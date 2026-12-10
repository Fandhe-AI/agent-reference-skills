# Args

Dynamic inputs passed to components as a plain JavaScript object, enabling interactive prop modification via Controls without changing component code.

## Overview

Args are Storybook's mechanism for defining component inputs. They replace hardcoded props and integrate with the Controls addon to allow runtime modifications. Args can be defined at three levels: story, component (meta), and global.

## Usage

### Story-level args

```typescript
// Button.stories.ts
import type { Meta, StoryObj } from '@storybook/react';
import { Button } from './Button';

const meta = { component: Button } satisfies Meta<typeof Button>;
export default meta;

type Story = StoryObj<typeof meta>;

export const Primary: Story = {
  args: {
    primary: true,
    label: 'Button',
  },
};
```

### Component-level args (meta)

```typescript
const meta = {
  component: Button,
  args: {
    // applied to all stories in this file
    primary: true,
  },
} satisfies Meta<typeof Button>;
```

### Global args

```typescript
// .storybook/preview.ts
import type { Preview } from '@storybook/react';

const preview: Preview = {
  args: { theme: 'light' },
};

export default preview;
```

### Args composition

```typescript
export const Secondary: Story = {
  args: {
    ...Primary.args,
    primary: false,
  },
};
```

### Updating args from within a component (`useArgs`)

```typescript
import { useArgs } from 'storybook/preview-api';

export const Controlled: Story = {
  render: function Render(args) {
    const [{ isChecked }, updateArgs] = useArgs();
    return (
      <Checkbox
        {...args}
        onChange={() => updateArgs({ isChecked: !isChecked })}
      />
    );
  },
};
```

### Mapping complex values

Use `argTypes.mapping` to convert simple Control values (e.g., strings) to complex types (e.g., JSX elements):

```typescript
const meta = {
  component: MyComponent,
  argTypes: {
    icon: {
      mapping: {
        'check': <CheckIcon />,
        'cross': <CrossIcon />,
      },
    },
  },
} satisfies Meta<typeof MyComponent>;
```

### Setting args from within a story (Svelte CSF)

Interactive components often need to be controlled by their containing component or page to respond to events, modify their state, and reflect those changes in the UI. In a Svelte CSF file, keep the value in `$state` in the module script (`<script module>`) and pass it to the `args` of the `Story` component. When the state changes, Storybook updates the arg and the story renders the new value. The Controls panel shows the new value; if you change the arg in the Controls panel, the story uses your value until the state changes again.

```svelte title="Checkbox.stories.svelte"
<script module lang="ts">
  import preview from '../.storybook/preview';

  import Checkbox from './Checkbox.svelte';

  const { Story } = preview.meta({
    title: 'Inputs/Checkbox',
    component: Checkbox,
  });

  // 👇 Storybook updates the args of the story when this state changes
  let isChecked = $state(false);

  function onChange() {
    isChecked = !isChecked;
  }
</script>

<Story name="Example" args={{ isChecked, label: 'Try Me!', onChange }} />
```

## Notes

- Args merge across levels: story args override meta args, which override global args.
- URL query parameters can set initial arg values; values are limited to alphanumeric characters, spaces, underscores, and dashes. Values set this way are not stored in the URL, so they are lost when the page is reloaded and are not included when you share the story's URL.
  - Source inconsistency: the official page says this, but an `args` query parameter you type into the URL stays in that URL, so reloading or sharing that URL reapplies it. Read the sentence as: arg changes made later (for example in Controls) are not written back to the URL.
- Svelte CSF: only the `args` of the `Story` component follow state. Storybook reads the `args` of `defineMeta` and `preview.meta` once, so a later change to state passed there does not update the stories. To use state in every story of a file, read it directly in a `template` snippet instead of passing it as an arg.
- Source: https://storybook.js.org/docs/writing-stories/args (storybookjs/storybook tag v11.0.3, `docs/writing-stories/args.mdx`, retrieved 2026-12-10)
- Do not mix `useArgs` with React hooks (`useState`, `useEffect`) inside render functions — side effects will bypass Storybook's context.

## Related

- [Parameters](./parameters.md)
- [Decorators](./decorators.md)
