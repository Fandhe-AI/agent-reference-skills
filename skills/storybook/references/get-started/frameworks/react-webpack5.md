# Storybook for React with Webpack

`@storybook/react-webpack5` is the Storybook framework for React applications built with Webpack 5.

## Signature / Usage

```bash
npm install --save-dev @storybook/react-webpack5
```

```ts
// .storybook/main.ts
import type { StorybookConfig } from '@storybook/react-webpack5';

const config: StorybookConfig = {
  // ...
  framework: '@storybook/react-webpack5', // 👈 Add this
};

export default config;
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `builder` | `Record<string, any>` | Options for the framework's builder (the Webpack builder). |

## Notes

- Requirements: React ≥ 16.8 (the Storybook 11 migration guide lists React 18 as the minimum), Webpack ≥ 5.101.
- Component documentation (Storybook 11): server-side docgen is the default (`react-component-meta`; no docgen configuration or extra packages needed). Builder-side `react-docgen` and `react-docgen-typescript` are deprecated and will be removed in Storybook 12; to use them set `features.docgenServer: false`, set `typescript.reactDocgen` (default `'react-docgen'`), and install the packages for that mode: `react-docgen`, or `@storybook/react-docgen-typescript-plugin@1.0.6--canary.9.0c3f3b7.0` (this exact version; its `latest` tag is older) and `react-docgen-typescript`. A missing package stops Storybook with the install command; `typescript.reactDocgen: false` runs without docgen. TypeScript 7.0 projects cannot use server-side docgen; upgrade to TypeScript 7.1 or newer.
- The docs recommend `@storybook/react-vite` for most React projects (faster, more modern, better testing support). Use this Webpack framework only if you need Webpack features not available in Vite.
- Manual install also requires installing and registering a compiler addon, SWC (recommended) or Babel. (The official page no longer mentions skipping this step for Create React App projects.) See the Webpack builder docs for compiler support.
- Create React App support was removed in Storybook 11: `@storybook/preset-create-react-app` is no longer published and the upgrade stops while it is installed. Use `@storybook/react-vite`.
- For manually initialized apps, ensure `react-dom` is a dependency; otherwise Storybook may hit unforeseen issues.
- Migrating to Vite: follow the migration instructions on the `react-vite` page.
- Source: https://storybook.js.org/docs/get-started/frameworks/react-webpack5 (Storybook v11.1.0, retrieved 2026-12-23)

## Related

- [react-vite](./react-vite.md)
