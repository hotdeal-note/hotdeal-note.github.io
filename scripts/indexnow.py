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
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    remote = subprocess.check_output(["git", "rev-parse", "origin/main"], text=True).strip()
    if head != remote:
        raise RuntimeError("Superseded deployment")
    url = f"https://api.github.com/repos/hotdeal-note/{HOST}/actions/workflows/indexnow.yml/runs?status=success&per_page=30"
    history = json.loads(fetch(Request(url, headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"]})))
    baseline = "c6f196ccd5898cc5eaebbdd0ed7f3aef89072690"
    for run in history["workflow_runs"]:
        candidate = run["head_sha"]
        if subprocess.run(["git", "merge-base", "--is-ancestor", candidate, head]).returncode == 0:
            baseline = candidate
            break
    previous = snapshot(lambda p: subprocess.check_output(["git", "show", baseline + ":" + p]))
    print("Baseline", baseline)
    changed = [p for p in current if previous.get(p) != current[p]]
    if not changed:
        print("No HTML changes")
        return
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    api = f"https://api.github.com/repos/hotdeal-note/{HOST}/actions/runs?head_sha={sha}"
    runs = json.loads(fetch(Request(api, headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"]})))
    if not any(r["name"] == "pages build and deployment" and r["conclusion"] == "success"
               for r in runs["workflow_runs"]):
        raise RuntimeError("Pages deployment not yet successful")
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


if __name__ == "__main__":
    main()
