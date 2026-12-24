---
source: https://www.typescriptlang.org/docs/handbook/content-mappers/introduction.html
---

# Content mappers

Content mappers (TypeScript 7.1) let TypeScript understand specialized file types such as `.vue` by mapping their content to equivalent TypeScript code. The virtual file is analyzed like any other TypeScript file, so diagnostics and editor commands work on it.

## Signature / Usage

Install the content mapper as a dependency, then configure it in `tsconfig.json`:

```jsonc
{
  "compilerOptions": {
    // ...
  },
  "contentMappers": [
    {
      "package": "@vue/content-mapper",
      "extensions": [".vue"],
      "options": {
        // Add any specific options for the content mapper here
        "target": 3.5
      }
    }
  ]
}
```

Run the compiler with `--runExternalCode`; without it, content mappers are ignored:

```sh
tsc --runExternalCode
```

Projects can share the configuration through `extends`:

`configs/base.json`:

```jsonc
{
  "compilerOptions": {
    // ...
  },
  "contentMappers": [
    {
      "package": "@vue/content-mapper",
      "extensions": [".vue"],
      "options": {
        "target": 3.5
      }
    },
    // ...
  ]
}
```

`tsconfig.json`:

```jsonc
{
  "extends": "./configs/base.json",
  // ...
}
```

A mapper-specific `include` filters which files the mapper handles:

```jsonc
{
  "compilerOptions": {
    // ...
  },
  "include": ["src/**/*"],
  "contentMappers": [{
    "package": "@vue/content-mapper",
    "extensions": [".vue"],
    "include": ["src/components/**/*"], // filter which .vue files are handled by @vue/content-mapper
  }]
}
```

Importing a content-mapped file:

```ts
import { createApp } from 'vue'
import UserList from './UserList.vue'

createApp(UserList).mount('#app')
```

## Options / Props

| `contentMappers[]` field | Description |
|------|-------------|
| `package` | Content mapper package name. |
| `extensions` | File extensions the mapper handles. The package can declare defaults in its manifest. |
| `options` | Passed directly to the content mapper. |
| `include` | Filters which files can be content-mapped by this mapper. |

## Notes

- Sources: https://www.typescriptlang.org/docs/handbook/content-mappers/introduction.html and https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/ (retrieved 2026-12-23).
- **Security**: content mappers are effectively arbitrary executables that TypeScript runs, which is why `--runExternalCode` is required. Use only packages you trust, and do not pass the flag for untrusted projects.
- In editors, content mappers are only enabled on trusted workspaces; the announcement adds that VS Code also requires content mapper permissions to be granted. The `js/ts.contentMappers.enabled` setting enables or disables them.
- A content-mapped file joins the program through `files` / `include` or an import. With `"include": ["src/**/*.ts"]`, a `.vue` file is not automatically part of the program.
- Relative imports of content-mapped files must specify the file extension.
- The announcement lists content mappers for Astro, CSS Modules, Ember, MDX, Svelte and Vue; some are published only as pre-releases.

## Related

- [Implementing content mappers](./implementation.md)
- [TypeScript 7.1](../versions/typescript-7-1.md)
- [tsc CLI Options](../project-config/compiler-options-cli.md)
