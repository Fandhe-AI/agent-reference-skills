# tags

Defines custom tags for stories or modifies default behavior of built-in tags.

## Type

```typescript
type tags = {
  [tagName: string]: {
    defaultFilterSelection?: 'include' | 'exclude';
    hideFromSidebar?: boolean;
    hideFromAutodocs?: boolean;
    hideFromFilterPanel?: boolean;
  }
}
```

## Usage

```typescript
// .storybook/main.ts
import type { StorybookConfig } from '@storybook/your-framework';

const config: StorybookConfig = {
  framework: '@storybook/your-framework',
  stories: ['../src/**/*.mdx', '../src/**/*.stories.@(js|jsx|mjs|ts|tsx)'],
  tags: {
    experimental: {
      defaultFilterSelection: 'exclude',
    },
  },
};

export default config;
```

## Options

| Name | Type | Description |
|------|------|-------------|
| `[tagName]` | `string` | Tag name (built-in or custom); must be a static string |
| `defaultFilterSelection` | `'include' \| 'exclude'` | Default filter state in the sidebar |
| `hideFromSidebar` | `boolean` | Remove stories with this tag from the sidebar; the filter menu cannot bring them back (stronger than `defaultFilterSelection: 'exclude'`, which the user can clear) |
| `hideFromAutodocs` | `boolean` | Remove stories with this tag from autodocs pages |
| `hideFromFilterPanel` | `boolean` | Hide this tag from the sidebar filter menu; stories with the tag stay visible unless `hideFromSidebar` or `hideFromAutodocs` also applies |

## Notes

- Tags are used for filtering stories in the Storybook sidebar
- This configuration applies globally across the entire Storybook instance
- When `defaultFilterSelection` is omitted, the tag has no default selection behavior
- A hidden tag can still be an active filter when `defaultFilterSelection` or the URL selects it; the menu then shows an active-filter count and no checkbox for that tag. Do not combine `hideFromFilterPanel` with a default or URL selection for the same tag
- Per the Storybook 11 migration guide, `sidebar.filters` in `.storybook/manager` is replaced by the `hideFromSidebar` tag option or `setFilter`, and the `tag-filter-api` automigration renames the tag options `excludeFromSidebar` and `excludeFromDocsStories`
- Source: https://storybook.js.org/docs/api/main-config/main-config-tags (Storybook v11.0.3, retrieved 2026-12-10)
