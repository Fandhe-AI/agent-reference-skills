# Migration guide for Storybook 11

Guide for upgrading from Storybook 10.x to 11. Storybook 11 is agent-ready for React, Vue, Angular, Web Components, and Svelte: automated setup and upgrade, optimized docgen and code examples, typesafe stories, fast component testing, and agentic UI review. The 10.x minor-version migration notes (10.0 to 10.6) from `MIGRATION.md` are retained under Notes.

## Signature / Usage

```bash
npx storybook@next upgrade
```

Run it at the repository root (official snippet `storybook-upgrade-prerelease`, which uses the `next` tag; pnpm: `pnpm --allow-build=esbuild dlx storybook@next upgrade`, yarn: `yarn dlx storybook@next upgrade`). It finds all Storybook projects, checks that no blocking requirement applies (otherwise prints instructions), upgrades dependencies, and runs automigrations (check, explain, ask approval, apply). To add Storybook 11 to a new project:

```bash
npm create storybook@next
```

Migration steps: (1) check the new requirements, (2) run the upgrade command, (3) make the manual changes that apply, (4) consider optional migrations. Using a version older than 10: first upgrade to Storybook 10 (see the 9.x to 10 guide). The Storybook 11 upgrade does not include the automigrations for Storybook 10 and earlier, so upgrading directly leaves the old configuration unchanged and the project broken.

## Options / Props

### Minimum versions

| Dependency | Minimum version |
|------------|-----------------|
| Node.js | 22.12 |
| TypeScript | 5.9 (React: 5.9, 6.x, or 7.1 and newer; other renderers: 5.9 or 6.x) |
| Vite | 6.3 |
| Webpack | 5.101 |
| Vitest (for `@storybook/addon-vitest`) | 4.0 |
| React | 18 |
| Preact | 10.9.0 |
| Next.js | 15 |
| Angular | 21 |
| SvelteKit | 3 |
| Chromatic CLI (for TurboSnap with Vite) | 18.13.1 |
| Visual Tests addon (`@chromatic-com/storybook`) | 5.5.0 |
| Browsers for the Storybook UI | Chrome 147, Edge 150, Firefox 152, Safari 26.5 |

### Removed support

- Create React App preset: `@storybook/preset-create-react-app` is no longer published and the upgrade stops while it is installed. Use `@storybook/react-vite`.
- Yarn Plug'n'Play: set `nodeLinker: node-modules` in `.yarnrc.yml` and run `yarn install`.
- Test runner: `@storybook/test-runner` is incompatible with Storybook 11. Migrate to `addon-vitest` (Webpack-based frameworks: switch to Vite first).
- Community addons and builders that import `storybook/internal/babel` stop loading until they publish a release for Storybook 11.

If any of these block the project, keep using Storybook 10.x.

### Automigrations (new in Storybook 11)

Run one again later with `npx storybook automigrate <id>`.

