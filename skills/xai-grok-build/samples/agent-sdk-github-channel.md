---
source: https://docs.grok.com/build/agents-window/agent-sdk/guides/github
---

# Agent SDK GitHub channel

Wake an Agent SDK agent from GitHub pull request events and test the channel with replayed events.

## Signature / Usage

Review each opened pull request in `bot/channels/github.ts`:

```typescript
// bot/channels/github.ts
import { defaultGitHubAuth, githubChannel } from "@grok/agent-sdk/channels/github";

export default githubChannel({
  // Skip the agent's own comments so replies don't re-trigger it.
  botName: "my-agent",
  cursorAccount: { repos: ["acme/checkout"] },
  onPullRequest: (ctx, pr) => {
    if (pr.draft) {
      return null;
    }
    if (pr.action !== "opened" && pr.action !== "ready_for_review") {
      return null;
    }
    // `auth` starts a model turn running as the sender.
    return { auth: defaultGitHubAuth(ctx) };
  },
});
```

Answer a mention:

```typescript
onComment: (ctx, comment) => {
  if (!comment.body.includes("@my-agent")) {
    return null;
  }
  return { auth: defaultGitHubAuth(ctx) };
},
```

Label a failing check with host code and no model turn:

```typescript
onCheckSuite: (ctx, suite) => {
  if (suite.conclusion !== "failure") {
    return null;
  }
  // `task` runs host code instead of a model turn.
  return { task: () => labelFailure(ctx, suite) };
},
```

Replay events to test:

```text
agent-sdk github replay https://github.com/acme/checkout/pull/42 --dir . --action opened

# Replay everything the channel listens for, with CI failing
agent-sdk github replay acme/checkout#42 --dir . --events '*' --conclusion failure

# Save the payloads as fixtures instead of posting them
agent-sdk github replay acme/checkout#42 --dir . --events '*' --dry-run --fixtures-dir fixtures/github
```

## Notes

- Every wake for the same pull request resumes one session.
- Hooks: `onPullRequest`, `onComment`, `onIssue`, `onCheckSuite`, `onCheckRun`, `onWorkflowRun`, `onStatus`, and catch-all `onEvent`; each returns `{ auth }`, `{ task }`, or `null`.
- `cursorAccount` reuses the Grok Build GitHub connection, so no public webhook URL, GitHub App, or personal access token is needed; every repository in one channel must share one GitHub owner.
- Tools should check `ctx.session.purpose === "eval"` before writing so evals do not post to GitHub.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/guides/github (retrieved 2026-12-07)

## Related

- [agent-sdk quickstart reference](../references/agent-sdk/quickstart.md)
- [Agent SDK evals](./agent-sdk-evals.md)
- [agent-sdk GitHub guide reference](../references/agent-sdk/guide-github.md)
