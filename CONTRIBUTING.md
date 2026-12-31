# Change process

New to this? Follow the step-by-step guide for the GitHub web interface:
[docs/editing-with-github.md](docs/editing-with-github.md).

This repository is internal. Only the project team, the UNIS DPO and the legal
adviser change it. Issues and PRs are public: **no personal data, no
confidential details.**

1. **Issue.** Open an issue with the matching form. Data processing changes go to the DPO for assessment.
2. **Branch.** Create a branch from `main`, named `issue-<n>-short-description` so the PR links the issue.
3. **Edit.** Change the markdown and bump `version` in the front-matter of each
   changed document. Update `last_reviewed`. To publish on merge, also set
   `status: approved` and `effective_date`.
4. **PR.** Pushing the branch triggers an automation that adds the
   [CHANGELOG.md](CHANGELOG.md) entry (from your latest commit message) and opens
   the PR. Complete the PR description. CI must pass.
5. **Review.** Code Owners (UNIS DPO, legal adviser, project lead) must approve. Merging without approval is blocked.
6. **Release.** Automatic on merge. If a document's `version` was bumped and it
   is `approved` with `effective_date` and `last_reviewed` set and a changelog
   entry, the tag `privacy-policy-vX.Y.Z` / `terms-of-service-vX.Y.Z` and a GitHub
   Release with the document as PDF are created. Never tag or release by hand.
7. **Notify.** If the PR template says users must be notified, coordinate with the app team before the change goes live.

## Status values

`draft` (placeholder), `in-review`, `approved`. Only `approved` documents should
be pinned in production.
