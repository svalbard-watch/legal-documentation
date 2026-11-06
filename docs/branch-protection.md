# Branch protection (apply manually)

Apply under Settings > Rules > Rulesets (or Settings > Branches) for `main`.

## Rules for `main`

- Require a pull request before merging, with at least 1 approval.
- Require review from Code Owners (see `.github/CODEOWNERS`).
- Dismiss stale approvals when new commits are pushed.
- Require approval of the most recent push by someone other than the pusher.
- Require status checks to pass: `markdownlint`, `links`, `frontmatter`, `team-approvals`.
- Require branches to be up to date before merging.
- Require conversation resolution.
- Block force pushes and deletion.
- Do not allow bypassing (including admins).

## Tags

Add a tag ruleset for `privacy-policy-v*` and `terms-of-use-v*`: restrict
creation to maintainers, block deletion and updates.

## Repository settings

- Disable Wikis, Projects and Discussions.
- Consider interaction limits (collaborators only), since the repo is public but
  closed to outside contribution.
- Allow squash merge only (one commit per change).
- Add the DPO and legal adviser as collaborators with Write access, so
  CODEOWNERS can request their review.

## Before CODEOWNERS works

`.github/CODEOWNERS` uses GitHub groups, so membership is managed in GitHub and
the file does not need to change when people join or leave. Team handles must be
written `@svalbard-watch/<team-slug>`, and each team needs Write access on this
repository. GitHub ignores owners without access.

Several owners on one line means any one of them can satisfy the Code Owner
review. CODEOWNERS therefore only requests reviews. It does not enforce that
every team approves.

## Requiring approval from every team

In the ruleset for `main`, under "Require a pull request", add one
"Required reviewers" entry per team (`unisdpo`, `unislegal`, `swprojectlead`),
each with a minimum of 1 approval and these file patterns:

- `unisdpo` and `unislegal`: `privacy_policy_*.md`, `term_of_use_*.md`, `CHANGELOG.md`
- `swprojectlead`: the same three, plus `.github/**` and `scripts/**`

### CI enforcement (`team-approvals`)

[approvals.yml](../.github/workflows/approvals.yml) runs
[check_team_approvals.py](../scripts/check_team_approvals.py), which fails unless
a member of each required team has approved the PR's current head commit. It
mirrors the ruleset, so **keep `REQUIRED` in the script in sync with the ruleset
patterns and the team slugs**. The script is run from the base branch so a PR
cannot change its own check.

One-time setup: add the secret `TEAM_READ_TOKEN`. It must be able to read org
team membership (a GitHub App with Organization "Members: read", or a token from
an org member with `read:org`). The default `GITHUB_TOKEN` cannot read teams.
Without the secret the check fails.

## Automatic changelog and PR (`branch-automation`)

[branch-automation.yml](../.github/workflows/branch-automation.yml) runs on every
push to a branch other than `main`. It adds the CHANGELOG entry for bumped
document versions (via [add_changelog_entry.py](../scripts/add_changelog_entry.py))
and opens a PR if none exists. The scripts are always taken from `main`, never
from the pushed branch.

One-time setup:

- Add the secret `BOT_PUSH_TOKEN`: a GitHub App token or fine-grained token
  with Contents: write and Pull requests: write on this repository. The default
  `GITHUB_TOKEN` is not enough: pushes and PRs it creates do not trigger the
  other workflows, so the required checks would never run on the bot's commit.
- The bot's commit changes the head commit, so it resets approvals. It runs
  within a minute of the push, before reviewers are asked.
- If the token belongs to a person, branch pushes by it are attributed to that
  person. Prefer a GitHub App.
- Changes to the workflow and scripts need `swprojectlead` approval (`.github/**`,
  `scripts/**`).

## Releases with PDF (`release`)

[release.yml](../.github/workflows/release.yml) runs when a tag
`privacy-policy-v*` or `terms-of-use-v*` is pushed. It runs
[release_info.py](../scripts/release_info.py), which releases every language file
of that document whose front-matter `version` equals the tag version, and fails
if none match. It builds a PDF per file (pandoc and weasyprint), puts the
CHANGELOG entry in the release notes and marks the release as a pre-release unless
the status is `approved`. It uses the default `GITHUB_TOKEN`, no extra secret.

The tag ruleset above matters here: anyone who can create a matching tag can
publish a release, so restrict tag creation to maintainers. Also check
Settings > Actions > General > Workflow permissions allows workflows to create
releases (Read and write permissions).

## Note

Issues and PRs on a public repository are public. The issue forms include a
confirmation that no personal or confidential data is included.
