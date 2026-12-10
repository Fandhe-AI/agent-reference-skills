# Frameworks

> **Note:** This page has moved to `/docs/configure/integration/frameworks` in the current documentation.

Storybook framework packages automatically configure Storybook for popular development environments.

## Overview

When you install Storybook into an existing project, it detects your framework and automatically configures Storybook to work with it by adding necessary dependencies and adjusting configuration settings.

## Supported Frameworks

| Builder | Frameworks |
|---------|-----------|
| Webpack | React, Angular, Vue 3, Web Components, Next.js, HTML, Ember, Svelte |
| Vite | React, Preact, Vue 3, Web Components, HTML, Svelte, SvelteKit, Qwik, Solid, Astro |

## Configuration

```typescript
// .storybook/main.ts
import type { StorybookConfig } from '@storybook/your-framework';

const config: StorybookConfig = {
  framework: {
    name: '@storybook/your-framework',
    options: {
      // Framework-specific options
    },
  },
};

export default config;
```

### Framework-specific Options

| Framework | Option | Description |
|-----------|--------|-------------|
| Next.js | `nextConfigPath` | Path to the Next.js config file |
| React | `strictMode` | Enable React strict mode |
| Angular | `enableIvy` | Enable Ivy (default in Angular 9+) |
| Angular | `enableNgcc` | Enable ngcc for backwards compatibility |

### Remix 3

There is no `@storybook/remix` package, and `storybook init` does not detect Remix 3 yet. In a Remix 3 project, initialize the HTML renderer with the Vite builder:

```bash
storybook init --type html --builder vite
```

A story renders a Remix component by creating a DOM node, mounting into it with `createRoot` from `remix/component`, and returning that node:

Adapted (not in the official docs): the file name uses `.tsx` because the story contains JSX, the import path is `@storybook/html-vite`, and `export default meta;` is added so the file loads as a CSF module.

```tsx title="Counter.stories.tsx"
import { createRoot } from 'remix/component';
import type { Meta, StoryObj } from '@storybook/html-vite';

import { Counter } from './Counter';

const meta = {
  component: Counter,
} satisfies Meta<typeof Counter>;

export default meta;

type Story = StoryObj<typeof meta>;

export const Default: Story = {
  render: (args) => {
    const div = document.createElement('div');
    createRoot(div).render(<Counter {...args} />);
    return div;
  },
};
```

Vite picks up `jsxImportSource` from `tsconfig.json`. When that option is already `"remix/component"`, the JSX in the story compiles against Remix.

## Notes

- Storybook maintains the same level of feature support across all frameworks
- Next.js 13+ support for TurboPack and Server Components is incomplete
- The Storybook 11 docs no longer carry the 10.x deprecation notice for legacy frameworks (Aurelia, Marionette, Mithril, Rax, Riot)
- The React framework option `legacyRootApi` is removed in Storybook 11: React 18 or newer is required, and the upgrade stops until you delete `framework.options.legacyRootApi` (migration guide). Create React App (`@storybook/preset-create-react-app`) is no longer supported; use `@storybook/react-vite`
- Remix 3 example: per the official page, it was tried with Storybook 11.0.0-alpha.6, `@storybook/html-vite`, Vite 7, and `remix@3.0.0`; `storybook build` completed, while Controls, play functions, and the Vitest addon were not part of that run
- Adapted from the official docs: the Remix 3 example is saved as `Counter.stories.tsx` (the official snippet title says `.ts` but contains JSX), imports from `@storybook/html-vite` (the official snippet writes `storybook/html-vite`, which is not a package), and adds the missing `export default meta;`
- Source: https://storybook.js.org/docs/configure/integration/frameworks (Storybook v11.0.3, retrieved 2026-12-10)
- Projects using custom configurations like CRACO may require additional addon or integration setup

## Related

- [Compilers](./compilers.md)
- [TypeScript](./typescript.md)
