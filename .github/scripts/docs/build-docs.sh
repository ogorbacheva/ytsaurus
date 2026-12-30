#!/usr/bin/env bash
# Run in the source checkout. The caller supplies one revision for the whole push.
set -euo pipefail

component=${1:?module}
revision=${2:?revision}
version=${3:-}
tools=yt/docs/tools
registry=yt/docs/public/config/docs-modules.yaml
# A release or an older push can still use the previous registry location.
if [[ ! -f "$registry" && -f "$tools/docs-modules.yaml" ]]; then registry=$tools/docs-modules.yaml; fi
assembler=$tools/build/assemble-modular-docs.py
# Release branches cut before the registry migration still use JSON.
if [[ ! -f "$registry" && -n "$version" ]]; then registry=$tools/docs-modules.json; fi
# The current policy may build an older main commit as well as a release branch.
if [[ ! -f "$assembler" && -f "$tools/assemble-modular-docs.py" ]]; then
    assembler=$tools/assemble-modular-docs.py
elif [[ -n "$version" && ! -f "$assembler" ]]; then
    assembler=.github/scripts/assemble-modular-docs.py
    registry=.github/docs-modules.json
fi
input="_docs-input/$component"
output="build-output-md/$component"

mode=(--public-head-preview)
if [[ -n "$version" ]]; then
    routes=$(python3 - "$registry" "$component" "$version" <<'PYTHON'
import json
from pathlib import Path
import sys
import yaml

registry, selected, version = sys.argv[1:]
modules = yaml.safe_load(Path(registry).read_text())["modules"]
print(json.dumps({m["name"]: "?version=" + version if m["name"] == selected else "" for m in modules}))
PYTHON
    )
    mode=(--public-version-preview --route-queries "$routes")
fi

python3 "$assembler" --source-root yt/docs --registry "$registry" \
    --module "$component" --output-root _docs-input --clean --docs-revision "$revision" \
    --docs-revision-query '' "${mode[@]}"

jq -e --arg component "$component" '
    .modules | length == 1 and (.[0] |
        .name == $component and .storage_prefix == $component and
        .viewer_url == ("https://common-ytsaurus---" + $component + ".viewer.ydocs.io"))
' _docs-input/assembly-manifest.json
yfm -i "$input" -o "build-output-html/$component" --strict
yfm -i "$input" -o "$output" --strict --output-format md --add-map-file --allow-custom-resources --no-search
grep -Eq "^[[:space:]]*project-name: $component$" "$output/.yfm"
grep -Fq 'no-index: true' "$output/.yfm"
grep -Fq 'unrestrict-revision-access: true' "$output/.yfm"
for lang in ru en; do
    test -s "build-output-html/$component/$lang/index.html"
    test -s "$output/$lang/index.md" || test -s "$output/$lang/index.yaml"
    if [[ -n "$version" ]]; then
        grep -Fq "?version=$version" "$output/$lang/toc.yaml"
    fi
done
