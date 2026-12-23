"""Publish the APKs listed in release-manifest.json as GitHub release assets.

Run by .github/workflows/publish-apks.yml, or by hand:
    GH_TOKEN=... PICK=all python3 publish-apks.py

Each entry is downloaded from its public Google Drive part URLs, checked against
the size and md5 in the manifest, and attached to a release with its tag. An
existing release gets the asset replaced; a missing one is created.
"""
import hashlib
import json
import os
import pathlib
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "out"


def md5_of(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def download(url, dest):
    for attempt in range(1, 4):
        r = subprocess.run(
            ["curl", "-sS", "-L", "--fail", "--max-time", "1800", "-o", str(dest), url]
        )
        if r.returncode == 0 and dest.exists() and dest.stat().st_size > 0:
            return True
        print("  part attempt %d failed (curl %d)" % (attempt, r.returncode))
        time.sleep(5)
    return False


def main():
    manifest = json.loads((HERE / "release-manifest.json").read_text())
    pick = os.environ.get("PICK", "all")
    OUT.mkdir(exist_ok=True)
    failed = []

    for key, app in manifest.items():
        if pick not in ("all", key):
            continue
        if app.get("publish") is False:
            print("== %s: not published by this run" % key)
            continue
        print("== %s: %s" % (key, app["filename"]))
        target = OUT / app["filename"]
        part = OUT / "part.bin"
        ok = True
        with open(target, "wb") as out:
            for n, url in enumerate(app["urls"], 1):
                if not download(url, part):
                    ok = False
                    break
                with open(part, "rb") as pf:
                    while True:
                        block = pf.read(1 << 20)
                        if not block:
                            break
                        out.write(block)
                part.unlink(missing_ok=True)
        if not ok:
            print("  DOWNLOAD FAILED")
            failed.append(key)
            continue
        size = target.stat().st_size
        digest = md5_of(target)
        print("  size %d md5 %s" % (size, digest))
        if size != app["size"] or digest != app["md5"]:
            print("  MISMATCH, expected size %d md5 %s" % (app["size"], app["md5"]))
            failed.append(key)
            continue
        exists = subprocess.run(
            ["gh", "release", "view", app["tag"]], capture_output=True
        ).returncode == 0
        if exists:
            cmd = ["gh", "release", "upload", app["tag"], str(target), "--clobber"]
        else:
            cmd = [
                "gh", "release", "create", app["tag"], str(target),
                "--title", app["title"], "--notes", app["notes"],
            ]
        r = subprocess.run(cmd, capture_output=True, text=True)
        print("  %s" % ("ok" if r.returncode == 0 else "FAILED"))
        if r.returncode:
            print("  " + (r.stderr or "").strip()[-500:])
            failed.append(key)
        target.unlink(missing_ok=True)

    print("FAILED: %s" % (failed if failed else "none"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
