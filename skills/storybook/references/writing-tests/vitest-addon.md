# Vitest Addon

Transform stories into component tests that run in a real browser environment via Vitest and Playwright.

## Overview

`@storybook/addon-vitest` integrates Storybook with Vitest browser mode. Stories are executed as smoke tests (renders + play function) in Chromium via Playwright. Tests can be run from the Storybook UI or CLI, with watch mode and CI support.

## Setup

### Requirements

- Storybook framework using Vite (`react-vite`, `vue3-vite`, `sveltekit`, `@storybook/nextjs-vite`, or `storybook-solidjs-vite` for SolidJS)
- Vitest >= 3.0
- MSW >= 2.0 (if used)
- Next.js >= 14.1 (for Next.js projects)

### Automatic installation (recommended)

```bash
npx storybook add @storybook/addon-vitest
```

This installs and registers the addon, inspects your Vite/Vitest setup, configures Vitest with defaults, sets up browser mode with Playwright Chromium, and prompts for Playwright binary installation.

### Manual `vitest.config.ts` example (Vitest 4)

```typescript
import { defineConfig, mergeConfig } from 'vitest/config';
import { playwright } from '@vitest/browser-playwright';
import { storybookTest } from '@storybook/addon-vitest/vitest-plugin';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const dirname = path.dirname(fileURLToPath(import.meta.url));
import viteConfig from './vite.config';

export default mergeConfig(
  viteConfig,
  defineConfig({
    test: {
      projects: [
        {
          extends: true,
          plugins: [
            storybookTest({
              configDir: path.join(dirname, '.storybook'),
              storybookScript: 'yarn storybook',
            }),
          ],
          test: {
            name: 'storybook',
            browser: {
              enabled: true,
              provider: playwright({}),
              headless: true,
              instances: [{ browser: 'chromium' }],
            },
          },
        },
      ],
    },
  }),
);
```

## Usage

**Storybook UI:** Click "Run tests" in the testing widget at the bottom of the sidebar.

**CLI:**

```bash
npm run test-storybook
```

**`package.json` scripts:**

```json
{
  "scripts": {
    "test": "vitest",
    "test-storybook": "vitest --project=storybook"
  }
}
```

### Filter tests by tags

```typescript
// In a story file
const meta = {
  component: Button,
  tags: ['stable'],
} satisfies Meta<typeof Button>;

export const ExperimentalStory: Story = {
  tags: ['!stable', 'experimental'],
};
```

```typescript
// In vitest.config.ts plugin options
storybookTest({
  tags: {
    include: ['test'],
    exclude: ['experimental'],
  },
})
```

## Options / Props

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `configDir` | string | `.storybook` | Storybook config directory |
| `storybookScript` | string | — | Script to run Storybook in watch mode |
| `storybookUrl` | string | `http://localhost:6006` | Storybook hosting URL |
| `tags` | object | `{include: ['test']}` | Story filtering by tags |
| `disableAddonDocs` | boolean | `true` | Disable MDX parsing during tests |
| `initialGlobals` | `Record<string, unknown>` | `{}` | Initial global values applied to every story this project runs (added in 10.5.0). Use one Vitest project per value, e.g. one per theme. Mirrors `initialGlobals` in `.storybook/preview.*` but per-project; the plugin's values take precedence |

```typescript
storybookTest({
  configDir: path.join(dirname, '.storybook'),
  // Pin the `theme` global for every story in this project
  initialGlobals: { theme },
})
```

## Notes

- Vitest 5 browser tests are supported (10.6.1, CHANGELOG: "Addon Vitest: Support Vitest 5 browser tests - #36270"). The requirements list above (Vitest >= 3.0) is unchanged between the 10.6.2 and 10.6.7 docs; the 11.0.3 docs add SolidJS (see the 11.0 note below)
- Does **not** require a running Storybook instance to execute tests
- For projects with existing Vitest tests, use a separate test project to define separate configurations for Storybook tests and other tests
- Playwright browser binaries must be installed: `playwright install`
- 11.0: SolidJS is added to the supported renderers (the Vite framework linked in the docs is `storybook-solidjs-vite`, https://github.com/solidjs-community/storybook). The Webpack builder is not supported; migrate to Vite (see the migration guide).
- 11.0: the docs' Vitest config examples no longer set `setupFiles: ['./.storybook/vitest.setup.ts']` and use `storybookScript: 'yarn storybook'` (without `--no-open`). The docs do not state why `setupFiles` was dropped or whether preview decorators / globalTypes / parameters are applied automatically in 11; if migrating from 10.x, check the migration guide before removing an existing `setupFiles` entry.
- 11.0: the Vitest 3 workspace-file example and the "Comparison to the test runner" section were removed (the comparison table moved to the migration guide), as was the `m.createRoot is not a function` React FAQ. The 11.0.3 docs show `test.projects` only, while the Requirements line still says Vitest >= 3.0; the docs do not say how Vitest 3.0-3.1 users should configure it.
- Source: https://storybook.js.org/docs/writing-tests/integrations/vitest-addon (Storybook v11.0.3, fetched 2026-12-10).

### Isolating Storybook tests from other tests

- The generated Storybook test project uses `extends: true` to share your root Vite configuration, including framework plugins and aliases. It also inherits root-level test settings, so unit-only setup files at the root can interfere with your stories
- Move unit-only settings, such as `setupFiles` and `environment`, into the unit-test project inside `test.projects`. Keep shared Vite plugins and aliases at the root. When the addon converts a single test configuration into projects, it moves project-specific test settings into the unit project automatically
- To isolate inherited project configuration, set `extends: false` on the Storybook project and explicitly configure its required framework plugins and aliases, either on that project or through Storybook's `viteFinal` (see the main-config `viteFinal` page)
- Root `globalSetup` still runs once per test run, even with `extends: false`. Root Vite plugins are not inherited by that project, so configure any plugin it needs on the Storybook project itself. Move unit-only global setup into the unit-test project
- Coverage is a global Vitest option, so `extends: false` does not isolate it. When you run `vitest --project=storybook --coverage`, Vitest still uses the root `test.coverage` configuration
- Use a test project to define separate configurations for Storybook tests and other tests

## Related

- [Vitest Addon Migration Guide](./vitest-addon-migration-guide.md)
- [Test runner (removed in Storybook 11)](./test-runner.md)
- [Running in CI](./in-ci.md)
- [Test Coverage](./test-coverage.md)
- [Interaction Testing](./interaction-testing.md)
- [Accessibility Testing](./accessibility-testing.md)