| Automigration | What it changes |
|---------------|-----------------|
| `addon-svelte-csf-to-core` | Replaces `@storybook/addon-svelte-csf` with imports from your Svelte framework |
| `argtypes-default-value` | Deletes `argTypes.<name>.defaultValue`, which has not set an arg's value since Storybook 7 |
| `component-subtitle` | Moves `parameters.componentSubtitle` to `parameters.docs.subtitle` |
| `csf-next-mocked-args` | Wraps mock API calls on args in `mocked()` in CSF 4 (aka CSF Next) stories |
| `docgen-server` | Renames `features.experimentalDocgenServer` to `docgenServer` |
| `globaltypes-default-value` | Moves `globalTypes.<name>.defaultValue` to `initialGlobals`, preserving existing initial values |
| `remove-change-detection-flag` | Deletes the removed `features.changeDetection` flag |
| `remove-experimental-review` | Deletes the removed `features.experimentalReview` flag |
| `remove-legacy-feature-flags` | Deletes the removed `features.argTypeTargetsV7` and `features.disallowImplicitActionsInRenderV8` flags |
| `set-config-layout` | Moves top-level `addons.setConfig` options into `layout` and `ui` |
| `skills` | Replaces the `stories` agent skill with `component-docs`, `write-stories`, `test-stories` and `ui-review` |
| `story-sort-to-main` | Moves `parameters.options.storySort` from the preview to `storySorts` in main |
| `tag-filter-api` | Renames the tag options `excludeFromSidebar` and `excludeFromDocsStories`, and `experimental_setFilter(s)` |
| `typescript-dependency` | Adds `typescript@^7.1` (React, Svelte) or `typescript@^6` when your project has no TypeScript |
| `typescript-native-api` | Upgrades a React or Svelte project from TypeScript 7.0 to `typescript@^7.1` |
| `viewport-default-viewport` | Moves `parameters.viewport.defaultViewport` to `initialGlobals` in the preview and `globals` in stories |
| `vitest-setup-file` | Removes `setProjectAnnotations` calls from Vitest setup files |
| `web-components-runtime-manifest` | Replaces `setCustomElementsManifest()` with `framework.options.customElementsManifest` |

An automigration stops when it cannot safely edit a file; it prints manual instructions and lists affected files in `automigrations-summary.md`.

### Manual migrations: configuration

| If you... | Do this |
|-----------|---------|
| Pass `--preview-url` or `--force-build-preview` to `storybook dev` / `storybook build` | Remove them. There is no replacement |
| Embed a `storybook dev` server in an `<iframe>` on a page served from an origin other than `localhost` / `127.0.0.1` | Embed a built Storybook instead, or set `security.insecureRemoteIframeEmbed` in the embedded Storybook |
| Compose a `storybook dev` server from an origin other than `localhost` / `127.0.0.1` | Compose a built Storybook instead, or set both `security.insecureRemoteIframeEmbed` and `security.insecureIframeMessaging` in the composed Storybook |
| Run `storybook ai setup` | Run `storybook skills setup` instead |
| Set `framework.options.legacyRootApi` in `.storybook/main` | Delete it. The upgrade stops until you do |
| Set `features.legacyDecoratorFileOrder` in `.storybook/main` | Delete it, then check that your preview decorators still work |
| Have `globalTypes` defaults the automigration cannot move, or undocumented keys in a toolbar entry | Move the remaining defaults to `initialGlobals` and the undocumented keys out of the entry |
| Import `responsiveViewport` in `.storybook/preview` | Remove the import |
| Set `sidebar.filters` in `.storybook/manager` | Use the `hideFromSidebar` tag option or `setFilter` |

### Manual migrations: stories and tests

| If you... | Do this |
|-----------|---------|
| Set meta args in CSF 4 that are not component props | Declare them with `preview.type<{ args }>()` |
| Read `argTypes` from the story context (render, decorator, play) | Read `args` instead; for component metadata use the framework's reflection API. Reading `argTypes` from the context throws |
| Read `kind` or `story` from a story context, or use the `LinkTo` `kind` / `story` props | Use `title` and `name`; replace removed type aliases such as `PlayFunctionContext` |
| Set annotations on `Story.story` | Move each field onto the story itself (for a function story, `name` becomes `storyName`) |
| Use Flow syntax in story files | Convert those files to TypeScript or JavaScript |
| Pass custom annotations to `setProjectAnnotations` in a Vitest setup file | Move them into `.storybook/preview.js` / `.ts` and delete the call |
| Use `mockChannel` in tests | Use `new Channel({})` from `storybook/internal/channels` |
| Use `ExternalDocs` or `ExternalDocsContainer` | Write MDX docs that Storybook renders |

### Manual migrations: frameworks

