---
source: https://docs.grok.com/build/agents-window/agent-sdk/guides/origin
---

# Origin agents

An Origin agent wakes on pull request and comment events from repositories
hosted on Origin, then writes its answer back to the pull request. Every wake
for the same pull request resumes one session, so the first event, later
pushes, and comments share one conversation.

Use `originChannel()` for repositories that live on Origin. Use
[`githubChannel()`](./guide-github.md) for repositories on github.com or GitHub
Enterprise Server.

At runtime, a GitHub channel receives only GitHub events, so it ignores an
Origin repository. On Grok Build hosting, since 0.8.0:

- A deploy with no `--cursor-events-repo` watches its GitHub or Origin source
  repository on that forge only.
- `--cursor-events-repo` accepts a GitHub or Origin repository URL, with or
  without `https://` and `.git`, and watches the repository on that forge only.
- A bare `owner/name` passed to `--cursor-events-repo` still watches it on both.
- A deploy that watches a GitHub repository where Grok Build's GitHub App isn't
  installed fails on the first try, and the error names the repository and how
  to fix it.

A `githubChannel()` bound to an Origin repository fails the deploy. When the
Grok Build GitHub app is installed but cannot see the repository, the error is
`PROVIDER_SCOPE_UNBOUND`. Keep Origin channels and GitHub channels in separate
agents.

## Signature / Usage

### Connect a repository

Sign the host in with `agent-sdk login`, and list the Origin repositories that
may wake the agent. `cursorAccount` reuses your Grok Build account for events and
API calls, so you don't need a public webhook URL or an Origin app. On Grok Build
hosting, also [pass the repositories when you deploy](#deploy-to-grok-build-hosting).

```typescript
// bot/channels/origin.ts
import { originChannel } from "@grok/agent-sdk/channels/origin";

export default originChannel({
  cursorAccount: { repos: ["acme/checkout"] },
});
```

Write each repository as `owner/name`, not as a URL. A channel accepts up to 50
repositories.

With no hooks, the channel starts a turn when a pull request is created,
published, pushed to, or when its base ref updates. When the turn finishes, it
posts the agent's reply as a comment on the pull request.

## Options / Props

### Review a pull request

When someone opens a pull request or pushes a new commit, the agent starts a
turn, reads the change, and posts its review as a comment.

```typescript
// bot/channels/origin.ts
import { defaultOriginAuth, originChannel } from "@grok/agent-sdk/channels/origin";

export default originChannel({
  cursorAccount: { repos: ["acme/checkout"] },
  onPullRequest: (ctx, pr) => {
    if (pr.draft) {
      return null;
    }
    if (
      pr.type !== "pull_request.created" &&
      pr.type !== "pull_request.published" &&
      pr.type !== "pull_request.head_ref.pushed"
    ) {
      return null;
    }
    // `auth` starts a model turn running as the sender.
    return { auth: defaultOriginAuth(ctx) };
  },
});
```

Once you declare `onPullRequest`, it also receives `pull_request.closed` and
`pull_request.merged`, so return `null` for the events you want to ignore.
Set `deliverReplies: false` when the agent should post nothing on its own.

### Answer a comment

Comments are opt-in. Declare `onComment` to wake the agent on a new comment,
and skip the agent's own replies so they don't trigger another turn. Pass
`admission: "coalesce"` so a follow-up comment queues behind an active turn on
the same pull request instead of cancelling it.

```typescript
// bot/channels/origin.ts, in the options of the same originChannel()
import {
  defaultOriginAuth,
  ORIGIN_OUTBOUND_MARKER,
} from "@grok/agent-sdk/channels/origin";

onComment: (ctx, comment) => {
  if (comment.body.includes(ORIGIN_OUTBOUND_MARKER)) {
    return null;
  }
  if (!comment.body.includes("@my-agent")) {
    return null;
  }
  return { auth: defaultOriginAuth(ctx), admission: "coalesce" };
},
```

Add this property to the same `originChannel()` as the review handler. The
channel marks every comment it posts with `ORIGIN_OUTBOUND_MARKER`.

### Events

Declare a hook for each event that should wake the agent: `onPullRequest`,
`onComment`, `onReview`, and the catch-all `onEvent`, which receives only the
events that have no typed hook. Each hook returns `{ auth }`, `{ task }`, or
`null`, as [handler results](./reference-channels.md)
describes.

### Choose watched repositories

On a local server, the examples above list their repositories with
`cursorAccount: { repos: [...] }`. To keep the list out of source, set
`cursorAccount: true` and pass `--repo` to `agent-sdk serve`.

```text
agent-sdk serve --dir . --cursor-events \
  --repo acme/checkout --repo acme/payments
```

### Deploy to Grok Build hosting

On Grok Build hosting, the watched repositories do not come from
`cursorAccount.repos`. They come from `--cursor-events-repo`. When you pass none,
the deploy watches the repository it builds from. `cursorAccount.repos` only
filters the events that arrive, so an agent deployed from another repository
drops every event from `acme/checkout` without a message. Pass each watched
repository when you deploy.

```text
agent-sdk deploy --dir . \
  --cursor-events-repo acme/checkout \
  --cursor-events-repo acme/payments
```

Each deploy replaces the previous list, so pass every repository each time. Use
[`agent-sdk deployment update`](./reference-cli-hosting.md) with
`--event-repo` to change the list without redeploying.

### Call Origin from deterministic code via `ctx`

Hooks get `ctx.origin`, a client bound to the repository in the event. It can
call the Origin REST API, open a check run, or react to a comment before the
model turn starts.

```typescript
// bot/channels/origin.ts, in the options of the same originChannel()
import { defaultOriginAuth } from "@grok/agent-sdk/channels/origin";

onComment: async (ctx, comment) => {
  if (!comment.body.includes("@my-agent")) {
    return null;
  }
  await ctx.origin.reactToComment({ commentId: comment.id, emoji: "👀" });
  return { auth: defaultOriginAuth(ctx) };
},
```

With `cursorAccount`, these calls use the same Grok Build account connection as
the event stream. On Grok Build hosting, they run as the deployment's service
account.

### Receive deliveries from an Origin app

Without `cursorAccount`, an Origin app sends signed webhook deliveries to your
server. Create the app in Origin, then name it on the channel so the channel
can tell its own deliveries from any other app's.

```typescript
// bot/channels/origin.ts
import { originChannel } from "@grok/agent-sdk/channels/origin";

export default originChannel({
  appId: "app_01abc",
});
```

Point the app's webhook at `https://<your-host>/<slug>/v1/channels/origin`.
The channel checks the delivery signature and the app id, and answers `401`
when either is wrong. You can set the app id with `AGENT_SERVE_ORIGIN_APP_ID`
instead of `appId`. For calls back to Origin, set `ORIGIN_APP_ID`,
`ORIGIN_APP_INSTALLATION_ID`, and `ORIGIN_APP_PRIVATE_KEY`, or pass `app`.

## Notes

- Corrected from the official docs: the source page says a deploy binds the same `owner/name` to every GitHub and Origin channel, that `--cursor-events-repo` does not change that, and that a missing GitHub App gives an unclear `[unauthenticated] Error`. The 0.8.0 entry of the [changelog](./changelog.md) says otherwise, so the list above follows the changelog. That is the behavior of releases before 0.8.0.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/guides/origin (retrieved 2026-12-23)

## Related

- [Overview](./overview.md)
