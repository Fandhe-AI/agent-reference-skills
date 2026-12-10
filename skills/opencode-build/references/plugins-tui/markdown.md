---
source: https://opencode.ai/docs/build/plugins/cli/#markdown
---

# Markdown

Register a fenced-code renderer by language, or an inline math renderer; the returned function unregisters it.

## Signature / Usage

Register a fenced-code renderer by language; the returned function unregisters it.

```ts
const unregister = context.markdown.registerCodeBlockRenderer("acme", (_token, render) => render.defaultRender())
return unregister
```

Register an inline math renderer to draw `$…$` and `\(…\)` in rendered Markdown. It gets the TeX without its delimiters and returns one row of text, or `undefined` to show the TeX as typed. With one registered, `$$…$$` and `\[…\]` reach the `math` code-block renderer. The last plugin to register wins.

```ts
context.markdown.registerInlineMathRenderer((tex) => (tex === "\\pi" ? "π" : undefined))
```

## Notes

- OpenCode plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [theme-and-renderer.md](./theme-and-renderer.md)
