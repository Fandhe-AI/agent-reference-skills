---
source: https://opencode.ai/docs/build/plugins/gui/#contributions
---

# CodeBlock

Render fenced code blocks of some languages, or add a button beside their Copy button.

## Signature / Usage

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/workbench/init.js

```js
ctx.AddCodeBlock({
    id: "outline",
    languages: ["ui"],
    render: (_view, props) => ui.genUi({ source: props.code, w: "full" }),
});
```

## Options / Props

### CodeBlockSpec

Renders the fenced code blocks of some languages as your own UI. Desktop's plugin API calls it `CodeBlock`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Its id within the plugin. |
| `languages` | `string[]` | The languages it renders. The host resolves no aliases. |
| `render` | `(view: View, props: CodeBlockProps) => UiNode \| null \| undefined` | Draws a block. Return `null \| undefined` to keep the highlighted code. |

### CodeBlockActionSpec

A button beside a code block's Copy button. Desktop's plugin API calls it `CodeBlockAction`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Its id within the plugin. |
| `languages` | `string[]` | The languages whose blocks show it. |
| `icon` | `IconName` | Its icon. |
| `title` | `string` | Its accessible name and tooltip. |
| `order` | `number \| undefined` | Ascending order, before Copy. |
| `run` | `(props: CodeBlockProps) => void` | Runs on a click. |

### CodeBlockProps

One complete fenced code block.

| Field | Type | Description |
| --- | --- | --- |
| `code` | `string` | The source between the fences. |
| `language` | `string` | The fence's language, lowercased. Empty when it has none. |
| `sessionId` | `string \| undefined` | The session that shows it. |
| `streaming` | `boolean \| undefined` | The reply it is in still streams: the block may grow, and may not be closed yet. |

## Notes

- Code blocks come from model output and are untrusted. If `run` executes code, show it, ask the user to confirm, and prefer a disposable environment.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#contributions (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Contributions](./registries.md)
- [Build UI](./build-ui.md)
