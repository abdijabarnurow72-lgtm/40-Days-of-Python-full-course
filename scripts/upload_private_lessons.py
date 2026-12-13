#!/usr/bin/env python3
"""Upload and verify the 40 root-level Day-*.md lesson files in private Supabase Storage."""
from __future__ import annotations

import hashlib
import os
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

BUCKET = "course-lessons"
EXPECTED_LESSONS = 40
BASE_URL = os.environ.get("SUPABASE_URL", "").rstrip("/")
SERVICE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "").strip()


def request(url: str, method: str, body: bytes | None = None, content_type: str = "application/json") -> bytes:
    headers = {
        "apikey": SERVICE_KEY,
        "Authorization": f"Bearer {SERVICE_KEY}",
        "Content-Type": content_type,
    }
    if method == "POST":
        headers["x-upsert"] = "true"
    req = Request(url, data=body, headers=headers, method=method)
    try:
        with urlopen(req, timeout=60) as response:
            return response.read()
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"Supabase returned HTTP {exc.code}: {detail}") from exc
    except URLError as exc:
        raise RuntimeError(f"Could not reach Supabase: {exc.reason}") from exc


def main() -> int:
    if not BASE_URL.startswith("https://") or not SERVICE_KEY:
        print("Required GitHub Actions secrets SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are missing.")
        return 1

    files = sorted(Path(".").glob("Day-*.md"))
    if len(files) != EXPECTED_LESSONS:
        print(f"Safety check failed: expected exactly {EXPECTED_LESSONS} lesson files, found {len(files)}.")
        print("No files were uploaded. Check the repository root before retrying.")
        return 1

    checksums: dict[str, str] = {}
    try:
        for path in files:
            object_name = quote(path.name, safe="")
            endpoint = f"{BASE_URL}/storage/v1/object/{BUCKET}/{object_name}"
            payload = path.read_bytes()
            request(endpoint, "POST", payload, "text/markdown; charset=utf-8")
            checksums[path.name] = hashlib.sha256(payload).hexdigest()
            print(f"Uploaded: {path.name}")

        verified = 0
        for filename, expected_hash in checksums.items():
            object_name = quote(filename, safe="")
            endpoint = f"{BASE_URL}/storage/v1/object/{BUCKET}/{object_name}"
            downloaded = request(endpoint, "GET")
            actual_hash = hashlib.sha256(downloaded).hexdigest()
            if actual_hash != expected_hash:
                raise RuntimeError(f"Verification failed for {filename}: downloaded content does not match the source.")
            verified += 1
            print(f"Verified: {filename}")

        if verified != EXPECTED_LESSONS:
            raise RuntimeError(f"Only {verified} of {EXPECTED_LESSONS} lessons were verified.")

        print(f"SUCCESS: all {verified} lesson files are uploaded and verified in the private '{BUCKET}' bucket.")
        print("The original GitHub Markdown files have NOT been deleted by this workflow.")
        return 0
    except Exception as exc:
        print(f"PRIVATE LESSON MIGRATION FAILED: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
