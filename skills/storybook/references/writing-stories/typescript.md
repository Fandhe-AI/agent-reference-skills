# TypeScript

Writing type-safe stories using Storybook's built-in TypeScript support with `Meta`, `StoryObj`, and the `satisfies` operator.

## Overview / Signature

```typescript
import type { Meta, StoryObj } from '@storybook/your-framework';
import { Button } from './Button';

const meta = {
  component: Button,
} satisfies Meta<typeof Button>;

export default meta;

type Story = StoryObj<typeof meta>;
```

Both `Meta<T>` and `StoryObj<T>` accept either the component type (`typeof Button`) or the component's props type directly.

## Usage

### Basic story definition

```typescript
export const Basic = {} satisfies Story;

export const Primary = {
  args: {
    primary: true,
  },
} satisfies Story;
```

### Custom args with intersection types

For stories that need non-component props (e.g., a `footer` slot):

```typescript
type PagePropsAndCustomArgs = React.ComponentProps<typeof Page> & {
  footer?: string;
};

const meta = {
  component: Page,
  render: ({ footer, ...args }) => (
    <Page {...args}>
      <footer>{footer}</footer>
    </Page>
  ),
} satisfies Meta<PagePropsAndCustomArgs>;
```

## Notes

- **`satisfies` operator (TypeScript 4.9+)** is preferred over type annotation (`const meta: Meta<...>`) because it provides stricter inference, catches missing required args, and correctly links `meta` to derived `StoryObj` types.
- No configuration is required — Storybook ships with TypeScript support out of the box.
- Benefits: editor autocomplete for props, type errors on missing required props, auto-generated Controls table.
- [CSF 4](./csf.md) provides significantly improved TypeScript support over earlier versions of CSF: it infers component types automatically and requires no explicit typing for most cases. It is recommended for all new TypeScript stories (React, Vue, Angular, Web Components, Svelte, SolidJS). The `Meta` / `StoryObj` sections on this page describe CSF 3.
- In CSF 4, the component's props are already inferred, so for args that are not component props pass only the type of your custom args to `preview.type<{ args: ... }>()` (see [CSF API](./csf-api.md#previewtypemeta)); the intersection type above applies to CSF 3.
- CSF 4 adds support for generic Vue components (`<script lang="ts" setup generic="T">`): pass the type parameter directly to the component. For Svelte generic components (`<script lang="ts" generics="T">`), pass the type argument directly, e.g. `component: GenericList<{ id: number; name: string }>` in `preview.meta`. In Svelte CSF 4, `preview.meta` infers args from the component props and a story must set every required prop that the meta doesn't; use `meta.type` to add args that only some stories use.
- Angular: CSF 4 infers types for Angular components, but the inferred types are optional (`Partial<T>`), so required props are not enforced. CSF 3 offers basic TypeScript support for Angular but does not infer component types.
- Web components: CSF 4 infers types only if the custom element is declared in the global `HTMLElementTagNameMap` interface; CSF 3 does not infer component types and provides no type generics for `Meta` and `StoryObj`.
- Source: https://storybook.js.org/docs/writing-stories/typescript (storybookjs/storybook tag v11.0.3, `docs/writing-stories/typescript.mdx`, retrieved 2026-12-10). v11 documents the CSF 3 `Meta` / `StoryObj` section as "Typing CSF 3 stories" and links CSF 3 to the Storybook 10 docs.

## Related

- [Args](./args.md)
- [Multiple Components](./multiple-components.md)
- [Play Function](./play-function.md)
