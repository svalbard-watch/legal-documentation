#!/usr/bin/env python3
"""Add a CHANGELOG entry for every document whose version was bumped in this PR.

Run from the branch checkout. Environment: BASE_REF (target branch), PR_TITLE
(entry text, usually the latest commit subject), optional PR_NUMBER. Does
nothing if every bumped version already has an entry.
"""
import datetime
import glob
import os
import re
import subprocess

DOCS = sorted(glob.glob("privacy_policy_*.md") + glob.glob("terms_of_service_*.md"))
CHANGELOG = "CHANGELOG.md"


def version_of(text):
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text or "", re.S)
    v = re.search(r"^version:\s*(\S+)", m.group(1), re.M) if m else None
    return v.group(1) if v else None


def git_show(ref, path):
    r = subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def main():
    base = f"origin/{os.environ['BASE_REF']}"
    title = os.environ.get("PR_TITLE", "").strip() or "Update document"
    number = os.environ.get("PR_NUMBER", "")
    suffix = f" (#{number})" if number else ""
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")

    with open(CHANGELOG, encoding="utf-8", newline="") as f:
        lines = f.read().split("\n")
    changed = False

    for doc in DOCS:
        with open(doc, encoding="utf-8") as f:
            new_v = version_of(f.read())
        old_v = version_of(git_show(base, doc))
        if not new_v or new_v == old_v:
            continue

        # Find this document's section: a "## " heading mentioning `doc`.
        start = next((i for i, l in enumerate(lines) if l.startswith("## ") and f"`{doc}`" in l), None)
        if start is None:
            print(f"WARNING: no CHANGELOG section for {doc}; add one by hand")
            continue
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        if any(l.startswith(f"### {new_v} ") or l == f"### {new_v}" for l in lines[start:end]):
            continue  # entry already exists (written by hand or earlier run)

        # Newest entry goes directly under the section heading.
        lines[start + 1 : start + 1] = ["", f"### {new_v} - {today}", "", f"- {title}{suffix}"]
        changed = True
        print(f"Added {doc} {new_v} to {CHANGELOG}")

    if changed:
        with open(CHANGELOG, "w", encoding="utf-8", newline="") as f:
            f.write("\n".join(lines))


if __name__ == "__main__":
    main()
