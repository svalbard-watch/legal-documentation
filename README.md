# legal-documentation

Privacy Policy and Terms of Service for Svalbard Watch, for the instance hosted by
the University Centre in Svalbard (UNIS).

> This repository is public for our own use only. It does **not** accept outside
> contributions. Issues and pull requests are public, so never put personal data
> or confidential information in them.

## Documents

| Document | File | Status |
| --- | --- | --- |
| Privacy Policy (English) | [privacy_policy_EN.md](privacy_policy_EN.md) | Approved, effective 4 January 2027 |
| Terms of Service (English) | [terms_of_service_EN.md](terms_of_service_EN.md) | Approved, effective 4 January 2027 |

A Norwegian version (`_NO`) may be added later, once confirmed.

## How the documents are used

The Svalbard Watch backend fetches the markdown from this repository and serves
it to the front end through its own API, with caching. Browsers never contact
GitHub, so no user data reaches GitHub. Production should pin a tag (see
below). Development can follow `main`.

## Updating

1. Open an issue with the matching form (**Data processing change** or
   **Terms of service change**).
2. A maintainer edits the markdown on a branch and opens a PR linked to the issue.
3. The PR needs approval from the Code Owners (UNIS DPO, legal adviser, project lead).
4. After merge, tag the release. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Versioning

Each document has front-matter (`version`, `status`, `effective_date`,
`last_reviewed`) and its own tag series: `privacy-policy-vX.Y.Z` and
`terms-of-service-vX.Y.Z`. Changes are listed in [CHANGELOG.md](CHANGELOG.md).
Branch protection setup is described in [docs/branch-protection.md](docs/branch-protection.md).
