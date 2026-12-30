#!/usr/bin/env bash
# Usage: bash tools/preview/github.sh [output-directory] [module|all]
set -Eeuo pipefail
trap 'printf "Documentation preview failed at line %s.\n" "${LINENO}" >&2' ERR

docs_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
repo_dir="$(cd -- "${docs_dir}/../.." && pwd)"
preview_tmp="$(mktemp -d "${TMPDIR:-/tmp}/ytsaurus-docs-preview.XXXXXX")"
trap 'rm -rf -- "${preview_tmp}"' EXIT
output_dir="${1:-${preview_tmp}/html}"
module="${2:-core}"
registry="${docs_dir}/public/config/docs-modules.yaml"

set -- --source-root "${docs_dir}" --repository-root "${repo_dir}" \
  --registry "${registry}" --output-root "${preview_tmp}/input" --docs-revision-query ''
if [[ "${module}" != all ]]; then
  set -- "$@" --module "${module}"
fi
python3 "${docs_dir}/tools/build/assemble-modular-docs.py" "$@"

while IFS= read -r selected; do
  npx --yes --package=@diplodoc/cli@5.56.0 yfm \
    -i "${preview_tmp}/input/${selected}" -o "${output_dir}/${selected}" --strict
  printf 'Preview: http://localhost:8888/%s/\n' "${selected}"
done < <(python3 -c 'import json, sys; print("\n".join(item["name"] for item in json.load(open(sys.argv[1]))["modules"]))' \
  "${preview_tmp}/input/assembly-manifest.json")

python3 -m http.server 8888 --bind 127.0.0.1 --directory "${output_dir}"
