# Storybook for React with Vite

`@storybook/react-vite` is the Storybook framework for developing and testing UI components in isolation in React applications built with Vite.

## Signature / Usage

```bash
# Install Storybook in an existing React project (project root)
npm create storybook@latest

# Manual install of the framework
npm install --save-dev @storybook/react-vite
```

```ts
// .storybook/main.ts
import type { StorybookConfig } from '@storybook/react-vite';

const config: StorybookConfig = {
  // ...
  // framework: '@storybook/react-webpack5', 👈 Remove this
  framework: '@storybook/react-vite', // 👈 Add this
};

export default config;
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `builder` | `Record<string, any>` | Options for the framework's builder (the Vite builder). |

## Notes

- Requirements: React ≥ 16.8 (per the framework page; the Storybook 11 migration guide lists React 18 as the minimum), Vite ≥ 5.
- Component documentation (Storybook 11): server-side docgen is the default (`react-component-meta`; no docgen configuration or extra packages needed). Builder-side `react-docgen` and `react-docgen-typescript` are deprecated and will be removed in Storybook 12; to use them set `features.docgenServer: false`, set `typescript.reactDocgen` (default `'react-docgen'`), and install the packages for that mode: `react-docgen`, or `@joshwooding/vite-plugin-react-docgen-typescript@^0.7.0` and `react-docgen-typescript`. A missing package stops Storybook with the install command; `typescript.reactDocgen: false` runs without docgen. TypeScript 7.0 projects cannot use server-side docgen; upgrade to TypeScript 7.1 or newer.
- Run with `npm run storybook`; build with the build command. Output goes to the configured `outputDir` (default `storybook-static`).
- Migrating from the React Webpack framework: running the `upgrade` command should prompt you to migrate to `@storybook/react-vite`. Otherwise install the framework and change the `framework` property in `.storybook/main.js|mjs|ts`.
- Source: https://storybook.js.org/docs/get-started/frameworks/react-vite (Storybook v11.1.0, retrieved 2026-12-23)

## Related

- [react-webpack5](./react-webpack5.md)
- [tanstack-react](./tanstack-react.md)
