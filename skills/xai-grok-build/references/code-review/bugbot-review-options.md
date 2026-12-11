---
source: https://docs.grok.com/build/agents-window/bugbot
---

# Bugbot review options

Incremental reviews, PR summaries, and effort levels, plus the `/review-bugbot` skill that runs Bugbot from your agent.

## Signature / Usage

Use the `/review-bugbot` or `/review` skills to run Bugbot from your agent before you push the code.

```text
/review-bugbot
/review
```

## Options / Props

### Effort levels

| Level | Behavior |
| :---- | :------- |
| **Low** | Optimizes for cost, with quality close to Default. Reviews are cheaper and take longer. |
| **Default** | Optimizes for efficiency and speed. Reviews are less expensive, but Bugbot may find fewer bugs. |
| **High** | Spends more time reasoning. Reviews are more expensive and take longer, but Bugbot may find more bugs. |
| **Smart** | Lets you describe when Bugbot should use Low, Default, or High. Grok Build dynamically sets effort levels based on your instructions. Smart reads your instructions with the PR's title, author, repository name, and diff (trimmed on large PRs). It doesn't read the PR description, labels, or `BUGBOT.md`. Smart uses Low only when your instructions ask for it, and uses Default when they don't clearly call for another level. When Smart picks Default or High and the review finds issues, the review comment names the effort level it used. |

### PR summaries (**Post PR Summary**)

| Option | Behavior |
| :----- | :------- |
| **In Description** (default) | Bugbot adds the summary to the pull request description and updates it on each review. |
| **As Comment** | Bugbot posts the summary as a comment and updates that comment on each review. |
| **Off** | Bugbot posts no summary. |

## Notes

- Effort levels control how much time Bugbot spends reasoning. Higher effort levels can find more bugs, but each review may take longer and take up more usage. Effort levels are available only for usage-based Bugbot plans.
- Incremental reviews: by default, Bugbot reviews only the changes since the previous Bugbot review. Turn off **Incremental Review** in Bugbot Automations to review the full pull request diff on every push.
- Bugbot writes a summary of each pull request it reviews. Turn summaries on or off for your own PRs with the **PR Summaries** personal setting: **On**, **Off**, or **Use Installation Default**.
- What diff is reviewed: by default, `/review-bugbot` reviews your branch changes, every change relative to the base branch, including committed and uncommitted changes. Ask it to review only your uncommitted changes when you want narrower feedback.
- Against which branch: `/review-bugbot` compares against your default base branch. When your base branch isn't the default (such as `main`), tell the agent which branch to compare against or let it infer from the context.
- `/review-bugbot` reviews stay in sync with Bugbot on your connected SCM (GitHub, GitLab, or Bitbucket). It stores the patch ID (https://git-scm.com/docs/git-patch-id) of the reviewed diff; when Bugbot on your SCM sees a diff with the same patch ID, it skips the review and leaves a comment noting it already reviewed that diff. A common use: run `/review-bugbot`, then open a pull request with the same diff, and Bugbot recognizes the review and skips the remote PR review.
- `/review` and `/review-bugbot` are available in Grok Build 3.7+, at cursor.com/agents, and in the legacy CLI (`cursor-agent`).
- These are Grok Build skills and are not the same as Claude Code's `/review` or Codex's review commands (anthropic-claude-code*, openai-codex).
- Source: https://docs.grok.com/build/agents-window/bugbot (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [bugbot-overview.md](./bugbot-overview.md)
- [bugbot-configuration.md](./bugbot-configuration.md)
- [security-review-run-in-agent.md](./security-review-run-in-agent.md)
