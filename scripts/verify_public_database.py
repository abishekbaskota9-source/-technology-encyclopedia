#!/usr/bin/env python3
"""Fail the build unless every public record meets the verified-only contract.

This validates metadata and provenance fields; it does not independently prove
that cited pages substantiate the claims. That remains a manual editorial review.
"""
import collections
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

DATA = Path("data/resources.json")
APPROVED_STATUSES = {
    "Verified",
    "Manually verified — official documentation reviewed",
    "Manually verified — official specification registry and announcement reviewed",
    "Manually verified — DOE program and tool description reviewed",
}
REQUIRED = ("id", "name", "department", "subcategory", "type", "url", "description", "status", "lastChecked", "docs", "evidence", "verificationLevel", "verificationNotes")

def canonical(url):
    p = urlsplit((url or "").strip())
    if p.scheme not in ("http", "https") or not p.netloc:
        return None
    host = p.netloc.lower()
    path = re.sub(r"/+$", "", p.path) or "/"
    return urlunsplit((p.scheme.lower(), host, path, "", ""))

def main():
    records = json.loads(DATA.read_text(encoding="utf-8"))
    errors = []
    ids = []
    urls = []
    departments = collections.Counter()
    for i, r in enumerate(records):
        label = f"record[{i}] {r.get('id', '<no-id>')}"
        missing = [k for k in REQUIRED if k not in r or r[k] in (None, "", [])]
        if missing:
            errors.append(f"{label}: missing required fields {missing}")
        if r.get("status") not in APPROVED_STATUSES:
            errors.append(f"{label}: non-approved public status {r.get('status')!r}")
        if r.get("verificationLevel") != "Manual primary-source review":
            errors.append(f"{label}: verificationLevel is not manual primary-source review")
        if not isinstance(r.get("evidence"), list) or not r.get("evidence"):
            errors.append(f"{label}: evidence must be a non-empty list")
        for field in ("url", "docs"):
            if r.get(field) and not canonical(r[field]):
                errors.append(f"{label}: {field} must be an absolute HTTP(S) URL")
        for evidence_url in r.get("evidence", []) if isinstance(r.get("evidence"), list) else []:
            if not canonical(evidence_url):
                errors.append(f"{label}: invalid evidence URL {evidence_url!r}")
        ids.append(r.get("id"))
        if canonical(r.get("url")):
            urls.append(canonical(r["url"]))
        departments[r.get("department", "unknown")] += 1
    if len(ids) != len(set(ids)):
        errors.append("duplicate record IDs detected")
    if len(urls) != len(set(urls)):
        errors.append("duplicate canonical primary URLs detected")
    summary = {"public_records": len(records), "by_department": dict(sorted(departments.items())), "unique_ids": len(set(ids)), "unique_canonical_urls": len(set(urls)), "errors": errors}
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if errors:
        sys.exit(1)

if __name__ == "__main__":
    main()
