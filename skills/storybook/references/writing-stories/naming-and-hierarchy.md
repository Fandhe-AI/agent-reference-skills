# Naming and Hierarchy

Controls how stories are organized and sorted in the Storybook sidebar using implicit (file-system) or explicit (`title`) structuring.

## Overview / Signature

Story hierarchy is built from: **Category / Folder / Component / Docs / Story**.

Titles can be set explicitly via the `title` field in the CSF meta object, or derived implicitly from the file path.

## Usage

### Explicit title with grouping

Use `/` as a separator to create nested groups:

```typescript
const meta = {
  title: 'Design System/Atoms/Button',
  component: Button,
} satisfies Meta<typeof Button>;
```

### Flat (ungrouped) title

```typescript
const meta = {
  title: 'Button',
  component: Button,
} satisfies Meta<typeof Button>;
```

### Sorting stories (`storySorts` in `.storybook/main.ts`)

```ts
// .storybook/main.ts
// Replace your-framework with the framework you are using (e.g., react-vite, nextjs, nextjs-vite)
import { defineMain } from '@storybook/your-framework/node';

export default defineMain({
  framework: '@storybook/your-framework',
  stories: ['../src/**/*.mdx', '../src/**/*.stories.@(js|jsx|mjs|ts|tsx)'],
  storySorts: [
    (a, b) => (a.id === b.id ? 0 : a.id.localeCompare(b.id, undefined, { numeric: true })),
  ],
});
```

### Sorter configuration object

A sorter can also be a configuration object (an entry of `storySorts`):

```typescript
{
  method: 'alphabetical',    // 'alphabetical' or default import order
  order: ['Intro', 'Pages', ['Home', 'Login', 'Admin'], 'Components'],
  includeNames: false,       // include story name in sort (default: false)
  locales: 'en-US',          // locale for string comparison
}
```

### Wildcard `*` for unmatched categories

```typescript
{
  order: ['Intro', 'Pages', 'Components', '*', 'WIP'],
}
```

### Combining sorters

When `storySorts` lists several sorters, each one only decides the order of the stories that the sorters before it consider equal. The following shows `Intro` and `Components` first and sorts all other stories alphabetically:

```ts
storySorts: [{ order: ['Intro', 'Components'] }, { method: 'alphabetical' }],
```

## Notes

- Source: https://storybook.js.org/docs/writing-stories/naming-components-and-hierarchy (storybookjs/storybook tag v11.0.3, `docs/writing-stories/naming-components-and-hierarchy.mdx`, retrieved 2026-12-10). v11 documents sorting with `storySorts` in the main config (docs/api/main-config/main-config-story-sorts.mdx) instead of `parameters.options.storySort` in the preview file; the v11 migration guide lists an automigration `story-sort-to-main` that moves `parameters.options.storySort` from the preview to `storySorts` in main. The sort function can also use the `title`, `name`, and import path.

- **Single-story hoisting**: if a component has only one story whose display name matches the component name, the story is promoted to replace the parent node in the sidebar.
- Story export names are auto "start cased" (`myStory` → `"My Story"`).
- The `order` array and `method` are independent; stories sort first by `order`, then by `method`.
- Nested arrays in `order` define sub-ordering within a group.

## Related

- [Tags](./tags.md)
- [Parameters](./parameters.md)
