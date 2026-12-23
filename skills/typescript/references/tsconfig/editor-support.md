---
source: https://www.typescriptlang.org/tsconfig/#Editor_Support_6249
---

# Editor Support options

Options that affect the TypeScript language server and editor integration: `disableSizeLimit` and `plugins`.

## Signature / Usage

```json
{
  "compilerOptions": {
    "disableSizeLimit": true
  }
}
```

## Options / Props

| Option | Default | Allowed | Description |
| --- | --- | --- | --- |
| `disableSizeLimit` | `false` | — | Remove the 20mb cap on total source code size for JavaScript files in the TypeScript language server. |
| `plugins` | — | — | Specify a list of language service plugins to include. |

## Notes

- The Default column is copied from the rendered `/tsconfig/` page; "—" means the page shows no default for that option.
- `disableSizeLimit`: to avoid memory bloat in very large JavaScript projects there is an upper limit on the memory TypeScript allocates; turning this flag on removes the limit.
- `plugins`: language service plugins run inside the editor. They provide additional information based on existing TypeScript files, either enhancing messages between TypeScript and the editor or providing their own error messages. Examples listed on the official page: ts-sql-plugin (SQL linting in template strings), typescript-styled-plugin (CSS linting inside template strings), typescript-eslint-language-service (eslint messaging and fix-its in the compiler output), ts-graphql-plugin (GraphQL validation and completion in template strings).
- VS Code extensions can automatically include language service plugins (`typescriptServerPlugins` contribution point), so some may run without being declared in `tsconfig.json`.
- The `plugins` option page shows no code example, so none is given here.
- Changed (7.0): JavaScript language service plugins only apply to TypeScript 6.0 and below. The native language service in 7.0 does not load JavaScript `tsserver` plugins.
- Source: https://www.typescriptlang.org/tsconfig/ (retrieved 2026-12-24; TypeScript 7.1, TypeScript-Website `0f42ac7`)

## Related

- [javascript-support](./javascript-support.md)
- [watch-options](./watch-options.md)
