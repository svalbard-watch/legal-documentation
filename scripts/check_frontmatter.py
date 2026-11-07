#!/usr/bin/env python3
"""Validate legal document front-matter and, on PRs, version/changelog bumps."""
import glob
import os
import re
import subprocess
import sys

REQUIRED = ["title", "document", "language", "version", "status", "effective_date", "last_reviewed"]
STATUSES = {"draft", "in-review", "approved"}
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
DOCS = sorted(glob.glob("privacy_policy_*.md") + glob.glob("terms_of_service_*.md"))


def parse(text):
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return None
    data = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            data[k.strip()] = v.split("#")[0].strip()
    return data


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)


def main():
    errors = []
    parsed = {}
    for path in DOCS:
        with open(path, encoding="utf-8") as f:
            fm = parse(f.read())
        if fm is None:
            errors.append(f"{path}: missing front-matter")
            continue
        parsed[path] = fm
        for key in REQUIRED:
            if key not in fm:
                errors.append(f"{path}: missing key '{key}'")
        if "version" in fm and not SEMVER.match(fm["version"]):
            errors.append(f"{path}: version '{fm['version']}' is not X.Y.Z")
        if fm.get("status") not in STATUSES:
            errors.append(f"{path}: status must be one of {sorted(STATUSES)}")
        if fm.get("status") == "approved":
            for key in ("effective_date", "last_reviewed"):
                if fm.get(key) in (None, "", "null"):
                    errors.append(f"{path}: approved documents need {key}")

    base = os.environ.get("BASE_REF")
    if base and not errors:
        changed = git("diff", "--name-only", f"origin/{base}...HEAD").stdout.split()
        changed_docs = [d for d in DOCS if d in changed]
        if changed_docs and "CHANGELOG.md" not in changed:
            errors.append("Documents changed but CHANGELOG.md was not updated")
        for d in changed_docs:
            old = git("show", f"origin/{base}:{d}")
            if old.returncode != 0:
                continue  # new file
            old_fm = parse(old.stdout) or {}
            if old_fm.get("version") == parsed[d]["version"]:
                errors.append(f"{d}: changed but version was not bumped ({parsed[d]['version']})")

    for e in errors:
        print(f"ERROR: {e}")
    if errors:
        sys.exit(1)
    print(f"OK: {len(DOCS)} document(s) validated")


if __name__ == "__main__":
    main()
