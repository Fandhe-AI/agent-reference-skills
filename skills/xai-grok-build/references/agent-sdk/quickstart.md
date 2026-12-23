---
source: https://docs.grok.com/build/agents-window/agent-sdk/quickstart
---

# Build a PR reviewer with Agent SDK

Build a reviewer that rates each pull request as `trivial`, `moderate`, or `large`, then approves safe changes or asks for a human review.

## Signature / Usage

### Prerequisites

You need Node 22.13 or newer and a Grok Build login for model turns:

```bash
npm install -g @grok/agent-sdk
agent-sdk login
```

### Create and run the project

```bash
agent-sdk init ./pr-reviewer
cd pr-reviewer
agent-sdk dev
```

In a second terminal, confirm the agent replies:

```bash
agent-sdk run --dir . --message "Introduce yourself in one sentence."
```

## Notes

- When the reviewer is deployed, manage it in Deployed Agents (https://grok.com/dashboard/cloud-agents/deployed-agents). Deploying is covered in [Deployment](./deployment.md).
- Next steps named by the source: turn the two pull requests from the `inspect_pr` check into regression checks with [Evals](./evals.md), read about typed tools in [Tools](./reference-tools.md), and set up fixtures and forwarding with the GitHub guide ([guide-github.md](./guide-github.md)).
- Steps on the official page after these commands: replace `bot/instructions.md` with review instructions (call `inspect_pr`, then approve `trivial` changes only when the diff matches the title and nothing looks risky, approve `moderate` ones only when you understand every patch and see no risk (otherwise request a human review), and request a human review for `large` ones, and never approve a draft); add a pull request URL parser in `bot/lib/github.ts`; add an `inspect_pr` tool that fetches the title, patches (capped at 3,000 characters, skipped for `large`), and complexity; check it with `agent-sdk tool call inspect_pr`; add a `submit_review` tool that posts `APPROVE` or a human-review comment with `octokit.rest.pulls.createReview`; run `agent-sdk run --dir . --message "Review <PR URL>"`; and add a `githubChannel` with `onPullRequest` for `opened`, `reopened`, and `ready_for_review`, tested with `agent-sdk github replay`.
- Omitted: the instructions, `inspect_pr`, `submit_review`, and GitHub channel code from the official page, and its "Build it with a coding agent" prompt (which tells a coding agent to fetch the page and use that code as written). The source tools read and post on whatever pull request URL the model passes, with the shared GitHub credential and the agent's full built-in toolset, so a prompt injected through a pull request diff can read other repositories, approve other pull requests, or approve changes the model never saw (a later push, a changed base, a pull request turned back into a draft). Making the example safe needs host-side checks that the official page does not provide, so the code is not reproduced here; read it on the official page and add those checks before running it on repositories you don't fully trust.
- Before building a reviewer on untrusted pull requests: take the target from the session instead of model input (the GitHub guide's `submit_review` reads the pull request from `parseGitHubPrContinuationKey(ctx.session.continuationKey)`, see [guide-github.md](./guide-github.md)), and limit built-in tools with `tools` (see [Agent config](./reference-agent-config.md); that page also notes that `local.sandbox` makes MCP tool calls, including `bot/tools/`, fail closed).
- Source: https://docs.grok.com/build/agents-window/agent-sdk/quickstart (retrieved 2026-12-07)

## Related

- [Overview](./overview.md)
- [Deployment](./deployment.md)
- [Evals](./evals.md)
- [Tools](./reference-tools.md)
