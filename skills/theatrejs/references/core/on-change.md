# onChange

Subscribes to value changes on a pointer. The callback fires whenever the pointed-to value changes. Returns an unsubscribe function.

## Signature / Usage

```ts
import { onChange } from '@theatre/core'
```

```ts
declare function onChange<P extends PointerType<$IntentionalAny> | Prism<$IntentionalAny>>(pointer: P, callback: (value: P extends PointerType<infer T> ? T : P extends Prism<infer T> ? T : unknown) => void, rafDriver?: IRafDriver): VoidFn;
```

```ts
// Subscribe to a single prop
const unsub = onChange(obj.props.position.x, (x) => {
  mesh.position.x = x
})

// Subscribe to sequence playhead position
onChange(sheet.sequence.pointer.position, (pos) => {
  console.log('playhead at', pos)
})

// Stop listening
unsub()
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `pointer` | `PointerType<T> \| Prism<T>` | The pointer or prism to observe |
| `callback` | `(value: T) => void` | Called with the new value on each change |
| `rafDriver` | `IRafDriver` | Optional custom RAF driver for scheduling callbacks |

## Notes

- The returned function must be called to avoid memory leaks (analogous to `addEventListener`/`removeEventListener`)
- `onChange` calls the callback with the current value on subscribe, then on every change, including programmatic writes and Studio edits
- For subscribing to all props of an object at once, prefer `object.onValuesChange(callback)` over multiple `onChange` calls
- `rafDriver` allows batching updates to a custom animation loop instead of the default `requestAnimationFrame`
- Source: https://unpkg.com/@theatre/core@0.7.2/dist/index.d.ts (fetched 2026-12-24) and https://github.com/theatre-js/theatre/blob/0.7.1/theatre/core/src/coreExports.ts

## Related

- [val](./val.md)
- [Object](./object.md)
- [dataverse](./dataverse.md)
