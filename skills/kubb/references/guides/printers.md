# Printers

## Signature / Usage

`printer.nodes` replaces the handler that prints one schema type, such as `date` or `object`. To change the schema itself, use a [macro](./macros.md).

| Plugin                 | A handler returns, as a string               |
| ---------------------- | -------------------------------------------- |
| `@kubb/plugin-ts`      | A TypeScript type                            |
| `@kubb/plugin-zod`     | A Zod expression, Zod Mini with `mini: true` |
| `@kubb/plugin-valibot` | A Valibot expression                         |
| `@kubb/plugin-faker`   | A Faker expression                           |

Inside a handler, `this.transform(node)` prints a nested node, `this.base(node)` returns the built-in output, and `this.options` holds the printer options. [Printer handlers and context](../kit/ast.md#printer-handlers-and-context) has the full context.

```typescript [plugin-ts]
pluginTs({
  printer: {
    nodes: {
      // A JavaScript Date instead of string
      date: () => 'Date',
    },
  },
})
```

```typescript [plugin-zod]
pluginZod({
  printer: {
    nodes: {
      date: () => 'z.iso.date()',
      // Decorate the default output. Nested nodes still print through the regular handlers.
      object(node) {
        return `${this.base(node)}.openapi(${JSON.stringify({ description: node.description })})`
      },
    },
  },
})
```

- In `@kubb/plugin-ts`, `this.transform(node)` and `this.base(node)` return strings, so `ts.factory` cannot take their output. Build the type as a string.
- In `@kubb/plugin-zod`, `this.options.direction` is `'decode'` for response schemas and `'encode'` for request bodies and parameters. Type the handlers as `PrinterZodNodes` to read it. [Encode custom types](../plugin-guides/zod-customization.md#encode-custom-types) shows an example.

## Notes

- Migration (5.20 → 5.40): printer handlers and the root `print` override get their context as the second argument, so they can be arrow functions (v5.23.2, #4708); `printer.print(node)` and `printer.transform(node)` no longer take options, use `printer.with(options).print(node)` (#4701); `this.transform(node, options)` passes options to one child (v5.23.0, #4686); a plugin registers its printer once with `setPrinter` and templates read it as `ctx.printer` (#4701). In Kubb v6 `ctx.printer` is typed as possibly `undefined`. `TsNode` (compiler nodes passed to `print`) is deprecated in `@kubb/parser-ts` in favor of printed strings (`reference/deprecations.md`)
- Migration (5.11 → 5.20): `@kubb/plugin-ts` printer handlers now return the type as a string (for example `return 'Date'`) instead of a `ts.TypeNode`. Returning compiler nodes is deprecated and needs `typescript` installed (kubb changelog v5.13.0), emits a `DeprecationWarning` since v5.15.2, and is removed in the next major; handlers that pass `this.transform(node)` into `ts.factory` break because it now returns a string (docs diff 5.11 → 5.20)
- Source: https://kubb.dev/docs/5.x/how-to/customize#printers (`docs/5.x/how-to/customize.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [customize](./customize.md)
- [macros](./macros.md)
- [ast](./ast.md)
- [resolver-customization](./resolver-customization.md)
