# Storybook for React Native Web

`@storybook/react-native-web-vite` is the Storybook framework for developing and testing React Native components in the browser, using Vite and react-native-web.

## Signature / Usage

```bash
npm install --save-dev @storybook/react-native-web-vite vite
```

```ts
// .storybook/main.ts
import { defineMain } from '@storybook/react-native-web-vite/node';

export default defineMain({
  framework: {
    name: '@storybook/react-native-web-vite',
    options: {
      // Add libraries that are not transpiled for web by default
      modulesToTranspile: ['my-library'],
      // Apply Babel plugins/presets (e.g. reanimated) or JSX options (e.g. nativewind)
      pluginReactOptions: {
        jsxRuntime: 'automatic', // 'automatic' | 'classic'
        jsxImportSource: 'react',
        babel: {
          plugins: [],
          presets: [],
        },
      },
    },
  },
});
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `modulesToTranspile` | `string[]` | Packages that are not transpiled for the web by default (`react-native`, `@react-native`, `expo`, and `@expo` are included automatically). |
| `pluginReactOptions` | `Record<string, any>` | Options forwarded to `vite-plugin-rnw` / React JSX and Babel transformation, including `jsxRuntime`, `jsxImportSource`, `babel`, `include`, and `exclude`. |
| `builder` | `Record<string, any>` | Options for the framework's builder (Vite builder docs). |

`pluginReactOptions` fields:

| Field | Type | Default |
|-------|------|---------|
| `jsxRuntime` | `'automatic' \| 'classic'` | `'automatic'` |
| `jsxImportSource` | `string` | `'react'` |
| `babel.plugins` | `Array<string \| [string, any]>` | — |
| `babel.presets` | `Array<string \| [string, any]>` | — |
| `include` | `Array<string \| RegExp>` | — |
| `exclude` | `Array<string \| RegExp>` | — |

### React Native Reanimated configuration

To enable support for the React Native Reanimated library, add the following configuration to the `pluginReactOptions` option:

```ts
// .storybook/main.ts
import { defineMain } from '@storybook/react-native-web-vite/node';

export default defineMain({
  // ... rest of config
  framework: {
    name: '@storybook/react-native-web-vite',
    options: {
      pluginReactOptions: {
        babel: {
          plugins: [
            '@babel/plugin-proposal-export-namespace-from',
            'react-native-reanimated/plugin',
          ],
        },
      },
    },
  },
});
```

### NativeWind configuration

If you're using the NativeWind library for styling, you can enable support with:

```ts
// .storybook/main.ts
import { defineMain } from '@storybook/react-native-web-vite/node';

export default defineMain({
  // ... rest of config
  framework: {
    name: '@storybook/react-native-web-vite',
    options: {
      pluginReactOptions: {
        jsxImportSource: 'nativewind',
      },
    },
  },
});
```

### Transpiling additional packages

```ts
// .storybook/main.ts
import { defineMain } from '@storybook/react-native-web-vite/node';

export default defineMain({
  // ... rest of config
  framework: {
    name: '@storybook/react-native-web-vite',
    options: {
      modulesToTranspile: ['my-library'],
    },
  },
});
```

## Notes

- Requirements: React Native ≥ 0.74.5, React Native Web ≥ 0.19, Vite ≥ 6.3.
- Two options exist for React Native: on-device Native Storybook (high fidelity, limited feature set) and this Web framework (feature-rich: sharing, docs, testing, addons, but limited by `react-native-web` compatibility). Both can be used together by choosing "Both" in the installer; the native side needs additional manual setup.
- Migrating from the `addon-react-native-web` addon: upgrade Storybook, install this framework and its peer dependencies, set `framework` to `@storybook/react-native-web-vite`, remove `@storybook/addon-react-native-web` from `addons`, and remove the addon and `@storybook/react-webpack5` packages. Designed for Storybook 8.5 and above; older versions are unsupported.
- Component documentation (Storybook 11): server-side docgen is the default (`react-component-meta`; no docgen configuration or extra packages needed). Builder-side `react-docgen` and `react-docgen-typescript` are deprecated and will be removed in Storybook 12; to use them set `features.docgenServer: false`, set `typescript.reactDocgen` (default `'react-docgen'`), and install the packages for that mode: `react-docgen`, or `@joshwooding/vite-plugin-react-docgen-typescript@^0.7.0` and `react-docgen-typescript`. A missing package stops Storybook with the install command; `typescript.reactDocgen: false` runs without docgen. TypeScript 7.0 projects cannot use server-side docgen; upgrade to TypeScript 7.1 or newer.
- Source: https://storybook.js.org/docs/get-started/frameworks/react-native-web-vite (Storybook v11.1.0, retrieved 2026-12-23)

## Related

- [react-vite](./react-vite.md)
