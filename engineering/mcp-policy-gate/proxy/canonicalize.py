"""Use the same compact UTF-8 bytes for signing, hashing and forwarding."""
import hashlib
import json


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode("utf-8")


def args_sha256(arguments):
    return hashlib.sha256(canonical(arguments)).hexdigest()


def _unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON key")
    return obj


def parse(line):
    value = json.loads(line.decode("utf-8"), object_pairs_hook=_unique)
    canonical(value)  # Reject non-finite numbers and lone surrogates.
    return value
