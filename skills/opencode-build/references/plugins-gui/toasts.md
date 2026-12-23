---
source: https://opencode.ai/docs/build/plugins/gui/#host-services-and-commands
---

# Toasts and notifications

Show a short message in the window, or a system notification while the window is not in front.

## Signature / Usage

Show an error toast when a request fails:

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/goal/init.js

```js
function run(sessionId, action) {
    Popover.Close();
    busy[sessionId] = true;
    changed.Fire();
    task.spawn(async () => {
        const res = await Server.RequestAsync("POST", `/api/session/${sessionId}/command`, {
            name: "goal",
            text: action,
        });
        delete busy[sessionId];
        if (!res.ok) {
            Toast.Error("Couldn't update the goal", res.error);
        }
        changed.Fire();
    });
}
```

## Options / Props

### Toast service

Short messages in a corner of the window. From the app half, in the focused window. Halves: window, app.

| Member | Type | Description |
| --- | --- | --- |
| `.Show` | `(spec: ToastSpec) => ToastHandle` | Shows a toast. |
| `.Info` | `(title: string, description?: string) => ToastHandle` | Shows a `default` toast. |
| `.Success` | `(title: string, description?: string) => ToastHandle` | Shows a `success` toast. |
| `.Error` | `(title: string, description?: string) => ToastHandle` | Shows an `error` toast that stays until dismissed. |

### ToastSpec

What a toast shows.

| Field | Type | Description |
| --- | --- | --- |
| `title` | `string` | The headline. |
| `description` | `string \| undefined` | More detail under the title. |
| `variant` | `ToastVariant \| undefined` | The tone. Defaults to `default`. |
| `icon` | `IconName \| undefined` | An icon before the title. |
| `duration` | `number \| undefined` | Seconds before it closes. Ignored when `persistent`. Defaults to 5. |
| `persistent` | `boolean \| undefined` | Stays until the user or `Dismiss` closes it. |
| `actions` | `ToastAction[] \| undefined` | Buttons, in order. |

### ToastAction

A button on a toast.

| Field | Type | Description |
| --- | --- | --- |
| `label` | `string` | The button's label. |
| `revealPath` | `string \| undefined` | Shows this path in the system's file manager. |
| `openUrl` | `string \| undefined` | Opens this URL in the system's browser. |
| `run` | `(() => void) \| undefined` | Runs when the user clicks it. The toast then closes. |
| `variant` | `ToastActionVariant \| undefined` | Its look: `primary` (the default) or `secondary`. |

### ToastHandle

One toast the plugin showed. It closes when the plugin goes away.

| Member | Type | Description |
| --- | --- | --- |
| `.Dismiss` | `() => void` | Closes it. Does nothing once it closed. |
| `.Update` | `(spec: ToastSpec) => void` | Replaces what it shows, in place. |

### Notifications service

System notifications that follow the user's notification settings. Halves: window, app.

| Member | Type | Description |
| --- | --- | --- |
| `.Notify` | `(spec: NotificationSpec) => void` | Shows a notification when the window is not in front. |

### NotificationSpec

A system notification. It follows the user's notification settings.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string \| undefined` | Optional deduplication key. Reusing an id deduplicates repeats and cross-window alerts. Since 1.15. |
| `title` | `string` | The title. |
| `body` | `string \| undefined` | The text under it. |
| `sessionId` | `string \| undefined` | Clicking it opens this session. |
| `server` | `string \| undefined` | Optional server key paired with `sessionId` when clicking the notification. Since 1.15. |
| `variant` | `NotificationVariant \| undefined` | Follows the user's Agent (`default`) or Errors (`error`) notification preference. Since 1.15. |
| `sound` | `boolean \| undefined` | Plays the user's notification sound. |
| `onClick` | `(() => void) \| undefined` | Called when the user clicks the OS notification. Cleared automatically on plugin reload or stop. Since 1.15. |

## Notes

- System notifications follow the notification settings of the user.
- The snippet sends a `POST` request, which needs the `server-write` capability.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#host-services-and-commands (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Dialogs, popovers and menus](./dialogs.md)
- [App, system and processes](./system-environment.md)
