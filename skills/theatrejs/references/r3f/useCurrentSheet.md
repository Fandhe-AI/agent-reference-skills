# useCurrentSheet

Hook that returns the `ISheet` instance from the nearest ancestor `SheetProvider`. Useful for triggering playback or accessing the sheet inside a component tree without prop drilling.

## Signature / Usage

```tsx
import { useCurrentSheet } from '@theatre/r3f'
import { useEffect } from 'react'

function SceneController() {
  const sheet = useCurrentSheet()

  useEffect(() => {
    sheet?.project.ready.then(() => {
      sheet.sequence.play({ iterationCount: Infinity, range: [0, 2] })
    })
  }, [sheet])

  return null
}
```

## Notes

- The declared type is `ISheet | undefined`, but calling it outside a `SheetProvider` throws `No sheet found. You need to add a <SheetProvider> higher up in the tree.`
- Imported from `@theatre/r3f`, not `@theatre/react`
- Gives access to `sheet.sequence` for controlling playback (`.play()`, `.pause()`, `.position`)
- Source: https://unpkg.com/@theatre/r3f@0.7.2/dist/main/SheetProvider.d.ts (fetched 2026-12-24) and https://unpkg.com/@theatre/r3f@0.7.2/dist/index.esm.js

## Related

- [SheetProvider.md](./SheetProvider.md)
- [useVal.md](./useVal.md)
