---
source: https://drei.docs.pmnd.rs/controls/motion-path-controls
---

# MotionPathControls

Motion path controls, it takes a path of bezier curves or catmull-rom curves as input and animates the passed `object` along that path. It can be configured to look upon an external object for staging or presentation purposes by adding a `focusObject` property (ref).

## Signature / Usage

You can use MotionPathControls with declarative curves.

```jsx
function App() {
  const poi = useRef()
  return (
    <group>
      <MotionPathControls offset={0} focus={poi} damping={0.2}>
        <cubicBezierCurve3 v0={[-5, -5, 0]} v1={[-10, 0, 0]} v2={[0, 3, 0]} v3={[6, 3, 0]} />
        <cubicBezierCurve3 v0={[6, 3, 0]} v1={[10, 5, 5]} v2={[5, 5, 5]} v3={[5, 5, 5]} />
      </MotionPathControls>
      <Box args={[1, 1, 1]} ref={poi}/>
```

Or with imperative curves.

```jsx
<MotionPathControls
  offset={0}
  focus={poi}
  damping={0.2}
  curves={[
    new THREE.CubicBezierCurve3(
      new THREE.Vector3(-5, -5, 0),
      new THREE.Vector3(-10, 0, 0),
      new THREE.Vector3(0, 3, 0),
      new THREE.Vector3(6, 3, 0)
    ),
    new THREE.CubicBezierCurve3(
      new THREE.Vector3(6, 3, 0),
      new THREE.Vector3(10, 5, 5),
      new THREE.Vector3(5, 3, 5),
      new THREE.Vector3(5, 5, 5)
    ),
  ]}
/>
```

You can exert full control with the `useMotion` hook, it allows you to define the current position along the path for instance, or define your own lookAt. Keep in mind that MotionPathControls will still these values unless you set damping and focusDamping to 0. Then you can also employ your own easing.

`const state: MotionState = useMotion()`

```jsx
function Loop() {
  const motion = useMotion()
  useFrame((state, delta) => {
    // Set the current position along the curve, you can increment indiscriminately for a loop
    motion.current += delta
    // Look ahead on the curve
    motion.object.current.lookAt(motion.next)
  })
}

<MotionPathControls>
  <cubicBezierCurve3 v0={[-5, -5, 0]} v1={[-10, 0, 0]} v2={[0, 3, 0]} v3={[6, 3, 0]} />
  <Loop />
```

You can also use the MotionPathControls's reference to control the motion state in the `motion` property.

Adapted (not in the official docs): keep the element open so that the child is inside it.

```tsx
const motionPathRef = useRef<MotionPathRef>(null!)
const motionPathObject = useRef<Mesh>(null!)

useFrame(() => {
  if (motionPathRef.current) {
    motionPathRef.current.motion.current += 0.01
  }
})

<MotionPathControls
  ref={motionPathRef}
  object={motionPathObject}
  curves={[
    new THREE.CubicBezierCurve3(
      new THREE.Vector3(-5, -5, 0),
      new THREE.Vector3(-10, 0, 0),
      new THREE.Vector3(0, 3, 0),
      new THREE.Vector3(6, 3, 0)
    ),
    new THREE.CubicBezierCurve3(
      new THREE.Vector3(6, 3, 0),
      new THREE.Vector3(10, 5, 5),
      new THREE.Vector3(5, 3, 5),
      new THREE.Vector3(5, 5, 5)
    ),
  ]}
>
  <mesh ref={motionPathObject}>
    <planeGeometry args={[10, 10, 1, 1]} />
  </mesh>
</MotionPathControls>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| curves | `THREE.Curve<THREE.Vector3>[]` | `[]` (children are used) | An optional array of THREE curves |
| debug | `boolean` | `false` | Show debug helpers |
| debugColor | `THREE.ColorRepresentation` | `'black'` | Color of debug helpers |
| object | `React.RefObject<THREE.Object3D>` | the default camera | The target object that is moved |
| focus | `[x: number, y: number, z: number] \| React.RefObject<THREE.Object3D>` | — | An object where the target looks towards, can also be a vector |
| loop | `boolean` | `true` | Should the target object loop back to the start when reaching the end |
| offset | `number` | — | Position between 0 (start) and end (1), if this is not set useMotion().current must be used |
| smooth | `boolean \| number` | `false` | Optionally smooth the curve |
| eps | `number` | `0.00001` | Damping tolerance |
| damping | `number` | `0.1` | Damping factor for movement along the curve |
| focusDamping | `number` | `0.1` | Damping factor for lookAt |
| maxSpeed | `number` | `Infinity` | Damping maximum speed |

Other `group` props are passed through.

### MotionState

| Name | Type | Description |
| --- | --- | --- |
| current | `number` | The user-defined, mutable, current goal position along the curve, it may be >1 or <0 |
| path | `THREE.CurvePath<THREE.Vector3>` | The combined curve |
| focus | `React.RefObject<THREE.Object3D<THREE.Event>> \| [x: number, y: number, z: number] \| undefined` | The focus object |
| object | `React.RefObject<THREE.Object3D<THREE.Event>>` | The target object that is moved along the curve |
| offset | `number` | The automated, 0-1 normalised and damped current goal position along curve |
| point | `THREE.Vector3` | The current point on the curve |
| tangent | `THREE.Vector3` | The current tangent on the curve |
| next | `THREE.Vector3` | The next point on the curve |

## Notes

- The introduction mentions a `focusObject` property; the prop is named `focus`.
- The ref example is adapted: the published snippet self-closes `<MotionPathControls ... />` and then adds a child and a closing tag. The `/>` is replaced with `>`.
- `useMotion` throws outside `MotionPathControls`.
- The declarative and `useMotion` examples elide their closing tags, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/MotionPathControls.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/controls/motion-path-controls.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [ScrollControls](./scroll-controls.md)
