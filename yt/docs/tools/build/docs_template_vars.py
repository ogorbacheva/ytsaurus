"""Shared scalar preset loading and strict substitution for YFM entry pages.

This small YAML subset reads direct scalar children of default/audience presets.
Nested dictionaries stay with Diplodoc; they are never flattened or guessed.
The CLI renders a separate output for native RUN_PYTHON3. GitHub calls the same
functions with its resolved preview/production variables.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
from typing import Mapping, Sequence
from urllib.parse import urlsplit

if __package__:
    from .docs_inputs import InputError
else:
    # RUN_PYTHON3 uses runpy and supplies only the declared files in this directory.
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from docs_inputs import InputError

PRESET_SCALAR_RE = re.compile(r"^  ([A-Za-z0-9][A-Za-z0-9_.-]*):(?:\s+(.*?))?\s*$")
PLACEHOLDER_RE = re.compile(r"{{\s*([A-Za-z0-9][A-Za-z0-9_.-]*)\s*}}")
_INDENTED_SCALAR_RE = re.compile(r"^( +)([A-Za-z0-9][A-Za-z0-9_.-]*):(?:\s+(.*?))?\s*$")


def parse_scalar(value: str) -> str:
    value = value.strip()
    if value.startswith('"'):
        try:
            parsed = json.loads(value)
        except json.JSONDecodeError as error:
            raise InputError(f"Invalid quoted preset scalar {value!r}: {error}") from error
        if not isinstance(parsed, str):
            raise InputError(f"Expected string preset scalar, found: {value!r}")
        return parsed
    if value.startswith("'") and value.endswith("'"):
        return value[1:-1].replace("''", "'")
    return value


def public_presets(path: Path, modules: Sequence[dict] | None = None, *, site: str | None = None) -> str:
    """Expand public.docs-url for the full registry, including single-module builds."""
    text = path.read_text(encoding="utf-8")
    profiles = list(re.finditer(r"(?m)^public:[ \t]*\n(?:[ #].*\n?|\n)*", text))
    sections = list(re.finditer(r"(?m)^  docs-url:[ \t]*\n((?:    .*\n?|\n)*)", text))
    if not sections and site is None:
        # A CI overlay or an older release branch may already have concrete roots.
        return text
    if len(profiles) != 1 or len(sections) != 1 or not profiles[0].start() < sections[0].start() < profiles[0].end():
        raise InputError(f"Expected one public.docs-url section in {path}")
    section = sections[0]
    sites = {}
    for line in section[1].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = PRESET_SCALAR_RE.fullmatch(line[2:])
        if not match or match[1] not in ("prod", "preprod") or match[1] in sites or not match[2]:
            raise InputError(f"Invalid public.docs-url entry in {path}: {line}")
        base = parse_scalar(match[2])
        url = urlsplit(base)
        if (
            url.scheme != "https"
            or not url.hostname
            or url.username is not None
            or any(c.isspace() or c in "?#" for c in base)
            or base.endswith("/")
        ):
            raise InputError(f"Expected an HTTPS docs root without query, fragment or trailing slash: {base}")
        sites[match[1]] = base
    site = site or "prod"
    if set(sites) != {"prod", "preprod"} or site not in sites:
        raise InputError(f"Expected prod and preprod in public.docs-url in {path}")
    if modules is None:
        if __package__:
            from .docs_modules import PUBLIC_REGISTRY, read_registry
        else:
            from docs_modules import PUBLIC_REGISTRY, read_registry

        registry = path.parents[1] / PUBLIC_REGISTRY
        modules = read_registry(registry)["modules"]
    base = sites[site]
    roots = {"docs_root": base}
    for module in modules:
        name = module["name"]
        root = base if name == "landing" else f"{base}/{name}"
        roots[f"{name}-docs-root"] = root
        roots[f"navigation-{name}-root"] = root
    for line in text.splitlines():
        match = PRESET_SCALAR_RE.fullmatch(line)
        if match and match[1] in roots:
            raise InputError(f"Duplicate generated preset {match[1]} in {path}")
    values = "".join(f"  {key}: {value}\n" for key, value in roots.items())
    return text[: section.start()] + values + text[section.end() :]


def project_presets(common: Path, profile: Path, audience: str, modules: Sequence[dict] | None = None) -> str:
    """Combine the two root sections without reserializing nested YFM values."""
    if audience not in {"public", "internal"}:
        raise InputError(f"Unsupported documentation audience: {audience}")
    defaults = common.read_text(encoding="utf-8")
    values = public_presets(profile, modules) if audience == "public" else profile.read_text(encoding="utf-8")
    for path, text, section in ((common, defaults, "default"), (profile, values, audience)):
        headers = [line.partition("#")[0].rstrip() for line in text.splitlines() if line and line[0] not in " #"]
        if headers != [f"{section}:"]:
            raise InputError(f"Expected only the {section} section in {path}")
    return defaults.rstrip("\n") + "\n\n" + values


def load_preset_scalars(path: Path, audience: str = "public", *, require_audience: bool = True) -> dict[str, str]:
    text = public_presets(path) if audience == "public" else path.read_text(encoding="utf-8")
    return parse_preset_scalars(text, path, audience, require_audience=require_audience)


def parse_preset_scalars(
    text: str, path: Path, audience: str = "public", *, require_audience: bool = True
) -> dict[str, str]:
    if audience not in {"public", "internal"}:
        raise InputError(f"Unsupported documentation audience: {audience}")
    sections: dict[str, dict[str, str]] = {"default": {}, audience: {}}
    found = set()
    section, indent = None, None
    for line in text.splitlines():
        if line and not line[0].isspace() and not line.startswith("#"):
            key = line.split(":", 1)[0]
            section = key if key in sections else None
            if section:
                found.add(section)
            indent = None
            continue
        if section is None:
            continue
        match = _INDENTED_SCALAR_RE.fullmatch(line)
        if not match:
            continue
        if indent is None:
            indent = len(match[1])
        value = match[3]
        if len(match[1]) != indent or value is None:
            continue
        # Multiline/structured values are not scalar template inputs. A page
        # that tries to use one fails below as an unknown variable.
        if value.startswith(("|", ">", "{", "[")) or (value.startswith("'") and not value.endswith("'")):
            continue
        sections[section][match[2]] = parse_scalar(value)
    if require_audience and audience not in found:
        raise InputError(f"Preset has no {audience} section: {path}")
    return {**sections["default"], **sections[audience]}


def load_public_scalars(path: Path) -> dict[str, str]:
    return load_preset_scalars(path, "public")


def merge_variables(*layers: Mapping[str, str], overrides: Mapping[str, str] | None = None) -> dict[str, str]:
    variables = {}
    for layer in (*layers, overrides or {}):
        for name, value in layer.items():
            if not isinstance(name, str) or not isinstance(value, str):
                raise InputError("Template variable names and values must be strings")
            variables[name] = value
    return variables


def load_variables(
    paths: Sequence[Path], audience: str, language: str, overrides: Mapping[str, str] | None = None
) -> dict[str, str]:
    variables = merge_variables(
        *(load_preset_scalars(path, audience, require_audience=False) for path in paths), overrides=overrides
    )
    if variables.get("lang") != language:
        raise InputError(f"Language preset mismatch: expected lang={language!r}, found {variables.get('lang')!r}")
    return variables


def render_template(text: str, variables: Mapping[str, str], context: str) -> str:
    names = set(PLACEHOLDER_RE.findall(text))
    missing = sorted(name for name in names if name not in variables)
    if missing:
        raise InputError(f"Unknown assembly-time variables in {context}: {', '.join(missing)}")
    rendered = PLACEHOLDER_RE.sub(lambda match: variables[match.group(1)], text)
    if PLACEHOLDER_RE.search(rendered):
        raise InputError(f"Unresolved assembly-time variables in {context}")
    return rendered


def render_template_file(path: Path, variables: Mapping[str, str], module: str, language: str) -> None:
    rendered = render_template(path.read_text(encoding="utf-8"), variables, f"{module}/{language}")
    path.write_text(rendered, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--preset-file", action="append", type=Path, required=True)
    parser.add_argument("--audience", choices=("public", "internal"), required=True)
    parser.add_argument("--language", required=True)
    parser.add_argument("--module", required=True)
    parser.add_argument(
        "--vars-file", type=Path, help="Optional resolved build-profile overrides as a flat JSON object."
    )
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve():
        parser.error("The native output must differ from its source")
    try:
        overrides = json.loads(args.vars_file.read_text()) if args.vars_file else {}
        if not isinstance(overrides, dict):
            raise InputError("Build-profile variables must be a JSON object")
        variables = load_variables(args.preset_file, args.audience, args.language, overrides)
        text = render_template(args.input.read_text(encoding="utf-8"), variables, f"{args.module}/{args.language}")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError, InputError) as error:
        parser.exit(1, f"Documentation template preparation failed: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
