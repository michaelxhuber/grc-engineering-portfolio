#!/usr/bin/env bash
# Static checks for Python, shell scripts and GitHub workflows.
# Install the pinned tools first, as described in QA.md.
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."

missing=()
for tool in ruff shellcheck actionlint; do
  command -v "$tool" >/dev/null 2>&1 || missing+=("$tool")
done
if (( ${#missing[@]} )); then
  echo "Missing: ${missing[*]}. Install the tools in tools/requirements-dev.txt as described in QA.md." >&2
  exit 127
fi

# ruff would leave out folders and files that an ignore file names, but it checks each file that the command names.
git ls-files -z --cached --others --exclude-standard '*.py' | xargs -0 ruff check --

# The hook has no .sh suffix.
scripts=()
while IFS= read -r file; do
  scripts+=("$file")
done < <(git ls-files '*.sh' '.githooks/*')
if (( ${#scripts[@]} == 0 )); then
  echo "No shell scripts found. Run this inside the git repository." >&2
  exit 1
fi
shellcheck "${scripts[@]}"

actionlint
echo "Static checks passed: Python, ${#scripts[@]} shell scripts, GitHub workflows."
