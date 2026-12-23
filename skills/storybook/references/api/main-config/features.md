# features

Enables or disables Storybook's built-in capabilities and experimental functionalities.

## Signature / Usage

```typescript
{
  actions?: boolean;
  angularFilterNonInputControls?: boolean; // Angular only
  babelRemoveBugfixes?: boolean; // webpack only
  backgrounds?: boolean;
  componentsManifest?: boolean; // React / Angular / Vue / Svelte / Web Components / Solid
  controls?: boolean;
  developmentModeForBuild?: boolean;
  experimentalCodeExamples?: boolean; // React only
  docgenServer?: boolean; // React / Angular / Vue / Svelte / Web Components / Solid
  experimentalLiveServerSnippets?: boolean; // same renderers as docgenServer
  experimentalTestSyntax?: boolean; // React only
  highlight?: boolean;
  interactions?: boolean;
  measure?: boolean;
  outline?: boolean;
  sidebarOnboardingChecklist?: boolean;
  menuOnboardingChecklist?: boolean;
  toolbars?: boolean;
  viewport?: boolean;
}
```

```typescript
// .storybook/main.ts
import type { StorybookConfig } from '@storybook/your-framework';

const config: StorybookConfig = {
  framework: '@storybook/your-framework',
  stories: ['../src/**/*.stories.@(js|jsx|ts|tsx)'],
  features: {
    experimentalCodeExamples: true,
    experimentalTestSyntax: true,
    componentsManifest: false,
  },
};

export default config;
```

## Options

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `actions` | `boolean` | `true` | Enables the Actions addon |
| `backgrounds` | `boolean` | `true` | Enables the Backgrounds feature |
| `controls` | `boolean` | `true` | Enables the Controls addon |
| `highlight` | `boolean` | `true` | Enables element highlight inspection |
| `interactions` | `boolean` | `true` | Enables interaction test debugging tools |
| `measure` | `boolean` | `true` | Enables the Measure tool |
| `outline` | `boolean` | `true` | Enables visual element outline |
| `viewport` | `boolean` | `true` | Enables the Viewport addon |
| `componentsManifest` | `boolean` | `true` for React, Angular Vite, Vue 3 Vite, Svelte, Web Components Vite, and `storybook-solidjs-vite`; `false` otherwise | Generates manifests, used by the MCP server (React / Angular / Vue / Svelte / Web Components / Solid; see ../../ai/manifests.md) |
| `sidebarOnboardingChecklist` | `boolean` | `true` | Shows the onboarding checklist in sidebar |
| `menuOnboardingChecklist` | `boolean` | `true` | Enables a link to the onboarding guide in the menu |
| `angularFilterNonInputControls` | `boolean` | — | (Angular only) Filters non-input controls. Deprecated on `@storybook/angular-vite` in favor of the `propsTable` framework option (`true` maps to `propsTable: 'inputs'`, `false` to `'all'`); `@storybook/angular` still reads it |
| `babelRemoveBugfixes` | `boolean` | — | (Webpack builder only) Disables the `bugfixes` option in `@babel/preset-env`, removed in Babel 8. Set `true` with Babel 8 if Storybook fails to detect your Babel version |
| `docgenServer` | `boolean` | `true` for React and Vue 3 when the `typescript` package is installed, for Svelte with TypeScript 5.9 or 6, for `@storybook/angular-vite`, `@storybook/web-components-vite`, and community frameworks that support it; `false` for other frameworks | Server-side docgen via the TypeScript Language Service (React / Angular / Vue / Svelte / Web Components / Solid). Renamed from `experimentalDocgenServer`; set `false` to use the deprecated builder-based docgen |
| `experimentalLiveServerSnippets` | `boolean` | `true` | (Experimental) Story snippets follow the Controls table (Code panel, Canvas **Show code**, MDX `<Source>`). Needs `docgenServer`; set `false` to keep snippets static |
| `developmentModeForBuild` | `boolean` | — | Sets `NODE_ENV` to development in built Storybooks |
| `experimentalCodeExamples` | `boolean` | — | (Experimental; React only) Faster, more accurate code generation for autodocs. Superseded by `docgenServer` |
| `experimentalTestSyntax` | `boolean` | — | (Experimental; React only) Enables the CSF 4 `.test` method syntax |

