---
source: https://geminicli.com/docs/contributing
---

# Contribution guide: process and pull requests

How to contribute code to Gemini CLI: CLA, issue selection, code review with the automated review tool, self-assignment and pull request guidelines.

## Signature / Usage

Automated review helper script:

```bash
./scripts/review.sh <PR_NUMBER> [model]
```

Manual review from within Gemini CLI:

```text
/review-frontend <PR_NUMBER>
```

Self-assign and unassign (the comment must contain only that text):

```text
/assign
```

```text
/unassign
```

Run all checks before opening a PR:

```text
npm run preflight
```

Example PR titles and issue link:

```text
feat(cli): Add --json flag to 'config get' command
```

```text
Fixes #123
```

## Options / Props

| Step | Description |
| --- | --- |
| 1. Find an issue | If an issue is tagged as `🔒Maintainers only`, it is reserved for project maintainers and PRs for it are not accepted. Leave a comment if an issue is a good candidate for community contribution; a maintainer applies `help-wanted` if appropriate (only maintainers should add that label). |
| 2. Fork the repository | Create a new branch. |
| 3. Make your changes | In the `packages/` directory. |
| 4. Ensure all checks pass | `npm run preflight`. |
| 5. Open a pull request | With your changes. |

Pull request guidelines (PRs that do not meet these standards may be closed):

| Guideline | Description |
| --- | --- |
| Link to an existing issue | Bug fixes link to the bug report; features link to a feature request or proposal approved by a maintainer. A PR without an issue is automatically closed with a reminder comment. Open the issue first and wait for feedback. |
| Keep it small and focused | Do: one specific bug fix or feature. Don't: bundle unrelated changes (bug fix, feature, refactor). Break large changes into smaller PRs. |
| Use draft PRs for work in progress | Use GitHub's Draft Pull Request feature for early feedback. |
| Ensure all checks pass | `npm run preflight` runs all tests, linting and other style checks. |
| Update documentation | User-facing changes (new command, modified flag, behavior change) must update the relevant docs in `/docs`. |
| Clear commit messages and PR description | Follow Conventional Commits; explain the "why" and link the issue (for example `Fixes #123`). Good title: `feat(cli): Add --json flag to 'config get' command`. Bad title: `Made some changes`. |

## Notes

- Contributions require a Contributor License Agreement (CLA) (https://cla.developers.google.com/about). You or your employer retain the copyright; the CLA gives permission to use and redistribute contributions. If you already signed the Google CLA for another project, you probably do not need to again. The project follows Google's Open Source Community Guidelines (https://opensource.google/conduct/).
- All submissions, including those by project members, require review through GitHub pull requests. Reviewers should use the automated review tool to augment, not replace, manual review.
- `scripts/review.sh` checks the PR out into a separate worktree, installs dependencies, builds the project and launches the review tool. Warning (from the source): you must first verify that the PR code is safe to run and contains no data exfiltration attacks. Authors are strongly encouraged to run it on their own PRs right after creation.
- By default the script uses the latest Pro model (`gemini-3.1-pro-preview`); with insufficient Pro quota run `./scripts/review.sh <PR_NUMBER> gemini-3-flash-preview`. The `/review-frontend <PR_NUMBER>` form needs the PR checked out and built.
- Self-assignment: a maximum of 3 issues assigned to you at a time, and only issues labeled "help wanted" may be self-assigned; an issue must be unassigned to be assigned.
- Forking: Build, Test and Integration test workflows can run in a fork. For integration tests, add a GitHub Repository Secret named `GEMINI_API_KEY` set to a valid API key, and enable workflows from the `Actions` tab of your repository.
- This is the contributor workflow for the Google Gemini CLI repository (`gemini` command). It is unrelated to Claude Code, OpenAI Codex or OpenCode contribution processes.
- Source: https://geminicli.com/docs/contributing (v0.72.1, retrieved 2026-12-07)

## Related

- [Development setup and workflow](./contributing-dev-setup.md)
- [Sandboxing for development](./contributing-sandboxing.md)
- [Documentation contribution](./contributing-docs.md)
- [Issue and PR automation](./issue-and-pr-automation.md)