- Next.js (Webpack-only): importing a Node.js built-in such as `path` or `url` from a story or component makes `storybook build` fail with `Module not found`. Remove the import or add a browser polyfill in `webpackFinal`.
- Angular (`@storybook/angular-vite`): `BrowserAnimationsModule` / `NoopAnimationsModule` in `moduleMetadata.imports` are no longer converted. Add `provideAnimations()` or `provideNoopAnimations()` to the `providers` of the `applicationConfig` decorator.
- Svelte / SvelteKit: Svelte CSF supports only stories defined with `defineMeta` (Svelte CSF 3) or `preview.meta` (Svelte CSF 4); migrate `<Meta>`, `<Template>`, `let:args`, and the `id` / `autodocs` / `source` props on `<Story>` by hand. A stories file that needs a preprocessor outside `<style>` (for example TypeScript enums) must move that code to a separate module. With SvelteKit 3 replace `$app/stores` with `$app/state`. `parameters.sveltekit_experimental` is removed and a story that sets it fails: set up the SvelteKit mocks in `beforeEach` (import `goto` etc. from `$app/navigation`, set `page` from `$app/state`, use `link`, `setAfterNavigate` and `formAction` from `@storybook/sveltekit/navigation.mock` and `@storybook/sveltekit/forms.mock`).
- Web Components: add the category suffix to `argTypes` keys for events, slots, and CSS parts (for example `my-change-event` instead of `my-change`); custom `render` functions read the same suffixed keys. Stories without `render` no longer log events by themselves: pass `fn()` as the `<name>-event` arg for each event to appear in the Actions panel. Remove `@wc-toolkit/storybook-helpers`; Storybook now does the same work.
- Custom tooling on `storybook/internal/*`: `storybook/internal/babel` is removed, `csf-tools` uses ESTree nodes, and several internal APIs changed or became private (see `MIGRATION.md`, "Changes for tooling that imports Storybook's internal entry points").

### Optional migrations

- CSF 3 to CSF 4 (previously CSF Next): the recommended story format in Storybook 11 for React, Vue, Angular, Web Components, and Svelte. CSF 3 stories still work and can be upgraded one file at a time. Upgrade all CSF 3 stories with `npx storybook automigrate csf-factories` (monorepo and manual steps: "Upgrade to CSF 4" in the official docs, `https://storybook.js.org/docs/writing-stories/csf/upgrade`).
- Builder docgen to server-side docgen: builder docgen (React `react-docgen` / `react-docgen-typescript`, the Vue 3 Vite `docgen` option, the Svelte `docgen` option) is deprecated, runs only with `features.docgenServer: false` (and prints a deprecation warning), and will be removed in Storybook 12. React projects on TypeScript 7.0 also fall back to it when `react-docgen` is installed; upgrade them to TypeScript 7.1 to use server-side docgen instead. React no longer installs the builder docgen packages: with `docgenServer: false`, add `react-docgen` (or, for `typescript.reactDocgen: 'react-docgen-typescript'`, the plugin for your builder and `react-docgen-typescript`) to devDependencies.
- Next.js Webpack to Next.js Vite: `@storybook/nextjs` is deprecated. Migrate to `@storybook/nextjs-vite` or run `npx storybook automigrate nextjs-to-nextjs-vite`. The automigration does not change `webpackFinal`: move custom Webpack configuration to `viteFinal` and add Vite's `?raw` suffix to direct `.md` imports.
- Web Components runtime manifest API: `setCustomElementsManifest()` and `setCustomElements()` are deprecated. Remove the call from `.storybook/preview` and, to keep a self-generated manifest, set its path in `framework.options.customElementsManifest` in main (the `web-components-runtime-manifest` automigration does both).

## Notes

### What changes after you upgrade

These changes need no action but can affect the project.

