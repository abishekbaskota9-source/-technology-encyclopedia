#!/usr/bin/env python3
"""Check URL reachability without changing editorial verification status."""
import concurrent.futures
import datetime as dt
import json
import urllib.error
import urllib.request
from pathlib import Path

DATA = Path("data/resources.json")
TIMEOUT = 18
WORKERS = 24
USER_AGENT = "TechnologyEncyclopedia-LinkChecker/1.1 (+https://github.com/abishekbaskota9-source/-technology-encyclopedia)"

def check(entry):
    url = entry.get("url", "")
    result = {
        "checkedAt": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "httpStatus": None,
        "finalUrl": url,
        "result": "error",
        "note": "Reachability check only; content verification is unchanged."
    }
    if not url.startswith(("http://", "https://")):
        result["note"] = "Invalid or unsupported URL scheme"
        return entry.get("id"), result
    request = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Range": "bytes=0-2047", "Accept": "text/html,application/pdf,*/*"},
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            code = response.getcode()
            result["httpStatus"] = code
            result["finalUrl"] = response.geturl()
            result["result"] = "reachable" if 200 <= code < 400 else "http_error"
    except urllib.error.HTTPError as exc:
        result["httpStatus"] = exc.code
        result["finalUrl"] = exc.geturl() or url
        if exc.code in (401, 403, 407, 429):
            result["result"] = "restricted"
            result["note"] = "Server restricted automated access; manual check required. Editorial status unchanged."
        elif exc.code in (404, 410):
            result["result"] = "not_found"
            result["note"] = "Destination returned not found/gone. Editorial status unchanged."
        elif 500 <= exc.code < 600:
            result["result"] = "server_error"
            result["note"] = "Destination returned a server error. Editorial status unchanged."
        else:
            result["result"] = "http_error"
            result["note"] = "Destination returned an HTTP error. Editorial status unchanged."
    except Exception as exc:
        result["note"] = (type(exc).__name__ + ": " + str(exc))[:240] + "; editorial status unchanged."
    return entry.get("id"), result

def main():
    entries = json.loads(DATA.read_text(encoding="utf-8"))
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = [pool.submit(check, entry) for entry in entries]
        for future in concurrent.futures.as_completed(futures):
            resource_id, outcome = future.result()
            results[resource_id] = outcome
    counts = {}
    for entry in entries:
        entry["urlCheck"] = results.get(entry.get("id"), {})
        state = entry["urlCheck"].get("result", "error")
        counts[state] = counts.get(state, 0) + 1
    DATA.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"checked": len(entries), "counts": counts, "editorial_statuses_changed": 0}, indent=2))

if __name__ == "__main__":
    main()
