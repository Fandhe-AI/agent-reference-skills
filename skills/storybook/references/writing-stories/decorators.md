# Decorators

Functions that wrap stories in extra rendering functionality such as markup, context providers, or theme wrappers.

## Overview

A decorator is a function `(Story, context) => JSX` that wraps the rendered story. Decorators are used to inject providers (theme, router, i18n), add layout padding, or mock context without modifying the component itself. They can be applied at story, component (meta), or global level.

## Usage

### Story-level decorator

```typescript
// Button.stories.ts
import type { Meta, StoryObj } from '@storybook/react';
import { Button } from './Button';

const meta = { component: Button } satisfies Meta<typeof Button>;
export default meta;

type Story = StoryObj<typeof meta>;

export const Primary: Story = {
  decorators: [
    (Story) => (
      <div style={{ margin: '3em' }}>
        <Story />
      </div>
    ),
  ],
};
```

### Component-level decorator (meta)

```typescript
const meta = {
  component: Button,
  decorators: [
    (Story) => (
      <ThemeProvider theme="default">
        <Story />
      </ThemeProvider>
    ),
  ],
} satisfies Meta<typeof Button>;
```

### Global decorator

```typescript
// .storybook/preview.ts
import type { Preview } from '@storybook/react';

const preview: Preview = {
  decorators: [
    (Story) => (
      <div style={{ margin: '3em' }}>
        <Story />
      </div>
    ),
  ],
};

export default preview;
```

### Using context inside a decorator

The second argument provides story context with `args`, `globals`, `hooks`, `parameters`, `viewMode`:

```typescript
const preview: Preview = {
  decorators: [
    (Story, context) => {
      const { parameters } = context;
      if (parameters.pageLayout === 'centered') {
        return (
          <div style={{ display: 'grid', placeItems: 'center', height: '100vh' }}>
            <Story />
          </div>
        );
      }
      return <Story />;
    },
  ],
};
```

### JSX decorators in SolidJS

SolidJS uses fine-grained reactivity. When args or globals change, Storybook re-runs decorators and story functions (similar to React). JSX decorators that re-run can leave duplicate DOM nodes in the canvas. Use `createJSXDecorator` for decorators that return JSX. The decorator runs once per story mount; `context.globals` and `context.args` are reactive stores, so bindings in JSX still update without re-running the decorator. For side effects that should run on every story update (for example, syncing `document.body` when globals change), use `createDecorator` from `storybook-solidjs-vite` instead.

```tsx
// .storybook/preview.tsx
import { createJSXDecorator } from 'storybook-solidjs-vite';

export const withLayout = createJSXDecorator((Story, context) => (
  <main data-theme={context.globals.theme}>
    <Story />
  </main>
));
```

## Notes

- Source: https://storybook.js.org/docs/writing-stories/decorators (storybookjs/storybook tag v11.0.3, `docs/writing-stories/decorators.mdx`, retrieved 2026-12-10). v11 adds the SolidJS section above and removes `argTypes` from (and lists `hooks` in) the official story context property list.

- Execution order: global decorators run first (outermost), then component decorators, then story decorators (innermost).
- Multiple decorators in an array are applied from last to first (outermost-to-innermost left-to-right).
- The Source Doc Block works best when decorators are kept separate from the story implementation.

## Related

- [Parameters](./parameters.md)
- [Args](./args.md)
