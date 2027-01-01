"""Notify IndexNow only for deployed, changed public content."""
import hashlib
import json
import os
import subprocess
from pathlib import Path
from urllib.request import Request, urlopen

HOST = "hotdeal-note.github.io"
BASE = "https://" + HOST + "/"
KEY = "5b8baa3d197a41ed9b395e6785a9e299"
STATE = Path(".indexnow-state")
PATHS = ["", "guide/food-deals/", "guide/household-deals/", "guide/price-comparison/"]


def fetch(req):
    with urlopen(req, timeout=15) as response:
        return response.read()


def snapshot(read):
    pages = {p: read(p + "index.html") for p in PATHS}
    result = {}
    for path, html in pages.items():
        # Ignore metadata outside the body, except title and description.
        text = html.decode().replace("\r\n", "\n")
        result[path] = [line for line in text.split("<body", 1)[0].splitlines()
                        if "<title>" in line or 'name="description"' in line]
        result[path].append(text.split("<body", 1)[1])
    return {p: hashlib.sha256(json.dumps(v).encode()).hexdigest() for p, v in result.items()}


def main():
    current = snapshot(lambda p: Path(p).read_bytes())
    previous = json.loads(STATE.read_text()) if STATE.exists() else snapshot(
        lambda p: subprocess.check_output(["git", "show", "c59678f:" + p]))
    changed = [p for p in current if previous.get(p) != current[p]]
    if not changed:
        print("No HTML changes")
        return
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    api = f"https://api.github.com/repos/hotdeal-note/{HOST}/actions/runs?head_sha={sha}"
    runs = json.loads(fetch(Request(api, headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"]})))
    if not any(r["name"] == "pages build and deployment" and r["conclusion"] == "success"
               for r in runs["workflow_runs"]):
        print("Waiting for successful Pages deployment")
        return
    if fetch(BASE + KEY + ".txt").decode().strip() != KEY:
        raise ValueError("Ownership check failed")
    for p in changed:
        if fetch(BASE + p) != Path(p + "index.html").read_bytes():
            raise ValueError("Deployment mismatch: " + p)
    payload = {"host": HOST, "key": KEY, "urlList": [BASE + p for p in changed]}
    req = Request("https://searchadvisor.naver.com/indexnow", json.dumps(payload).encode(),
                  {"Content-Type": "application/json; charset=utf-8"})
    with urlopen(req, timeout=20) as response:
        print(response.status, payload["urlList"])
        if response.status not in (200, 202):
            raise ValueError("Unexpected response")
    STATE.write_text(json.dumps(current))
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        print("sent=yes", file=output)


if __name__ == "__main__":
    main()
