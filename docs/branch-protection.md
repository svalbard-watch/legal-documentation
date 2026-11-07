# Branch protection (apply manually)

Apply under Settings > Rules > Rulesets (or Settings > Branches) for `main`.

## Rules for `main`

- Require a pull request before merging. The required approving review count is 0:
  approval comes from the team reviewers below, not from a global count.
- Do not enable "Require review from Code Owners" (not available here). The
  team reviewers below enforce the approvals. `.github/CODEOWNERS` only requests
  reviews.
- Dismiss stale approvals when new commits are pushed.
- Do not require approval of the most recent reviewable push: the legal
  reviewers edit the documents themselves and then approve.
- Require status checks to pass: `markdownlint`, `links`, `frontmatter`, `team-approvals`.
- Require branches to be up to date before merging.
- Require conversation resolution.
- Block force pushes and deletion.
- Do not allow bypassing (including admins).

## Tags

Add a tag ruleset for `privacy-policy-v*` and `terms-of-service-v*` that blocks
deletion and updates, so a published version cannot be moved or removed.
Nobody tags by hand: tags are created by the `release` workflow with the default
`GITHUB_TOKEN`.

Do not restrict tag **creation** unless "GitHub Actions" can be added to the
ruleset's bypass list in your org. If it cannot, a creation restriction would
also block the release workflow. Without that restriction, anyone with Write
access can create such a tag by hand, but that does not publish a release.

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

- `unisdpo` and `unislegal`: `privacy_policy_*.md`, `terms_of_service_*.md`, `CHANGELOG.md`
- `swprojectlead`: the same three, plus `.github/**`, `scripts/**` and `*`
  (so the project lead approves every PR)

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

- It uses the default `GITHUB_TOKEN`, no secret. Enable Settings > Actions >
  General > Workflow permissions: **Read and write permissions** and **Allow
  GitHub Actions to create and approve pull requests**.
- **The checks do not start by themselves.** GitHub does not run other
  workflows for commits or PRs created with the default token. The required
  checks (`markdownlint`, `links`, `frontmatter`, `team-approvals`) therefore stay
  "waiting" until someone starts them: **close and reopen the PR** (or push any
  commit to the branch). This is the "approve the run" step, and the PR body
  says so.
- Do the close/reopen before asking for reviews. A new commit resets approvals.
- The bot's commit "Add changelog entry" is authored by `github-actions[bot]`.
- Changes to the workflow and scripts need `swprojectlead` approval (`.github/**`,
  `scripts/**`).

## Releases with PDF (`release`)

[release.yml](../.github/workflows/release.yml) runs on every push to `main`
(that is, every merge). It first checks the commit belongs to a merged pull
request (direct pushes publish nothing). Then
[release_info.py](../scripts/release_info.py) compares each document with the
previous `main` and releases it when all of these hold:

- the front-matter `version` changed (or the file is new),
- `status` is `approved`, and `effective_date` and `last_reviewed` are set,
- `CHANGELOG.md` has an entry for that version (otherwise the run fails),
- the tag `privacy-policy-vX.Y.Z` / `terms-of-service-vX.Y.Z` does not exist yet.

Drafts and in-review bumps are skipped silently. For each release the workflow
builds a PDF per language file (pandoc and weasyprint), creates the tag on the
merge commit and publishes the release with the CHANGELOG entry as notes.

The "approved by every team" guarantee comes from the ruleset and the
`team-approvals` check, which must pass before the merge. The release job does
not re-check approvals, so keep both required.

One-time setup:

- It uses the default `GITHUB_TOKEN`, no secret (job permissions: contents
  write, pull-requests read). Settings > Actions > General > Workflow
  permissions must be Read and write.
- See "Tags" above: do not block tag creation for the workflow.
- The release and tag are created by the workflow, so they do not start other
  workflows. Nothing else listens for them today.
- Allow squash merge only, so one merge is one commit on `main`.
- Recovery: a failed run can be re-run from the Actions tab. To redo a release,
  delete the release and the tag, then re-run the job.

## Note

Issues and PRs on a public repository are public. The issue forms include a
confirmation that no personal or confidential data is included.
