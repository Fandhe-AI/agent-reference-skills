# Advanced Uses

Custom `rafDriver`s (v0.6.0+) for controlling when and how often Theatre.js processes animation computations. Enables synchronization with other libraries and specialized rendering environments.

## Signature / Usage

```javascript
import { createRafDriver } from '@theatre/core'

const rafDriver = createRafDriver({ name: 'a custom 5fps raf driver' })
setInterval(() => {
  rafDriver.tick(performance.now())
}, 200)
```

```javascript
import { onChange } from '@theatre/core'

onChange(
  // let's say object is a Theatre object, the one returned from calling `sheet.object()`
  object.props,
  // this callback will now only be called at 5fps (and won't be called if there are no new values)
  // even if `sequence.play()` updates `object.props` at 60fps, this listener is called a maximum of 5fps
  (propValues) => {
    console.log(propValues)
  },
  rafDriver,
)

// this will update the values of `object.props` at 60fps, but the listener above will still get called a maximum of 5fps
sheet.sequence.play()

// we can also customize at what resolution the sequence's playhead moves forward
sheet.sequence.play({ rafDriver }) // the playhead will move forward at 5fps
```

```javascript
studio.initialize({
  __experimental_rafDriver: rafDriver,
})
```

## Options / Props

`createRafDriver(conf?)`:

| Name | Type | Description |
|------|------|-------------|
| `name` | `string` | Identifier for the driver |
| `start` | `() => void` | Called when Theatre.js has computations scheduled |
| `stop` | `() => void` | Called when there is nothing to update after a few ticks |

Returned `IRafDriver`:

| Member | Type | Description |
|--------|------|-------------|
| `type` | `'Theatre_RafDriver_PublicAPI'` | Type marker |
| `name` | `string` | Driver name |
| `id` | `number` | Driver id |
| `tick(time)` | `(time: number) => void` | Advance computations to the given time |

## Notes

- The default Theatre.js driver uses `requestAnimationFrame`; replace it only when you need synchronization with another loop
- With `@react-three/fiber`: `import { RafDriverProvider } from '@theatre/r3f'` and wrap components in `<RafDriverProvider driver={rafDriver}>` to scope the driver to that subtree
- With XR environments: use `xr.requestAnimationFrame()` as the tick source
- Multiple drivers can coexist on the same page
- `start` / `stop` are arguments of `createRafDriver()`, not members of the returned driver
- Source: https://www.theatrejs.com/docs/latest/manual/advanced (fetched 2026-12-24) and https://unpkg.com/@theatre/core@0.7.2/dist/index.d.ts

## Related

- [Sequences](./sequences.md)
- [Using Audio](./audio.md)
