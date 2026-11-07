#!/usr/bin/env python3
"""Fail unless every required team has approved the PR's current head commit.

Mirrors the "Require review from specific teams" ruleset. Keep REQUIRED in sync
with it. Environment: GITHUB_TOKEN (read PRs), TEAM_READ_TOKEN (read org team
membership), REPO (owner/name), ORG, PR_NUMBER, HEAD_SHA.
"""
import fnmatch
import json
import os
import sys
import urllib.error
import urllib.request

POLICY_FILES = ["privacy_policy_*.md", "terms_of_service_*.md", "CHANGELOG.md"]

# team slug -> file patterns that team must review
REQUIRED = {
    "unisdpo": POLICY_FILES,
    "unislegal": POLICY_FILES,
    "swprojectlead": POLICY_FILES + [".github/**", "scripts/**", "*"],
}

API = "https://api.github.com"


def call(path, token, allow_404=False):
    req = urllib.request.Request(
        API + path,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    try:
        with urllib.request.urlopen(req) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if allow_404 and e.code == 404:
            return None
        raise


def paged(path, token):
    page, out = 1, []
    sep = "&" if "?" in path else "?"
    while True:
        data = call(f"{path}{sep}per_page=100&page={page}", token)
        out += data
        if len(data) < 100:
            return out
        page += 1


def matches(filename, pattern):
    if pattern.endswith("/**"):
        return filename.startswith(pattern[:-2])
    return fnmatch.fnmatch(filename, pattern) or fnmatch.fnmatch(os.path.basename(filename), pattern)


def main():
    env = os.environ
    gh, team_token = env["GITHUB_TOKEN"], env["TEAM_READ_TOKEN"]
    repo, org, pr, head = env["REPO"], env["ORG"], env["PR_NUMBER"], env["HEAD_SHA"]

    files = [f["filename"] for f in paged(f"/repos/{repo}/pulls/{pr}/files", gh)]
    needed = [t for t, pats in REQUIRED.items() if any(matches(f, p) for f in files for p in pats)]
    if not needed:
        print("No team approval required for the changed files.")
        return

    # Latest review per user, only counting reviews on the current head commit.
    latest = {}
    for r in paged(f"/repos/{repo}/pulls/{pr}/reviews", gh):
        if r["state"] in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED"):
            latest[r["user"]["login"]] = r
    approvers = [u for u, r in latest.items() if r["state"] == "APPROVED" and r["commit_id"] == head]

    missing = []
    for team in needed:
        ok = False
        for user in approvers:
            m = call(f"/orgs/{org}/teams/{team}/memberships/{user}", team_token, allow_404=True)
            if m and m.get("state") == "active":
                print(f"{team}: approved by {user}")
                ok = True
                break
        if not ok:
            missing.append(team)
            print(f"{team}: NO approval on {head[:7]}")

    if missing:
        print(f"ERROR: missing approval from: {', '.join(missing)}")
        sys.exit(1)
    print("All required teams approved.")


if __name__ == "__main__":
    main()
