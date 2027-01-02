#!/usr/bin/env python3
"""Get an outside timestamp for the stored registers and copy them to locked storage (part of A.5.28).

  python3 evidence_copy.py --stamp /var/lib/example/evidence-copy.json

Run it after the collector, with the same ISMS_STATE. For the newest line of the index it asks each service in
ISMS_TIMESTAMP_URLS for a signed timestamp (RFC 3161). The service sees only a hash. Then it copies each new record,
its index line and its timestamps to a bucket, and compares everything that is already there.

The storage must refuse to overwrite and delete for the retention period. The script tests that on every run: it
sends the oldest and the newest index line, record and timestamp again, and the storage must answer that a lock
protects them. Cloudflare R2 with a bucket lock gives this answer. It never overwrites or deletes anything.

The timestamps stay next to the stamp. Run the script as another user than the collector, which then can read neither
the key of the storage nor change the result. It needs only read access to ISMS_STATE.

Whoever has root rights here could stop the script or change its result. So check the copy with evidence_proof.py on
another machine.
"""
import argparse
import datetime as dt
import functools
import hashlib
import hmac
import json
import os
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

sys.pycache_prefix, sys.dont_write_bytecode = os.devnull, True  # as in collect.py: only the source counts

import collect  # noqa: E402
import evidence_records as er  # noqa: E402
from evidence_proof import CLOCK_TOLERANCE, LINE_FOLDER, RECORD_FOLDER, STAMP_FOLDER, links, openssl, token_time  # noqa: E402

URLS = tuple(url.strip() for url in collect.ENV("ISMS_TIMESTAMP_URLS", "").split(",") if url.strip())
ROOTS = collect.ENV("ISMS_TIMESTAMP_ROOTS", "")
ENDPOINT = collect.ENV("ISMS_COPY_ENDPOINT", "").rstrip("/")
BUCKET = collect.ENV("ISMS_COPY_BUCKET", "")
KEY_ID = collect.ENV("ISMS_COPY_KEY_ID", "")
SECRET = collect.ENV("ISMS_COPY_SECRET", "")
REGION = collect.ENV("ISMS_COPY_REGION", "auto")
LOCKED = "ObjectLockedByBucketPolicy"
MAX_ANSWER = 16 * 1024 * 1024


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *_):
        return None  # a signed request goes only to the address in the settings


@functools.cache
def _opener():
    return urllib.request.build_opener(NoRedirect)


def send(request):
    """(status, body). An error of the server is an answer too."""
    try:
        with _opener().open(request, timeout=60) as response:
            return response.status, response.read(MAX_ANSWER)
    except urllib.error.HTTPError as exc:
        with exc:
            return exc.code, exc.read(MAX_ANSWER)


def md5(data):
    """The storage names each object by its MD5. The SHA-256 of a record is in the index."""
    return hashlib.md5(data, usedforsecurity=False).hexdigest()


class Storage:
    """The three requests that the copy needs, signed with AWS Signature Version 4."""

    def request(self, method, key="", query=None, body=b"", headers=None, now=None):
        now = now or dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        path = urllib.parse.quote(f"/{BUCKET}/{key}" if key else f"/{BUCKET}")
        parameters = "&".join(f"{urllib.parse.quote(name, safe='')}={urllib.parse.quote(value, safe='')}"
                              for name, value in sorted((query or {}).items()))
        sent = {"host": urllib.parse.urlsplit(ENDPOINT).netloc, "x-amz-date": now,
                "x-amz-content-sha256": hashlib.sha256(body).hexdigest(), **(headers or {})}
        names = ";".join(sorted(sent))
        canonical = "\n".join([method, path, parameters, *(f"{name}:{sent[name]}" for name in sorted(sent)), "", names,
                               sent["x-amz-content-sha256"]])
        scope = f"{now[:8]}/{REGION}/s3/aws4_request"
        key_ = f"AWS4{SECRET}".encode()
        for part in scope.split("/"):
            key_ = hmac.new(key_, part.encode(), hashlib.sha256).digest()
        text = "\n".join(["AWS4-HMAC-SHA256", now, scope, hashlib.sha256(canonical.encode()).hexdigest()])
        signature = hmac.new(key_, text.encode(), hashlib.sha256).hexdigest()
        sent["Authorization"] = f"AWS4-HMAC-SHA256 Credential={KEY_ID}/{scope}, SignedHeaders={names}, Signature={signature}"
        url = f"{ENDPOINT}{path}" + (f"?{parameters}" if parameters else "")
        return send(urllib.request.Request(url, data=body if method == "PUT" else None, headers=sent, method=method))  # noqa: S310 - main() accepts only https

    def list(self):
        """{key: MD5} of all objects."""
        found, token = {}, None
        while True:
            status, body = self.request("GET", query={"list-type": "2", **({"continuation-token": token} if token else {})})
            if status != 200:
                raise OSError(f"the storage refused the list (HTTP {status})")
            answer = ET.fromstring(body)  # noqa: S314 - from the storage in the settings, and expat limits entity expansion
            name = answer.tag.removesuffix("ListBucketResult")
            if name == answer.tag:
                raise OSError("the storage sent something else than a list")
            for item in answer.iter(f"{name}Contents"):
                found[item.findtext(f"{name}Key")] = (item.findtext(f"{name}ETag") or "").strip('"')
            if answer.findtext(f"{name}IsTruncated") != "true":
                return found
            token = answer.findtext(f"{name}NextContinuationToken")
            if not token:
                raise OSError("the storage cut off the list")

    def put(self, key, data):
        """Never replaces an object, also without a lock."""
        return self.request("PUT", key, body=data, headers={"if-none-match": "*"})

    def is_locked(self, key, data):
        status, body = self.put(key, data)
        return status == 409 and LOCKED.encode() in body


