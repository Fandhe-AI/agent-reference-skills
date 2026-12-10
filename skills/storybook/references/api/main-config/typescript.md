# typescript

Manages how Storybook processes TypeScript files, including type checking and React component documentation.

## Type

```typescript
{
  check?: boolean;
  checkOptions?: CheckOptions;
  docgenSpecifier?: string; // React / Angular only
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

`docgenSpecifier` (React / Angular):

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

## Options

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `check` | `boolean` | — | Runs `fork-ts-checker-webpack-plugin` (Webpack only) |
| `checkOptions` | `CheckOptions` | — | Options passed to `fork-ts-checker-webpack-plugin` |
| `docgenSpecifier` | `string` | `'typescript'` | (React / Angular) The TypeScript package Storybook loads to read component types for Controls and the Docs args table. A package name, a `file:` URL, or a path to the package's folder (absolute or relative to the config directory), without a subpath such as `/sync`. `@storybook/angular-vite` reads it |
| `reactDocgen` | `'react-docgen' \| 'react-docgen-typescript' \| false` | `'react-docgen'` (if `@storybook/react` installed and `docgenServer` is off) | (Deprecated) Selects which library parses React component props on the legacy builder-based path |
| `reactDocgenTypescriptOptions` | `ReactDocgenTypescriptOptions` | — | (Deprecated) Options passed to the react-docgen-typescript-plugin when `react-docgen-typescript` is enabled and `docgenServer` is off |
| `skipCompiler` | `boolean` | — | Disables TypeScript compiler processing for Webpack5 builds |

## Notes

- `check` is Webpack-specific and unavailable for Vite builds
- `react-docgen` is faster but may miss complex types; `react-docgen-typescript` is slower but more accurate
- The default `propFilter` excludes node_modules from documentation extraction
- `reactDocgen` and `reactDocgenTypescriptOptions` are deprecated and will be removed in Storybook 12. They only apply when the `docgenServer` feature is off, and Storybook warns when builder docgen runs. Server-side docgen does not translate `reactDocgenTypescriptOptions` (including `propFilter`). Storybook does not install the libraries for builder docgen; see the Component documentation section of your framework page for the packages
- `docgenSpecifier`: Storybook reads the package's version and uses the API that version has: the compiler API of TypeScript 5.9 and 6, or the API of TypeScript 7.1 and newer (faster). TypeScript 7.0 has neither. Set it when `typescript` must stay on TypeScript 6 (for example because Angular's compiler or `typescript-eslint` requires it) and you install TypeScript 7.1 or newer under another name, as in the side-by-side `package.json` setup from the TypeScript 7 announcement
- Source: https://storybook.js.org/docs/api/main-config/main-config-typescript (Storybook v11.0.3, retrieved 2026-12-10)

## Related

- [docs.md](./docs.md)
- [babel.md](./babel.md)
