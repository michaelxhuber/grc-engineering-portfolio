#!/usr/bin/env python3
"""Build and validate a CycloneDX 1.6 JSON SBOM from host package inventory.

Zero external runtime dependencies (Python standard library only). Produces a
deterministic, schema-conformant CycloneDX 1.6 SBOM covering installed Debian
packages and global npm packages without writing hostnames, filesystem paths,
IP addresses, or secrets.

Usage:
  python3 sbom.py --validate sbom.cdx.json
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
import urllib.parse
import uuid
from pathlib import Path
from typing import Any

from evidence_records import write_whole

SPEC_VERSION = "1.6"
SCHEMA_URI = "http://cyclonedx.org/schema/bom-1.6.schema.json"
OUTPUT_NAME = "sbom.cdx.json"
TOOL_NAME = "grc-evidence-collector"
TOOL_VERSION = "1.9.0"
SYSTEM_BOM_REF = "system-root"

_NAMESPACE = uuid.uuid5(
    uuid.NAMESPACE_URL,
    "https://github.com/michaelxhuber/grc-engineering-portfolio/evidence-collector/sbom",
)

URN_UUID_RE = re.compile(
    r"^urn:uuid:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$"
)
RFC3339_TZ_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$"
)
DISTRO_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
PURL_SAFE = "-._~"


def _iso_utc(value: str) -> str:
    """Normalize an ISO-8601 timestamp to RFC 3339 UTC."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Timestamp must be a non-empty ISO-8601 string")
    parsed = dt.datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=dt.timezone.utc)
    return parsed.astimezone(dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def normalize_distro(value: str | None) -> str:
    """Normalize an OS distro slug for pkg:deb PURLs, defaulting to debian."""
    if not isinstance(value, str):
        return "debian"
    cleaned = value.strip().strip('"').strip("'").lower()
    return cleaned if DISTRO_RE.fullmatch(cleaned) else "debian"


def _require_token(value: str, label: str) -> str:
    if not isinstance(value, str) or not value.strip() or any(ch.isspace() for ch in value):
        raise ValueError(f"Invalid {label}: {value!r}")
    return value.strip()


def deb_purl(name: str, version: str, arch: str, distro: str = "debian") -> str:
    """Build a Package URL for a Debian package."""
    pkg = _require_token(name, "deb package name")
    ver = _require_token(version, "deb package version")
    architecture = _require_token(arch, "deb architecture")
    ns = normalize_distro(distro)
    return (
        f"pkg:deb/{ns}/"
        f"{urllib.parse.quote(pkg, safe=PURL_SAFE)}@"
        f"{urllib.parse.quote(ver, safe=PURL_SAFE)}"
        f"?arch={urllib.parse.quote(architecture, safe=PURL_SAFE)}"
    )


def npm_purl(name: str, version: str) -> tuple[str | None, str, str]:
    """Return (group, short_name, purl) for a scoped or unscoped npm package."""
    raw_name = _require_token(name, "npm package name")
    ver = _require_token(version, "npm package version")
    if raw_name.startswith("@"):
        parts = raw_name.split("/")
        if len(parts) != 2 or len(parts[0]) < 2 or not parts[1]:
            raise ValueError(f"Invalid scoped npm package name: {raw_name!r}")
        group, short_name = parts[0], parts[1]
        purl = (
            f"pkg:npm/{urllib.parse.quote(group, safe=PURL_SAFE)}/"
            f"{urllib.parse.quote(short_name, safe=PURL_SAFE)}@"
            f"{urllib.parse.quote(ver, safe=PURL_SAFE)}"
        )
        return group, short_name, purl
    if "/" in raw_name:
        raise ValueError(f"Invalid unscoped npm package name: {raw_name!r}")
    purl = (
        f"pkg:npm/{urllib.parse.quote(raw_name, safe=PURL_SAFE)}@"
        f"{urllib.parse.quote(ver, safe=PURL_SAFE)}"
    )
    return None, raw_name, purl


def build_sbom(
    collected_at: str,
    deb_packages: Any = (),
    npm_packages: Any = (),
    *,
    distro: str = "debian",
    system_name: str = "linux-host",
    npm_prefixes_scanned: int = 0,
    register_sha256: str | None = None,
    incomplete_sources: Any = (),
) -> dict[str, Any]:
    """Construct a deterministic CycloneDX 1.6 JSON SBOM."""
    timestamp = _iso_utc(collected_at)
    host_label = system_name.strip() if isinstance(system_name, str) and system_name.strip() else "linux-host"
    norm_distro = normalize_distro(distro)

    by_purl: dict[str, dict[str, Any]] = {}
    deb_count = 0
    npm_count = 0

    for item in deb_packages:
        name, version, arch = item
        purl = deb_purl(name, version, arch, distro=norm_distro)
        if purl in by_purl:
            continue
        by_purl[purl] = {
            "type": "library",
            "bom-ref": purl,
            "name": name.strip(),
            "version": version.strip(),
            "purl": purl,
            "properties": [
                {"name": "ecosystem", "value": "deb"},
                {"name": "architecture", "value": arch.strip()},
            ],
        }
        deb_count += 1

    for item in npm_packages:
        name, version = item
        group, short_name, purl = npm_purl(name, version)
        if purl in by_purl:
            continue
        comp: dict[str, Any] = {
            "type": "library",
            "bom-ref": purl,
            "name": short_name,
            "version": version.strip(),
            "purl": purl,
            "properties": [
                {"name": "ecosystem", "value": "npm"},
            ],
        }
        if group is not None:
            comp["group"] = group
        by_purl[purl] = comp
        npm_count += 1

    components = [by_purl[k] for k in sorted(by_purl)]

    props: list[dict[str, str]] = [
        {"name": "components-total", "value": str(len(components))},
        {"name": "components-deb", "value": str(deb_count)},
        {"name": "components-npm", "value": str(npm_count)},
        {"name": "npm-prefixes-scanned", "value": str(int(npm_prefixes_scanned))},
        {"name": "os-distro", "value": norm_distro},
    ]
    if register_sha256:
        if not isinstance(register_sha256, str) or not SHA256_RE.fullmatch(register_sha256):
            raise ValueError("register_sha256 must be a 64-character lowercase hex digest")
        props.append({"name": "register-sha256", "value": register_sha256})
    bad_sources = sorted({str(s).strip() for s in incomplete_sources if str(s).strip()})
    if bad_sources:
        props.append({"name": "incomplete-sources", "value": ",".join(bad_sources)})

    serial_seed = json.dumps(
        {
            "timestamp": timestamp,
            "system": host_label,
            "purls": [c["purl"] for c in components],
            "register_sha256": register_sha256 or "",
            "incomplete": bad_sources,
        },
        sort_keys=True,
    )
    serial = f"urn:uuid:{uuid.uuid5(_NAMESPACE, serial_seed)}"

    return {
        "$schema": SCHEMA_URI,
        "bomFormat": "CycloneDX",
        "specVersion": SPEC_VERSION,
        "serialNumber": serial,
        "version": 1,
        "metadata": {
            "timestamp": timestamp,
            "tools": {
                "components": [
                    {
                        "type": "application",
                        "name": TOOL_NAME,
                        "version": TOOL_VERSION,
                    }
                ]
            },
            "component": {
                "type": "operating-system",
                "bom-ref": SYSTEM_BOM_REF,
                "name": host_label,
            },
            "properties": props,
        },
        "components": components,
        "dependencies": [
            {
                "ref": SYSTEM_BOM_REF,
                "dependsOn": [c["bom-ref"] for c in components],
            }
        ],
    }


def validate_document(doc: Any) -> list[str]:
    """Validate CycloneDX 1.6 SBOM structure and referential integrity using stdlib only."""
    errors: list[str] = []
    if not isinstance(doc, dict):
        return ["Root document must be a JSON object"]
    if doc.get("bomFormat") != "CycloneDX":
        errors.append(f"bomFormat must be 'CycloneDX', got {doc.get('bomFormat')!r}")
    if doc.get("specVersion") != SPEC_VERSION:
        errors.append(f"specVersion must be {SPEC_VERSION!r}, got {doc.get('specVersion')!r}")
    serial = doc.get("serialNumber")
    if not isinstance(serial, str) or not URN_UUID_RE.fullmatch(serial):
        errors.append(f"Invalid serialNumber: {serial!r}")
    version = doc.get("version")
    if not isinstance(version, int) or isinstance(version, bool) or version < 1:
        errors.append(f"version must be a positive integer, got {version!r}")

    meta = doc.get("metadata")
    if not isinstance(meta, dict):
        errors.append("Missing metadata object")
        return errors
    ts_val = meta.get("timestamp")
    if not isinstance(ts_val, str) or not RFC3339_TZ_RE.fullmatch(ts_val):
        errors.append(f"Invalid metadata.timestamp: {ts_val!r}")
    root_comp = meta.get("component")
    root_ref = root_comp.get("bom-ref") if isinstance(root_comp, dict) else None
    if not isinstance(root_ref, str) or not root_ref.strip():
        errors.append("Missing metadata.component.bom-ref")
    if not isinstance(root_comp, dict) or not isinstance(root_comp.get("name"), str) or not root_comp["name"].strip():
        errors.append("Missing metadata.component.name")

    components = doc.get("components")
    if not isinstance(components, list):
        errors.append("components must be a list")
        return errors

    seen_refs: set[str] = set()
    for idx, comp in enumerate(components):
        if not isinstance(comp, dict):
            errors.append(f"components[{idx}] must be an object")
            continue
        ref = comp.get("bom-ref")
        if not isinstance(ref, str) or not ref.strip():
            errors.append(f"components[{idx}] missing bom-ref")
        elif ref in seen_refs:
            errors.append(f"Duplicate component bom-ref: {ref!r}")
        else:
            seen_refs.add(ref)
        for field in ("type", "name", "version", "purl"):
            val = comp.get(field)
            if not isinstance(val, str) or not val.strip():
                errors.append(f"components[{idx}] missing {field}")
        purl = comp.get("purl")
        if isinstance(purl, str) and not purl.startswith(("pkg:deb/", "pkg:npm/")):
            errors.append(f"components[{idx}] unexpected purl: {purl!r}")

    known_refs = set(seen_refs)
    if isinstance(root_ref, str) and root_ref.strip():
        known_refs.add(root_ref)

    deps = doc.get("dependencies")
    if not isinstance(deps, list):
        errors.append("dependencies must be a list")
    else:
        for idx, dep in enumerate(deps):
            if not isinstance(dep, dict):
                errors.append(f"dependencies[{idx}] must be an object")
                continue
            ref = dep.get("ref")
            if ref not in known_refs:
                errors.append(f"Dangling dependency ref: {ref!r}")
            depends_on = dep.get("dependsOn", [])
            if not isinstance(depends_on, list):
                errors.append(f"dependencies[{idx}].dependsOn must be a list")
                continue
            for target in depends_on:
                if target not in seen_refs:
                    errors.append(f"Dangling dependsOn target: {target!r}")

    return errors


def write_sbom(
    out_dir: Path,
    collected_at: str,
    deb_packages: Any = (),
    npm_packages: Any = (),
    *,
    distro: str = "debian",
    system_name: str = "linux-host",
    npm_prefixes_scanned: int = 0,
    register_bytes: bytes | None = None,
    incomplete_sources: Any = (),
) -> Path:
    """Build, validate, and write sbom.cdx.json into out_dir."""
    digest = hashlib.sha256(register_bytes).hexdigest() if register_bytes is not None else None
    doc = build_sbom(
        collected_at,
        deb_packages,
        npm_packages,
        distro=distro,
        system_name=system_name,
        npm_prefixes_scanned=npm_prefixes_scanned,
        register_sha256=digest,
        incomplete_sources=incomplete_sources,
    )
    errors = validate_document(doc)
    if errors:
        raise ValueError("Generated CycloneDX SBOM failed validation: " + "; ".join(errors))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_NAME
    write_whole(target, json.dumps(doc, indent=2) + "\n")
    return target


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate a CycloneDX 1.6 JSON SBOM.")
    parser.add_argument("--validate", required=True, metavar="PATH", help="Validate an existing CycloneDX 1.6 SBOM JSON file")
    args = parser.parse_args(argv)
    target = Path(args.validate)
    doc = json.loads(target.read_text(encoding="utf-8"))
    errors = validate_document(doc)
    if errors:
        for err in errors:
            print(f"INVALID: {err}", file=sys.stderr)
        return 1
    print(f"VALID: {target} (CycloneDX {SPEC_VERSION})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
