---
source: https://opencode.ai/docs/build/plugins/gui/#contributions
---

# ComposerPill and Composer

Add a pill above the session composer, and read or change the composer of the active session or draft.

## Signature / Usage

The `show` callback of a pill. It returns `null` to hide the pill:

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/goal/init.js

```js
show: (props) => {
    const goal = goals[props.sessionId];
    if (!goal) {
        return null;
    }
    if (goal.status === "paused") {
        return { label: "Goal paused", icon: "circle-exclamation", tone: "warning", title: goal.objective };
    }
    if (goal.status === "complete") {
        return { label: "Goal met", icon: "circle-check", tone: "success", title: goal.objective };
    }
    return { label: "Goal", icon: "outline-steer", title: goal.objective };
},
```

## Options / Props

### ComposerPillSpec

A pill in the row above a session's composer. Desktop's plugin API calls it `ComposerPill`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Its id within the plugin. |
| `order` | `number \| undefined` | Ascending order among plugin pills. |
| `show` | `(props: ComposerPillProps) => ComposerPillView \| null \| undefined` | What it shows above this session's composer, or `null \| undefined` for nothing. Must be synchronous. |
| `renderMenu` | `((view: View, props: ComposerPillProps) => UiNode \| null \| undefined) \| undefined` | Content for the popover the pill opens. The host owns the capsule and the popover's frame (its width, a 4 pt inset, placement, focus and dismissal); everything inside, any heading included, is yours. |
| `run` | `((props: ComposerPillProps) => void) \| undefined` | Runs on a click when the pill has no menu. |

### ComposerPillView

What a composer pill shows above one session's composer.

| Field | Type | Description |
| --- | --- | --- |
| `label` | `string` | The capsule's text. |
| `icon` | `IconName \| undefined` | The capsule's icon. |
| `tone` | `Tone \| undefined` | Colors the icon. |
| `title` | `string \| undefined` | The accessible name, when it differs from `label`. It names the popover `renderMenu` fills, which has no heading of the host's. |
| `rows` | `ComposerPillRow[] \| undefined` | The menu it opens, when the pill has no `renderMenu`. |

### ComposerPillRow

One row of the menu a composer pill opens.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Its id within the pill. |
| `label` | `string` | Its text. |
| `icon` | `IconName \| undefined` | Its icon. |
| `tone` | `Tone \| undefined` | Colors its icon. |
| `detail` | `string \| undefined` | Muted text at its end. |
| `run` | `(() => void) \| undefined` | Runs when the user picks it. |

### ComposerPillProps

What a composer pill receives.

| Field | Type | Description |
| --- | --- | --- |
| `sessionId` | `string` | The session whose composer it sits above. |
| `directory` | `string` | Its workspace folder. |

### Composer service

The active session's or draft's composer. Halves: window.

| Member | Type | Description |
| --- | --- | --- |
| `.InsertPill` | `(id: string, label: string) => void` | Puts a pill at the caret, with a space on each side, and gives the composer the keyboard. |
| `.Active` | `() => boolean` | Whether the current screen has a composer (a draft or a root session). Since 1.5. |
| `.Directory` | `() => string` | The composer's workspace folder (the active session's, or the draft's). Since 1.5. |
| `.Model` | `() => ComposerModel \| null` | The model currently selected in the composer, when listed in the model catalog. Since 1.5. |
| `.Picker` | `() => ComposerPicker \| null` | Which composer picker overlay is currently open, or `null \| undefined` when none is open. Since 1.5. |
| `.PickerChanged` | `Signal<[ComposerPicker \| undefined]>` | Fires when a composer picker opens or closes, with the open picker kind or `null \| undefined`. Since 1.5. |
| `.Text` | `() => string` | Reads the active session or draft composer's text. Since 1.14. |
| `.SetText` | `(text: string) => void` | Replaces the active composer's text. Since 1.14. |
| `.InsertText` | `(text: string) => void` | Inserts text at the current caret in the active composer. Since 1.14. |
| `.Focus` | `() => void` | Focuses the active composer input. Since 1.14. |
| `.SetModel` | `(providerId: string, modelId: string, variant?: string) => void` | Switches the active composer's selected model and optional variant. Since 1.14. |
| `.Quotable` | `() => boolean` | Whether the active composer can currently accept a quote card. Since 1.14. |
| `.AttachQuote` | `(spec: ComposerQuoteSpec) => void` | Attaches a quote card to the active composer. Since 1.14. |
| `.TextChanged` | `Signal<[string]>` | Fires with the new text when the active composer's text changes. Since 1.14. |
| `.SetGhostText` | `(text?: string, opts?: GhostTextOptions) => void` | Displays inline ghost text in the active composer without shifting layout height. Auto-clears on text edits and hides during IME composition. Since 1.15. |
| `.ClearGhostText` | `() => void` | Clears this plugin's inline composer ghost text. Since 1.15. |
| `.Focused` | `() => boolean` | Whether the active composer input currently holds keyboard focus. Since 1.15. |
| `.Composing` | `() => boolean` | Whether the active composer input is currently in an IME composition. Since 1.15. |
| `.FocusChanged` | `Signal<[boolean]>` | Fires when the active composer gains or loses keyboard focus. Since 1.15. |
| `.SetVariant` | `(variant?: string) => boolean` | Sets the active model's variant (or resets to default when `null \| undefined`/empty), returning false if the variant is unsupported for the active model. Since 1.15. |
| `.Delivery` | `() => ComposerDelivery \| null` | Returns the active composer's current prompt delivery mode (`"send"`, `"steer"`, or `"queue"`), or `null \| undefined` when no composer is active. Since 1.15. |
| `.AttachFile` | `(spec: ComposerFileAttachmentSpec) => string \| null` | Attaches a file or line-range comment card to the active composer, returning its attachment id or `null \| undefined`. Since 1.15. |
| `.AttachNote` | `(spec: ComposerNoteAttachmentSpec) => string \| null` | Attaches a structured note card to the active composer, returning its attachment id or `null \| undefined`. Since 1.15. |
| `.UpdateAttachment` | `(id: string, patch: ComposerAttachmentPatch) => boolean` | Updates an existing composer attachment's comment or preview by id. Since 1.15. |
| `.DetachAttachment` | `(id: string) => boolean` | Removes a composer attachment by id. Since 1.15. |
| `.SendAttachment` | `(id: string) => boolean` | Sends a single composer attachment immediately using the active delivery mode without clearing the draft. Since 1.15. Requires capability: `"server-write"`. |
| `.IsEmpty` | `() => boolean` | True when the active draft has no text, files, quotes, or notes. Files still loading or uploading count as attachments. Since 1.22. |
| `.Agent` | `() => string \| null` | The currently selected composer agent name, if any. Since 1.22. |
| `.SetAgent` | `(agent: string) => boolean` | Selects a composer agent by name. Returns true when the agent exists in the catalog. Since 1.22. |
| `.Selection` | `() => EditorSelection` | The composer's active selection range in 0-based UTF-16 code-unit offsets. Since 1.22. |
| `.SetSelection` | `(anchor: number, focus: number) => boolean` | Sets the composer's selection range in 0-based UTF-16 code-unit offsets. Since 1.22. |
| `.RevealCaret` | `() => void` | Scrolls the composer field so the caret is visible. Since 1.22. |
| `.Submitted` | `Signal<[ComposerSubmittedEvent]>` | Fires non-blockingly when a prompt is submitted from the composer. Since 1.22. |

