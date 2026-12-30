"""Select public documentation from the event, the release policy and the branch diff."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
DOCS = ROOT / "yt/docs"
sys.path.insert(0, str(DOCS / "tools/build"))
from docs_modules import PUBLIC_REGISTRY, read_registry, release_policy, trigger_paths  # noqa: E402

REGISTRY = DOCS / PUBLIC_REGISTRY
VERSION = r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)"


def pattern(template):
    return re.compile(
        re.escape(template)
        .replace(r"\{version\}", f"(?P<version>{VERSION})")
        .replace(r"\{patch\}", r"(?P<patch>0|[1-9][0-9]*)")
    )


def read_config():
    return release_policy(read_registry(REGISTRY))


def stable(release):
    return bool(release["published_at"]) and not release["draft"] and not release["prerelease"]


def docs_version(rule, match):
    if rule["source"] == "release_tag":
        return f"{match['version']}.{match['patch']}"
    return match["version"]


def version_only(rule, version, releases):
    tags = pattern(rule["github"]["release_tag"])
    versions = {docs_version(rule, match) for r in releases if stable(r) and (match := tags.fullmatch(r["tag_name"]))}
    if version not in versions:
        return None
    latest = max(versions, key=lambda v: tuple(map(int, v.split("."))))
    return version != latest


def list_releases(repository=None):
    # The latest release of the repository may belong to a different product.
    repository = repository or os.environ["GITHUB_REPOSITORY"]
    pages = subprocess.check_output(
        ["gh", "api", "--paginate", "--slurp", f"repos/{repository}/releases?per_page=100"]
    )
    return [release for page in json.loads(pages) for release in page]


def targets(config, event_name, event, event_sha, get_releases=list_releases):
    """Return components, checkout ref and Viewer version. Only release_branch reads the branch tip on a release."""
    rules = config["components"]
    is_release = event_name == "release"
    if is_release:
        release = event["release"]
        if event["action"] != "published" or not stable(release):
            return [], "", ""
        ref = release["tag_name"]
    elif event_name == "push" and not event.get("deleted") and not event.get("created"):
        if not event["ref"].startswith("refs/heads/"):
            return [], "", ""
        ref = event["ref"].removeprefix("refs/heads/")
        if ref == config["trunk"]["github"]["branch"]:
            return [n for n, r in rules.items() if r["source"] == "trunk"], event_sha, ""
    else:
        return [], "", ""

    for name, rule in rules.items():
        if rule["source"] == "trunk" or not rule["github"].get("publish_enabled", True):
            continue
        if not is_release and rule["source"] != "release_branch":
            continue
        github = rule["github"]
        match = pattern(github["release_tag" if is_release else "branch"]).fullmatch(ref)
        if match:
            version = docs_version(rule, match)
            if not is_release and version_only(rule, version, get_releases()) is None:
                return [], "", ""
            if is_release and rule["source"] == "release_branch":
                return [name], "refs/heads/" + github["branch"].format(version=version), version
            return [name], event_sha, version
    return [], "", ""


def changed_files(source, before, after):
    # Compare both ends of a multi-commit push, including removed and renamed files.
    for sha in (before, after):
        if not re.fullmatch(r"[a-f0-9]{40}", sha) or sha == "0" * 40:
            raise ValueError(f"Invalid push commit: {sha}")
    git = ["git", "-C", str(source)]
    subprocess.run(git + ["fetch", "--no-tags", "--depth=1", "--filter=blob:none", "origin", before], check=True)
    data = subprocess.check_output(git + ["diff", "--no-renames", "--name-only", "-z", before, after])
    return set(os.fsdecode(data).split("\0")) - {""}


def affected(name, files, document):
    module = next(m for m in document["modules"] if m["name"] == name)
    for path in trigger_paths(document, module):
        if path.endswith("/**"):
            if any(file.startswith(path[:-2]) for file in files):
                return True
        elif path in files:
            return True
    return False


def output(**values):
    with open(os.environ["GITHUB_OUTPUT"], "a") as out:
        for key, value in values.items():
            print(f"{key}={value}", file=out)
            print(f"{key}={value}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=["validate", "select", "plan", "publish"])
    args = parser.parse_args()
    document = read_registry(REGISTRY)
    config = release_policy(document)
    if args.step == "validate":
        return
    if args.step == "select":
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
        names, ref, version = targets(config, os.environ["GITHUB_EVENT_NAME"], event, os.environ["GITHUB_SHA"])
        output(candidates=json.dumps(names), checkout_ref=ref, version=version)
    elif args.step == "plan":
        source = Path("source")
        names = json.loads(os.environ["CANDIDATES"])
        commit = subprocess.check_output(["git", "-C", source, "rev-parse", "HEAD"], text=True).strip()
        ref = os.environ["CHECKOUT_REF"]
        if not ref.startswith("refs/heads/") and commit != os.environ["GITHUB_SHA"]:
            raise ValueError("Checkout does not match the event commit")
        if os.environ["GITHUB_EVENT_NAME"] == "push":
            files = changed_files(source, os.environ["BEFORE"], commit)
            names = [name for name in names if affected(name, files, document)]
        # Two releases can tag the same commit but embed different version links.
        revision = hashlib.sha256(f"{commit}:{os.environ['VERSION']}".encode()).hexdigest()[:40]
        output(components=json.dumps(names), revision=revision, commit=commit)
    else:
        # Re-evaluate after the build: a newer stable series may have shipped meanwhile.
        rule = config["components"][os.environ["COMPONENT"]]
        version = os.environ["VERSION"]
        if rule["source"] == "trunk":
            if version:
                raise ValueError("Trunk cannot have a version")
            only = False
        else:
            only = version_only(rule, version, list_releases())
            if only is None or not rule["github"].get("publish_enabled", True):
                raise ValueError("No matching published stable release")
        output(version_only=json.dumps(only))


if __name__ == "__main__":
    main()
