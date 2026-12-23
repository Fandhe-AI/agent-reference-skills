# Storybook for Vue with Vite

`@storybook/vue3-vite` is the Storybook framework for Vue 3 applications built with Vite.

## Signature / Usage

```bash
npm install --save-dev @storybook/vue3-vite
```

```ts
// .storybook/main.ts
import type { StorybookConfig } from '@storybook/vue3-vite';

const config: StorybookConfig = {
  framework: {
    name: '@storybook/vue3-vite',
    options: {
      docgen: 'vue-component-meta',
    },
  },
};

export default config;
```

Extending the Vue application (global components, plugins, directives):

```js
// .storybook/preview.ts
import { setup } from '@storybook/vue3-vite';

setup((app) => {
  app.use(MyPlugin);
  app.component('my-component', MyComponent);
  app.mixin({
    // My mixin
  });
});
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `builder` | `Record<string, any>` | Options for the framework's builder (Vite builder docs). |
| `docgen` | `'vue-docgen-api' \| 'vue-component-meta' \| boolean` (default: server-side `vue-component-meta`; builder default `'vue-docgen-api'` when `features.docgenServer` is off) | Builder-based docgen tool used to generate controls. Ignored when `docgenServer` is on. Builder docgen is deprecated and will be removed in Storybook 12. `false` (together with `features.docgenServer: false`) disables docgen entirely. |

## Notes

- Requirements: Vue ≥ 3, Vite ≥ 5.
- Storybook 11: server-side `vue-component-meta` (`features.docgenServer`, on by default) is the default docgen engine. Builder-side `vue-component-meta` and `vue-docgen-api` are deprecated and will be removed in Storybook 12 (Storybook warns when they run). To migrate, remove `features.docgenServer: false` and the `docgen` option. Server-side docgen does not need `docgen.tsconfig` for `tsconfig` references, because it follows them from the closest `tsconfig.json`. If you keep `docgen.tsconfig` with server-side docgen, Storybook reads it, relative to the project root, as [`typescript.docgenTsconfig`](../../api/main-config/typescript.md), which applies that tsconfig to every component. When you set `typescript.docgenTsconfig` yourself, that value wins.
- `vue-component-meta` supports SFC, functional, and composition/options API components from `.vue`, `.ts`, `.tsx`, `.js`, `.jsx` files with default or named exports; extracts prop descriptions/JSDoc tags, emitted event types (`defineEmits`), slot types (including `defineSlots`), and exposed properties/methods (`defineExpose`).
- Vapor mode (Vue 3.6+): install Vue's `vaporInteropPlugin` on the story app with Storybook's `setup` function in `.storybook/preview.ts` (`import { setup } from '@storybook/vue3-vite'; import { vaporInteropPlugin } from 'vue'; setup((app) => { app.use(vaporInteropPlugin); });`) only if the project uses Vapor mode; interop does not cover every edge case yet, and the latest `@vitejs/plugin-vue` is recommended.
- With builder-based docgen and `tsconfig` references (e.g. `tsconfig.app.json`), pass `docgen: { plugin: 'vue-component-meta', tsconfig: 'tsconfig.app.json' }`; otherwise component types/descriptions or import aliases like `@/some/import` may be missing.
- Disabling docgen entirely (both `docgenServer: false` and `docgen: false`) means argTypes are not inferred automatically, so Controls and docs need manually defined `argTypes`.
- Vue 2 is not supported (EOL 2023-12-31); use the latest Storybook 7 for Vue 2 projects.
- Source: https://storybook.js.org/docs/get-started/frameworks/vue3-vite (Storybook v11.1.0, retrieved 2026-12-23)

## Related

- [react-vite](./react-vite.md)
