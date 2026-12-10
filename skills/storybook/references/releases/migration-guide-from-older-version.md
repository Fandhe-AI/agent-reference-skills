# Migration guide from Storybook 9.x to 10.6

Guide for upgrading from Storybook 9.x to 10.6 (the last 10.x minor). Storybook 10 is a breaking maintenance release focused on ESM-only package distribution; main features: ESM-only to reduce install size, CSF Next preview with better type safety and autocompletion, improved tags-based filtering. For 10.x to 11 see the Storybook 11 guide. The earlier 8.x to 9.1 guide is retained under Notes.

## Signature / Usage

```bash
npx storybook@^10 upgrade
```

Run it at the repository root (pnpm: `pnpm --allow-build=esbuild dlx storybook@^10 upgrade`, yarn: `yarn dlx storybook@^10 upgrade`). It finds all Storybook projects, checks that none of the breaking changes below blocks the project (otherwise it prints resolution instructions), upgrades dependencies, and runs automigrations (check, explain, ask approval, apply). To add Storybook 10 to a new project:

```bash
npm create storybook@^10
```

## Options / Props

### Major breaking changes

- Main configuration (`.storybook/main.js|ts`) and other presets must be valid ESM.
- Node.js 20.19+ or 22.12+ is required.

If a blocker applies, keep using Storybook 9.x. See `MIGRATION.md` ("From version 9.x to 10.0.0") for the full list.

### Optional migrations

- `test-runner` to `addon-vitest`: `addon-vitest` and the Storybook Test experience are designed to supersede the `test-runner` (faster, better authoring). Consider it if the project uses React, Vue, or Svelte and is built with Vite (see the Vitest addon automatic setup). The test runner is incompatible with Storybook 11.
- CSF 2 to CSF 3: a codemod converts stories (update the glob to fit your files):

```bash
npx storybook@latest migrate csf-2-to-3 --glob="**/*.stories.tsx"
```

## Notes

- Using Storybook 7 or 8: use the prior migration guides (8.x to 9.1 is retained below; 7.x to 8.6 is on the 8.6 docs).
- Troubleshooting: run `storybook doctor`; try `build` instead of `dev`; consult the full migration notes (`MIGRATION.md`, "From version 9.x to 10.0.0"); search or file GitHub issues; remove non-`@storybook` addons to isolate incompatibilities (keep the `storybook` package); bisect prereleases (for example `10.0.0-alpha.0` is nearly identical to `9.1.x`).
- The page title in the v11.0.3 docs is "Migration guide from Storybook 9.x to 10.6"; in the v10.6.2 docs this slug held the 8.x to 9.1 guide.
- Source: https://storybook.js.org/docs/releases/migration-guide-from-older-version (Storybook v11.0.3; the retained 8.x to 9.1 section is from the v10.6.2 page).

### Migration guide from Storybook 8.x to 9.1 (retained from v10.6.2)

Storybook 9 adds Storybook Test (component testing, accessibility testing, test coverage), a 48% lighter bundle, React Native for device and web, and tags-based story organization. Command: `npx storybook@9 upgrade` (new project: `npm create storybook@latest`).
#### Major breaking changes

- Packages consolidated/removed (see below)
- Essential addons (viewport, controls, interactions, actions) moved to core
- Test addon renamed from `experimental-addon-test` to `addon-vitest`
- `nextjs-vite` framework stabilized
- Webpack builder support removed for Preact, Vue, and Web Components in favor of Vite
- Manager builder removed alias for `util`, `assert` and `process`
- Ecosystem minimums: Node 20+, Angular 18+, Lit v3+, Next.js 14+, Svelte 5+, Vite 5+, Vitest 3+, npm 10+, pnpm 9+, yarn 4+, TypeScript 4.9+

#### Package structure changes

Removed packages (consolidated into core `storybook`):

| Removal | Replacement |
|---------|-------------|
| `@storybook/addon-actions` | `storybook/actions` |
| `@storybook/addon-backgrounds` | N/A |
| `@storybook/addon-controls` | N/A |
| `@storybook/addon-highlight` | `storybook/highlight` |
| `@storybook/addon-interactions` | N/A |
| `@storybook/addon-measure` | N/A |
| `@storybook/addon-outline` | N/A |
| `@storybook/addon-toolbars` | N/A |
| `@storybook/addon-viewport` | `storybook/viewport` |
| `@storybook/manager-api` | `storybook/manager-api` |
| `@storybook/preview-api` | `storybook/preview-api` |
| `@storybook/test` | `storybook/test` |
| `@storybook/theming` | `storybook/theming` |

Moved to internal paths (work in 9.x, likely removed in 10.0; addon authors may keep using them, no replacement yet):

| Deprecation | Replacement |
|-------------|-------------|
| `@storybook/builder-manager` | `storybook/internal/builder-manager` |
| `@storybook/channels` | `storybook/internal/channels` |
| `@storybook/client-logger` | `storybook/internal/client-logger` |
| `@storybook/components` | `storybook/internal/components` |
| `@storybook/core-common` | `storybook/internal/common` |
| `@storybook/core-events` | `storybook/internal/core-events` |
| `@storybook/core-server` | `storybook/internal/core-server` |
| `@storybook/csf-tools` | `storybook/internal/csf-tools` |
| `@storybook/docs-tools` | `storybook/internal/docs-tools` |
| `@storybook/manager` | `storybook/internal/manager` |
| `@storybook/node-logger` | `storybook/internal/node-logger` |
| `@storybook/preview` | `storybook/internal/preview` |
| `@storybook/router` | `storybook/internal/router` |
| `@storybook/telemetry` | `storybook/internal/telemetry` |
| `@storybook/types` | `storybook/internal/types` |

#### Optional migrations

- `test-runner` to `addon-vitest`: `addon-vitest` and the Storybook Test experience are designed to supersede the `test-runner` (faster, better authoring). Consider it if the project uses React, Vue, or Svelte and is built with Vite.
- CSF 2 to CSF 3: a codemod converts stories (update the glob to fit your files). The codemod command is given in the official page as a snippet; it is not reproduced in the local source.

Optional migrations (8.x to 9.1; the test runner is removed in Storybook 11): `test-runner` to `addon-vitest`; CSF 2 to CSF 3 via the codemod above.

If a new requirement blocks you, stay on Storybook 8.x. Troubleshooting: see `MIGRATION.md`, "From version 8.x to 9.0.0"; bisect prereleases (`9.0.0-alpha.0` is nearly identical to `8.6.x`).

## Related

- [Migration guide for Storybook 11](./migration-guide.md)
- [Upgrading Storybook](./upgrading.md)
