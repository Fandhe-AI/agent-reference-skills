# storySorts

Sorts the stories in the sidebar. Without sorters, stories appear in the order in which they are imported.

## Type

```typescript
type storySorts = (StorySortConfig | StorySortOrder | StorySortFn)[];
```

Default: `[]`

## Signature / Usage

```ts
// .storybook/main.ts
// Replace your-framework with the framework you are using (e.g., react-vite, nextjs, nextjs-vite)
import { defineMain } from '@storybook/your-framework/node';

export default defineMain({
  framework: '@storybook/your-framework',
  stories: ['../src/**/*.mdx', '../src/**/*.stories.@(js|jsx|mjs|ts|tsx)'],
  storySorts: [{ order: ['Intro', 'Components'] }, { method: 'alphabetical' }],
});
```

Each sorter compares two stories. When a sorter considers two stories equal, the next sorter decides their order. In the example above, `Intro` and `Components` come first, and the alphabetical sorter orders every other story.

Presets and addons can add sorters too. Storybook applies `storySorts` like other preset fields, so a preset receives the sorters defined so far and returns the new list:

```js
// my-addon/preset.js
export const storySorts = (existing = []) => [...existing, { method: 'alphabetical' }];
```

To give your own sorters precedence over those added by addons (the main configuration is applied after all addons), write `storySorts` as a function and put yours first:

```js
// .storybook/main.ts
// Replace your-framework with the framework you are using (e.g., nextjs-vite, sveltekit, etc.)
import { defineMain } from '@storybook/your-framework/node';

export default defineMain({
  storySorts: (existing = []) => [{ order: ['Intro'] }, ...existing],
});
```

## Options / Props

### `StorySortConfig`

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `includeNames` | `boolean` | `false` | Whether to compare story names as well as titles |
| `locales` | `string` | system locale | The locale to use for alphabetical sorting |
| `method` | `'alphabetical' \| 'configure'` | — | `'alphabetical'` sorts the stories not listed in `order` alphabetically; `'configure'` keeps them in import order |
| `order` | `StorySortOrder` | — | The titles to show first, in the given order |

### `StorySortOrder`

```ts
type StorySortOrder = (string | StorySortOrder)[];
```

An array is shorthand for `{ order: [...] }`. A nested array orders the second level of the title before it, as in `['Intro', 'Pages', ['Home', 'Login'], 'Components']`. A `'*'` entry marks where all unlisted stories go.

### `StorySortFn`

```ts
type StorySortFn = (a: IndexEntry, b: IndexEntry) => number;
```

A comparator like the one passed to `Array.prototype.sort`. It receives two story index entries, each with an `id`, `title`, `name`, and `importPath`, and returns a negative number, zero, or a positive number. The comparator runs in Node.js when Storybook builds the story index, so it cannot use browser APIs.

## Notes

- New in Storybook 11. The `story-sort-to-main` automigration moves `parameters.options.storySort` from the preview to `storySorts` in main
- Source: https://storybook.js.org/docs/api/main-config/main-config-story-sorts (Storybook v11.0.3, retrieved 2026-12-10)

## Related

- [parameters.md](../parameters.md)
- [stories.md](./stories.md)
