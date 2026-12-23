# Signature Pad

Enables users to draw signatures using an interactive drawing surface, useful for digital signature capture in forms and applications.

## Anatomy

- `Root` — main container wrapper
- `Label` — associated label element
- `Control` — drawing area container
- `Segment` — SVG canvas for signature rendering
- `Guide` — visual guide element
- `ClearTrigger` — button to reset the signature
- `HiddenInput` — form submission support

## Signature / Usage

```tsx
import { SignaturePad } from '@ark-ui/react/signature-pad'

<SignaturePad.Root>
  <SignaturePad.Label />
  <SignaturePad.Control>
    <SignaturePad.Segment />
    <SignaturePad.ClearTrigger />
    <SignaturePad.Guide />
  </SignaturePad.Control>
</SignaturePad.Root>
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `defaultPaths` | `Path[]` | Initial signature paths |
| `disabled` | `boolean` | Disable drawing capability |
| `readOnly` | `boolean` | Prevent modifications |
| `invalid` | `boolean` | Marks the signature pad as invalid (5.40.2) |
| `onDraw` / `onDrawEnd` | `function` | Drawing event callbacks |
| `drawing` | `object` | Configure brush size and pressure simulation |
| `name` | `string` | Form field identification |

## Notes

- Context API exposes `empty`, `drawing`, `paths`, and methods like `getDataUrl()` and `clear()`
- Combine with `RootProvider` + `useSignaturePad` hook for external state control
- When used via Chakra UI v3, import from `@chakra-ui/react` instead; Chakra adds `size` / `variant` / `colorPalette` props.
- 5.40.2: `invalid` sets `data-invalid` on the parts and `aria-invalid` on the control. It is also picked up from `Field.Root`.
- 5.40.2: `data-readonly` is set on the root, control and clear trigger, and the clear trigger no longer erases the signature when `readOnly` is set.
- Source: https://ark-ui.com/docs/components/signature-pad (Ark UI @ark-ui/react 5.40.3, fetched 2026-12-23)
- Source: https://github.com/chakra-ui/ark/blob/8ba3f39d38cc5dfcd9b0b7c0f0135911d0e8e215/packages/react/CHANGELOG.md (@ark-ui/react 5.40.3, fetched 2026-12-23)

## Related

- [Field](./field.md)
