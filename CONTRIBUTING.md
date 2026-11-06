# Change process

New to this? Follow the step-by-step guide for the GitHub web interface:
[docs/editing-with-github.md](docs/editing-with-github.md).

This repository is internal. Only the project team, the UNIS DPO and the legal
adviser change it. Issues and PRs are public: **no personal data, no
confidential details.**

1. **Issue.** Open an issue with the matching form. Data processing changes go to the DPO for assessment.
2. **Branch.** Create a branch from `main`, for example `data/add-analytics`.
3. **Edit.** Change the markdown and in the same PR:
   - bump `version` in the front-matter of each changed document,
   - update `last_reviewed` (and `effective_date` once approved),
   - add an entry to [CHANGELOG.md](CHANGELOG.md).
4. **PR.** Fill in the PR template and link the issue (`Closes #n`). CI must pass.
5. **Review.** Code Owners (UNIS DPO, legal adviser, project lead) must approve. Merging without approval is blocked.
6. **Tag.** After merge, tag the commit: `privacy-policy-vX.Y.Z` and/or `terms-of-use-vX.Y.Z`.
7. **Notify.** If the PR template says users must be notified, coordinate with the app team before the change goes live.

## Status values

`draft` (placeholder), `in-review`, `approved`. Only `approved` documents should
be pinned in production.
