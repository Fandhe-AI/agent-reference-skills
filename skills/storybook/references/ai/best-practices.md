# Best practices for using Storybook with AI

How to write stories and docs so agents reading the generated manifests can reuse your components correctly.

## Signature / Usage

Component summary/description and story summary via JSDoc (React):

```ts
/**
 * Button is used for user interactions that do not navigate to another route.
 * For navigation, use [Link](?path=/docs/link--default) instead.
 *
 * @summary for user interactions that do not navigate to another route
 */
export const Button = // ...
```

```js
/**
 * Primary buttons are used for the main action in a view.
 * There should not be more than one primary button per view.
 *
 * @summary for the main action in a view
 */
export const Primary = {
  args: { primary: true },
};
```

SolidJS (TSX) component summary:

```tsx
/**
 * Button is used for user interactions that do not navigate to another route.
 * For navigation, use [Link](?path=/docs/link--default) instead.
 *
 * @summary for user interactions that do not navigate to another route
 */
export function Button(props: ButtonProps) {
  // ...
}
```

Docs summary and manifest exclusion:

```mdx
import { Meta } from '@storybook/addon-docs/blocks';

<Meta
  title="Design Tokens/Colors"
  summary="A list of our color tokens, their usages, and guidelines for using them."
/>
```

## Notes

- Applies to skills, the MCP server, and published Storybooks: all read the generated manifests. The v10 "preview" notice is gone in v11. Not available for frameworks that generate no manifests.
- Stories: demonstrate one concept or use case each, and describe the "why". The manifest evaluates the final rendered story with all args and decorators applied.
- Component description: placed as JSDoc above the export; the agent receives the `@summary` if present, otherwise a truncated description. Markdown is allowed.
- Story descriptions: the agent sees the first three stories with a code snippet in full (every story with a snippet if no component API details were extracted). For each other story it receives the summary if present, otherwise the first 90 characters of the description (v10: 60 characters).
- JSDoc may also be written above the `meta` declaration in the stories file (React, Vue, SolidJS); if both have a description, the one on `meta` is used. Useful for components whose source you can't or shouldn't edit.
- Prop descriptions: JSDoc on props (e.g. `/** The icon to render before the button text */`).
- React: Storybook uses server-side docgen by default for accurate prop information. If you opt out with `docgenServer: false`, the `reactDocgen` option selects the legacy builder-based parser (v10 recommended `react-docgen-typescript`).
- Vue `<script setup>`: attach the docblock to a `defineOptions()` call.
- Docs content: the docs manifest comes from static analysis of MDX, so values not explicitly in the source (e.g. colors mapped from an imported module) are not included. Put relevant details directly in the MDX.
- Curation: too little or too much context hurts agent performance. Remove the `manifest` tag (`tags: ['!manifest']`) from stories, component meta, or MDX `Meta` to exclude them.
- Source: https://storybook.js.org/docs/ai/best-practices (Storybook v11.0.3, retrieved 2026-12-10).

## Related

- [Manifests](./manifests.md)
- [Connect your agent](./connect.md)
- [Component docs skill](./skill-component-docs.md)
