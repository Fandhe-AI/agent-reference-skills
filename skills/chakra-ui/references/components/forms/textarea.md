# Textarea

Multi-line text input field with optional auto-resize behavior.

## Import

```tsx
import { Textarea } from "@chakra-ui/react"
```

## Usage

```tsx
<Textarea placeholder="Enter description..." size="md" variant="outline" />
```

## Props

| Prop | Type | Default | Description |
|------|------|---------|-------------|
| `size` | `"xs" \| "sm" \| "md" \| "lg" \| "xl"` | `"md"` | The size of the textarea |
| `variant` | `"outline" \| "subtle" \| "flushed"` | `"outline"` | The visual variant |
| `colorPalette` | `string` | `"gray"` | The color palette |
| `autoresize` | `boolean` | `false` | Whether the textarea grows to fit content |
| `disabled` | `boolean` | — | Whether the textarea is disabled |
| `readOnly` | `boolean` | — | Whether the textarea is read-only |
| `invalid` | `boolean` | — | Whether the textarea is invalid |
| `rows` | `number` | — | Number of visible text lines |

## Variants / Sizes

- **sizes**: `xs`, `sm`, `md`, `lg`, `xl`
- **variants**: `outline`, `subtle`, `flushed`

## Notes

- Set `autoresize` to `true` to automatically expand the textarea height as content grows.
- Wrap with `Field.Root` for accessible label and error message associations.
- Browsers on iOS don't support resizing a textarea, so the resize handle isn't shown and the textarea can't be dragged to a new size there. Use `autoresize` if the textarea should grow with its content on mobile.
- Source: https://github.com/chakra-ui/chakra-ui/blob/acb492e5fb7aa191581c806a29b046c96397d895/apps/www/content/docs/components/textarea.mdx (docs on `main`, retrieved 2026-12-26)

## Related

- [input.md](./input.md)
- [editable.md](./editable.md)
- [field.md](./field.md)
