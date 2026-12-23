# GPUTimer

Measures the GPU time of the render and compute passes issued between `begin()` and `end()`, from the start of the first pass to the end of the last one.

## Signature / Usage

Adapted (not in the official docs): the result is checked for `null` before reading `delta`.

```js
const timer = new GPUTimer( renderer );

timer.begin();
renderer.render( scene, camera );

const timing = await timer.end();

if ( timing !== null ) {

	console.log( timing.delta ); // milliseconds

}
```

`GPUTimer` is exported from `three/webgpu`.

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `renderer` | `Renderer` | Constructor parameter and property: the renderer whose passes are timed. Must be initialized before `begin()` is called |

### Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `begin()` | — | Starts timing the passes the renderer issues. Throws if the renderer is not initialized or the timer is already active |
| `end()` | `Promise<{ start, end, delta } \| null>` | Stops timing and returns the GPU timing, in milliseconds, of the passes issued since `begin()`. Throws if called without `begin()`. The timer can begin a new measurement before the result is read |

Result fields:

- `start`: the GPU timestamp of the start of the first pass.
- `end`: the GPU timestamp of the end of the last pass.
- `delta`: the time between them, `0` without any pass.

## Notes

- Requires the `timestamp-query` feature in WebGPU or the `EXT_disjoint_timer_query_webgl2` extension in WebGL. The result is `null` when the backend does not support timing.
- Adapted from the official JSDoc example, which destructures `const { delta } = await timer.end();` directly and throws a `TypeError` when the backend does not support timing and `end()` resolves with `null`.
- `start` and `end` can only be compared with each other, and are `null` in WebGL or without any pass.
- Migration (r187 → r188): added. It replaces the `trackTimestamp` renderer option, which now only logs a warning, and `Renderer#resolveTimestampsAsync()`, which is deprecated (https://github.com/mrdoob/three.js/pull/35412, https://github.com/mrdoob/three.js/pull/35519).
- Source: https://threejs.org/docs/pages/GPUTimer.html (three.js r188, `src/renderers/common/GPUTimer.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [Renderer](./Renderer.md)
- [Info](./Info.md)
