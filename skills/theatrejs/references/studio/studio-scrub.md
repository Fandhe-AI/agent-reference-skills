# studio.scrub

Creates a scrub interface that accumulates multiple property captures into a single undoable action. Useful for continuous interactions like dragging.

## Signature / Usage

Declared as a member of `IStudio`; call it on the `studio` instance.

```ts
scrub(): IScrub;
debouncedScrub(threshhold: number): Pick<IScrub, 'capture'>;
```

```ts
import studio from '@theatre/studio'

const scrub = studio.scrub()

// called repeatedly during a drag
scrub.capture(({ set }) => {
  set(obj.props.x, currentX)
})

// finalise as one undo entry
scrub.commit()
// or discard all changes
// scrub.discard()
// or revert to the state before the first capture
// scrub.reset()
```

```ts
const scrub = studio.scrub()
scrub.capture(({set}) => {
  set(obj.props.x, 10) // set the value of obj.props.x to 10
})

// half a second later...
scrub.capture(({set}) => {
  set(obj.props.y, 11) // set the value of obj.props.y to 11
  // note that since we're not setting obj.props.x, its value reverts back to its old value (ie. not 10)
})
```

## Options / Props

### IScrub methods

| Name | Type | Description |
|------|------|-------------|
| `capture(fn)` | `(fn: (api: { set }) => void) => void` | Records a set of changes; replaces any previous capture in this scrub |
| `commit()` | `() => void` | Finalizes all captures as a single undo level |
| `reset()` | `() => void` | Clears all captured operations but keeps the scrub open |
| `discard()` | `() => void` | Destroys the scrub; captured changes are abandoned |

## Notes

- Multiple `capture()` calls on the same scrub do **not** create multiple undo entries — only `commit()` creates one
- The capture API only has `set` (no `unset`)
- `studio.debouncedScrub(threshhold)` returns a scrub with only `capture`; it commits automatically `threshhold` milliseconds after the last capture
- `reset()` reverts values to what they were before the first `capture()` in this scrub
- After `commit()` or `discard()`, the scrub object should not be reused
- Source: https://unpkg.com/@theatre/studio@0.7.2/dist/index.d.ts (fetched 2026-12-24)

## Related

- [studio.transaction](./studio-transaction.md)
