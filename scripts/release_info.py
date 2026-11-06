#!/usr/bin/env python3
"""Prepare a release for a document tag such as privacy-policy-v1.2.0.

Writes into the output directory (default: release/):
  files.tsv        one line per document to build: file, version, status, effective_date
  notes.md         release notes taken from CHANGELOG.md
  prerelease.txt   "true" unless every released document has status "approved"

Only files whose front-matter version equals the tag version are released.
Fails if none match.
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from check_frontmatter import parse  # noqa: E402

PREFIXES = {"privacy-policy-v": "privacy_policy", "terms-of-use-v": "term_of_use"}


def changelog_entry(changelog, doc, version):
    """Return the text of the '### version' entry in the section for `doc`."""
    lines = changelog.split("\n")
    start = next((i for i, l in enumerate(lines) if l.startswith("## ") and f"`{doc}`" in l), None)
    if start is None:
        return ""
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
    return ""


def main():
    tag = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else "release"
    prefix = next((p for p in PREFIXES if tag.startswith(p)), None)
    if not prefix:
        sys.exit(f"ERROR: tag '{tag}' does not start with one of {list(PREFIXES)}")
    version = tag[len(prefix):]
    if not re.match(r"^\d+\.\d+\.\d+$", version):
        sys.exit(f"ERROR: tag version '{version}' is not X.Y.Z")

    docs = sorted(glob.glob(f"{PREFIXES[prefix]}_*.md"))
    matched = []
    for d in docs:
        with open(d, encoding="utf-8") as f:
            fm = parse(f.read()) or {}
        if fm.get("version") == version:
            matched.append((d, fm))
        else:
            print(f"Skipping {d}: version {fm.get('version')} != tag {version}")
    if not matched:
        sys.exit(f"ERROR: no {PREFIXES[prefix]}_*.md file has version {version}")

    with open("CHANGELOG.md", encoding="utf-8") as f:
        changelog = f.read()

    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "files.tsv"), "w", encoding="utf-8") as f:
        for d, fm in matched:
            f.write("\t".join([d, version, fm.get("status", ""), fm.get("effective_date", "")]) + "\n")

    notes = []
    for d, fm in matched:
        entry = changelog_entry(changelog, d, version) or "No changelog entry found."
        notes.append(f"**{d}** version {version} (status: {fm.get('status')})\n\n{entry}")
    with open(os.path.join(out, "notes.md"), "w", encoding="utf-8") as f:
        f.write("\n\n".join(notes) + "\n")

    approved = all(fm.get("status") == "approved" for _, fm in matched)
    with open(os.path.join(out, "prerelease.txt"), "w", encoding="utf-8") as f:
        f.write("false" if approved else "true")
    print(f"Prepared release for {', '.join(d for d, _ in matched)}")


if __name__ == "__main__":
    main()
