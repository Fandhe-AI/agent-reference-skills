---
source: https://opencode.ai/docs/build/plugins/gui/#contributions
---

# File viewers and workspace

Show files with some extensions in your own viewer, and read or write files of the workspace.

## Signature / Usage

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/workbench/init.js

```js
ctx.AddFileViewer({
    id: "js",
    title: "JavaScript source",
    extensions: ["js", "mjs", "cjs"],
    render: (_view, props) =>
        ui.codeView({
            key: props.path,
            doc: Workspace.OpenDocument(props.path),
            w: "full",
            h: "full",
            lineWrap: false,
        }),
});
```

## Options / Props

### FileViewerSpec

Shows files with some extensions in the file panel. Desktop's plugin API calls it `FileViewer`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Its id within the plugin. |
| `title` | `string` | Its name, such as `"Word document"`. |
| `extensions` | `string[]` | The extensions it shows, without the dot. |
| `render` | `(view: View, props: FileViewerProps) => UiNode \| null \| undefined` | Draws the file. |

### FileViewerProps

What a file viewer's render receives.

| Field | Type | Description |
| --- | --- | --- |
| `path` | `string` | The file. |
| `sessionId` | `string \| undefined` | The session that opened it. |
| `directory` | `string` | Its workspace folder. |

### Workspace service

Files in the workspace and the apps that open them. Halves: window, app.

| Member | Type | Description |
| --- | --- | --- |
| `.ReadFileAsync` | `(path: string) => Promise<ReadResult>` | Reads a UTF-8 text file strictly confined within the active local workspace (bounded to 32 MiB). Async (`Promise`). |
| `.SaveDownloadAsync` | `(name: string, content: string) => Promise<SaveResult>` | Saves content as a file in the downloads folder. Async (`Promise`). Requires capability: `"workspace-write"`. |
| `.OpenDocument` | `(path: string) => CodeDocument` | Opens a file for `ui.codeView`. |
| `.OpenTree` | `(directory: string) => FileTreeModel` | Opens a folder for `ui.fileTree`. |
| `.OpenInApps` | `() => OpenInApp[]` | The installed apps that can open a path. |
| `.OpenIn` | `(appId: string, path: string) => void` | Opens a path in one of those apps. Requires capability: `"workspace-write"`. |
| `.Relative` | `(path: string, directory: string) => string \| null` | A path inside a workspace folder, relative to it with `/` between parts; `null \| undefined` for a path outside it. A relative path stays as it is. |
| `.OpenFile` | `(sessionId: string, path: string, options?: OpenFileOptions) => void` | Opens workspace file `path` in a tab of the session's side region, leaving the keyboard where it was. |
| `.WriteFileAsync` | `(path: string, content: string \| Uint8Array, opts?: WriteFileOptions) => Promise<WriteFileResult>` | Atomically writes text or binary content to a path confined within the active workspace. Async (`Promise`). Since 1.14. Requires capability: `"workspace-write"`. |
| `.ListDirAsync` | `(path?: string) => Promise<DirEntry[]>` | Lists entries in a directory confined within the active workspace (defaults to the workspace root). Async (`Promise`). Since 1.14. |
| `.StatAsync` | `(path: string) => Promise<StatResult>` | Returns file metadata for a path confined within the active workspace. Async (`Promise`). Since 1.14. |
| `.SearchFilesAsync` | `(query: string, opts?: SearchFilesOptions) => Promise<string[]>` | Searches files in the active workspace using the host file index. Async (`Promise`). Since 1.14. |
| `.PickFileAsync` | `(opts?: PickFileOptions) => Promise<string[] \| null>` | Opens the native file picker and returns chosen path(s), or `null \| undefined` if cancelled. Async (`Promise`). Since 1.14. |
| `.PickDirectoryAsync` | `(opts?: PickDirectoryOptions) => Promise<string \| null>` | Opens the native folder picker and returns the chosen directory path, or `null \| undefined` if cancelled. Async (`Promise`). Since 1.14. |
| `.WatchPath` | `(path: string) => WatchHandle` | Watches a file or directory confined within the active workspace for on-disk changes. Since 1.14. |
| `.CreateDirAsync` | `(path: string, opts?: CreateDirOptions) => Promise<WriteFileResult>` | Creates a directory strictly confined within the active local workspace. Async (`Promise`). Since 1.15. Requires capability: `"workspace-write"`. |
| `.DeleteFileAsync` | `(path: string, opts?: DeleteFileOptions) => Promise<WriteFileResult>` | Deletes a file or directory strictly confined within the active local workspace (refuses deleting the workspace root). Async (`Promise`). Since 1.15. Requires capability: `"workspace-write"`. |
| `.RenameFileAsync` | `(from: string, to: string, opts?: RenameFileOptions) => Promise<WriteFileResult>` | Renames or moves a file or directory with both paths strictly confined within the active local workspace. Async (`Promise`). Since 1.15. Requires capability: `"workspace-write"`. |
| `.ReadBytesAsync` | `(path: string) => Promise<Uint8Array \| null>` | Reads a binary file strictly confined within the active local workspace as a `Uint8Array` (bounded to 32 MiB). Async (`Promise`). Since 1.15. |
| `.SaveFileAsAsync` | `(name: string, content: string \| Uint8Array) => Promise<boolean>` | Opens the native Save-As dialog to save text or binary content. Returns false if cancelled or failed. Window half only. Async (`Promise`). Since 1.15. Requires capability: `"workspace-write"`. |
| `.FileChanged` | `Signal<[string]>` | Fires with a workspace path after it changes on disk. |
| `.Removed` | `Signal<[WorkspaceRemoved]>` | Fires when a workspace or project is removed from the sidebar or server. Since 1.15. |

### OpenFileOptions

How `Workspace.OpenFile` opens a file.

| Field | Type | Description |
| --- | --- | --- |
| `preview` | `boolean \| undefined` | Opens it in the preview tab, which the next preview replaces, instead of a kept one. |
| `startLine` | `number \| undefined` | The first line to select and scroll into view, from 1. |
| `endLine` | `number \| undefined` | The last line to select. Defaults to `startLine`. |

## Notes

- On remote servers and `wasm32`, reads fall back to `/api/fs/*`, where `size` and `modified` are `0`.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#contributions (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Review changes](./review-changes.md)
- [Capabilities](./capabilities.md)
