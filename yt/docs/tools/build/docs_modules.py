"""Read the public project registry and resolve shared build and release inputs."""

from __future__ import annotations

from pathlib import Path
import re
import sys

try:
    import yaml
except ModuleNotFoundError:
    # Arcadia CI may run system Python without site packages.
    root = Path(__file__).resolve().parents[4]
    if not (root / ".arc").exists():
        raise
    sys.path.insert(0, str(root / "contrib/python/PyYAML/py3"))
    import yaml


PUBLIC_REGISTRY = Path("public/config/docs-modules.yaml")


class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        result = super().construct_mapping(node, deep)
        if len(result) != len(node.value):
            raise ValueError(f"Duplicate key near line {node.start_mark.line + 1}")
        return result


def read_registry(path: Path) -> dict:
    try:
        document = yaml.load(path.read_text(encoding="utf-8"), Loader=UniqueLoader)
    except yaml.YAMLError as error:
        raise ValueError(f"Cannot parse {path}: {error}") from error
    if not isinstance(document, dict):
        raise ValueError(f"Expected a mapping in {path}")
    return document


def docs_version_format(module: dict) -> str:
    """Validate the header version and return its format for release updates."""
    fmt = module.get("docs_version_format", "X.Y")
    if fmt not in ("X.Y", "X.Y.Z"):
        raise ValueError(f"Invalid docs_version_format for {module['name']}: {fmt!r}")
    version = module["docs_version"]
    number = r"(?:0|[1-9][0-9]*)"
    pattern = rf"{number}\.{number}" + (rf"\.{number}" if fmt == "X.Y.Z" else "")
    if not isinstance(version, str) or not re.fullmatch(pattern, version):
        raise ValueError(f'Module {module["name"]} must specify docs_version as a quoted "{fmt}" without v')
    return fmt


def check_path(path: str) -> None:
    if (
        not isinstance(path, str)
        or not re.fullmatch(r"[a-zA-Z0-9_./-]+", path)
        or path.startswith("/")
        or any(part in {"", ".", "..", ".git"} for part in path.split("/"))
    ):
        raise ValueError(f"Invalid documentation dependency: {path!r}")


def dependency_paths(module: dict, *, local_only: bool = False) -> list[str]:
    """Resolve paths in the Arcadia tree, also used as checkout destinations on GitHub."""
    paths = []
    for group in module.get("dependencies", []):
        if not isinstance(group, dict) or set(group) - {"repository", "prefix", "paths", "ref"}:
            raise ValueError(f"Invalid dependency group in {module['name']}")
        prefix, repo = group.get("prefix"), group.get("repository")
        check_path(prefix)
        if repo == "self":
            if "ref" in group:
                raise ValueError("Local inputs use the source commit")
        else:
            if not re.fullmatch(r"[\w-]+/[\w.-]+", repo or "") or not re.fullmatch(
                r"[a-f0-9]{40}", group.get("ref", "")
            ):
                raise ValueError(f"Expected a repository and pinned commit for {prefix}")
            if not prefix.startswith("yt/") or prefix.split("/")[1] == "docs":
                raise ValueError(f"Invalid external checkout destination: {prefix}")
            if local_only:
                continue
        if not isinstance(group.get("paths"), list) or not group["paths"]:
            raise ValueError(f"Expected at least one path for {prefix}")
        for path in group["paths"]:
            check_path(path)
            paths.append(f"{prefix}/{path}")
    if len(set(paths)) != len(paths):
        raise ValueError(f"Duplicate dependency in {module['name']}")
    return paths


def trigger_paths(document: dict, module: dict) -> list[str]:
    name = module["name"]
    paths = [f"yt/docs/public/{name}/**"]
    if module["common"]:
        paths.append(f"yt/docs/common/{name}/**")
    return paths + document["shared_dependencies"] + dependency_paths(module, local_only=True)


def release_policy(document: dict) -> dict:
    """Adapt each module's release rule to the event selector."""
    if document.get("schema_version") != 1 or set(document) != {
        "schema_version",
        "trunk",
        "modules",
        "shared_dependencies",
    }:
        raise ValueError("Expected docs-modules.yaml with trunk, modules and shared_dependencies")
    shared = document["shared_dependencies"]
    if not isinstance(shared, list) or not document["modules"]:
        raise ValueError("Expected shared dependencies and at least one module")
    for path in shared:
        check_path(path.removesuffix("/**"))
    rules = {}
    for module in document["modules"]:
        if not isinstance(module.get("release"), dict) or not isinstance(module.get("common"), bool):
            raise ValueError(f"Missing release rule or common flag for {module.get('name')}")
        dependency_paths(module)
        rules[module["name"]] = module["release"]
    config = {"schema_version": 2, "trunk": document["trunk"], "components": rules}
    validate(config, [m["name"] for m in document["modules"]])
    return config


def validate(config, modules):
    if config.get("schema_version") != 2 or set(config) != {"schema_version", "trunk", "components"}:
        raise ValueError("Expected release policy schema 2 with trunk and components")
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
        if rule.get("source") not in ("release_branch", "release_tag") or set(rule) != {"source", "arcadia", "github"}:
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
