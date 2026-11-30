#!/usr/bin/env python3
"""Check resource URL reachability without claiming editorial/content verification."""
import concurrent.futures
import datetime as dt
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

DATA = Path("data/resources.json")
TIMEOUT = 18
WORKERS = 24
USER_AGENT = "TechnologyEncyclopedia-LinkChecker/1.0 (+https://github.com/abishekbaskota9-source/-technology-encyclopedia)"

def check(entry):
    url = entry.get("url", "")
    result = {
        "checkedAt": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "httpStatus": None,
        "finalUrl": url,
        "result": "error",
        "note": ""
    }
    if not url.startswith(("http://", "https://")):
        result["note"] = "Invalid or unsupported URL scheme"
        return entry.get("id"), result

    headers = {"User-Agent": USER_AGENT, "Range": "bytes=0-2047", "Accept": "text/html,application/pdf,*/*"}
    request = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            code = response.getcode()
            result["httpStatus"] = code
            result["finalUrl"] = response.geturl()
            result["result"] = "reachable" if 200 <= code < 400 else "http_error"
            result["note"] = "HTTP response received; content relevance not manually reviewed"
            try:
                response.read(2048)
            except Exception:
                pass
    except urllib.error.HTTPError as exc:
        result["httpStatus"] = exc.code
        result["finalUrl"] = exc.geturl() or url
        if exc.code in (401, 403, 407, 429):
            result["result"] = "restricted"
            result["note"] = "Server restricted automated access; manual check required"
        elif exc.code == 404 or exc.code == 410:
            result["result"] = "not_found"
            result["note"] = "Destination returned not found/gone"
        elif 500 <= exc.code < 600:
            result["result"] = "server_error"
            result["note"] = "Destination returned a server error"
        else:
            result["result"] = "http_error"
            result["note"] = "Destination returned an HTTP error"
    except Exception as exc:
        result["result"] = "error"
        result["note"] = (type(exc).__name__ + ": " + str(exc))[:240]
    return entry.get("id"), result

def main():
    entries = json.loads(DATA.read_text(encoding="utf-8"))
    now = dt.datetime.now(dt.timezone.utc).date().isoformat()
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = [pool.submit(check, entry) for entry in entries]
        for future in concurrent.futures.as_completed(futures):
            resource_id, outcome = future.result()
            results[resource_id] = outcome

    counts = {"reachable": 0, "restricted": 0, "not_found": 0, "server_error": 0, "http_error": 0, "error": 0}
    for entry in entries:
        outcome = results.get(entry.get("id"), {})
        entry["urlCheck"] = outcome
        entry["lastChecked"] = now
        status = outcome.get("result")
        counts[status] = counts.get(status, 0) + 1
        if status == "reachable":
            entry["status"] = "URL reachable"
            entry["verificationLevel"] = "Automated URL check — content not manually reviewed"
        elif status == "restricted":
            entry["status"] = "Access restricted — manual review"
            entry["verificationLevel"] = "Not verified"
        else:
            entry["status"] = "Needs attention — manual review"
            entry["verificationLevel"] = "Not verified"

    DATA.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"checked": len(entries), "checkedDate": now, "counts": counts}, indent=2))

if __name__ == "__main__":
    main()
