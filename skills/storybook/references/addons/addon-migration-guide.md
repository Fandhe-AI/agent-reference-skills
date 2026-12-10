# Addon migration guide for Storybook 11.0

Migrating addons from Storybook 10.x to 11.0: dependency updates, minimum versions, CSF 4 support, and addon API changes (tab UI type removed, layout configuration, theming imports). The earlier 9.x to 10.0 guide is retained under Notes.

## Signature / Usage

Dependency updates (peer dependencies must point to `^11.0.0`; development dependencies can be `^11.0.0` or `next`):

```jsonc
{
  "devDependencies": {
    "@storybook/addon-docs": "next",
    "@storybook/react-vite": "next",
    "storybook": "next",
  },
  "peerDependencies": {
    "storybook": "^11.0.0",
  },
}
```

Supporting earlier versions as well (a new addon major alongside each Storybook major is still recommended):

```jsonc
{
  "name": "your-storybook-addon",
  "peerDependencies": {
    "storybook": "^10.0.0 || ^11.0.0",
  },
  "devDependencies": {
    "storybook": ">=11.0.0-0 <12.0.0-0", // For local development
  },
}
```

CSF 4 support (`src/index.ts`; the default CSF format in Storybook 11 — export a `definePreviewAddon` callback that users call in `preview.ts`):

```diff
- // make it work with --isolatedModules
- export default {};
+ import { definePreviewAddon } from "storybook/internal/csf";
+ import addonAnnotations from "./preview";
+
+ export default () => definePreviewAddon(addonAnnotations);
```

Tell users to register it in `.storybook/preview.ts`:

```ts
// Replace your-framework with the framework you are using (e.g., react-vite, nextjs-vite)
import { definePreview } from '@storybook/your-framework';

import myAddon from 'my-addon';

export default definePreview({
  // ...rest of preview
  addons: [myAddon()], // 👈 register the addon here
});
```

`type: types.TAB` is removed; register the same UI as a panel:

```diff
 import { addons, types } from 'storybook/manager-api';

 addons.register('my-addon', () => {
   addons.add('my-addon/panel', {
-    type: types.TAB,
-    title: 'My Addon',
-    render: () => <div>Hello World</div>,
+    type: types.PANEL,
+    title: 'My Addon',
+    render: ({ active }) => (active ? <div>Hello World</div> : null),
   });
 });
```

Theming imports (Emotion and theme-data helpers moved):

```diff
-import { styled, css, jsx, useTheme, ThemeProvider, color } from 'storybook/theming';
+import { styled, css, jsx, useTheme, ThemeProvider, color } from 'storybook/theming/emotion';
```

`@storybook/global` is deprecated (use `globalThis`):

```diff
- import { global } from '@storybook/global';
-
- const { document } = global;
+ const { document } = globalThis;
```

`useThemeParameters` is removed:

```diff
- const { themeOverride } = useThemeParameters(context);
+ const { themeOverride } = context.parameters.themes ?? {};
```

## Options / Props

