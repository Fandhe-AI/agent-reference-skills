# studio.transaction

Executes a batch of property changes as a single undoable action. Rolls back automatically if an error is thrown inside the callback.

## Signature / Usage

Declared as a member of `IStudio`; call it on the `studio` instance.

```ts
transaction(fn: (api: ITransactionAPI) => void): void;
```

```ts
import studio from '@theatre/studio'

studio.transaction(({ set, unset }) => {
  set(obj.props.x, 10)
  set(obj.props.y, 20)
  unset(obj.props.z)
})
```

## Options / Props

### Callback API

| Name | Type | Description |
|------|------|-------------|
| `set(pointer, value)` | `(pointer: Pointer<V>, value: V) => void` | Sets the value of a prop by its pointer; the value is treated as a deep partial |
| `unset(pointer)` | `(pointer: Pointer<V>) => void` | Reverts a prop to its default value |
| `__experimental_forgetObject(object)` | `(object) => void` | Experimental: forget the object's overrides and sequenced props |
| `__experimental_forgetSheet(sheet)` | `(sheet) => void` | Experimental: forget the sheet |

## Notes

- All changes inside one `transaction()` call appear as a **single undo level** in Studio
- If an error is thrown inside `fn`, all changes within that transaction are rolled back
- For incremental changes (e.g., dragging a slider) use `studio.scrub()` instead to avoid creating many undo entries
- Source: https://unpkg.com/@theatre/studio@0.7.2/dist/index.d.ts (fetched 2026-12-24)

## Related

- [studio.scrub](./studio-scrub.md)
- [studio.selection](./studio-selection.md)
