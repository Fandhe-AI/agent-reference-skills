# Templates (formerly Generators)

## Signature / Usage

A template turns AST nodes of one kind into files. `render` returns JSX for a [renderer](./renderers.md), or `FileNode`s. See [Templates](../kit/templates.md).

| `kind`       | `render` runs                                          |
| ------------ | ------------------------------------------------------ |
| `Schema`     | Once per schema node                                   |
| `Operation`  | Once per operation node                                |
| `Operations` | Once per plugin, with every operation its filters keep |

Snippet taken from https://kubb.dev/docs/5.x/reference/kit/templates#definetemplate:

```typescript [Signature]
// One overload per kind: 'Schema', 'Operation', and 'Operations'.
function defineTemplate<TOptions extends PluginType = PluginType, TElement = unknown>(
  template: TemplateOf<'Schema', TOptions, TElement>,
): TemplateOf<'Schema', TOptions, TElement>
```

## Notes

- The 5.x docs have no standalone concept page. This page is the section of the architecture page; the details are in [kit/templates](../kit/templates.md).
- Source: https://kubb.dev/docs/5.x/introduction/architecture#templates (`docs/5.x/introduction/architecture.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [kit/templates](../kit/templates.md)
- [kit/generators](../kit/generators.md)
- [architecture](./architecture.md)
- [concepts-plugins](./concepts-plugins.md)
- [ast](./ast.md)
- [renderers](./renderers.md)
