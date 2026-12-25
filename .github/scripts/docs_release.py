"""Select public documentation from the event, the release policy and the branch diff."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

import yaml

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "yt/docs"
sys.path.insert(0, str(DOCS / "tools"))
from docs_inputs import audience_content, iter_code_directives  # noqa: E402

SHARED = {
    "yt/docs/public/config/presets.yaml",
    "yt/docs/public/config/search-projects.yaml",
    "yt/docs/tools/docs-modules.json",
    "yt/docs/tools/assemble-modular-docs.py",
    "yt/docs/tools/docs_inputs.py",
    "yt/docs/tools/docs_template_vars.py",
    "yt/docs/public/presets.yaml",
    ".github/scripts/assemble-modular-docs.py",
    ".github/docs-modules.json",
}
VERSION = r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)"


class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        result = super().construct_mapping(node, deep)
        if len(result) != len(node.value):
            raise ValueError(f"Duplicate key near line {node.start_mark.line + 1}")
        return result


def pattern(template):
    return re.compile(
        re.escape(template).replace(r"\{version\}", f"(?P<version>{VERSION})").replace(r"\{patch\}", "[0-9]+")
    )


def validate(config, modules):
    if config.get("schema_version") != 1 or set(config) != {"schema_version", "trunk", "components"}:
        raise ValueError("Expected release policy schema 1 with trunk and components")
    for platform in ("arcadia", "github"):
        if not re.fullmatch(r"[\w./-]+", config["trunk"][platform]["branch"]):
            raise ValueError(f"Invalid {platform} trunk branch")
    components = config["components"]
    if set(components) != set(modules) or len(modules) != len(components):
        raise ValueError(f"Release policy must cover each module once: {modules}")
    seen = set()
    for name, rule in components.items():
        if not re.fullmatch(r"[a-z][a-z0-9-]*", name):
            raise ValueError(f"Invalid component {name!r}")
        if rule == {"source": "trunk"}:
            continue
        if rule.get("source") != "release" or set(rule) != {"source", "arcadia", "github"}:
            raise ValueError(f"Invalid source configuration for {name}")
        github = rule["github"]
        if set(github) - {"repository", "branch", "release_tag", "publish_enabled"}:
            raise ValueError(f"Unknown GitHub option for {name}")
        if not isinstance(github.get("publish_enabled", True), bool):
            raise ValueError(f"Expected boolean publish_enabled for {name}")
        if github["repository"] != "self" and github.get("publish_enabled", True):
            raise ValueError(f"Cross-repository publication is disabled for {name}")
        for key, template, suffix in (
            ("arcadia", rule["arcadia"]["branch"], "{version}"),
            ("github", github["branch"], "{version}"),
            ("tag", github["release_tag"], "{version}.{patch}"),
        ):
            if not re.fullmatch(r"[a-zA-Z0-9_./-]+" + re.escape(suffix), template) or ".." in template:
                raise ValueError(f"Invalid {name} {key} template: {template}")
            if (key, template) in seen:
                raise ValueError(f"Ambiguous {key} template: {template}")
            seen.add((key, template))


def read_config():
    config = yaml.load((DOCS / "public/config/releases.yaml").read_text(), Loader=UniqueLoader)
    registry = json.loads((DOCS / "tools/docs-modules.json").read_text())
    validate(config, [m["name"] for m in registry["modules"]])
    return config


def stable(release):
    return bool(release["published_at"]) and not release["draft"] and not release["prerelease"]


def version_only(rule, version, releases):
    tags = pattern(rule["github"]["release_tag"])
    versions = {
        match["version"] for r in releases if stable(r) and (match := tags.fullmatch(r["tag_name"]))
    }
    if version not in versions:
        return None
    latest = max(versions, key=lambda v: tuple(map(int, v.split("."))))
    return version != latest


def list_releases():
    # The latest release of the repository may belong to a different product.
    pages = subprocess.check_output([
        "gh", "api", "--paginate", "--slurp", f"repos/{os.environ['GITHUB_REPOSITORY']}/releases?per_page=100"
    ])
    return [release for page in json.loads(pages) for release in page]


def targets(config, event_name, event, get_releases=list_releases):
    """Return candidate components, branch and version. No file filter on first release."""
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
            return [n for n, r in rules.items() if r["source"] == "trunk"], ref, ""
    else:
        return [], "", ""

    for name, rule in rules.items():
        if rule["source"] != "release" or not rule["github"].get("publish_enabled", True):
            continue
        github = rule["github"]
        match = pattern(github["release_tag" if is_release else "branch"]).fullmatch(ref)
        if match:
            version = match["version"]
            if not is_release and version_only(rule, version, get_releases()) is None:
                return [], "", ""
            return [name], github["branch"].format(version=version), version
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


def affected(name, files, source):
    prefixes = (f"yt/docs/public/{name}/", f"yt/docs/common/{name}/")
    assets = ("yt/docs/public/navigation/_assets/", "yt/docs/navigation/_assets/")
    if files & SHARED or any(path.startswith(prefixes + assets) for path in files):
        return True
    # Compare actual public code includes, not an entire SDK or examples directory.
    external = {p for p in files if not p.startswith("yt/docs/")}
    if external:
        for prefix in prefixes:
            for page in (source / prefix).rglob("*.md"):
                text = audience_content(page.read_text(), page)
                if any(code.source in external for code in iter_code_directives(text, page)):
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
    config = read_config()
    if args.step == "validate":
        return
    if args.step == "select":
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
        names, branch, version = targets(config, os.environ["GITHUB_EVENT_NAME"], event)
        output(candidates=json.dumps(names), branch=branch, version=version)
    elif args.step == "plan":
        source = Path("source")
        names = json.loads(os.environ["CANDIDATES"])
        commit = subprocess.check_output(["git", "-C", source, "rev-parse", "HEAD"], text=True).strip()
        if os.environ["GITHUB_EVENT_NAME"] == "push":
            if commit != os.environ["GITHUB_SHA"]:
                raise ValueError("Checkout does not match pushed commit")
            files = changed_files(source, os.environ["BEFORE"], commit)
            names = [name for name in names if affected(name, files, source)]
        revision = hashlib.sha256(f"{commit}:{os.environ['BRANCH']}".encode()).hexdigest()[:40]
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