- Server-side docgen is on by default (`features.docgenServer`) for `@storybook/angular-vite`, `nextjs`, `nextjs-vite`, `react-native-web-vite`, `react-vite`, `react-webpack5`, `svelte-vite`, `sveltekit`, `tanstack-react`, `vue3-vite`, and `web-components-vite`. Storybook reads component props on the server with the TypeScript compiler API to generate manifests, Controls, story snippets, and code panels. It replaces React's `typescript.reactDocgen` and Vue's `framework.options.docgen`. Check Controls, docs pages, and args tables after upgrading: builder options such as `propFilter` have no equivalent (prop types are now read from `node_modules` by default, with heuristics against unnecessary types); React props come from TypeScript types (defaults from destructuring and `defaultProps`, destructuring winning) and `propTypes` are no longer read; Web Components event / slot / part argType keys get a suffix; Svelte `Snippet` and callback props move to the slots and events categories. Keep builder docgen with `features.docgenServer: false`.
- `typescript` is now a required peer dependency of the React, Vue 3, Svelte, and Web Components renderers and frameworks (also for JavaScript projects), because server-side docgen uses it. TypeScript 7.0 lacks an API Storybook can use; TypeScript 7.1 and newer include one, which React uses. React projects need TypeScript 5.9, 6.x, or 7.1 and newer; the other renderers need 5.9 or 6.x. Yarn does not install a missing peer dependency; npm and pnpm install the newest TypeScript 7, which docgen can use only in React projects. If the project has no `typescript`, run `npx storybook@next automigrate typescript-dependency` (adds `typescript@^7.1` for React, `typescript@^6` for the other renderers). If a React project is on TypeScript 7.0, upgrade to `typescript@^7.1` (`storybook upgrade` offers to do that). For the other renderers, to use TypeScript 6 for Storybook and 7 for `tsc`:

```json
{
  "devDependencies": {
    "@typescript/native": "npm:typescript@^7.0.2",
    "typescript": "npm:@typescript/typescript6@^6.0.2"
  }
}
```

- Server-side docgen builds its TypeScript program from the stories (since 11.0.4; `typescript.docgenTsconfig` defaults to `'auto'` for React, Angular, Vue, and Svelte). A prop can be missing from Controls and the docs when a `declare module` or `declare global` sits in a `.ts` file that neither a story nor the preview file imports: import that file in the preview file, move the declaration to a `.d.ts` file that the tsconfig includes, or set `typescript.docgenTsconfig: 'full'`. Source: https://github.com/storybookjs/storybook/blob/v11.1.0/MIGRATION.md ("From version 11.0.3 to 11.0.4").
- `storybook dev` no longer opens a browser (it prints the local URL). Add `--open` to the `storybook dev` script, or set `"open": true` in the Angular builder options.
- The Code panel is on whenever `@storybook/addon-docs` is installed. Hide it with `parameters.docs.codePanel: false`.
- Change detection and agentic review are always on in `storybook dev` (new and modified stories and the Review button in the sidebar); they cannot be turned off.
- Standalone MDX docs pages are single sidebar entries and are no longer wrapped in a component with one `Docs` child; check custom `sidebar.renderLabel` functions and sidebar filters.

### Troubleshooting

1. Run `storybook doctor` (duplicate dependencies, incompatible addons, mismatched versions).
2. If using `dev`, try `build`; its errors are sometimes more legible.
3. Check the full migration notes in `MIGRATION.md` ("From version 10.x to 11.0.0").
4. Search / file GitHub issues.
5. Remove non-`@storybook` addons to isolate incompatible community addons (keep the `storybook` package).
6. Bisect prereleases (for example `11.0.0-alpha.0` is nearly identical to `10.6.x`).

### Storybook 10.x minor migrations (retained from MIGRATION.md at v10.6.2)

Not part of the Storybook 11 docs page; kept as history for projects still moving through 10.x. Statements below about changes "planned for Storybook 11" (server-side docgen as the default, removal of deprecated components, mandatory `ariaLabel`) describe the 10.x announcements; Storybook 11 behavior is documented above. Flag names in those 10.x notes changed in Storybook 11: `features.experimentalDocgenServer` is now `docgenServer` (on by default), and `features.experimentalReview` and `features.changeDetection` are removed (always on).

#### From 10.5.x to 10.6.0