## Notes

- Most features default to `true`; set to `false` only when needed
- Experimental features may change or be removed in future releases
- Removed in Storybook 11 (per the Storybook 11 migration guide): `changeDetection` and `experimentalReview` (change detection and agentic review are always on in `storybook dev`; the `remove-change-detection-flag` and `remove-experimental-review` automigrations delete the flags), `argTypeTargetsV7` and `disallowImplicitActionsInRenderV8` (`remove-legacy-feature-flags`), and `legacyDecoratorFileOrder` (delete it manually, then check that preview decorators still work)
- `experimentalDocgenServer` is renamed to `docgenServer` (the `docgen-server` automigration renames it). Server-side docgen is on by default in Storybook 11 and replaces React's `typescript.reactDocgen` and the `framework.options.docgen` option of Vue and Svelte. There is no translation for `reactDocgenTypescriptOptions` (including `propFilter`); a custom Vue docgen `tsconfig` carries over as `typescript.docgenTsconfig`. Set `docgenServer: false` if the project depends on the former. Builder docgen is deprecated and will be removed in Storybook 12
- React falls back to builder docgen only when `react-docgen` is installed if the `typescript` package is missing (otherwise Controls and the Docs args table show no props); Vue 3 falls back to builder docgen. On `@storybook/angular-vite`, `framework.options.compodoc: false` only stops Compodoc on the legacy path; it does not turn off `docgenServer`
- `componentsManifest` per renderer: React manifests use a ref-based format with per-component JSON snapshots under the default `docgenServer`; Angular manifests come from `@storybook/angular-vite` only (the Webpack-based `@storybook/angular` generates none); Vue manifests come from `@storybook/vue3-vite` and `@storybook-vue/nuxt` (11 or later) and need `docgenServer`; Svelte from `@storybook/svelte-vite` / `@storybook/sveltekit` (needs `docgenServer`, on with TypeScript 5.9 or 6); Web Components from `@storybook/web-components-vite` (needs `docgenServer`); Solid from `storybook-solidjs-vite`, which enables it from its preset (disable with `framework.options.docgen: false` or `features.componentsManifest: false`)
- `experimentalLiveServerSnippets`: if a snippet cannot follow a changed arg, Storybook shows the static snippet with a warning. Manifests and the MCP server always read the static snippet
- `experimentalCodeExamples` reads source files directly; dynamic control updates are not reflected. Prefer `docgenServer`, which supersedes it (with it enabled, `experimentalCodeExamples` is not needed)
- Flags are renderer-specific: `experimentalCodeExamples` and `experimentalTestSyntax` apply to React only; `angularFilterNonInputControls` to Angular only
- `angularFilterNonInputControls` is deprecated on `@storybook/angular-vite` in favor of the `propsTable` framework option; setting both leaves `propsTable` in charge. `@storybook/angular` (webpack) still reads it and is unaffected
- Source inconsistency: the official features page still says Svelte needs TypeScript 5.9 or 6 for the `docgenServer` default, while the TypeScript configuration page and `MIGRATION.md` (Storybook 11.1.0, https://github.com/storybookjs/storybook/blob/v11.1.0/MIGRATION.md) say Svelte projects can use TypeScript 7.1 (see [TypeScript](../../configure/typescript.md)).
- Source: https://storybook.js.org/docs/api/main-config/main-config-features and https://storybook.js.org/docs/releases/migration-guide (Storybook v11.1.0, retrieved 2026-12-23)

## Related

- [addons.md](./addons.md)
- [docs.md](./docs.md)
- [typescript.md](./typescript.md)
