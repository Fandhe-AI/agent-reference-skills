# useDisclosure

Used to manage the open and closed state of a component.

## Signature / Usage

The `useDisclosure` hook returns the open state and functions to open, close,
and toggle it.

```tsx
import { useDisclosure } from "@chakra-ui/react"
```

```tsx
const { open, onOpen, onClose, onToggle } = useDisclosure()
```

### Demo

```tsx
"use client"

import { Box, Button, Stack, useDisclosure } from "@chakra-ui/react"
import { useId } from "react"

export const UseDisclosureBasic = () => {
  const { open, onToggle } = useDisclosure()
  const detailsId = useId()

  return (
    <Stack align="flex-start">
      <Button
        variant="outline"
        size="sm"
        aria-controls={detailsId}
        aria-expanded={open}
        onClick={onToggle}
      >
        {open ? "Hide details" : "Show details"}
      </Button>
      <Box id={detailsId} hidden={!open} p="4" borderWidth="1px" rounded="l2">
        Additional details
      </Box>
    </Stack>
  )
}
```

### Examples

#### Dialog

Pass `open` to the dialog, and call `onOpen` or `onClose` from `onOpenChange`.

```tsx
"use client"

import {
  Button,
  CloseButton,
  Dialog,
  Portal,
  useDisclosure,
} from "@chakra-ui/react"

export const UseDisclosureWithDialog = () => {
  const { open, onOpen, onClose } = useDisclosure()

  return (
    <>
      <Button variant="outline" size="sm" onClick={onOpen}>
        Open Dialog
      </Button>
      <Dialog.Root
        open={open}
        onOpenChange={({ open: nextOpen }) => (nextOpen ? onOpen() : onClose())}
      >
        <Portal>
          <Dialog.Backdrop />
          <Dialog.Positioner>
            <Dialog.Content>
              <Dialog.Header>
                <Dialog.Title>Dialog Title</Dialog.Title>
              </Dialog.Header>
              <Dialog.Body>
                The dialog reads its open state from useDisclosure.
              </Dialog.Body>
              <Dialog.Footer>
                <Button variant="outline" onClick={onClose}>
                  Close
                </Button>
              </Dialog.Footer>
              <Dialog.CloseTrigger asChild>
                <CloseButton size="sm" />
              </Dialog.CloseTrigger>
            </Dialog.Content>
          </Dialog.Positioner>
        </Portal>
      </Dialog.Root>
    </>
  )
}
```

#### Controlled

Pass `open` to control the state from the parent. The returned functions call
`onOpen` and `onClose`, but don't change the value themselves.

```tsx
const [open, setOpen] = useState(false)

const disclosure = useDisclosure({
  open,
  onOpen: () => setOpen(true),
  onClose: () => setOpen(false),
})
```

## Options / Props

| Option        | Description                                    |
| ------------- | ---------------------------------------------- |
| `defaultOpen` | The initial open state. Defaults to `false`.   |
| `open`        | The controlled open state.                     |
| `onOpen`      | Called when `onOpen` or `onToggle` opens it.   |
| `onClose`     | Called when `onClose` or `onToggle` closes it. |

### Return value

| Value      | Description                                                |
| ---------- | ---------------------------------------------------------- |
| `open`     | Whether it's open.                                         |
| `onOpen`   | Opens it.                                                  |
| `onClose`  | Closes it.                                                 |
| `onToggle` | Opens it if closed, closes it if open.                     |
| `setOpen`  | Sets the open state without calling `onOpen` or `onClose`. |

## Notes

- `useDisclosure` is exported from `@chakra-ui/react` 3.38.0 (checked in `packages/react/src/hooks/use-disclosure.ts` at commit `f0387b6e8`).
- Source: https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/www/content/docs/utilities/use-disclosure.mdx (published at https://chakra-ui.com/docs/utilities/use-disclosure, fetched 2026-12-26).
- Demo code is verbatim from https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/compositions/src/examples/use-disclosure-basic.tsx, https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/compositions/src/examples/use-disclosure-with-dialog.tsx (added after the 3.38.0 tag, fetched 2026-12-26).

## Related

- [Dialog](../components/overlays/dialog.md)
- [useControllableState](./use-controllable-state.md)
