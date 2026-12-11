# Basic Story

Define a component's renderable states using Component Story Format (CSF 3). Storybook 11 docs present CSF 4 first (shown second below); CSF 3 still works but is marked for removal in a future version.

```typescript
import type { Meta, StoryObj } from '@storybook/your-framework';
import { Button } from './Button';

const meta = {
  component: Button,
} satisfies Meta<typeof Button>;

export default meta;
type Story = StoryObj<typeof meta>;

export const Primary: Story = {
  args: {
    primary: true,
    label: 'Button',
  },
};

export const Secondary: Story = {
  args: {
    primary: false,
    label: 'Button',
  },
};
```

The same stories in CSF 4 (`preview.meta()` / `meta.story()`, the primary form in the Storybook 11 docs):

```typescript
import preview from '../.storybook/preview';

import { Button } from './Button';

const meta = preview.meta({
  component: Button,
});

export const Primary = meta.story({
  args: {
    primary: true,
    label: 'Button',
  },
});

export const Secondary = meta.story({
  args: {
    primary: false,
    label: 'Button',
  },
});
```

## Notes

- The default export (`meta`) describes the component; named exports are individual stories
- `args` map to component props (React props, Vue props, Angular `@Input`, etc.)
- Each story appears as a separate entry in the Storybook sidebar
- CSF 4 needs a `.storybook/preview` that uses `definePreview` (see `references/get-started/setup.md`); upgrade existing CSF 3 files with `npx storybook automigrate csf-factories`
- Story files (`*.stories.ts`) are excluded from production bundles automatically
