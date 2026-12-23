# Manifests (components / docs manifest)

Manifests are JSON objects describing your Storybook's contents in a form AI agents can use. They are generated automatically from CSF and MDX files. There are two types: components and docs.

## Signature / Usage

Turn the components manifest on (or off) in `.storybook/main.ts` (most frameworks that generate one turn it on by default; see the Framework support note under Notes):

```ts
import type { StorybookConfig } from '@storybook/your-framework';

const config: StorybookConfig = {
  framework: '@storybook/your-framework',
  stories: ['../src/**/*.mdx', '../src/**/*.stories.@(js|jsx|mjs|ts|tsx)'],
  features: {
    componentsManifest: true,
  },
};

export default config;
```

Raw JSON endpoints (dev server or built Storybook):

- `http://localhost:6006/manifests/components.json`
- `http://localhost:6006/manifests/docs.json`
- Debugger: `http://localhost:6006/manifests/components.html`

Exclude a story, a component, or an MDX docs page by removing the `manifest` tag:

```ts
export const ForInstructionOnly = {
  tags: ['!manifest'], // exclude this story from the manifests
};
```

```mdx
import { Meta } from '@storybook/addon-docs/blocks';

<Meta title="Doc for Humans Only" tags={['!manifest']} />
```

## Notes

- The manifest schema is not a public API and may change (v11 wording; v10 called it a preview feature).
- Framework support: the docs manifest is generated for every framework. The components manifest is generated only by these frameworks:

  | Framework | Components manifest |
  | --- | --- |
  | Every React framework (`react-vite`, `react-webpack5`, `nextjs`, `nextjs-vite`, `tanstack-react`, `react-native-web-vite`) | On by default |
  | `@storybook/angular-vite` | On by default |
  | `@storybook/vue3-vite`, `@storybook-vue/nuxt` (11 or later) | On by default |
  | `@storybook/svelte-vite`, `@storybook/sveltekit` | On by default |
  | `@storybook/web-components-vite` | Enable `componentsManifest` |
  | `storybook-solidjs-vite` | On by default |
  | `@storybook/angular` (Webpack) | Not supported |
  | Every other framework | Not supported |

- For Angular, Vue, Svelte, Web Components, and SolidJS the components manifest needs `docgenServer`, which Storybook turns on by default for these frameworks when the project has TypeScript installed; if you turn it off, they generate no components manifest. React generates one either way. Vue setups other than `@storybook/vue3-vite` and `@storybook-vue/nuxt` (11 or later) generate none.
- The skills can read the components manifest even when `componentsManifest` is off. The MCP server and published Storybooks need it on; installing `@storybook/addon-mcp` turns it on.
- Components manifest: from static analysis of CSF files plus prop type extraction.
  - Prop extraction runs server-side by default (React Component Meta for React; `vue-component-meta` for Vue; `svelte2tsx` plus the TypeScript compiler for Svelte, which needs TypeScript installed; `solid-component-meta` for SolidJS). Manifests use a ref-based format with per-component JSON snapshots when combined with `componentsManifest`.
  - If you turn `docgenServer` off, React uses the builder-based parser selected by the `reactDocgen` option (`react-docgen` by default); install that parser yourself, Storybook does not install it.
  - Angular (`@storybook/angular-vite`): the API is read from your TypeScript sources and delivered as a Markdown API description (inputs and outputs listed separately with types, defaults, JSDoc). The Webpack-based `@storybook/angular` generates no components manifest.
  - Web Components (`@storybook/web-components-vite`): elements are read from your Custom Elements Manifest if the project has one, otherwise from source with the TypeScript compiler, including Lit elements; requires `componentsManifest` (set it yourself; see the Framework support table) and `docgenServer`.
  - SolidJS (`storybook-solidjs-vite`): requires `componentsManifest` (enabled by the preset); prop types come from `solid-component-meta` on the default `docgenServer`, aligned with Storybook's `react-component-meta` format. Without the docgen server, no components manifest.
- JSDoc comments on components and props enrich the manifest. In a Vue `<script setup>` SFC, attach the component docblock to a `defineOptions()` call; a docblock on its own at the top of the block is not picked up.
- If a story file declares `subcomponents`, the manifest includes a `subcomponents` object for that component.
- With `docgenServer` enabled, the dev server returns 404 for both JSON routes (manifest assembled on demand); read it from a built Storybook or use the debugger. In v11 this affects every React framework, `@storybook/angular-vite`, `@storybook/vue3-vite`, `@storybook-vue/nuxt` (11 or later), and `storybook-solidjs-vite` by default.
  - Source inconsistency: the official sentence above lists only React, Angular, Vue, and SolidJS, while the same page (and the `docgenServer` option page) say `docgenServer` is also on by default for Svelte and Web Components when TypeScript is installed. The sentence is kept verbatim; per the `docgenServer` default, the 404 behavior should be expected for those frameworks too (not verified against a running Svelte / Web Components dev server).
- The debugger shows both manifests plus errors/warnings (filterable). It reads prop tables from React docgen data only, so Angular and Vue components are listed without prop types (the MCP tool `docs-show` still returns their inputs/outputs or API).
- By default all stories and independent docs pages carry the `manifest` tag; curate by removing it.
- Docs manifest entries include `id`, `name`, `path`, `title`, and `content` (raw MDX source).
- Migration (v10 → v11): the v10 option `experimentalDocgenServer` appears as `docgenServer` in the v11 docs (no rename note is given) and is on by default for supported frameworks (v10: opt-in for React, always on for Angular and Vue). v10 used `reactDocgen` (`react-docgen` by default; `react-docgen-typescript` recommended) for React prop types; in v11 that applies only when `docgenServer` is off. The v10 "Framework support" table lived in the MCP overview page; v11 puts it on this page and adds Svelte, Web Components, and SolidJS. The page moved from `ai/manifests` to `ai/reference/manifests`.
- Source: https://storybook.js.org/docs/ai/reference/manifests (Storybook v11.1.0, retrieved 2026-12-23).

## Related

- [Connect your agent](./connect.md)
- [Component docs skill](./skill-component-docs.md)
- [MCP server](./mcp-server.md)
- [Best practices](./best-practices.md)
