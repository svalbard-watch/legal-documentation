# Making a change using the GitHub web interface

You do not need Git or any tool installed. Everything below is done in the browser.

> This repository is public. Issues, pull requests and comments are visible to
> everyone. Never write personal data or confidential information in them.

## 1. Open an issue

1. Go to the **Issues** tab and click **New issue**.
2. Choose the form that matches your change:
   - **Data processing change**: new or changed data, purpose, recipient, retention or transfer.
   - **Terms of use change**: a change to a clause in the Terms of Use.
3. Fill in the form. Write "TBD" if you do not know a legal basis, the DPO will assess it. Tick the confirmation box.
4. Click **Create**. Note the issue number (for example `#12`).

## 2. Edit the document

1. Open the file on the **Code** tab, for example `privacy_policy_EN.md`.
2. Click the pencil icon (**Edit this file**).
3. GitHub will offer to create a **new branch** when you save. This is expected, since `main` cannot be edited directly.
4. Make the text change. At the top of the file, in the front-matter between the `---` lines:
   - increase `version` (see below),
   - set `last_reviewed` to today's date, like `2026-11-06`,
   - leave `status` as it is unless the reviewers ask otherwise.

### Which version number?

| Change | Example |
| --- | --- |
| Users must be told or must agree again (new data, new purpose) | `1.0.0` to `2.0.0` |
| Meaningful clarification, no change for users | `1.0.0` to `1.1.0` |
| Typo or formatting | `1.0.0` to `1.0.1` |

## 3. Update the changelog

In the same branch, open `CHANGELOG.md`, click the pencil icon and add one line
under the right document, with the new version number and what changed. Both
files must be part of the same pull request.

To edit a second file on the same branch, choose that branch in the branch
selector at the top left of the **Code** tab before you click the pencil icon.

## 4. Save and open a pull request

1. Click **Commit changes**.
2. Write a short message, such as `Add analytics to privacy policy`.
3. Choose **Create a new branch for this commit and start a pull request**, then **Propose changes**.
4. On the next page, fill in the template. Write `Closes #12` (your issue number) in the summary.
5. Click **Create pull request**.

## 5. Checks and review

- At the bottom of the pull request, wait for the checks to finish.
  - `frontmatter` fails if the version was not increased, the changelog was not updated or a front-matter key is missing. The error message says which. Fix it by editing the file on the same branch.
  - `markdownlint` and `links` report formatting problems and broken links.
- The pull request needs approval from each of the DPO, legal adviser and project lead teams. GitHub requests their review automatically.
- If a reviewer asks for changes, edit the file on the same branch. New commits require everyone to approve again.
- When all checks are green and all approvals are in, click **Merge pull request**.

## 6. After the merge

Tag the release so the app can use a fixed version. Only maintainers can do this.

1. Go to **Releases** and click **Draft a new release**.
2. In **Choose a tag**, type the new tag and select **Create new tag**:
   - `privacy-policy-vX.Y.Z` for the Privacy Policy,
   - `terms-of-use-vX.Y.Z` for the Terms of Use.
3. Use the version from the front-matter (for example `privacy-policy-v1.1.0`).
4. Click **Publish release**.

If the change requires users to be notified, tell the app team before it goes live.

## Something went wrong

- **I cannot edit the file.** You need Write access to the repository. Ask the project lead.
- **A check fails and I do not understand why.** Open the failed check, click **Details** and read the last lines of the log.
- **I put something sensitive in an issue or PR.** Tell the project lead immediately so it can be removed.
