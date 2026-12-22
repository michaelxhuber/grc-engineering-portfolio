#!/usr/bin/env bash
# Static checks for Python, shell scripts and GitHub workflows.
# Install the pinned tools first: pip install -r tools/requirements-dev.txt
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."

missing=()
for tool in ruff shellcheck actionlint; do
  command -v "$tool" >/dev/null 2>&1 || missing+=("$tool")
done
if (( ${#missing[@]} )); then
  echo "Missing: ${missing[*]}. Run: pip install -r tools/requirements-dev.txt" >&2
  exit 127
fi

ruff check . .agents/skills

# site/ is frozen. The hook has no .sh suffix.
scripts=()
while IFS= read -r file; do
  scripts+=("$file")
done < <(git ls-files '*.sh' '.githooks/*' | grep -v '^site/')
if (( ${#scripts[@]} == 0 )); then
  echo "No shell scripts found. Run this inside the git repository." >&2
  exit 1
fi
shellcheck "${scripts[@]}"

actionlint
echo "Static checks passed: Python, ${#scripts[@]} shell scripts, GitHub workflows."