**Vue 3: `vue-docgen-api` is deprecated.** It is the docgen engine `@storybook/vue3-vite` uses; it will be removed in the next major version, leaving `vue-component-meta` as the only engine. `vue-docgen-api` is still the default and logs the deprecation. Recommended: server-side docgen (becomes the default in Storybook 11):

```ts
// .storybook/main.ts
features: { experimentalDocgenServer: true },
```

To stay on builder-side docgen, select the engine explicitly:

```ts
// .storybook/main.ts
framework: {
  name: '@storybook/vue3-vite',
  options: {
    docgen: 'vue-component-meta',
  },
},
```

If the main `tsconfig.json` only references other tsconfig files, point the engine at the one that resolves your components:

```ts
// .storybook/main.ts
framework: {
  name: '@storybook/vue3-vite',
  options: {
    docgen: { plugin: 'vue-component-meta', tsconfig: 'tsconfig.app.json' },
  },
},
```

`docgen: true` is an alias for `vue-docgen-api` and is deprecated with it; `docgen: false` is unaffected. The two engines emit different `__docgenInfo` shapes (`expose` entries become `exposed`); the `VueDocgenInfo` / `VueDocgenInfoEntry` types from `@storybook/vue3` are parameterized by engine (`VueDocgenInfo<'vue-component-meta'>`).

**Angular Vite: new `propsTable` framework option.** `@storybook/angular-vite` lets you choose which members the props table documents. Default `'api'` leaves out TypeScript `private` members, ECMAScript `#` members, and `@internal` members. Declared inputs and outputs are always documented; `protected` members are documented. The default only changes what you see when `features.experimentalDocgenServer` is on (the Compodoc pipeline is unchanged).

```ts
// .storybook/main.ts
framework: {
  name: '@storybook/angular-vite',
  options: {
    // 'all' documents every member.
    // 'api' (the default) leaves out private and `#` properties and methods, and @internal members.
    // 'inputs' documents the inputs section only.
    propsTable: 'all',
  },
},
```

Tag a single member `@ignore` to drop it. `features.angularFilterNonInputControls` is deprecated on `@storybook/angular-vite` and will be removed in Storybook 11 (`true` maps to `propsTable: 'inputs'`, `false` to `'all'`; if both are set, `propsTable` wins). `@storybook/angular` (webpack) is unaffected.

**MCP tool names follow toolset.method.** Update agent prompts, skills, and hard-coded tool allowlists:

| Previous name | New name |
|---------------|----------|
| `preview-stories` | `stories-preview` |
| `get-changed-stories` | `stories-changed` |
| `get-stories-by-component` | `stories-find-by-component` |
| `display-review` | `review-create` |
| `run-story-tests` | `test-run` |
| `list-all-documentation` | `docs-list` |
| `get-documentation` | `docs-show` |
| `get-documentation-for-story` | `docs-show-story` |

`get-storybook-story-instructions` is unchanged.

**Angular Vite defaults to server-side docgen.** `@storybook/angular-vite` now enables `experimentalDocgenServer` by default: Angular metadata is extracted in process, Compodoc no longer runs, `documentation.json` is no longer read, and Compodoc is no longer a dependency. `storybook automigrate` removes the now-ineffective Compodoc setup (the `compodoc` / `compodocArgs` framework options, `setCompodocJson` wiring, Compodoc options on `angular.json` targets, and the `@compodoc/compodoc` dependency). To keep Compodoc, opt out and skip that automigration:

```js
// .storybook/main.js
export default {
  framework: '@storybook/angular-vite',
  features: { experimentalDocgenServer: false },
};
```

Projects created after this change have no Compodoc setup (`storybook init` no longer sets it up for the Vite builder); opting out there means installing `@compodoc/compodoc`, generating `documentation.json`, and passing it yourself:

```js
// .storybook/preview.js
import { setCompodocJson } from '@storybook/addon-docs/angular';

import docJson from '../documentation.json';

