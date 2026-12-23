# Vite Builder

Bundles Storybook components and stories using Vite, offering faster startup and hot module replacement compared to Webpack.

## Overview

The Vite builder (`@storybook/builder-vite`) is a fast ESM-based bundler ideal for Vite-based applications. It automatically merges your existing `vite.config.js|ts` and supports most frameworks out-of-the-box. Startup and refresh times are significantly faster than Webpack, though the execution environment differs.

## Signature / Usage

### Installation

```bash
npm install @storybook/builder-vite --save-dev
```

### Basic setup in `.storybook/main.ts`

```typescript
import type { StorybookConfig } from '@storybook/your-framework';

const config: StorybookConfig = {
  framework: '@storybook/your-framework',
  stories: ['../src/**/*.mdx', '../stories/**/*.stories.@(js|jsx|mjs|ts|tsx)'],
  core: {
    builder: '@storybook/builder-vite',
  },
};

export default config;
```

### Customizing with `viteFinal`

```typescript
async viteFinal(config) {
  const { mergeConfig } = await import('vite');

  return mergeConfig(config, {
    optimizeDeps: {
      include: ['storybook-dark-mode'],
    },
  });
}
```

### Environment-based configuration

```typescript
async viteFinal(config, { configType }) {
  if (configType === 'DEVELOPMENT') {
    // Development-specific options
  }
  if (configType === 'PRODUCTION') {
    // Production-specific options
  }
  return mergeConfig(config, { /* config */ });
}
```

### Custom Vite config path

```typescript
core: {
  builder: {
    name: '@storybook/builder-vite',
    options: {
      viteConfigPath: '../customVite.config.js',
    },
  },
}
```

### Set configLoader for vite config

Pass the `configLoader` argument to `vite` via builder options. This is equivalent to the `--configLoader` command line argument (added in 10.5.0: "Builder Vite: Support configLoader via builder options - [#34080](https://github.com/storybookjs/storybook/pull/34080)"). See Vite's documentation for valid `configLoader` options.

```typescript
core: {
  builder: {
    name: '@storybook/builder-vite',
    options: {
      configLoader: 'runner',
    },
  },
}
```

### Full bundle mode

Storybook does not support Vite's experimental full bundle mode (`experimental.bundledDev`) yet. If your Vite configuration enables it, turn it off for Storybook in `viteFinal`:

```ts title=".storybook/main.ts"
import type { StorybookConfig } from '@storybook/your-framework';

const config: StorybookConfig = {
  // ...
  viteFinal: (config) => ({
    ...config,
    experimental: { ...config.experimental, bundledDev: false },
  }),
};

export default config;
```

### Legacy `react-docgen-typescript` (React)

If you need the legacy `react-docgen-typescript` Vite plugin, install `@joshwooding/vite-plugin-react-docgen-typescript@^0.7.0` and `react-docgen-typescript` as devDependencies, turn off `features.docgenServer`, and update your Storybook configuration:

```js
// .storybook/main.mjs
// Replace your-framework with the framework you are using (e.g., react-vite, nextjs, nextjs-vite)
import { defineMain } from '@storybook/your-framework/node';

export default defineMain({
  framework: '@storybook/your-framework',
  stories: ['../src/**/*.mdx', '../stories/**/*.stories.@(js|jsx|mjs|ts|tsx)'],
  features: {
    docgenServer: false,
  },
  core: {
    builder: '@storybook/builder-vite',
  },
  typescript: {
    // Enables the `react-docgen-typescript` parser.
    // See https://storybook.js.org/docs/api/main-config/main-config-typescript for more information about this option.
    reactDocgen: 'react-docgen-typescript',
  },
});
```

## Notes

- Storybook does not inherit most of Vite's `build` options from `vite.config.js|ts`; it only carries over `build.target`. To customize the production build with options such as `build.chunkSizeWarningLimit` or `build.commonjsOptions`, set them in the `viteFinal` function in `.storybook/main.js|mjs|ts`.
- Auto ArgType inference is available for React, Vue 3, Angular, Web Components, and Svelte (JSDocs only). React, Vue 3, Angular, and Web Components use server-side docgen (`features.docgenServer`) by default; the legacy `react-docgen-typescript` path above is for React only.
- If interaction tests throw `window is undefined`, add `<script>window.global = window;</script>` to `.storybook/preview-head.html`.
- When migrating from Webpack, start with minimal Vite config — most features work automatically.
- Set `viteConfigPath` to a non-existent file to prevent automatic Vite config loading.
- Source: https://storybook.js.org/docs/builders/vite (Storybook v11.1.0, retrieved 2026-12-23).

## Related

- [Webpack Builder](./webpack.md)
- [Builder API](./builder-api.md)
