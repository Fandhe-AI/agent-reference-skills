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
| `docgenSpecifier` | string | (React / Angular) TypeScript package Storybook loads to read component types; defaults to `'typescript'` |
| `reactDocgen` | string \| false | (Deprecated) Legacy parser when `docgenServer` is off: `'react-docgen'` (builder default), `'react-docgen-typescript'`, or `false` |
| `reactDocgenTypescriptOptions` | object | (Deprecated) Requires `reactDocgen: 'react-docgen-typescript'` and `docgenServer: false`; configures `react-docgen-typescript-plugin` |
| `skipCompiler` | boolean | Disable TypeScript file parsing through the compiler |

## TypeScript 7

TypeScript 7.0 does not include an API that Storybook can use to read your component types for Controls and the Docs args table. TypeScript 7.1 and newer include one. To keep `tsc` on TypeScript 7, install TypeScript 7 and TypeScript 6 side by side, using the setup from the TypeScript team. The package named `typescript` is then TypeScript 6:

```json
{
  "devDependencies": {
    "@typescript/native": "npm:typescript@^7",
    "typescript": "npm:@typescript/typescript6@^6.0.2"
  }
}
```

`npx tsc` then runs TypeScript 7. If you replace `typescript` and leave out `@typescript/native`, the TypeScript 7 `tsc` binary is gone and only `tsc6` remains. Your editor uses the package named `typescript` by default, so its language service stays on TypeScript 6 until you select `@typescript/native`.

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

- React: when `@typescript/native` is TypeScript 7.1 or newer, set `typescript.docgenSpecifier` to `'@typescript/native'` so Storybook reads component types with it. `storybook init` and `storybook upgrade` add `react-docgen` to React projects on TypeScript 7.0 so that they keep their docs; once on TypeScript 7.1 Storybook no longer uses it. Angular's compiler needs TypeScript 6: with `@storybook/angular-vite`, set `docgenSpecifier` the same way. Vue, Web Components, and Svelte docgen needs the compiler API of TypeScript 6
- Types not generated for external packages: server-side docgen is the default; to use the legacy `react-docgen-typescript` path, set `features.docgenServer: false` and install its packages first (`@joshwooding/vite-plugin-react-docgen-typescript@^0.7.0` and `react-docgen-typescript` with Vite, or `@storybook/react-docgen-typescript-plugin@1.0.6--canary.9.0c3f3b7.0` (this exact version; the `latest` tag is older) and `react-docgen-typescript` with Webpack)
- Components with `forwardRef` or `Enums` may require the legacy `react-docgen-typescript` path (`docgenServer: false`) for proper type inference
- In a monorepo, with the legacy `react-docgen-typescript` Vite plugin, components from workspace packages can miss inherited args because the plugin's TypeScript program only includes files matching its `include` glob; add the workspace package source files to the `include` option (`tsconfigPath` only affects compiler options, not included files)
- Angular and Web Components frameworks may have constraints when applying `satisfies`: their renderer types cannot always determine whether a component property is required
- Source: https://storybook.js.org/docs/configure/integration/typescript (Storybook v11.0.3, retrieved 2026-12-10)

## Related

- [Frameworks](./frameworks.md)
- [Compilers](./compilers.md)
