"""Only the independent signer calls issue. The stdio client never gets the key."""
import hmac
import secrets
import time

from .canonicalize import args_sha256, canonical
from .evaluator import CATALOG, REGISTRY


def issue(key, session_id, tool, arguments, approver_id, justification, ttl=300):
    if not 0 < ttl <= 300 or len(key) < 32 or not justification.strip():
        raise ValueError("invalid approval parameters")
    now = time.time()
    spec = CATALOG[tool]
    claims = dict(session_id=session_id, tool=tool, args_sha256=args_sha256(arguments),
                  evaluation_id=secrets.token_hex(16), issued=now, expires=now + ttl,
                  approver=approver_id, justification=justification, approver_type="human",
                  status="approved", action=spec["action"], requested_scope=spec["required_scope"],
                  policy_revision=REGISTRY["policy_revision"])
    return dict(claims, signature=hmac.digest(key, canonical(claims), "sha256").hex())


def consume(token, key, session_id, tool, digest, human, agent, used):
    if not isinstance(token, dict) or len(key) < 32:
        raise ValueError("invalid approval")
    claims = token.copy()
    signature = claims.pop("signature")
    expected = hmac.digest(key, canonical(claims), "sha256").hex()
    if (not hmac.compare_digest(expected, signature)
            or not claims["issued"] <= time.time() < claims["expires"] <= claims["issued"] + 300
            or (claims["session_id"], claims["tool"], claims["args_sha256"]) != (session_id, tool, digest)
            or claims["approver"] in (human, agent) or claims["evaluation_id"] in used):
        raise ValueError("invalid approval")
    used.add(claims["evaluation_id"])
    return claims