setCompodocJson(docJson);
```

`@storybook/angular-vite` is planned to be marked stable in Storybook 11; `experimentalDocgenServer: false` is planned to be deprecated then and removed in Storybook 12, together with the `compodoc` / `compodocArgs` options and `setCompodocJson` wiring. The `compodoc` and `compodocArgs` options on the `start-storybook` / `build-storybook` builder schemas are deprecated (still accepted, nothing reads them). The webpack-based `@storybook/angular` keeps Compodoc.

**Angular Vite: tsconfig paths take priority over `node_modules` in production builds too.** `@storybook/angular-vite` now sets Vite's `resolve.tsconfigPaths` to `true` by default. This closes a dev/build asymmetry (a workspace alias with no `node_modules` package could build but fail in `dev`). It also changes `build` when a specifier resolves both via a tsconfig `paths` entry and an actual `node_modules` package of the same name (common in Nx or Yarn/npm workspaces): `build` now bundles the raw source from `paths` instead of the compiled package. To keep the previous `build` behavior:

```ts
// .storybook/main.ts
export default {
  framework: '@storybook/angular-vite',
  async viteFinal(config) {
    return {
      ...config,
      resolve: {
        ...config.resolve,
        tsconfigPaths: false,
      },
    };
  },
};
```

**Experimental Playwright CT integration removed.** The experimental `@storybook/*/experimental-playwright` API (`createPlaywrightTest`) is removed, as Playwright replaced its `@playwright/experimental-ct-*` approach with component testing in `@playwright/test`. Migrate along Playwright's guide. The portable stories core (`composeStories`, `setProjectAnnotations`) remains available for the Vitest addon and other supported paths. Docs for the older API remain at `storybook.js.org/docs/9/api/portable-stories/portable-stories-playwright`.

**`@storybook/csf-plugin` removed.** CSF source enrichment now lives inside `@storybook/addon-docs` and is registered from its presets for Vite and Webpack. Remove the package from `package.json` and configure enrichment via addon-docs:

```js
// .storybook/main.js
export default {
  addons: [
    {
      name: '@storybook/addon-docs',
      options: {
        csfPluginOptions: {
          /* EnrichCsfOptions */
        },
      },
    },
  ],
};
```

Direct imports of `@storybook/csf-plugin` in custom builders or standalone Vite/Webpack configs are no longer supported; there is no public replacement package.

#### From 10.4.0 to 10.5.0

**`ExternalDocs` and `ExternalDocsContainer` are deprecated.** These `@storybook/addon-docs` components (render docs pages outside the Storybook UI) will be removed in Storybook 11. Open an issue describing your use case if you rely on them.

#### From 10.3.0 to 10.4.0

**React Native: on-device addons moved to `deviceAddons`.** In `.rnstorybook/main.ts`, entries that used to live under `addons` must now be under `deviceAddons` (listing them under `addons` made `storybook extract` fail, because Core evaluates every `addons` entry as a Node.js preset). The automigration `rn-ondevice-addons-to-device-addons` renames the key automatically; it only acts on React Native main configs (detected by the `.rnstorybook` directory name or a `framework` of `@storybook/react-native`) and leaves a paired web `.storybook/main.ts` untouched.

```ts
// Before (.rnstorybook/main.ts)
export default {
  addons: [
    '@storybook/addon-ondevice-controls',
    '@storybook/addon-ondevice-actions',
  ],
};

// After (.rnstorybook/main.ts)
export default {
  deviceAddons: [
    '@storybook/addon-ondevice-controls',
    '@storybook/addon-ondevice-actions',
  ],
};
```

**TanStack Router projects: migrate from `@storybook/react-vite` to `@storybook/tanstack-react`.** Projects using `@storybook/react-vite` with `@tanstack/react-router` (or `@tanstack/react-start`) can migrate to the dedicated framework, which wraps every story in a TanStack Router instance (in-memory history) and provides TanStack Query support; manual decorators creating `RouterProvider`, `createRouter`, `createMemoryHistory` or `createRootRoute` should be removed.

```sh
npx storybook automigrate
```

The migration replaces `@storybook/react-vite` with `@storybook/tanstack-react` in `package.json`, updates the framework string in `.storybook/main.*` (regular and CSF factories `defineMain`), updates import sites (including `definePreview` / `defineMain` from `@storybook/react-vite/node`), and detects manual TanStack Router decorators (offering a copyable AI prompt to remove them). For stories that need a specific route, use `parameters.tanstack.router` (CSF factories):

```ts
// src/stories/Page.stories.ts
import preview from '#.storybook/preview';
import { Route } from './Page';