### ComposerModel

The model selected in the composer.

| Field | Type | Description |
| --- | --- | --- |
| `providerId` | `string` | The provider id. |
| `modelId` | `string` | The model id. |
| `name` | `string` | Its display name. |
| `variant` | `string \| undefined` | The selected model variant, such as `high`, or `null \| undefined` for the model's default. Since 1.14. |

### ComposerQuoteSpec

A quote card attached to the active composer with `Composer.AttachQuote`.

| Field | Type | Description |
| --- | --- | --- |
| `text` | `string` | The quoted text. Since 1.14. |
| `label` | `string \| undefined` | Optional label shown on the quote card. Since 1.14. |
| `source` | `string \| undefined` | Optional source name read by the model. Since 1.14. |
| `messageId` | `string \| undefined` | Optional source message id. Since 1.14. |
| `focus` | `boolean \| undefined` | Whether to focus the composer after attaching. Defaults to true. Since 1.14. |

### ComposerFileAttachmentSpec

File line-range attachment passed to `Composer.AttachFile`.

| Field | Type | Description |
| --- | --- | --- |
| `path` | `string` | Workspace-relative or absolute file path. Since 1.15. |
| `startLine` | `number \| undefined` | Optional 1-based starting line number. Since 1.15. |
| `stopLine` | `number \| undefined` | Optional 1-based ending line number. Since 1.15. |
| `comment` | `string \| undefined` | Optional comment attached to the file reference. Since 1.15. |
| `preview` | `string \| undefined` | Optional short snippet preview shown on the attachment card. Since 1.15. |
| `origin` | `string \| undefined` | Origin label (`"file"` or `"review"`). Since 1.15. |

### ComposerNoteAttachmentSpec

Structured note attachment passed to `Composer.AttachNote`.

| Field | Type | Description |
| --- | --- | --- |
| `text` | `string` | Note comment body sent to the model. Since 1.15. |
| `title` | `string \| undefined` | Optional short card title. Since 1.15. |
| `href` | `string \| undefined` | Optional link target revealed when clicking the card. Since 1.15. |
| `origin` | `string \| undefined` | Optional origin identifier (defaults to the plugin id). Since 1.15. |

### ComposerSubmittedEvent

Payload fired by `Composer.Submitted` when a prompt is submitted.

| Field | Type | Description |
| --- | --- | --- |
| `sessionId` | `string \| undefined` | Target session id, if submitting inside a session. Since 1.22. |
| `directory` | `string \| undefined` | Workspace directory of the composer. Since 1.22. |
| `mode` | `string` | Submit mode (`"default"`, `"alternate"`, `"in-place"`, or `"queue-first"`). Since 1.22. |

## Notes

- `show` must be synchronous. Read cached values in it, and fire a signal after they change.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#contributions (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Sessions](./sessions-screen.md)
- [Contributions](./registries.md)
