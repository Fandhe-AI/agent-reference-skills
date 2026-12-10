# Code Panel

Displays a story's source code in the canvas view, with arg values substituted inline — replacing the discontinued Storysource addon from Storybook 9.

## Overview

The code panel renders the same snippet as the `Source` doc block used in Autodocs pages. It is enabled by default when `@storybook/addon-docs` is installed (Storybook 11) and can be toggled at global, component, or story level via the `docs.codePanel` parameter.

## Usage

### Disable globally

```typescript
// .storybook/preview.ts
import type { Preview } from '@storybook/your-framework';

const preview: Preview = {
  parameters: {
    docs: {
      codePanel: false,
    },
  },
};

export default preview;
```

### Enable or disable per component (`true` or `false`)

```typescript
const meta = {
  component: Button,
  parameters: {
    docs: {
      codePanel: true,
    },
  },
} satisfies Meta<typeof Button>;
```

### Disable for a specific story

```typescript
export const Secondary: Story = {
  args: {
    children: 'Button',
    variant: 'secondary',
  },
  parameters: {
    docs: {
      codePanel: false,
    },
  },
};
```

## Options

| Parameter | Type | Description |
|-----------|------|-------------|
| `docs.codePanel` | `boolean` | Show or hide the code panel for the canvas view (default: shown when `@storybook/addon-docs` is installed) |

## Notes

- The code panel uses the same snippet and configuration as the `Source` doc block; customizing `parameters.docs.source` also affects the code panel output.
- Supported across all frameworks (React, Vue, Angular, Web Components, Svelte, etc.).
- Before Storybook 11 the panel had to be enabled by setting `parameters.docs.codePanel` to `true`; Storybook 11 enables it by default and the official snippet now shows disabling it.
- Introduced in Storybook 9 as a built-in replacement for the `@storybook/addon-storysource` addon.
- Source: https://storybook.js.org/docs/writing-docs/code-panel (Storybook v11.0.3).

## Related

- [Doc Blocks](./doc-blocks.md)
- [Autodocs](./autodocs.md)