const meta = preview.meta({
  title: 'Example/Page',
  parameters: {
    tanstack: {
      router: {
        route: Route,
      },
    },
  },
});

export const Default = meta.story();
```

With CSF3, import `Meta` and `StoryObj` from `@storybook/tanstack-react`:

```ts
import type { Meta, StoryObj } from '@storybook/tanstack-react';
import { Route } from './Page';

const meta = {
  title: 'Example/Page',
  parameters: {
    tanstack: { router: { route: Route } },
  },
} satisfies Meta<typeof Route>;

export default meta;
export const Default: StoryObj<typeof meta> = {};
```

`parameters.tanstack.router` also accepts `path`, `params`, `query`, `routeOverrides`, and `useRouterContext`. A project-wide default route can be set by passing `route` to `definePreview` in `.storybook/preview.*`.

#### From 10.0.0 to 10.1.0 (Storybook UI component API changes)

**Button:** added `ariaLabel` (becomes mandatory in Storybook 11; pass `false` only for text children that do not rely on visual context, otherwise a short label starting with an action verb); added `shortcut` (internal; appends a human-readable shortcut and sets `aria-keyshortcuts`); a tooltip is shown whenever `ariaLabel` or `shortcut` is set (customizable via `tooltip`); `active` is deprecated and will be removed in Storybook 11 (use ToggleButton for enabled-state toggles, Select for open/selected-value states).

**IconButton** is deprecated; use Button with the `'ghost'` variant and `'small'` padding plus `ariaLabel`.

**Bar:** internal layout changed (flex positioning, default item gap). New `innerStyle` prop: when `scrollable` is `true`, an inner container is added with default style `width: 100%; min-height: 40; display: flex; align-items: center; gap: 6px; padding-inline: 6px;`, overridable through `innerStyle`. `FlexBar` is deprecated; use `Bar` with `justifyContent: 'space-between'` in `innerStyle`.

**Tabs, TabsState, TabWrapper** are deprecated (not accessible); use `TabsView`, or `TabList` and `TabPanel` with the `useTabsState` hook (`TabsView` does not support mixing HTML links and tabs). `TabButton` is deprecated with no replacement (`TabList` handles tab buttons). `TabBar` is deprecated and will be hidden in Storybook 11; use `TabsView`.

**Modal:** `onInteractOutside` deprecated in favor of `dismissOnClickOutside`; `onEscapeKeyDown` deprecated in favor of `dismissOnEscape`; new `ariaLabel` (mandatory in Storybook 11; sets the modal title); `Modal.Dialog.Close` and `Modal.CloseButton` are replaced by `Modal.Close` (old names deprecated, removed in Storybook 11). `<Modal.Close />` renders a default close button, `<Modal.Close asChild>...</Modal.Close>` wraps a custom one; it closes the modal automatically, and an `onClick` handler is called in addition.

**ListItem, TooltipLinkList, TooltipMessage** are deprecated (WithTooltip has no keyboard interaction). Replace TooltipMessage by swapping WithTooltip for PopoverProvider with Popover as base; a dedicated menu component will be introduced later (use Popover meanwhile).

**PopoverProvider** is added as the counterpart of WithTooltip: use PopoverProvider and Popover for interactive overlays, WithTooltip with TooltipNote or Tooltip for static overlays on focus or hover. Based on react-aria; it needs a single pressable child that can receive refs (wrap in `forwardRef` if placement is off). `ariaLabel` was added in 10.3 (announced by screen readers; mandatory in Storybook 11):

```tsx
<PopoverProvider ariaLabel="Share options" popover={<ShareMenu />}>
  <Button ariaLabel="Share">Share</Button>
