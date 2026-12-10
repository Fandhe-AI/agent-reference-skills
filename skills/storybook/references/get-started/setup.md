# Setup

Configure Storybook after installation: render component styles, handle build errors, and provide runtime context via decorators.

## Overview

After writing initial stories, three areas typically need configuration: CSS/styling, build-tool settings (Webpack/Babel), and component context providers (themes, routers, state).

## Usage

**Create a story file alongside your component** (`.stories.js`, `.stories.jsx`, `.stories.ts`, `.stories.tsx`, or `.stories.svelte`; CSF 4 shown, CSF 3 still works):

Adapted (not in the official docs): the CSF 3 comment about the default export is removed because the CSF 4 example below has no default export.

```typescript
import preview from '../.storybook/preview';

import { YourComponent } from './YourComponent';

const meta = preview.meta({
  component: YourComponent,
});

export const Basic = meta.story({
  args: {
    //👇 The args you need here will depend on your component
  },
});
```

**Wrap all stories with a context provider via `.storybook/preview.ts`:**

```typescript
import React from 'react';

// Replace your-framework with the framework you are using (e.g., react-vite, nextjs, nextjs-vite)
import { definePreview } from '@storybook/your-framework';

import { ThemeProvider } from 'styled-components';

export default definePreview({
  addons: [/* ... */],
  decorators: [
    (Story) => (
      <ThemeProvider theme="default">
        {/* 👇 Decorators in Storybook also accept a function. Replace <Story/> with Story() to enable it  */}
        <Story />
      </ThemeProvider>
    ),
  ],
});
```

## Notes

- CSS setup recipes are available for Tailwind CSS, Material UI, Vuetify, Styled Components, Emotion, Sass, Bootstrap, Less, and Vanilla-extract
- Build errors (Webpack/Babel) can be resolved via **Presets** (e.g. Ant Design) or custom Babel/Webpack configuration
- Serve static assets externally rather than bundling them inside stories for consistent availability
- Decorators defined in `preview.ts` apply globally to every story
- Adapted: the official snippet keeps a CSF 3 comment ("This default export determines where your story goes in the story list") above `preview.meta()`; it was removed because CSF 4 has no default export.
- Source: https://storybook.js.org/docs/get-started/setup (Storybook v11.0.3).

## Related

- [Install](./install.md)
- [What's a Story?](./whats-a-story.md)
