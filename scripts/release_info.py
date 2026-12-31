#!/usr/bin/env python3
"""Work out which releases a merge to main should publish.

Usage: release_info.py <before_sha> [outdir]

A document is released when, between <before_sha> and HEAD:
  - its front-matter `version` changed (or the file is new),
  - status is "approved", and effective_date and last_reviewed are set,
  - CHANGELOG.md has an entry for that version,
  - the tag does not exist yet.
Drafts and in-review bumps are skipped silently. A bumped, approved document
with a missing changelog entry fails the run.

Output in outdir (default: release/):
  tags.txt                 one tag per line (privacy-policy-vX.Y.Z / terms-of-service-vX.Y.Z)
  <tag>/files.tsv          file, version, status, effective_date
  <tag>/notes.md           release notes from CHANGELOG.md
"""
import glob
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(__file__))
from check_frontmatter import parse  # noqa: E402

DOC_TYPES = {"privacy_policy": "privacy-policy-v", "terms_of_service": "terms-of-service-v"}
UNSET = (None, "", "null")


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)


def changelog_entry(changelog, doc, version):
    """Return the text of the '### version' entry in the section for `doc`, or None."""
    lines = changelog.split("\n")
    start = next((i for i, l in enumerate(lines) if l.startswith("## ") and f"`{doc}`" in l), None)
    if start is None:
        return None
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    section = lines[start + 1 : end]
    for i, l in enumerate(section):
        if l == f"### {version}" or l.startswith(f"### {version} "):
            body = []
            for l2 in section[i + 1 :]:
                if l2.startswith("### "):
                    break
                body.append(l2)
            return "\n".join(body).strip()
    return None


def main():
    before = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else "release"
    if set(before) == {"0"} or git("cat-file", "-e", before).returncode != 0:
        before = "HEAD~1"

    with open("CHANGELOG.md", encoding="utf-8") as f:
        changelog = f.read()

    # (doc_type, version) -> list of (file, frontmatter)
    groups = {}
    for doc_type in DOC_TYPES:
        for path in sorted(glob.glob(f"{doc_type}_*.md")):
            with open(path, encoding="utf-8") as f:
                fm = parse(f.read()) or {}
            old = git("show", f"{before}:{path}")
            old_version = (parse(old.stdout) or {}).get("version") if old.returncode == 0 else None
            if fm.get("version") == old_version:
                continue
            if fm.get("status") != "approved":
                print(f"Skip {path} {fm.get('version')}: status is '{fm.get('status')}', not approved")
                continue
            missing = [k for k in ("effective_date", "last_reviewed") if fm.get(k) in UNSET]
            if missing:
                print(f"Skip {path} {fm.get('version')}: approved but {', '.join(missing)} not set")
                continue
            groups.setdefault((doc_type, fm["version"]), []).append((path, fm))

    tags = []
    errors = []
    for (doc_type, version), files in sorted(groups.items()):
        tag = f"{DOC_TYPES[doc_type]}{version}"
        if git("rev-parse", "-q", "--verify", f"refs/tags/{tag}").returncode == 0:
            print(f"Skip {tag}: tag already exists")
            continue
        notes = []
        for path, fm in files:
            entry = changelog_entry(changelog, path, version)
            if entry is None:
                errors.append(f"{path} {version}: no CHANGELOG entry")
                continue
            notes.append(f"**{path}** version {version}, effective {fm['effective_date']}\n\n{entry}")
        if len(notes) != len(files):
            continue
        d = os.path.join(out, tag)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "files.tsv"), "w", encoding="utf-8") as f:
            for path, fm in files:
                f.write("\t".join([path, version, fm["status"], fm["effective_date"]]) + "\n")
        with open(os.path.join(d, "notes.md"), "w", encoding="utf-8") as f:
            f.write("\n\n".join(notes) + "\n")
        tags.append(tag)

    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "tags.txt"), "w", encoding="utf-8") as f:
        f.write("".join(t + "\n" for t in tags))
    for e in errors:
        print(f"ERROR: {e}")
    print(f"Releases to publish: {', '.join(tags) or 'none'}")
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
