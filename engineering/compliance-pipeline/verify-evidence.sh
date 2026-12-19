#!/usr/bin/env bash
# verify-evidence.sh <bundle.tar.gz>
# Fail at the first broken claim. Print CHAIN INTACT only after every check.
set -euo pipefail

BUNDLE="${1:?usage: verify-evidence.sh <bundle.tar.gz>}"

# Sidecar and bundle stay the originals next to this script unless overridden.
# Tamper test: pass a mutated copy; still check against the trusted sidecar.
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SIDECAR="${VERIFY_SIDECAR:-${ROOT}/evidence.tar.gz.sha256}"
SIGBUNDLE="${VERIFY_BUNDLE:-${ROOT}/evidence.sigstore.json}"
ISSUER="${COSIGN_CERTIFICATE_OIDC_ISSUER:-https://token.actions.githubusercontent.com}"
IDENTITY_DEFAULT="https://github.com/michaelxhuber/grc-eng-club-challenge/.github/workflows/grc-gate.yml@refs/heads/main"
IDENTITY_PREFIX="https://github.com/michaelxhuber/grc-eng-club-challenge/.github/workflows/grc-gate.yml@"
IDENTITY="${COSIGN_CERTIFICATE_IDENTITY:-}"

if [[ -z "${IDENTITY}" && -f "${ROOT}/evidence.identity.txt" ]]; then
  IDENTITY="$(tr -d '[:space:]' < "${ROOT}/evidence.identity.txt")"
fi
IDENTITY="${IDENTITY:-${IDENTITY_DEFAULT}}"

case "${IDENTITY}" in
  "${IDENTITY_PREFIX}"*) ;;
  *)
    echo "verify-evidence: identity is not this workflow: ${IDENTITY}" >&2
    exit 1
    ;;
esac

if [[ ! -f "${BUNDLE}" ]]; then
  echo "verify-evidence: missing bundle ${BUNDLE}" >&2
  exit 1
fi
if [[ ! -f "${SIDECAR}" ]]; then
  echo "verify-evidence: missing checksum ${SIDECAR}" >&2
  exit 1
fi
if [[ ! -f "${SIGBUNDLE}" ]]; then
  echo "verify-evidence: missing signature bundle ${SIGBUNDLE}" >&2
  exit 1
fi

# 1. Integrity — recompute SHA-256 and compare to the trusted sidecar.
if command -v sha256sum >/dev/null 2>&1; then
  ACTUAL="$(sha256sum "${BUNDLE}" | awk '{print $1}')"
else
  ACTUAL="$(shasum -a 256 "${BUNDLE}" | awk '{print $1}')"
fi
EXPECTED="$(awk '{print $1; exit}' "${SIDECAR}")"
if [[ -z "${EXPECTED}" || "${ACTUAL}" != "${EXPECTED}" ]]; then
  echo "verify-evidence: integrity fail (expected ${EXPECTED}, got ${ACTUAL})" >&2
  exit 1
fi

# 2. Authenticity — Cosign keyless verify, pinned issuer + this workflow identity.
cosign verify-blob "${BUNDLE}" \
  --bundle "${SIGBUNDLE}" \
  --certificate-identity="${IDENTITY}" \
  --certificate-oidc-issuer="${ISSUER}"

# 3. Preservation is a stretch (S3 Object Lock). Not required this week.

echo "CHAIN INTACT"
