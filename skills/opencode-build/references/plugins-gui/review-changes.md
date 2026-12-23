---
source: https://opencode.ai/docs/build/plugins/gui/#native-views
---

# Review changes

Open the changes of a session, and draw them with `ui.diffView`.

## Signature / Usage

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/workbench/init.js

```js
function openDiff(sessionId) {
    const diff = Diff.Open({ sessionId, source: "git" });
    diff.Changed.Connect(() => {
        changed.Fire();
    });
    diffs[sessionId] = diff;
    return diff;
}
```

## Options / Props

### Diff service

Session changes for `ui.diffView` and read-only workspace change summaries. Halves: window.

| Member | Type | Description |
| --- | --- | --- |
| `.Open` | `(spec: DiffOpenSpec) => DiffDocument` | Opens a set of changes. |
| `.Mode` | `() => DiffMode` | The mode diffs draw in now. A `SetMode` or `ui.diffView` `mode` change lands with a later frame, so what sizes around the diff reads this to change with it. |
| `.SetMode` | `(mode: DiffMode) => void` | Draws every diff in `mode`. |
| `.Summary` | `(sessionId?: string) => DiffSummary` | Read-only summary of the active session's (or `sessionId`'s) changed file count, line totals, status, and dirty flag. Since 1.14. |
| `.Files` | `(sessionId?: string) => DiffFile[]` | Read-only list of changed files for the active session (or `sessionId`). Since 1.14. |
| `.FromFiles` | `(files: CustomDiffFile[]) => DiffDocument` | Creates an in-memory custom `DiffDocument` from before/after file texts for rendering in `ui.diffView`. Since 1.15. |
| `.FromPatch` | `(patch: string) => DiffDocument` | Parses a unified diff patch string into an in-memory custom `DiffDocument` for rendering in `ui.diffView`. Since 1.15. |
| `.Changed` | `Signal<[]>` | Fires when the active session's workspace changes, file list, or totals change. Since 1.14. |

### DiffOpenSpec

Which changes to open.

| Field | Type | Description |
| --- | --- | --- |
| `sessionId` | `string` | The session. |
| `source` | `DiffSource` | What to compare. |
| `messageId` | `string \| undefined` | A `turn` source's user message. |

### DiffDocument

A set of changes for `ui.diffView`.

| Member | Type | Description |
| --- | --- | --- |
| `.Totals` | `() => DiffTotals` | Its size. |
| `.Files` | `() => DiffFile[]` | Its files. |
| `.SetSource` | `(source: DiffSource, messageId?: string) => void` | Compares something else. |
| `.Source` | `() => DiffSource` | What it compares. |
| `.Sources` | `() => DiffSource[]` | What it can compare in this folder: `branch` only on a branch other than the default one. |
| `.Status` | `() => DiffStatus` | How the read went. |
| `.Retry` | `() => void` | Reads again after a failure. |
| `.Error` | `() => string \| null` | Why the read failed, in the app's words, while `Status` is `error` or `offline`. |
| `.Active` | `() => string \| null` | The file the preview shows: the one focused last while it still changed, else the first the server lists. |
| `.Focus` | `(path: string) => void` | Shows a changed file in the preview, and selects it in the tree. |
| `.Tree` | `() => FileTreeModel` | Its changed files as a tree for `ui.fileTree`, every folder open until the user shuts it. |
| `.Loading` | `() => boolean` | A read is in flight. |
| `.Version` | `() => number` | Changes when the changes do. |
| `.Close` | `() => void` | Releases it. |
| `.Changed` | `Signal<[]>` | Fires when the changes change. |

### DiffSummary

Read-only summary of a session's workspace changes.

| Field | Type | Description |
| --- | --- | --- |
| `sessionId` | `string \| undefined` | The session whose changes are reported, or `null \| undefined` when no session is active. Since 1.14. |
| `status` | `DiffStatus` | How the change read stands. Since 1.14. |
| `source` | `DiffSource` | What the diff compares. Since 1.14. |
| `files` | `number` | Number of changed files. Since 1.14. |
| `added` | `number` | Total added lines. Since 1.14. |
| `removed` | `number` | Total removed lines. Since 1.14. |
| `dirty` | `boolean` | Whether any changed files exist. Since 1.14. |

### DiffFile

One changed file.

| Field | Type | Description |
| --- | --- | --- |
| `path` | `string` | Its path. |
| `status` | `string` | `added`, `modified`, `deleted` or `renamed`. |
| `added` | `number` | Added lines. |
| `removed` | `number` | Removed lines. |

## Notes

- Close a `DiffDocument` in `ctx.Disposing`.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#native-views (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Widgets and native views](./ui-components.md)
- [File viewers and workspace](./file-viewer.md)
