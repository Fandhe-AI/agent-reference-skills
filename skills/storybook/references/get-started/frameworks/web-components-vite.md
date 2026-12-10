# Storybook for Web components with Vite

`@storybook/web-components-vite` is the Storybook framework for applications using Web components built with Vite.

## Signature / Usage

```bash
npm install --save-dev @storybook/web-components-vite
```

```ts
// .storybook/main.ts
import type { StorybookConfig } from '@storybook/web-components-vite';

const config: StorybookConfig = {
  // ...
  framework: '@storybook/web-components-vite', // 👈 Add this
};

export default config;
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `builder` | `Record<string, any>` | Options for the framework's builder (Vite builder docs). |

## Notes

- Requirements: Vite ≥ 5.
- Detection: the installer detects Web Components projects through dependencies such as Lit. For vanilla Web Components pass `--type web_components` (or `--type html` for the plain HTML framework).
- Component documentation (Storybook 11): server-side docgen (`features.docgenServer`, on by default) reads custom elements from source with `@wc-toolkit/cem-generator`, or from your own Custom Elements Manifest set with `framework.options.customElementsManifest` (`string | string[]`, relative to the config directory; defaults to the `customElements` field in `package.json`). The runtime `setCustomElementsManifest()` call is deprecated and will be removed in Storybook 12. With server docgen off and no manifest, control generation is disabled. If you generate the manifest with `@custom-elements-manifest/analyzer`, enable the plugin for your library (such as `--litelement` for Lit).
- Writing stories: set `component` to the element's tag name and import the module that defines it. Arg keys: attribute name, property name, `<name>-event` (a function arg adds a listener), `<name>-method` (docs table only), `<name>-slot` / `default-slot`, `<name>-part`, `<name>-state`, and `--<name>` for CSS custom properties. Stories without `render` no longer log events by themselves: pass `fn()` as the `<name>-event` arg. Add a `render` function returning a Lit `html` template to write markup yourself. Remove `@wc-toolkit/storybook-helpers`; Storybook now does the same work.
- Code snippets: autodocs and the Code panel show generated HTML (a `<style>` block when needed, a `<script>` for event listeners); where it cannot (Lit directives, properties without attributes) a warning appears. Override with `parameters.docs.source.code`, hide with `null`.
- Stencil with static builds: if you register Stencil components with `defineCustomElements()` from the generated loader, enable import injection so Vite includes the lazy-loaded entry files. For Stencil 4.26+:

```ts
// stencil.config.ts
import type { Config } from '@stencil/core';

export const config: Config = {
  extras: {
    enableImportInjection: true,
  },
};
```

  For older Stencil versions use `experimentalImportInjection: true` instead.
- Source: https://storybook.js.org/docs/get-started/frameworks/web-components-vite (Storybook v11.0.3 docs)

## Related

- [preact-vite](./preact-vite.md)
