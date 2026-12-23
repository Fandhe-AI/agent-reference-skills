# TypeScript

> **Note:** This page has moved to `/docs/configure/integration/typescript` in the current documentation.

Storybook provides zero-configuration TypeScript support with type-safe story authoring.

## Overview

Storybook requires TypeScript 5.9 or newer.

The main configuration file (`main.ts`) is written in TypeScript as an ESM module, enabling strict type-checking and IDE autocompletion out of the box.

## Configuration

```typescript
// .storybook/main.ts
import type { StorybookConfig } from '@storybook/your-framework';

const config: StorybookConfig = {
  framework: '@storybook/your-framework',
  stories: ['../src/**/*.mdx', '../src/**/*.stories.@(js|jsx|mjs|ts|tsx)'],
  addons: ['@storybook/addon-docs'],
  staticDirs: ['../public'],
};

export default config;
```

## TypeScript Options

Configure TypeScript behavior under the `typescript` key in `main.ts`:

| Option | Type | Description |
|--------|------|-------------|
| `check` | boolean | Enable type checking within Storybook (Webpack only) |
| `checkOptions` | object | Configure `fork-ts-checker-webpack-plugin` |
| `docgenSpecifier` | string | (React / Angular / Svelte) TypeScript package Storybook loads to read component types; defaults to `'typescript'` |
| `docgenTsconfig` | `'auto' \| 'full' \| string` | Files the server-side docgen program is built from; defaults to `'auto'` (see [typescript main config](../api/main-config/typescript.md)) |
| `reactDocgen` | string \| false | (Deprecated) Legacy parser when `docgenServer` is off: `'react-docgen'` (builder default), `'react-docgen-typescript'`, or `false` |
| `reactDocgenTypescriptOptions` | object | (Deprecated) Requires `reactDocgen: 'react-docgen-typescript'` and `docgenServer: false`; configures `react-docgen-typescript-plugin` |
| `skipCompiler` | boolean | Disable TypeScript file parsing through the compiler |

## TypeScript 7

TypeScript 7.0 does not include an API that Storybook can use to read your component types for Controls and the Docs args table. TypeScript 7.1 and newer include one. React and Svelte projects can use TypeScript 7.1 or newer as their `typescript` package; if a React project is on TypeScript 7.0, upgrade to `typescript@^7.1` (`storybook init` and `storybook upgrade` offer to do that). To keep `tsc` on TypeScript 7, install TypeScript 7 and TypeScript 6 side by side, using the setup from the TypeScript team. The package named `typescript` is then TypeScript 6:

```json
{
  "devDependencies": {
    "@typescript/native": "npm:typescript@^7.1.0",
    "typescript": "npm:@typescript/typescript6@^6.0.2"
  }
}
```

`npx tsc` then runs TypeScript 7. If you replace `typescript` and leave out `@typescript/native`, the TypeScript 7 `tsc` binary is gone and only `tsc6` remains. Your editor uses the package named `typescript` by default, so its language service stays on TypeScript 6 until you select `@typescript/native`.

### Svelte

TypeScript 7.1 reads `.svelte` files only through the Svelte content mapper, which `svelte-check` uses too. Install `@sveltejs/ts-content-mapper`, and add it to the `contentMappers` of each tsconfig that includes your components:

```json title="tsconfig.json"
{
  "extends": "./.svelte-kit/tsconfig.json",
  "contentMappers": [{ "package": "@sveltejs/ts-content-mapper" }]
}
```

When `storybook init` or `storybook upgrade` installs TypeScript 7.1 in a Svelte project, it also installs `@sveltejs/ts-content-mapper` and adds it to your tsconfig files. If your project is on TypeScript 7.1 already, add the mapper yourself. Storybook reads a component through the tsconfig that includes it, or else through the tsconfig that includes its story; that tsconfig needs the content mapper. Without it, Storybook logs a warning with what to add and records the error in the component's docgen output.

## Writing Type-Safe Stories

```typescript
import type { Meta, StoryObj } from '@storybook/your-framework';
import { Button } from './Button';

const meta = {
  component: Button,
} satisfies Meta<typeof Button>;

export default meta;
type Story = StoryObj<typeof meta>;

export const Primary: Story = {
  args: {
    primary: true,
  },
};
```

The `satisfies` operator provides stricter type checking and notifies developers of missing required arguments.

## Notes

- React: earlier Storybook 11 releases added `react-docgen` to React projects on TypeScript 7.0 so that they kept their docs; once on TypeScript 7.1 Storybook no longer uses it. Keep it if `docgenServer` is off, because builder docgen still needs it
- If another tool needs the compiler API of TypeScript 6 (such as typescript-eslint, or `svelte-preprocess` in Svelte projects), install TypeScript 7 and 6 side by side and set `typescript.docgenSpecifier` to `'@typescript/native'` (in Svelte projects, when that package is 7.1 or newer). Angular's compiler needs TypeScript 6: with `@storybook/angular-vite`, set `docgenSpecifier` the same way. Vue and Web Components docgen needs the compiler API of TypeScript 6
- Source inconsistency: this page and the Storybook 11.1.0 `MIGRATION.md` (https://github.com/storybookjs/storybook/blob/v11.1.0/MIGRATION.md) say Svelte projects can use TypeScript 7.1, while the `svelte-vite` and `sveltekit` framework pages still say projects on TypeScript 7 get no docgen. Each page here follows its own official source
- Types not generated for external packages: server-side docgen is the default; to use the legacy `react-docgen-typescript` path, set `features.docgenServer: false` and install its packages first (`@joshwooding/vite-plugin-react-docgen-typescript@^0.7.0` and `react-docgen-typescript` with Vite, or `@storybook/react-docgen-typescript-plugin@1.0.6--canary.9.0c3f3b7.0` (this exact version; the `latest` tag is older) and `react-docgen-typescript` with Webpack)
- Components with `forwardRef` or `Enums` may require the legacy `react-docgen-typescript` path (`docgenServer: false`) for proper type inference
- In a monorepo, with the legacy `react-docgen-typescript` Vite plugin, components from workspace packages can miss inherited args because the plugin's TypeScript program only includes files matching its `include` glob; add the workspace package source files to the `include` option (`tsconfigPath` only affects compiler options, not included files)
- Angular and Web Components frameworks may have constraints when applying `satisfies`: their renderer types cannot always determine whether a component property is required
- Source: https://storybook.js.org/docs/configure/integration/typescript (Storybook v11.1.0, retrieved 2026-12-23)

## Related

- [Frameworks](./frameworks.md)
- [Compilers](./compilers.md)
