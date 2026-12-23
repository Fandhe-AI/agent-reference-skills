# typescript

Manages how Storybook processes TypeScript files, including type checking and React component documentation.

## Type

```typescript
{
  check?: boolean;
  checkOptions?: CheckOptions;
  docgenSpecifier?: string;
  docgenTsconfig?: 'auto' | 'full' | string;
  reactDocgen?: 'react-docgen' | 'react-docgen-typescript' | false;
  reactDocgenTypescriptOptions?: ReactDocgenTypescriptOptions;
  skipCompiler?: boolean;
}
```

## Usage

```typescript
// .storybook/main.ts
import type { StorybookConfig } from '@storybook/your-framework';

const config: StorybookConfig = {
  framework: '@storybook/your-framework',
  typescript: {
    reactDocgen: 'react-docgen-typescript',
    reactDocgenTypescriptOptions: {
      shouldExtractLiteralValuesFromEnum: true,
      propFilter: (prop) =>
        prop.parent ? !/node_modules/.test(prop.parent.fileName) : true,
    },
  },
};

export default config;
```

`docgenSpecifier` (React / Angular / Svelte):

```ts
// .storybook/main.ts
// Replace your-framework with the framework you are using (e.g., react-vite, nextjs, nextjs-vite)
import { defineMain } from '@storybook/your-framework/node';

export default defineMain({
  framework: '@storybook/your-framework',
  stories: ['../src/**/*.mdx', '../src/**/*.stories.@(js|jsx|mjs|ts|tsx)'],
  typescript: {
    docgenSpecifier: '@typescript/native',
  },
});
```

`docgenTsconfig` (React / Angular / Vue / Web Components / Svelte):

```ts
// Replace your-framework with the framework you are using, e.g. react-vite, nextjs, vue3-vite, etc.
import { defineMain } from '@storybook/your-framework/node';

export default defineMain({
  framework: '@storybook/your-framework',
  stories: ['../src/**/*.mdx', '../src/**/*.stories.@(js|jsx|mjs|ts|tsx)'],
  typescript: {
    docgenTsconfig: '../tsconfig.docgen.json',
  },
});
```

## Options

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `check` | `boolean` | — | Runs `fork-ts-checker-webpack-plugin` (Webpack only) |
| `checkOptions` | `CheckOptions` | — | Options passed to `fork-ts-checker-webpack-plugin` |
| `docgenSpecifier` | `string` | `'typescript'` | (React / Angular / Svelte) The TypeScript package Storybook loads to read component types for Controls and the Docs args table. A package name, a `file:` URL, or a path to the package's folder (absolute or relative to the config directory), without a subpath such as `/sync`. `@storybook/angular-vite` reads it. Only server-side docgen reads it |
| `docgenTsconfig` | `'auto' \| 'full' \| string` | `'auto'` | (React / Angular / Vue / Web Components / Svelte) Chooses the files the TypeScript program of server-side docgen is built from. Builder docgen ignores it. For Angular, `@storybook/angular-vite` reads it. See [docgenTsconfig](#docgentsconfig) |
| `reactDocgen` | `'react-docgen' \| 'react-docgen-typescript' \| false` | `'react-docgen'` (if `@storybook/react` installed and `docgenServer` is off) | (Deprecated) Selects which library parses React component props on the legacy builder-based path |
| `reactDocgenTypescriptOptions` | `ReactDocgenTypescriptOptions` | — | (Deprecated) Options passed to the react-docgen-typescript-plugin when `react-docgen-typescript` is enabled and `docgenServer` is off |
| `skipCompiler` | `boolean` | — | Disables TypeScript compiler processing for Webpack5 builds |

## Notes

- `check` is Webpack-specific and unavailable for Vite builds
- `react-docgen` is faster but may miss complex types; `react-docgen-typescript` is slower but more accurate
- The default `propFilter` excludes node_modules from documentation extraction
- `reactDocgen` and `reactDocgenTypescriptOptions` are deprecated and will be removed in Storybook 12. They only apply when the `docgenServer` feature is off, and Storybook warns when builder docgen runs. Server-side docgen does not translate `reactDocgenTypescriptOptions` (including `propFilter`). Storybook does not install the libraries for builder docgen; see the Component documentation section of your framework page for the packages
- `docgenSpecifier` is read only by server-side docgen (`features.docgenServer`, on by default); builder docgen ignores it. For Svelte, TypeScript 7.1 also needs the Svelte content mapper in your tsconfig (see [TypeScript](../../configure/typescript.md))
- `docgenSpecifier`: Storybook reads the package's version and uses the API that version has: the compiler API of TypeScript 5.9 and 6, or the API of TypeScript 7.1 and newer (faster). TypeScript 7.0 has neither. Set it when `typescript` must stay on TypeScript 6 (for example because Angular's compiler or `typescript-eslint` requires it) and you install TypeScript 7.1 or newer under another name, as in the side-by-side `package.json` setup from the TypeScript 7 announcement
- Source: https://storybook.js.org/docs/api/main-config/main-config-typescript (Storybook v11.1.0, retrieved 2026-12-23)

### docgenTsconfig

For Angular, `@storybook/angular-vite` reads this option.

The program is always built from your preview file (`.storybook/preview.ts`) as well, so whatever it imports is seen, with the program's compiler options. Next to it:

- `'auto'` (default): Storybook uses the closest `tsconfig.json` that includes each file, with all its compiler options, but builds the program from that tsconfig's story files (the files your `stories` entries match) and its `.d.ts` files outside `node_modules`. Your components and the files they use come in through the imports of the stories and the preview file.
- `'full'`: Storybook uses the closest `tsconfig.json` that includes each file, and builds the program from every file that tsconfig includes, as your editor does.
- A path, absolute or relative to the config directory: Storybook uses that tsconfig in place of the closest one for every file, and builds the program from every file it includes. A file that the tsconfig and its project references do not list joins its program. If Storybook cannot read the file, docgen reports an error instead of falling back to the closest `tsconfig.json`. For Vue, `@storybook/vue3-vite` sets this option from `framework.options.docgen.tsconfig` when you do not set it.

With `'auto'`, a prop can be missing from Controls and the docs, or its type can fall back, when a `.ts` file that neither a story nor the preview file reaches adds types to other modules or to the global scope (a `declare module` or `declare global`, a script that declares globals, or an import of an augmentation package). Docgen does not fail. To fix it:

- Import the file in your preview file (a `.js` preview file needs `allowJs` in the tsconfig). When the file must not run in Storybook, a type-only import is enough: `import type {} from '../src/main';`.
- Move the declaration to a `.d.ts` file that the tsconfig includes (a `.d.ts` file inside `node_modules` does not count).
- Set `'full'`.

Also note:

- Docgen reads each component with the tsconfig that includes it, so keep your components in a tsconfig's `include`.
- With `'auto'`, a tsconfig without a `jsx` option also loses a `.tsx` file that a component imports, as `tsc` does; set `jsx` in the tsconfig.
- Web Components build the program from the files that each story reaches and the `.d.ts` files, without the preview file, and treat `'full'` as `'auto'` with a warning. A tsconfig path changes which tsconfig they read, not this rule. A declaration they miss belongs in a `.d.ts` file.
- React: without this option, Storybook reads a component with the tsconfig that includes its story. When no tsconfig includes the story, it uses the tsconfig that includes the component, and when none includes that either, default compiler options.

## Related

- [docs.md](./docs.md)
- [babel.md](./babel.md)
