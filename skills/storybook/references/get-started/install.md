# Install

Set up Storybook in an existing project using the CLI, which auto-detects your framework and provides the optimal configuration.

## Overview

The `create storybook` CLI command inspects your project dependencies and scaffolds the best configuration automatically. After installation, an interactive onboarding wizard guides you through core concepts.

## Usage

```bash
# Latest version
npm create storybook@latest
pnpm --allow-build=esbuild create storybook@latest
yarn create storybook@latest

# Specific version
npm create storybook@8.3

# Older versions (< 8.3)
npx storybook@8.2 init
```

## Options

| Flag | Description |
|------|-------------|
| `--type <framework>` | Explicitly set the framework type (e.g. `react`, `nextjs`, `vue3`) |
| `--features <list>` | Select feature set: `docs test a11y` or minimal |
| `--package-manager=<pm>` | Force a specific package manager (e.g. `pnpm`) |

Available `--type` values: `angular`, `astro`, `ember`, `html`, `nextjs`, `nuxt`, `preact`, `qwik`, `react`, `react_native`, `react_native_web`, `react_native_and_rnw`, `react_project`, `server`, `solid`, `svelte`, `sveltekit`, `vue3`, `web_components`.

## Notes

- Project requirements (v11): Angular 18+, Lit 3+, Next.js 14+, Node.js 22.12+, npm 10+, pnpm 9+, Preact 10.9.0+, Solid 1.8+, React Native 0.72+, React Native Web 0.19+, Svelte 5+, SvelteKit 3+, TypeScript 5.9 or newer, Vite 5+, Vitest 3+, Vue 3+, Webpack 5.101+, Yarn 4. Yarn 4 is the tested release; Yarn 6 (Rust rewrite, still a release candidate) is best effort.
- Source inconsistency: the install page lists Angular 18+, Next.js 14+, Vite 5+ and Vitest 3+ (and no React entry), while `references/releases/migration-guide.md` (Minimum versions) lists Angular 21, Next.js 15, React 18, Vite 6.3 and Vitest 4.0. The install page also lists React Native 0.72+, while the React Native Web framework page requires 0.74.5 or newer. The install page is kept verbatim; treat the migration guide as the stricter floor for Storybook 11.
- Supported browsers for the Storybook app: Chrome 147+, Edge 150+, Firefox 152+, Safari 26.5+. If your browser meets Storybook 10's requirements but not Storybook 11's, stay on Storybook 10. "Preview-only" mode (`/iframe.html?navigator=true`) omits the manager UI and does not add older-browser support to the manager.
- pnpm 10+ blocks postinstall scripts (esbuild): pass `--allow-build=esbuild` to `pnpm create` / `pnpm dlx` (pnpm 10.2+). The CLI records esbuild under `allowBuilds` in `pnpm-workspace.yaml` (pnpm 10.26+); on older pnpm 10 run `pnpm approve-builds`.
- Package manager release delays: pnpm 11+ (`minimumReleaseAge`) and Yarn 4.15+ (`npmMinimalAgeGate`) wait about a day before installing a fresh release, so `storybook@latest` can briefly resolve to the previous version (Yarn) or a pre-release (pnpm). Exempt `storybook`, `create-storybook` and `@storybook/*` (plus `eslint-plugin-storybook`, `vite-plugin-storybook-nextjs`, `storybook-addon-pseudo-states` if installed) via `minimumReleaseAgeExclude` in `pnpm-workspace.yaml`, `npmPreapprovedPackages` in `.yarnrc.yml`, `min-release-age-exclude[]` in `.npmrc`, or `minimumReleaseAgeExcludes` in `bunfig.toml` (Bun has no wildcards). `storybook upgrade` / `create storybook` offer to add the exemptions, and add them without asking with `--yes`, without a terminal, in CI, or when an AI agent runs it.
- For JavaScript projects, `storybook init` creates `main.mjs`, because Node always loads a `.mjs` file as ESM. Node loads a `.js` file as CommonJS when the project's `package.json` has `"type": "commonjs"`, which `npm init` writes since npm 11. If your `main.js` fails with `SyntaxError: Cannot use import statement outside a module` or `Unexpected token 'export'`, rename it to `main.mjs`. Source: https://storybook.js.org/docs/api/main-config/main-config (Storybook v11.1.0, retrieved 2026-12-23)
- If auto-detection fails, use `--type` to specify the framework explicitly.
- For empty directories with Vite-based frameworks, install Vite manually before running the CLI.
- Removed in v11 docs: the `react_scripts` (Create React App) type and the Yarn PnP `node_modules` note (Yarn PnP support is removed in Storybook 11).
- Svelte: the "Writing native Svelte stories" install step for `@storybook/addon-svelte-csf` is gone; Svelte CSF ships with the Svelte frameworks in Storybook 11.
- Ask an AI agent to set up Storybook: see the `ai` category (skill setup).
- Source: https://storybook.js.org/docs/get-started/install (Storybook v11.1.0, retrieved 2026-12-23).

## Related

- [Setup](./setup.md)
- [Frameworks](./frameworks.md)
- [Browse Stories](./browse-stories.md)
