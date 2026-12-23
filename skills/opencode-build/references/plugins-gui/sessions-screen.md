---
source: https://opencode.ai/docs/build/plugins/gui/#host-services-and-commands
---

# Sessions

Read sessions, usage figures, models, timeline turns and draft comments.

## Signature / Usage

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/goal/init.js

```js
Sessions.RoutedChanged.Connect((session) => {
    if (session && goals[session.id] == null) {
        load(session.id, session.directory);
    }
});
```

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/goal/init.js

```js
const routed = Sessions.Routed();
if (routed) {
    load(routed.id, routed.directory);
}
```

## Options / Props

### Sessions service

The sessions the app holds. Halves: window, app.

| Member | Type | Description |
| --- | --- | --- |
| `.Get` | `(sessionId: string, server?: string) => Session \| null` | A session by id. Since 1.14, pass `server` (`ServerInfo.key`, `local` for the app's own server) to read from another connected server. |
| `.List` | `(options?: SessionListOptions) => Session[]` | Known sessions, optionally filtered by server (`*` for all connected servers) and directory. Since 1.14. |
| `.Routed` | `() => Session \| null` | The session this window shows. Always `null \| undefined` in the app half. |
| `.Open` | `() => Session[]` | The sessions of open tabs. |
| `.SetOwner` | `(sessionId: string, spec?: SessionOwnerSpec) => void` | Marks a session as owned by this plugin. `hideFromList` hides the row from sidebar and tab lists, `badge` appends a label to the row title, and `icon` is stored for future sidebar icon support. Pass `null` to clear. Since 1.22. |
| `.Changed` | `Signal<[Session]>` | Fires with a session after it changes. |
| `.RoutedChanged` | `Signal<[Session \| undefined]>` | Fires as this window routes another session, or none. |

### Session

A session as the app holds it.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | The session id. |
| `serverId` | `string` | The key of the server that owns it: a `ServerInfo.key`, `local` for the app's own server. |
| `directory` | `string` | Its workspace folder. |
| `title` | `string` | Its title. |
| `parentId` | `string \| undefined` | The parent session of a subagent's session. |
| `projectId` | `string \| undefined` | The project it belongs to. `null \| undefined` for a folder outside any project. |
| `agent` | `string \| undefined` | The agent it runs with, such as `build`. |
| `variant` | `string \| undefined` | The model variant it runs with, such as `high`. `null \| undefined` for the model's default. |
| `busy` | `boolean` | A turn is running. |
| `version` | `number` | Changes whenever anything here does: put it in a memo's version. |
| `messagesVersion` | `number` | Changes when its newest messages or its inbox's waiting input do, not as older ones are read or the reader scrolls: the version for a read of its newest messages. |
| `cost` | `number` | What it cost in USD, its subagents' sessions included. |
| `usage` | `SessionUsage \| undefined` | Token counts at the last step with tokens. |
| `usageProviderId` | `string \| undefined` | The provider of the step `usage` came from. |
| `usageModelId` | `string \| undefined` | The model of the step `usage` came from. |
| `usageMessageId` | `string \| undefined` | The id of the message `usage` came from: the last step with tokens after the last finished compaction and before a staged revert. |
| `windowStart` | `string \| undefined` | The oldest message Desktop's timeline would hold: its first read on opening the session, a page of 20 per approach of the top since, and every message after. `usage` and the Context tab's counts come from these messages, as Desktop's do. Empty while that is not known yet; `null \| undefined` before this window opened the session (every message counts). |
| `usageCreated` | `number \| undefined` | When the message `usage` came from was created, in milliseconds since the Unix epoch. |
| `providerId` | `string \| undefined` | The provider of the model the session runs with. |
| `modelId` | `string \| undefined` | The model the session runs with. |
| `created` | `number \| undefined` | When it was created, in milliseconds since the Unix epoch. |
| `updated` | `number \| undefined` | When it last changed, in milliseconds since the Unix epoch. |
| `messages` | `number \| undefined` | How many messages the app holds for it. `null \| undefined` before it has read them. |
| `lastErrorStatus` | `number \| undefined` | The HTTP status code of the session's last assistant message failure, when it failed with one (such as 402 or 429). Since 1.5. |
| `status` | `SessionStatus \| undefined` | Detailed session state distinguishing `waiting-permission`, `waiting-question`, `busy`, `error`, and `idle`. Since 1.15. |

### SessionUsage

A session's token counts at its last step.

| Field | Type | Description |
| --- | --- | --- |
| `input` | `number` | Input tokens. |
| `output` | `number` | Output tokens. |
| `reasoning` | `number` | Reasoning tokens. |
| `cacheRead` | `number` | Tokens read from the cache. |
| `cacheWrite` | `number` | Tokens written to the cache. |

### SessionOwnerSpec

Ownership annotation set via `Sessions.SetOwner(sessionId, spec)`.

| Field | Type | Description |
| --- | --- | --- |
| `hideFromList` | `boolean \| undefined` | Hide this session from the sidebar session/tab list while owned. Since 1.22. |
| `icon` | `IconName \| undefined` | Optional custom icon name stored with ownership metadata for future sidebar icon rendering. Since 1.22. |
| `badge` | `string \| undefined` | Optional short badge label for owned session rows. Since 1.22. |

### Models service

The server's model catalog. Halves: window, app.

| Member | Type | Description |
| --- | --- | --- |
| `.Get` | `(providerId: string, modelId: string) => ModelInfo` | How the catalog names a model. |
| `.List` | `() => ModelEntry[]` | Every model currently in the host's catalog. Since 1.5. |
| `.SetBadges` | `(badges: ModelBadge[]) => void` | Replaces this plugin's inline model-picker badges. Pass an empty list to clear them. Window halves only. Since 1.5. |
| `.SetGoUsage` | `(go?: GoUsage) => void` | Replaces this plugin's OpenCode Go usage meter in the model picker header. Pass `null \| undefined` to clear it. Window halves only. Since 1.15. |
| `.Changed` | `Signal<[]>` | Fires when the catalog changes. |

### Timeline service

Read-only session timeline turns, visible message anchor tracking, and programmatic scroll navigation. Halves: window. Since 1.15.

| Member | Type | Description |
| --- | --- | --- |
| `.Turns` | `(sessionId?: string) => TurnSummary[]` | Returns ordered user and assistant turn summaries for the active or specified session. |
| `.ActiveMessage` | `() => string \| null` | Returns the message id currently anchored or visible at the top of the active session timeline. |
| `.ScrollToMessage` | `(sessionId: string, messageId: string, opts?: TimelineScrollOptions) => boolean` | Scrolls the session timeline to `messageId` (switching to `sessionId` when known, paging older history, and applying sticky-header clearance and optional pulse highlight). Returns false when `messageId` is empty or `sessionId` is unknown. |
| `.Changed` | `Signal<[]>` | Fires when the active session's turn list changes. |
| `.ActiveMessageChanged` | `Signal<[string \| undefined]>` | Fires with the new visible anchor message id (or `null \| undefined`) when the active timeline anchor changes. |

### Comments service

Inline draft line comments unified with the host's code and diff comment store. Halves: window. Since 1.15.

| Member | Type | Description |
| --- | --- | --- |
| `.List` | `(file?: string) => DraftComment[]` | Lists draft comments on the active session, optionally filtered to `file`. |
| `.Add` | `(spec: DraftCommentSpec) => string \| null` | Adds a draft line comment on the active session and attaches its card to the composer, returning its id. |
| `.Update` | `(id: string, comment: string) => boolean` | Updates the text of draft comment `id` on the active session. |
| `.Remove` | `(id: string) => boolean` | Removes draft comment `id` from the active session and its composer card. |
| `.Focused` | `() => string \| null` | Returns the id of the currently focused or active draft comment on the active session. |
| `.SetFocused` | `(id?: string) => void` | Focuses and reveals draft comment `id` (or clears focus when `null \| undefined`). |
| `.Changed` | `Signal<[]>` | Fires when the active session's draft comments or focused comment changes. |

## Notes

- Token and cost figures of a session are in `Session.usage` and `Session.cost`.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#host-services-and-commands (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [ComposerPill and Composer](./composer-pill.md)
- [Server requests and events](./servers-events.md)