def ask(url, link, target, now):
    """Store a checked timestamp for the link. Raises ValueError or OSError without a usable one."""
    with tempfile.TemporaryDirectory() as tmp:
        query, reply = Path(tmp) / "query", Path(tmp) / "reply"
        if openssl("-query", "-digest", link, "-sha256", "-cert", "-out", query).returncode:
            raise ValueError("openssl can't create the request")
        status, body = send(urllib.request.Request(url, data=query.read_bytes(),  # noqa: S310 - main() accepts only http and https
                                                   headers={"Content-Type": "application/timestamp-query"}))
        if status != 200:
            raise OSError(f"HTTP {status}")
        reply.write_bytes(body)
        when = token_time(reply, ROOTS, query=query)
        token_time(reply, ROOTS, link)  # and once more in the way an auditor does it
        if abs(when - now) > CLOCK_TOLERANCE:
            raise ValueError(f"its time differs from the clock here by {abs(when - now).total_seconds() / 60:.0f} minutes")
        target.parent.mkdir(mode=0o750, exist_ok=True)
        er.write_whole(target, body)
        target.chmod(0o440)


def host(url):
    return urllib.parse.urlsplit(url).hostname


def timestamp(folder, day, link, now):
    """Timestamps for the newest link: (number of usable ones, what went wrong)."""
    good, problems = 0, []
    for url in URLS:
        target = folder / f"{day}.{host(url)}.tsr"
        try:
            if target.exists():
                token_time(target, ROOTS, link)
            else:
                ask(url, link, target, now)
            good += 1
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            problems.append(f"no timestamp from {host(url)}: {exc}")
    return good, problems


def expired(entry, now):
    """After the retention period, a record may be deleted."""
    return (now - entry["when"]).days >= collect.RECORDS_KEEP_DAYS


def expected(state, timestamps, entries, lines):
    """{key: content} of everything that belongs into the copy, by day."""
    wanted = {Path(entry["file"]).stem: {f"{LINE_FOLDER}/{Path(entry['file']).stem}.jsonl": line + b"\n"}
              for entry, line in zip(entries, lines, strict=True)}
    for day, parts in wanted.items():
        path = state / "records" / f"{day}.json"
        if path.exists():
            parts[f"{RECORD_FOLDER}/{day}.json"] = path.read_bytes()
    for path in sorted(timestamps.glob("*.tsr")):
        if path.name[:10] in wanted:
            wanted[path.name[:10]][f"{STAMP_FOLDER}/{path.name}"] = path.read_bytes()
    return wanted


def copy(storage, wanted, entries, confirmed, now):
    """Compare the copy, add what is new and test the lock. `confirmed` is the number of records of the last good run."""
    problems, there = [], storage.list()
    objects = {key: data for parts in wanted.values() for key, data in parts.items()}
    old = {Path(entry["file"]).stem for entry in entries if expired(entry, now)}
    earlier = {Path(entry["file"]).stem for entry in entries[:confirmed]}
    problems += [f"DIFFERENT IN THE COPY: {key}" for key, data in objects.items() if key in there and there[key] != md5(data)]
    # After the retention period, the record may be deleted here and still be there.
    problems += [f"ONLY IN THE COPY: {key}" for key in sorted(there) if key not in objects
                 and not (key.startswith(f"{RECORD_FOLDER}/") and key.removeprefix(f"{RECORD_FOLDER}/").removesuffix(".json") in old)]
    for day, parts in wanted.items():
        for key, data in parts.items():
            if key in there or (day in old and key.startswith(f"{RECORD_FOLDER}/")):  # the index and the timestamps stay
                continue
            # Timestamps can arrive later. Everything else of an earlier day was there after the last good run.
            if day in earlier and not key.startswith(f"{STAMP_FOLDER}/"):
                problems.append(f"MISSING IN THE COPY: {key}")
                continue
            status, _ = storage.put(key, data)
            if status != 200:
                problems.append(f"not copied: {key} (HTTP {status})")
    for folder in (LINE_FOLDER, RECORD_FOLDER, STAMP_FOLDER):  # a lock can cover only a part of the bucket
        # Only a record may lose its lock after the retention period. The later ones can't be checked without the old index lines.
        keys = [key for day, parts in wanted.items() if folder != RECORD_FOLDER or day not in old for key in parts if key.startswith(f"{folder}/")]
        for key in dict.fromkeys(keys[:1] + keys[-1:]):  # a shorter lock would no longer protect the oldest one
            if not any(key in problem for problem in problems) and not storage.is_locked(key, objects[key]):
                problems.append(f"NOT LOCKED: {key}")
    return problems


