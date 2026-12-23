# Object (Sheet Object)

An animatable or tweak-able entity on a Sheet with typed props. Created via `sheet.object()`.

## Signature / Usage

Declared as a member of `ISheet`; call it on the `sheet` instance.

```ts
object<Props extends UnknownShorthandCompoundProps>(key: string, props: Props, options?: {
    reconfigure?: boolean;
    __actions__THIS_API_IS_UNSTABLE_AND_WILL_CHANGE_IN_THE_NEXT_VERSION?: SheetObjectActionsConfig;
}): ISheetObject<Props>;
```

```ts
const obj = sheet.object('Box', { position: { x: 0, y: 0 } })
const div = document.getElementById('box')
const unsubscribe = obj.onValuesChange((newValues) => {
  div.style.left = newValues.position.x + 'px'
  div.style.top = newValues.position.y + 'px'
})
// you can call unsubscribe() to stop listening to changes
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `key` | `string` | Unique key for this object within the sheet |
| `config` | `Props` | Plain object or typed props using `types.*` |
| `options.reconfigure` | `boolean` | If `true`, updates the prop config of an existing object |

### Object properties

| Name | Type | Description |
| --- | --- | --- |
| `obj.value` | `PropsValue<Props>` | Current snapshot of all prop values |
| `obj.props` | `Pointer<this['value']>` | Reactive pointer to the object's props (for use with `val` / `onChange`) |
| `obj.initialValue` | `DeepPartialOfSerializableValue<this['value']>` (write-only) | Overrides default prop values without creating keyframes; accepts a partial value |
| `obj.sheet` | `ISheet` | Parent sheet reference |
| `obj.project` | `IProject` | Parent project reference |
| `obj.address` | `{ projectId, sheetId, sheetInstanceId, objectKey }` | Unique identifier |
| `obj.onValuesChange(fn, rafDriver?)` | `(fn: (values) => void, rafDriver?: IRafDriver) => VoidFn` | Subscribes to all prop value changes; returns unsubscribe |

## Notes

- Calling `sheet.object()` again with the same `key` and the same props returns the existing object. Different props without `reconfigure: true` throw an error in development builds; with it, the same reference is returned and its props are replaced. The replacement also happens only in development builds: production builds ignore `reconfigure` and silently return the existing object with its old props
- Use `obj.onValuesChange` to drive DOM/Three.js updates whenever values change
- `obj.initialValue` sets values that are used when no keyframe exists, without recording animation data
- Call `sheet.detachObject(key)` to remove the object; unsubscribe listeners first to avoid memory leaks
- Source: https://unpkg.com/@theatre/core@0.7.2/dist/index.d.ts (fetched 2026-12-24), https://unpkg.com/@theatre/core@0.7.2/dist/index.js, https://www.theatrejs.com/docs/latest/api/core and https://github.com/theatre-js/theatre/blob/0.7.1/theatre/core/src/sheets/TheatreSheet.ts

## Related

- [Sheet](./sheet.md)
- [types](./types.md)
- [val](./val.md)
- [onChange](./on-change.md)