| Change | Detail |
|--------|--------|
| Node.js | Storybook 11 targets Node.js 22.12 or higher; update `@types/node` to `^22.12.0` and CI matrix (for example `[22.12, 24.22]`) |
| TypeScript | Minimum 5.9; remove deprecated `baseUrl` from `tsconfig.json` |
| Preact | Supported peer range `^10.9.0 \|\| >=11.0.0-0` (`preact/compat/client` roots with `unmount()`, `useSyncExternalStore`); official framework `@storybook/preact-vite` |
| Manager layout | Move deprecated top-level `addons.setConfig` layout options into `layout`, and `enableShortcuts` into `ui`; old top-level values are no longer applied |
| Tab UI type | `types.TAB` removed; `match` no longer receives `tabId` (use `viewMode`); `parameters.previewTabs`, `layout.showTabs` and the `tabs` URL parameter no longer apply. A short-lived action: register a `TOOL` that opens a `Modal` |
| `@storybook/react-dom-shim` | No v11 release; upgrade all Storybook dependencies together and do not add a replacement. No public replacement for `renderElement` / `unmountElement`; search the workspace for imports, preset entries, aliases, and wrappers |
| Story index | Unattached MDX pages can be top-level entries without a `component` wrapper (affects addons parsing the index, e.g. `useStorybookState().index`); `StoriesHash` type removed (use `IndexHash`) |
| Removed components | Deprecated `storybook/internal/components` components (deprecated since 10.1) are removed |
| Icons | Import `@storybook/icons` icons by name; the default barrel export will be removed |
| Theming | `storybook/theming` keeps `create`, `themes`, `ThemeVars`, `ThemeVarsPartial` (lightweight in Node); `styled`, `css`, `jsx`, `useTheme`, `ThemeProvider`, `color`, `typography`, `background`, `convert`, `ensure` come from `storybook/theming/emotion` (already-published addons keep working at runtime) |
| `@storybook/global` | Deprecated; Storybook 12 stops installing it. Use `globalThis`; if you keep importing it, list it in `dependencies` (a deprecation warning is logged in users' browser console for preview code) |
| `useThemeParameters` | Removed; read `context.parameters.themes` |
| Internal APIs | WebSocket heartbeat controls removed, Vitest workspace configuration helper removed (Vitest 4+ required), toolset telemetry returned with the outcome (see `MIGRATION.md`) |

## Notes

- Optional: port the addon's local Storybook to CSF 4 (`definePreview({ addons: [addonDocs(), yourOwnAddon()], ... })`, `preview.meta()` / `meta.story()`), and adopt NPM Trusted Publishing (Node 24, `id-token: write`, no NPM token in the release workflow).
- Pin GitHub Actions to commit SHAs when updating the CI Node matrix (the official guide shows `actions/checkout`, `pnpm/action-setup`, `actions/setup-node` SHAs).
- Full list of changes: `MIGRATION.md`, "From version 10.x to 11.0.0". Migration example: the Addon Kit migration PR (`storybookjs/addon-kit` pull 94, to be merged). Support: GitHub discussions (migrations category) or the `#addons` Discord channel.
- Release a new major version of your addon to support Storybook 11; use the `next` tag for experimental testing.
- Source: https://storybook.js.org/docs/addons/addon-migration-guide (Storybook v11.0.3; the retained 10.0 section is from v10.6.2).

### Addon migration guide for Storybook 10.0 (retained from v10.6.2)

Not part of the Storybook 11 docs page; kept for addons still moving from 9.x to 10.

#### Signature / Usage

Dependency updates (peer dependencies must point to `^10.0.0`):

```jsonc
{
  "devDependencies": {
    "@storybook/addon-docs": "next",
    "@storybook/react-vite": "next",
    "storybook": "next",
  },
  "peerDependencies": {
    "storybook": "^10.0.0",
  },
}
```

Supporting earlier versions as well:

```jsonc
{
  "name": "your-storybook-addon",
  "peerDependencies": {
    "storybook": "^9.0.0 || ^10.0.0",
  },
  "devDependencies": {
    "storybook": ">=10.0.0-0 <11.0.0-0", // For local development
  },
}
```

Update `package.json` `exports` to drop CJS:

```diff
  "exports": {
    ".": {
      "types": "./dist/index.d.ts",
-      "import": "./dist/index.js",
-      "require": "./dist/index.cjs"
+      "default": "./dist/index.js"
    },
    "./preview": {
-      "types": "./dist/index.d.ts",
-      "import": "./dist/preview.js",
-      "require": "./dist/preview.cjs"
+      "types": "./dist/preview.d.ts",
+      "default": "./dist/preview.js"
    },
-    "./preset": "./dist/preset.cjs",
+    "./preset": "./dist/preset.js",
    "./manager": "./dist/manager.js",
    "./package.json": "./package.json"
  },
```

Top-level `preset.js` becomes ESM:

```diff
-module.exports = require('./dist/preset.cjs');
+export * from './dist/preset.js';
```

Local addon loading (`.storybook/local-preset.ts`, replacing `.storybook/local-preset.cjs`):

```ts
import { fileURLToPath } from 'node:url';

export function previewAnnotations(entry = []) {
  return [...entry, fileURLToPath(import.meta.resolve('../dist/preview.js'))];
}

export function managerEntries(entry = []) {
  return [...entry, fileURLToPath(import.meta.resolve('../dist/manager.js'))];
}

export * from '../dist/preset.js';
```

```diff
- addons: ["@storybook/addon-docs", "./local-preset.cjs"],
+ addons: ["@storybook/addon-docs", import.meta.resolve("./local-preset.ts")],
```

CSF Factories support (`src/index.ts`):

```diff
- // make it work with --isolatedModules
- export default {};
+ import { definePreviewAddon } from "storybook/internal/csf";
+ import addonAnnotations from "./preview";
+
+ export default () => definePreviewAddon(addonAnnotations);
```

#### Options / Props

| Change | Detail |
|--------|--------|
| Node target | Moves from Node 20.0 to `node20.19` |
| CJS builds | No longer needed; ESM-only (`format: ["esm"]`, `splitting: true`) |
| `globalManagerPackages` / `globalPreviewPackages` | No longer passed; `external: ["react", "react-dom", "@storybook/icons"]` instead |
| `bundler` config in `package.json` | No longer needs manual typing; prefer `previewEntries` and `managerEntries` over `exportEntries` |
| `tsconfig.json` | `moduleResolution: "bundler"`, `module: "preserve"`, `target: "esnext"`, `lib: ["esnext", "dom", "dom.iterable"]`, `rootDir: "."`, `include: ["src/**/*", "tsup.config.ts"]` |
| Keyword | Default addon keyword changes from `storybook-addons` to `storybook-addon` |

#### Notes

- Remove `@storybook/addon-essentials`, `@storybook/addon-interactions`, `@storybook/addon-links`, and `@storybook/blocks` from dependencies; they have been empty since Storybook 9 and are no longer published.
- Many `tsup.config.ts` changes are needed; copying the reference file from the `addon-kit` repository is easier.
- `exportEntries` removal: `src/index.ts` moves into `previewEntries` so exports are bundled for browsers and usable with CSF 4 (CSF Next). For manager exports (e.g. a sidebar `renderLabel`), create `src/manager-helpers.ts`, add it to `managerEntries`, and add a `"./manager-helpers": "./dist/manager-helpers.js"` export.
- CSF Factories (CSF 4) becomes the default way to write stories in Storybook 11; addons must export annotations to be compatible.
- Recommended cleanup script: `"prebuild": "node -e \"fs.rmSync('./dist', { recursive: true, force: true })\""`.
- Release a new major version of your addon alongside Storybook 10; use the `next` tag for experimental testing.
- For migrations from earlier versions, see the Storybook 9.0 addon migration guide; the full list of changes is in `MIGRATION.md` (from version 9.x to 10.0.0).
- Source: https://storybook.js.org/docs/addons/addon-migration-guide (Storybook v10.6.2).

## Related

- [Write an addon](./writing-addons.md)
- [Write a preset addon](./writing-presets.md)
- [Add to the integration catalog](./integration-catalog.md)
