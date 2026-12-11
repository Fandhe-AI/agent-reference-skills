# Compilers

Source: https://knip.dev/features/compilers

## Overview

Projects may have non-JS/TS source files requiring compilation. Knip uses compilers to extract import statements from these files.

## Built-in Compilers

| Extension | Enabled by |
|-----------|------------|
| `.astro` | Astro |
| `.css` | Tailwind |
| `.gjs`, `.gts` | Ember |
| `.html` | Bun, electron-vite, Parcel, Vite, webpack, WXT |
| `.less` | `less` |
| `.marko` | Marko |
| `.md` | unplugin-vue-markdown |
| `.mdx` | `@mdx-js/*`, `remark-mdx`, Astro, Fumadocs, Qwik, Rspress, Storybook |
| `.prisma` | Prisma |
| `.sass`, `.scss` | `sass`, `sass-embedded`, `node-sass`, Stencil |
| `.styl`, `.stylus` | `stylus` |
| `.svelte` | Svelte |
| `.tsrx` | `@tsrx/*` |
| `.vue` | Nuxt, unplugin-auto-import, unplugin-vue-components, Vue |

Built-in compilers use regex extraction to collect `import` statements (fast, no dependencies required). Tradeoff: unused exports inside these files go unreported. Override a built-in with the framework's own compiler when that fidelity is needed (see Svelte / Vue examples).

### Manual Enabling

Compilers are enabled only when a related dependency is found. If detection does not work for your project, set `true`:

```typescript
export default {
  compilers: {
    mdx: true,
  },
};
```

### Compiled files and `project` patterns

The default `project` patterns include compiler extensions automatically. When overriding `project`, list them explicitly:

```typescript
export default {
  project: ['src/**/*.{ts,tsx,css}'],
};
```

Files outside `project` are not analyzed, so their imports don't count. Excluding e.g. `.css` drops what stylesheets import (`@import 'tailwindcss'` then reports `tailwindcss` as an unused dependency, a false positive). Knip reports a configuration hint when a compiled extension is excluded this way.

## Custom Compilers

Function signature:

```typescript
(source: string, filename: string) => string | PromiseLike<string>;
```

Return a string or a Promise-like value resolving to a string; the `async` keyword is optional. Extensions are automatically added to file patterns.

### CSS Example

```typescript
export default {
  compilers: {
    css: (text: string) => [...text.matchAll(/(?<=@)import[^;]+/g)].join('\n'),
  },
};
```

### MDX Example

```typescript
import { compile } from '@mdx-js/mdx';
export default {
  compilers: {
    mdx: async text => (await compile(text)).toString(),
  },
};
```

### Svelte Example

```typescript
import { compile } from 'svelte/compiler';
export default {
  compilers: {
    svelte: (source: string) => compile(source, {}).js.code,
  },
};
```

### Vue Example

Uses `vue/compiler-sfc` to parse script blocks, script setup blocks, and style blocks.

## Notes

- The built-in `.html` compiler is the exception to the compiled-extension `project` rule above: it does not add `.html` to the `project` patterns, so HTML files are not reported as unused. It compiles HTML entries such as Vite's `index.html`, Vitest's `browser.testerHtmlPath`, Parcel's `source` and webpack's `entry`, and follows their scripts and stylesheets.
- Source: https://knip.dev/features/compilers (knip@6.55.0 docs, retrieved 2026-12-10)
