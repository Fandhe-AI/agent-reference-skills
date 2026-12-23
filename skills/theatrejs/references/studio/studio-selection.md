# studio.selection

Provides read and write access to the current selection of sheets and sheet objects in Studio.

## Signature / Usage

Declared as a member of `IStudio`; call it on the `studio` instance.

```ts
readonly selection: Array<ISheetObject<{}> | ISheet>;
onSelectionChange(fn: (s: Array<ISheetObject<{}> | ISheet>) => void): VoidFunction;
setSelection(selection: Array<ISheetObject<any> | ISheet>): void;
```

```ts
// Read current selection
console.log(studio.selection) // [ISheetObject, ISheet]

// Subscribe to selection changes
const unsubscribe = studio.onSelectionChange((newSelection) => {
  console.log(newSelection)
})

// Programmatically set selection
studio.setSelection([obj])
```

## Options / Props

### studio.selection

| Name | Type | Description |
|------|------|-------------|
| `studio.selection` | `Array<ISheet \| ISheetObject>` | Read-only array of currently selected items |

### studio.onSelectionChange

| Name | Type | Description |
|------|------|-------------|
| `callback` | `(selection: Array<ISheet \| ISheetObject>) => void` | Called whenever selection changes |
| returns | `() => void` | Unsubscribe function |

### studio.setSelection

| Name | Type | Description |
|------|------|-------------|
| `selection` | `Array<ISheet \| ISheetObject>` | Items to select; replaces the current selection |

## Notes

- `studio.selection` is a snapshot; use `onSelectionChange` to react to changes
- Passing an empty array to `setSelection([])` clears the selection
- Typically used in extensions to sync a custom editor pane with the selected object
- Source: https://unpkg.com/@theatre/studio@0.7.2/dist/index.d.ts (fetched 2026-12-24)

## Related

- [studio.transaction](./studio-transaction.md)
- [Authoring Extensions](./authoring-extensions.md)
