#!/usr/bin/env bash
# Write the Python lock files (*requirements*.txt) with checksums from the *requirements*.in files.
# Run it with the Python version of the CI runner, because the lock files hold the packages for that version.
# Existing versions stay, unless you pass an option of pip-compile such as --upgrade.
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."

if ! command -v pip-compile >/dev/null 2>&1; then
  echo "Missing: pip-compile. Install the tools as described in QA.md first." >&2
  exit 127
fi

git ls-files -z --cached --others --exclude-standard '*requirements*.in' | while IFS= read -r -d '' file; do
  (cd "$(dirname "$file")" && pip-compile --quiet --generate-hashes --allow-unsafe --strip-extras "$@" "$(basename "$file")")
  echo "Locked: ${file%.in}.txt"
done
