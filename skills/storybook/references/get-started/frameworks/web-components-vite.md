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
| `codeSnippetFormat` | `'auto' \| 'lit' \| 'html'` (default `'auto'`) | Language of the code snippets generated for stories that render the component from their args. `'lit'` prints a Lit template; `'html'` prints the element as HTML, with a `<script>` for its properties and event listeners; `'auto'` prints Lit when the `package.json` nearest to your Storybook configuration directory lists `lit` in `dependencies`, `devDependencies` or `peerDependencies`, and HTML otherwise. |
| `builder` | `Record<string, any>` | Options for the framework's builder (Vite builder docs). |

## Notes

- Requirements: Vite ≥ 5.
- Detection: the installer detects Web Components projects through dependencies such as Lit. For vanilla Web Components pass `--type web_components` (or `--type html` for the plain HTML framework).
- Component documentation (Storybook 11): server-side docgen (`features.docgenServer`, on by default) reads custom elements from source with `@wc-toolkit/cem-generator`, or from your own Custom Elements Manifest set with `framework.options.customElementsManifest` (`string | string[]`, relative to the config directory; defaults to the `customElements` field in `package.json`). The runtime `setCustomElementsManifest()` call is deprecated and will be removed in Storybook 12. With server docgen off and no manifest, control generation is disabled. If you generate the manifest with `@custom-elements-manifest/analyzer`, enable the plugin for your library (such as `--litelement` for Lit).
- Writing stories: set `component` to the element's tag name and import the module that defines it. Arg keys: attribute name, property name, `<name>-event` (a function arg adds a listener), `<name>-method` (docs table only), `<name>-slot` / `default-slot`, `<name>-part`, `<name>-state`, and `--<name>` for CSS custom properties. Stories without `render` no longer log events by themselves: pass `fn()` as the `<name>-event` arg. Add a `render` function returning a Lit `html` template to write markup yourself. Remove `@wc-toolkit/storybook-helpers`; Storybook now does the same work.
- Code snippets: autodocs and the Code panel show a snippet generated from the story. When the project depends on `lit` it is a Lit template by default, otherwise plain HTML; choose with `codeSnippetFormat`. An HTML snippet sets properties and adds event listeners in a `<script>` after the element; that script runs once the element is in the page, so an element that reads a property in `connectedCallback` sees its default value there. A story whose `render` function Storybook can read still shows its Lit template. When a value cannot be read from the story file (such as a variable declared in it), Storybook prints the code as written and shows a warning. An HTML snippet leaves out such code in a slot or in an attribute that no property backs, and code its classic `<script>` cannot run as written (such as TypeScript syntax or `import.meta`). Override with `parameters.docs.source.code`, hide with `null`.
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
- Source: https://storybook.js.org/docs/get-started/frameworks/web-components-vite (Storybook v11.1.0, retrieved 2026-12-23)

## Related

- [preact-vite](./preact-vite.md)