def last_links(stamp):
    """The newest links of the last good run and of the last good copy. None before the first one."""
    if not stamp.exists():
        return None, None
    data = json.loads(stamp.read_text(encoding="utf-8"))
    found = data["link"], data["copied_link"]
    if not all(link is None or (isinstance(link, str) and len(link) == 64) for link in found):
        raise ValueError("unknown format")
    return found


def protect(stamp, now):
    """One run. Returns the content of the stamp, or None if the last one is unreadable."""
    result = {"schema": 1, "ok": False, "generated_at": now.isoformat(timespec="seconds"), "records": 0, "link": None,
              "timestamps": 0, "copied": False, "copied_link": None, "problems": []}
    problems, own = result["problems"], stamp.parent / STAMP_FOLDER  # not in ISMS_STATE, which another user may own
    try:
        result["link"], result["copied_link"] = before, copied = last_links(stamp)
    except (OSError, ValueError, KeyError, TypeError):
        return None  # a new result would hide that something changed the old one
    try:
        folder = collect.STATE / "records"
        entries, newest = er.read_index(folder)
        lines = (folder / er.INDEX).read_bytes().splitlines()
    except (OSError, ValueError) as exc:
        problems.append(f"index unusable: {exc}")
        return result
    chain = links(entries, newest)
    if any(link and link not in chain for link in (before, copied)):
        problems.append("REBUILT: the index no longer contains the line that was copied last")
        return result
    result["records"] = len(entries)
    changed = [entry["file"] for entry in entries
               if (folder / entry["file"]).exists() and er.sha256((folder / entry["file"]).read_bytes()) != entry["sha256"]]
    if changed:
        problems.append(f"CHANGED: {', '.join(changed[:3])}")
        return result  # locked storage would keep the wrong content for years
    missing = [entry["file"] for entry in entries if not expired(entry, now) and not (folder / entry["file"]).exists()]
    if missing:  # the other records still need their timestamp and their copy
        problems.append(f"MISSING HERE: {', '.join(missing[:3])}{f' and {len(missing) - 3} more' if len(missing) > 3 else ''}")
    notes = []
    if URLS:
        result["timestamps"], notes = timestamp(own, Path(entries[-1]["file"]).stem, newest, now)
        if not result["timestamps"]:
            problems += notes
    if BUCKET:
        try:
            problems += copy(Storage(), expected(collect.STATE, own, entries, lines), entries, chain.index(copied) + 1 if copied else 0, now)
        except (OSError, ET.ParseError) as exc:
            problems.append(f"no copy: {exc}")
        if not problems:
            result.update(copied=True, copied_link=newest)
    if not problems:
        result.update(ok=True, link=newest, problems=notes)  # one service of several may be missing
    return result


def settings_problem():
    if not URLS and not BUCKET:
        return "set ISMS_TIMESTAMP_URLS, ISMS_COPY_BUCKET or both"
    if any(urllib.parse.urlsplit(url).scheme not in ("http", "https") or not host(url) for url in URLS):
        return "ISMS_TIMESTAMP_URLS needs addresses with http or https"
    if len({host(url) for url in URLS}) != len(URLS):
        return "ISMS_TIMESTAMP_URLS names a service twice"
    if URLS and not (ROOTS and Path(ROOTS).is_file()):
        return "ISMS_TIMESTAMP_ROOTS must name a file with the root certificates of the services"
    if BUCKET and not (KEY_ID and SECRET and urllib.parse.urlsplit(ENDPOINT).scheme == "https"):
        return "ISMS_COPY_BUCKET also needs ISMS_COPY_ENDPOINT (https), ISMS_COPY_KEY_ID and ISMS_COPY_SECRET"
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--stamp", type=Path, required=True, help="result for the collector (ISMS_COPY_STAMP)")
    args = parser.parse_args(argv)
    wrong = settings_problem()
    if wrong:
        parser.error(wrong)
    result = protect(args.stamp, dt.datetime.now(dt.timezone.utc))
    if result is None:
        print("FAILED: the result of the last run is unreadable. Find out why before you delete it.", file=sys.stderr)
        return 1
    er.write_whole(args.stamp, json.dumps(result, indent=2) + "\n")
    print(f"{'OK' if result['ok'] else 'FAILED'}: {result['records']} records, {result['timestamps']} usable timestamps, "
          f"{'copied and locked' if result['copied'] else 'no complete copy' if BUCKET else 'no copy configured'}")
    for problem in result["problems"]:
        print(problem, file=sys.stderr)
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
