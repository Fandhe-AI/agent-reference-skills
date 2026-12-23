---
source: https://drei.docs.pmnd.rs/controls/camera-controls
---

# CameraControls

This is an implementation of the [camera-controls](https://github.com/yomotsu/camera-controls) library.

## Signature / Usage

```tsx
<CameraControls />
```

### Recipes

#### `[camera]`

If you need CC to control a specific camera, make it reactive so `CameraControls` is mounted/updated "reactively" to `mycam`

```tsx
const [mycam, setMycam] = useState<THREE.PerspectiveCamera | null>();

<PerspectiveCamera ref={setMycam} />
{mycam && <CameraControls camera={mycam} />}
```

see: https://github.com/pmndrs/drei/blob/ca4e69c33e5b2eae9ad327c7319dda46de7fd4ae/src/core/CameraControls.tsx#L79-L82

#### Inputs

CC has ["user inputs"](https://yomotsu.github.io/camera-controls/#md:user-input-config) options:

```tsx
import { CameraControlsImpl } from "@react-three/drei"

const { ACTION } = CameraControlsImpl;

<CameraControls
  mouseButtons={{
    left: ACTION.ROTATE,
    middle: ACTION.DOLLY,
    right: ACTION.TRUCK,
    wheel: ACTION.DOLLY,
  }}
  touches={{
    one: ACTION.TOUCH_ROTATE,
    two: ACTION.TOUCH_DOLLY_TRUCK,
    three: ACTION.TOUCH_DOLLY_TRUCK,
  }}
/>
```

#### `[impl]` custom subclass

You can pass a custom subclass of `CameraControlsImpl` to the `impl` prop. This allows you to override methods or add new functionality:

```tsx
class MyCameraControls extends CameraControlsImpl {
  override rotate(...args: Parameters<CameraControlsImpl['rotate']>) {
    console.log('my rotate', ...args)
    return super.rotate(...args)
  }
}

<CameraControls impl={MyCameraControls} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| impl | `typeof CameraControlsImpl` | `CameraControlsImpl` | Optional CameraControls subclass |
| camera | `PerspectiveCamera \| OrthographicCamera` | state's `camera` | The camera to control |
| domElement | `HTMLElement` | `events.connected`, else `gl.domElement` | DOM element to connect to |
| makeDefault | `boolean` | — | Reference this CameraControls instance as state's `controls` |
| onControlStart | `(e?: { type: 'controlstart' }) => void` | — | Event callback |
| onControl | `(e?: { type: 'control' }) => void` | — | Event callback |
| onControlEnd | `(e?: { type: 'controlend' }) => void` | — | Event callback |
| onTransitionStart | `(e?: { type: 'transitionstart' }) => void` | — | Event callback |
| onUpdate | `(e?: { type: 'update' }) => void` | — | Event callback |
| onWake | `(e?: { type: 'wake' }) => void` | — | Event callback |
| onRest | `(e?: { type: 'rest' }) => void` | — | Event callback |
| onSleep | `(e?: { type: 'sleep' }) => void` | — | Event callback |
| regress | `boolean` | — | Call `performance.regress()` while the controls are used |
| events | `boolean` | — | Declared in the props type to enable events during controls interaction |
| onStart | `(e?: { type: 'controlstart' }) => void` | — | Deprecated: use `onControlStart` |
| onEnd | `(e?: { type: 'controlend' }) => void` | — | Deprecated: use `onControlEnd` |
| onChange | `(e?: { type: string }) => void` | — | Deprecated, for OrbitControls compatibility |

Event callbacks: see <https://github.com/yomotsu/camera-controls#events>

### Breaking changes in 10.5.0

This drei version includes camera-controls v3: see the [migration guide](https://github.com/yomotsu/camera-controls?tab=readme-ov-file#v3-migration-guide)

## Notes

- The published type block writes the callbacks as `(e? { type })`, which is not valid TypeScript. It also omits `regress`, `events`, `onStart`, `onEnd` and `onChange`. The table follows the implementation.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/CameraControls.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/controls/camera-controls.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Controls](./introduction.md)
