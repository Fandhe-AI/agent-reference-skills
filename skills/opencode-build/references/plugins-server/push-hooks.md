---
source: https://opencode.ai/docs/build/plugins/server/#push-experimental
---

# Push Hooks (experimental)

Send phone notifications from a plugin with `ctx.experimental.push`, and edit or drop any notification before OpenCode sends it with the `send` hook.

## Signature / Usage

Send your own phone notifications, and edit or drop any notification before OpenCode sends it. The `send` hook
runs once per notification OpenCode sends, for the plugins of the top-level session's location, and only while
that location is running. A plugin's own notifications run the hooks of the sending plugin's location instead.

```ts
await ctx.experimental.push.hook("send", (event) => {
  if (event.type === "turn" && event.data.outcome === "succeeded") event.skip = true
  if (event.type === "turn" && event.data.outcome === "failed") event.attention = true
  event.title = `[work] ${event.title}`
})
```

Push hooks follow these rules:

- Only `title`, `body`, `attention`, `data`, and `skip` can be changed; changes to the other fields are ignored. Set
  `skip` to `true` to not send the notification, or `attention` to `true` to also reach phones that only want
  notifications that need the person.
- For a `type` it knows, a phone builds what it shows from `data` and falls back to `title` and `body`, so changing what
  a known type shows means editing `data`. Replace the object: `event.data = { ...event.data, text: summary }`.
- The hook runs before pause and notification level checks, so it can run for a notification no phone ends up receiving.
- A hook that throws drops that notification.
- A notification cleared while its hook is still running is not sent: its request was answered, its finished turn was
  viewed or followed by a new prompt, or its session was archived or deleted.

To send a notification, name a session; tapping the notification opens it. Sending the same `id` again, for any
session, replaces the notification on the phone.

```ts
await ctx.experimental.push.send({
  id: "ci-failed-123",
  sessionID: session.id,
  body: "3 tests failed on main",
  attention: true, // also reaches phones whose level is "attention"; defaults to false
})

await ctx.experimental.push.clear(["ci-failed-123"])
```

Sending follows these rules:

- OpenCode fills in the rest: `type` is `"plugin"`, `title` defaults to the session's title, and `data` is empty.
- An unknown session fails `send`. With no phone registered, nothing happens. Otherwise the notification goes
  through pause, notification levels and session bells like OpenCode's own.
- `send` runs the `send` hooks of your plugin's own location, including yours, and waits for them. They can change
  the same fields as on OpenCode's notifications, and a clear while they run does not stop the notification. A hook
  that throws fails `send`.
- A `send` hook that calls `send` for every notification loops forever.
- OpenCode clears a plugin's notification only when its session is archived or deleted, or when it clears that id
  for its own reasons, as it does with a session's id on a new prompt. Call `clear` when it no longer applies.
  `clear` takes any ids, including OpenCode's own.

### Reference

```ts
interface ExperimentalPushContext {
  hook(name: "send", callback: (event: PushSend) => Promise<void> | void): Promise<Registration>
  send(notification: PushNotification): Promise<void>
  clear(ids: ReadonlyArray<string>): Promise<void>
}

interface PushNotification {
  readonly id: string
  readonly sessionID: string
  readonly title?: string
  readonly body: string
  readonly attention?: boolean
}

interface PushSend {
  readonly id: string
  readonly type: "turn" | "form" | "permission" | "plugin"
  readonly sessionID: string
  readonly directory: string
  readonly time: number
  attention: boolean
  // What the phone app needs to show and answer the notification. The fields depend on `type`; see `Push.Data` in
  // `@opencode/schema/push`.
  data: Push.Data
  title: string
  body: string
  skip: boolean
}
```

## Notes

- Experimental; shapes may change.
- Hooks registered here are OpenCode plugin hooks, distinct from Claude Code hooks (anthropic-claude-code-extend).
- Source: https://opencode.ai/docs/build/plugins/server/#push-experimental (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23). Added after v2.3.0.

## Related

- [Hooks overview](./hooks-overview.md)
- [Permission hooks](./permission-hooks.md)
- [Shell hooks](./shell-hooks.md)
