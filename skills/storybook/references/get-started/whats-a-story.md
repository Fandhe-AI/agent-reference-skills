# What's a Story?

A story captures the rendered state of a UI component; developers write multiple stories per component to describe all the interesting states it can support.

## Overview

Stories are written in **Component Story Format (CSF)**, an ES6 modules-based standard (CSF 4, with `preview.meta()` / `meta.story()`, is the format shown in Storybook 11 docs; CSF 3 default-export stories still work but are marked for future removal). Each named export in a `*.stories.ts` file is a story — an object that describes how to render the component in a specific state.

## Usage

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
```

## Notes

- The `args` property defines the component's input values and drives both the **Controls** panel (live editing) and the **Actions** panel (callback logging)
- Add new stories by exporting additional named objects from the same file
- Stories double as documentation and testing artifacts — running all stories catches visual regressions early
- Create new stories by copy/pasting an existing story file next to the component source and adjusting it, or by using the Controls panel to adjust a control value on a component that already has stories and saving the change as a new story. (The sidebar ➕ button for creating a story is no longer described in the Storybook 11 docs.)
- Svelte: stories are defined with a `Story` component using Svelte CSF, which ships with the Svelte frameworks (the separate community addon and the object-style CSF alternative are no longer described)
- Source: https://storybook.js.org/docs/get-started/whats-a-story (Storybook v11.0.3).

## Related

- [Setup](./setup.md)
- [Browse Stories](./browse-stories.md)
