# Storybook for Next.js (Webpack)

`@storybook/nextjs` is the Webpack 5 based Storybook framework for Next.js applications.

## Signature / Usage

```bash
npm install --save-dev @storybook/nextjs
```

```ts
// .storybook/main.ts
import type { StorybookConfig } from '@storybook/nextjs';

const config: StorybookConfig = {
  // ...
  framework: '@storybook/nextjs',
};

export default config;
```

Jest portable stories alias helper:

```ts
import { getPackageAliases } from '@storybook/nextjs/export-mocks';

const config: Config = {
  testEnvironment: 'jsdom',
  moduleNameMapper: {
    ...getPackageAliases(), // 👈 Add the utility as mapped module names
  },
};
```

## Options / Props

Framework options (`framework.options`):

| Name | Type | Description |
|------|------|-------------|
| `builder` | `Record<string, any>` | Options for the framework's builder (Webpack builder docs). |
| `nextConfigPath` | `string` | Absolute path to `next.config.js` when it is not in the project root. |

Parameters (`nextjs` namespace):

| Name | Type | Description |
|------|------|-------------|
| `image` | `object` | Props passed to every instance of `next/image`. |
| `appDirectory` | `boolean` (default `false`) | Set `true` for stories whose components use `next/navigation`. |
| `navigation` | `{ asPath?: string; pathname?: string; query?: Record<string, string>; segments?: (string \| [string, string])[] }` | Router object for the `next/navigation` context. `segments` defaults to `[]`. |
| `router` | `{ asPath?: string; pathname?: string; query?: Record<string, string> }` | Router object for the `next/router` context. |

Exported modules: `@storybook/nextjs/export-mocks` (`getPackageAliases({ useESM? })`), `@storybook/nextjs/cache.mock`, `@storybook/nextjs/headers.mock`, `@storybook/nextjs/navigation.mock`, `@storybook/nextjs/router.mock`.

## Notes

- Deprecated: `@storybook/nextjs` will be removed in Storybook 12. Migrate to `@storybook/nextjs-vite` (`storybook upgrade` offers the automigration, or `npx storybook automigrate nextjs-to-nextjs-vite`).
- Requirements: Next.js ≥ 15, Webpack ≥ 5.101. In Storybook 11, importing a Node.js built-in (`path`, `url`) from a story or component makes `storybook build` fail with `Module not found`: remove the import or add a polyfill in `webpackFinal`.
- Component documentation (Storybook 11): server-side docgen is the default (`react-component-meta`; no docgen configuration or extra packages needed). Builder-side `react-docgen` and `react-docgen-typescript` are deprecated and will be removed in Storybook 12; to use them set `features.docgenServer: false`, set `typescript.reactDocgen` (default `'react-docgen'`), and install the packages for that mode: `react-docgen`, or `@storybook/react-docgen-typescript-plugin@1.0.6--canary.9.0c3f3b7.0` (this exact version; its `latest` tag is older) and `react-docgen-typescript`. A missing package stops Storybook with the install command; `typescript.reactDocgen: false` runs without docgen. TypeScript 7.0 projects cannot use server-side docgen; upgrade to TypeScript 7.1 or newer.
- The docs recommend `@storybook/nextjs-vite` for most projects. Use this framework only for incompatible custom Webpack/Babel configuration or Webpack-only features. The `create` command prompts you to choose between the two.
- For local fonts (`next/font/local`) you must map the fonts directory via `staticDirs` (`from` relative to `.storybook`, `to` relative to Storybook's execution context). `next/font/google` works out of the box. `fallback` / `adjustFontFallback` are unsupported; `preload` is ignored; `display` is respected (defaulting to `swap`) and `optional` is loaded as `block`.
- Custom Webpack modifications go in `webpackFinal` in `.storybook/main.js|mjs|ts` (docs show SVGR as an example).
- Router and navigation are stubbed; interactions log to the Actions panel. Use `next/router` in `pages` only and `next/navigation` in `app` only.
- RSC support is experimental via `features: { experimentalRSC: true }`.
- Yarn v2/v3 users may hit `Can't resolve 'css-loader'` / `'style-loader'`; install those packages directly.
- Manual install: install the framework, change `framework` in `.storybook/main.js|mjs|ts`, and remove Next.js integration plugins that are no longer necessary.
- Pages fetching data in server components can break the Webpack build; extract the pure component, or polyfill in `webpackFinal`.
- Migrating to Vite: see the `nextjs-vite` page (`npx storybook automigrate nextjs-to-nextjs-vite`).
- Source: https://storybook.js.org/docs/get-started/frameworks/nextjs (Storybook v11.1.0, retrieved 2026-12-23)

## Related

- [nextjs-vite](./nextjs-vite.md)
