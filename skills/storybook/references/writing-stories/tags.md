# Tags

A categorization system that controls which stories appear in the sidebar, test runs, and documentation pages.

## Overview / Signature

### Built-in tags

| Tag | Default | Purpose |
|-----|---------|---------|
| `dev` | Yes | Rendered in Storybook's sidebar |
| `manifest` | Yes | Included in component/docs manifests, on the frameworks that generate them |
| `test` | Yes | Included in Vitest addon runs |
| `autodocs` | No | Included on the docs page |
| `play-fn` | Auto | Applied to stories that have a `play` function |
| `test-fn` | Auto | Applied to stories defined with the experimental `.test` method on CSF 4 |

## Usage

### Apply tags at component level

```typescript
const meta = {
  component: Button,
  tags: ['autodocs'],
} satisfies Meta<typeof Button>;
```

### Apply tags at story level

```typescript
export const ExperimentalStory: Story = {
  tags: ['experimental'],
};
```

### Remove inherited tags with `!` prefix

```typescript
export const ExperimentalStory: Story = {
  tags: ['!stable', 'experimental'],
};
```

### Custom tag definition (`.storybook/main.ts`)

```typescript
const config: StorybookConfig = {
  framework: '@storybook/your-framework',
  stories: ['../src/**/*.stories.@(js|jsx|ts|tsx)'],
  tags: {
    experimental: {
      defaultFilterSelection: 'exclude', // or 'include'
    },
  },
};
```

### Global tags (`.storybook/preview.ts`)

```typescript
const preview: Preview = {
  tags: ['autodocs'],
};
```

### Common recipes

**Docs-only — exclude from sidebar:**
```typescript
const meta = {
  component: Button,
  tags: ['autodocs', '!dev'],
} satisfies Meta<typeof Button>;
```

**Test individual variants but only display combo story:**
```typescript
export const Variant1: Story = {
  tags: ['!dev', '!autodocs'],
  args: { variant: 1 },
};

export const Combo: Story = {
  tags: ['!test'],
  render: () => <Button variant={1} />,
};
```

### Tags on docs pages

The autodocs page of a component and the MDX pages attached to it with `<Meta of={...} />` get their tags like one more story in the CSF file: they inherit the tags of the project and of the meta. They don't inherit tags from the other stories in the file. For example, if a story removes `manifest`, the docs pages keep it; if the meta removes `manifest`, the stories and the attached MDX pages aren't in the manifest. To add an attached MDX page again, set the tag in its own `<Meta tags={['manifest']} />`. The autodocs page always has the `autodocs` tag.

### Hiding stories and tags (`.storybook/main.ts`)

Configure a tag in main config when the filter menu is the wrong tool:

```ts
tags: {
  internal: {
    hideFromSidebar: true,
    hideFromAutodocs: true,
    hideFromFilterPanel: true,
  },
}
```

`hideFromSidebar` removes matching stories from the sidebar, and clearing filters does not bring them back. `hideFromAutodocs` removes them from autodocs pages. `hideFromFilterPanel` hides the tag from the filter menu and leaves the stories visible.

Addons can register a filter function at runtime. A story or docs entry is shown only when every registered filter passes. Call `setFilter` with a function that always returns true to stop filtering for that id:

```ts
// .storybook/manager.ts
import { addons } from 'storybook/manager-api';

addons.register('internal-stories', (api) => {
  void api.setFilter('internal-stories', (item) => !item.tags?.includes('internal'));
});
```

## Notes

- Source: https://storybook.js.org/docs/writing-stories/tags (storybookjs/storybook tag v11.0.3, `docs/writing-stories/tags.mdx`, retrieved 2026-12-10). v11: the `test` tag description refers only to the Vitest addon (the test runner is no longer listed); `sidebar.filters` and `experimental_setFilter` were removed in Storybook 11 (see MIGRATION.md, "Tag filtering API": https://github.com/storybookjs/storybook/blob/next/MIGRATION.md#tag-filtering-api).

- Tags are inherited from global → component → story; use the `!` prefix to remove an inherited tag.
- Sidebar filtering shows stories that contain **any** of the selected tags.
- `defaultFilterSelection` in `main.ts` controls whether custom tags are included or excluded by default in the filter UI.

## Related

- [Parameters](./parameters.md)
- [Play Function](./play-function.md)
- [Naming and Hierarchy](./naming-and-hierarchy.md)
