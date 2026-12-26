# Renderers

## Signature / Usage

A renderer turns a template's elements into `FileNode`s. The default `jsxRenderer` from `kubb/jsx` renders JSX without React. Pass another with `addTemplate(template, { renderer })`. See [JSX renderer](../reference/jsx.md#renderers).

Snippet taken from https://kubb.dev/docs/5.x/reference/jsx#setup:

```json [tsconfig.json]
{
  "compilerOptions": {
    "jsx": "react-jsx",
    "jsxImportSource": "kubb/jsx"
  }
}
```

## Notes

- The 5.x docs have no standalone concept page. This page is the section of the architecture page; the details are in [reference/jsx](../reference/jsx.md).
- Migration (5.20 → 5.40): the 5.40 architecture page says a renderer turns the elements a template returns into `FileNode`s, and Kit uses `jsxRenderer` from `kubb/jsx` (JSX without React) unless you pass another with `addTemplate(template, { renderer })`; generators are deprecated in favor of templates (see [generators.md](./generators.md) and [kit/templates](../kit/templates.md)). The renderer reference is `reference/jsx#renderers`.
- Source: https://kubb.dev/docs/5.x/introduction/architecture#renderers (`docs/5.x/introduction/architecture.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [generators](./generators.md)
- [concepts-plugins](./concepts-plugins.md)
- [ast](./ast.md)