</PopoverProvider>
```

**WithTooltip** is reimplemented under the name `TooltipProvider` (replaces `WithTooltip` entirely in Storybook 11). Changes: removed `trigger` (tooltips must not open on click); added `triggerOnFocusOnly` (only for keyboard navigation hints); `startOpen` renamed `defaultVisible` (`startOpen` removed in future versions); removed `svg`, `strategy`, `withArrows`, `mutationObserverOptions`; removed `hasChrome` (Popover and Tooltip have it, TooltipNote never needs it); removed `closeOnTriggerHidden`, `followCursor`, `closeOnOutsideClick` (it always closes on outside clicks); removed `interactive` (use PopoverProvider). Implementation moved from Popper.js to react-aria, so WithTooltip needs a single focusable child that can receive refs. `WithTooltipPure` and `WithTooltipState` are deprecated: use `WithTooltipNew` in Storybook 10 (`WithTooltip` in 11+); controlled via `onVisibleChange` / `visible`, uncontrolled default via `defaultVisible`.

**Link `isButton`** is deprecated: Link renders as an HTML `button` with keyboard focus when no `href` is given; `isButton` still forces a `button` role in Storybook 10 but is removed in Storybook 11.

### Notes on this page

- Migrating from a version prior to 10: first follow the 9.x to 10 guide (`./migration-guide-from-older-version.md`), then return here. The Storybook 11 guide above is distilled from the docs page; the linked `MIGRATION.md` sections give per-item detail and were not reproduced.
- The official snippets for the Storybook 11 upgrade and new-project commands use the `next` tag (`storybook@next`, `create storybook@next`) as of the v11.1.0 docs. On 2026-12-23 the npm `next` tag points to the pre-release 11.2.0-alpha.1; the stable release is `latest`.
- Source inconsistency: the TypeScript section of this guide and the CLI options page say `typescript@^7.1` is for React, while the automigration table of the same guide and `MIGRATION.md` say React and Svelte.
- Source inconsistency: the version requirements differ too. The minimum versions table and the peer dependency note above follow this guide, which allows TypeScript 7.1 and newer for React only and requires 5.9 or 6.x for the other renderers, while the TypeScript configuration page and `MIGRATION.md` (Storybook 11.1.0) say Svelte projects can also use TypeScript 7.1 and newer (see [TypeScript](../configure/typescript.md)).
- Source inconsistency: the server-side docgen item above says "since 11.0.4", following the `MIGRATION.md` heading "From version 11.0.3 to 11.0.4", while `CHANGELOG.md` at v11.1.0 lists the default change to build the TypeScript program from the stories (#38011) under 11.0.6; its 11.0.4 section has the addition of `typescript.docgenTsconfig` (#38006) but not #38011. Source: https://github.com/storybookjs/storybook/blob/v11.1.0/CHANGELOG.md
- Source inconsistency: the side-by-side example of this guide uses `npm:typescript@^7.0.2`, while the TypeScript configuration page uses `npm:typescript@^7.1.0`. TypeScript 7.0 has no API for docgen.
- Retained 10.x minor-migration sections come from `MIGRATION.md` at tag v10.6.2, lines 532-986; the "From version 9.x to 10.0.0" detail is not reproduced here.
- Source: https://storybook.js.org/docs/releases/migration-guide (Storybook v11.1.0, retrieved 2026-12-23; retained 10.x notes from https://github.com/storybookjs/storybook/blob/v10.6.2/MIGRATION.md).

## Related

- [Migration guide from Storybook 9.x to 10.6](./migration-guide-from-older-version.md)
- [Upgrading Storybook](./upgrading.md)
- [Feature lifecycle](./feature-lifecycle.md)
