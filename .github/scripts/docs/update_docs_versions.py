"""Refresh static header labels from published GitHub releases."""

import argparse
import re
import sys
import tempfile
from pathlib import Path

import yaml

from docs_release import DOCS, REGISTRY, list_releases, pattern, read_registry, stable

sys.path.insert(0, str(DOCS))
from tools.build.docs_modules import docs_version_format  # noqa: E402
from tools.sync import build_global_navigation as navigation  # noqa: E402


def version_key(version):
    return tuple(map(int, version.split(".")))


def version_updates(modules, get_releases):
    releases = {}
    updates = {}
    for module in modules:
        if "docs_version_source" not in module or "docs_version" not in module:
            continue
        name = module["name"]
        source = module["docs_version_source"]
        repository = source["repository"]
        prefix = source["tag_prefix"]
        if not re.fullmatch(r"[\w.-]+/[\w.-]+", repository) or not re.fullmatch(r"[\w.-]+(?:/[\w.-]+)*", prefix):
            raise ValueError(f"Invalid docs_version_source for {name}")
        current = module["docs_version"]
        include_patch = docs_version_format(module) == "X.Y.Z"
        if repository not in releases:
            releases[repository] = get_releases(repository)
        tag = pattern(prefix + "/{version}.{patch}")
        versions = {
            f"{match['version']}.{match['patch']}" if include_patch else match["version"]
            for release in releases[repository]
            if stable(release) and (match := tag.fullmatch(release["tag_name"]))
        }
        if not versions:
            raise ValueError(f"No stable releases for {name} in {repository} with prefix {prefix}/")
        latest = max(versions, key=version_key)
        if version_key(latest) > version_key(current):
            updates[name] = latest
    return updates


def fields(node):
    return {key.value: value for key, value in node.value}


def replace_versions(text, updates):
    # Replace just the quoted scalars. A full YAML dump would discard comments and reformat dependencies.
    modules = fields(yaml.compose(text, Loader=yaml.SafeLoader))["modules"]
    for node in reversed(modules.value):
        module = fields(node)
        name = module["name"].value
        if name in updates:
            value = module["docs_version"]
            start, end = value.start_mark.index, value.end_mark.index
            if value.style not in ('"', "'") or text[start:end] != value.style + value.value + value.style:
                raise ValueError(f"Expected a quoted docs_version scalar for {name}")
            text = text[: start + 1] + updates[name] + text[end - 1 :]
    return text


def sync(docs, registry, get_releases, dry_run=False):
    document = read_registry(registry)
    updates = version_updates(document["modules"], get_releases)
    if not updates:
        print("Header versions are up to date.")
        return
    if navigation.check(navigation.collect_updates(docs, registry), docs):
        raise ValueError("Regenerate stale navigation before updating versions")
    for module in document["modules"]:
        name = module["name"]
        if name in updates:
            print(f"{name}: {module['docs_version']} -> {updates[name]}")
            module["docs_version"] = updates[name]

    text = replace_versions(registry.read_text(encoding="utf-8"), updates)
    with tempfile.TemporaryDirectory() as tmp:
        proposed = Path(tmp) / registry.name
        proposed.write_text(text, encoding="utf-8")
        if read_registry(proposed) != document:
            raise ValueError("Unexpected registry changes")
        headers = navigation.collect_updates(docs, proposed)

    if not dry_run:
        registry.write_text(text, encoding="utf-8")
        navigation.build(headers, docs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Show version changes without modifying files")
    sync(DOCS, REGISTRY, list_releases, dry_run=parser.parse_args().dry_run)
