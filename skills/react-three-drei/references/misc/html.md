---
source: https://drei.docs.pmnd.rs/misc/html
---

# Html

Allows you to tie HTML content to any object of your scene. It will be projected to the objects whereabouts automatically.

## Signature / Usage

Adapted (not in the official docs): `wrapperClass` gets a string, the `calculatePosition` type annotation is replaced with a variable and `<Grid>` is replaced with `<p>`.

```jsx
<Html
  as='div' // Wrapping element (default: 'div')
  wrapperClass="wrapper" // The className of the wrapping element (default: undefined)
  prepend // Project content behind the canvas (default: false)
  center // Adds a -50%/-50% css transform (default: false) [ignored in transform mode]
  fullscreen // Aligns to the upper-left corner, fills the screen (default:false) [ignored in transform mode]
  distanceFactor={10} // If set (default: undefined), children will be scaled by this factor, and also by distance to a PerspectiveCamera / zoom by a OrthographicCamera.
  zIndexRange={[100, 0]} // Z-order range (default=[16777271, 0])
  portal={domnodeRef} // Reference to target container (default=undefined)
  transform // If true, applies matrix3d transformations (default=false)
  sprite // Renders as sprite, but only in transform mode (default=false)
  calculatePosition={calculatePosition} // Override default positioning function: (el, camera, size) => number[] [ignored in transform mode]
  occlude={[ref]} // Can be true or a Ref<Object3D>[], true occludes the entire scene (default: undefined)
  onOcclude={(hidden) => null} // Callback when the visibility changes (default: undefined)
  {...groupProps} // All THREE.Group props are valid
  {...divProps} // All HTMLDivElement props are valid
>
  <h1>hello</h1>
  <p>world</p>
</Html>
```

Html can hide behind geometry using the `occlude` prop.

```jsx
<Html occlude />
```

When the Html object hides it is set to `display: none`. If you want to animate or control the transition yourself then you can use `onOcclude`.

```jsx
const [hidden, set] = useState()

<Html
  occlude
  onOcclude={set}
  style={{
    transition: 'all 0.5s',
    opacity: hidden ? 0 : 1,
    transform: `scale(${hidden ? 0.5 : 1})`
  }}
/>
```

### Blending occlusion

Html can hide behind geometry as if it was part of the 3D scene using this mode. It can be enabled by using `"blending"` as the `occlude` prop.

```jsx
// Enable real occlusion
<Html occlude="blending" />
```

You can also give HTML material properties using the `material` prop.

Adapted (not in the official docs): `occlude` is set to `"blending"` and the `...` line is removed.

```jsx
<Html
  occlude="blending"
  material={
    <meshPhysicalMaterial
      side={DoubleSide} // Required
      opacity={0.1} // Degree of influence of lighting on the HTML
    />
  }
/>
```

Enable shadows using the `castShadow` and `receiveShadow` prop. Shadows only work with a custom material. Shadows will not work with `meshBasicMaterial` and `shaderMaterial` by default.

Adapted (not in the official docs): `occlude` is set to `"blending"`.

```jsx
<Html
  occlude="blending"
  castShadow // Make HTML cast a shadow
  receiveShadow // Make HTML receive shadows
  material={<meshPhysicalMaterial side={DoubleSide} opacity={0.1} />}
/>
```

Html 'blending' mode only correctly occludes rectangular HTML elements by default. Use the `geometry` prop to swap the backing geometry to a custom one if your Html has a different shape.

### Transform mode

If transform mode is enabled, the dimensions of the rendered html will depend on the position relative to the camera, the camera fov and the distanceFactor. For example, an Html component placed at (0,0,0) and with a distanceFactor of 10, rendered inside a scene with a perspective camera positioned at (0,0,2.45) and a FOV of 75, will have the same dimensions as a "plain" html element like in [this example](https://codesandbox.io/s/drei-html-magic-number-6mzt6m).

A caveat of transform mode is that on some devices and browsers, the rendered html may appear blurry, as discussed in [#859](https://github.com/pmndrs/drei/issues/859). The issue can be at least mitigated by scaling down the Html parent and scaling up the html children:

```jsx
<Html transform scale={0.5}>
  <div style={{ transform: 'scale(2)' }}>Some text</div>
</Html>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| as | `string` | `'div'` | Wrapping element |
| wrapperClass | `string` | — | Class name of the wrapping element |
| prepend | `boolean` | — | Project content behind the canvas |
| center | `boolean` | — | -50%/-50% CSS transform (ignored in transform mode) |
| fullscreen | `boolean` | — | Align to the upper-left corner and fill the screen (ignored in transform mode) |
| distanceFactor | `number` | — (`10` in transform mode) | Scale children by this factor and by distance / zoom |
| zIndexRange | `number[]` | `[16777271, 0]` | Z-order range |
| portal | `React.RefObject<HTMLElement>` | — | Target container |
| transform | `boolean` | `false` | Apply `matrix3d` transformations |
| sprite | `boolean` | `false` | Render as sprite, transform mode only |
| calculatePosition | `(el, camera, size) => number[]` | screen projection | Override positioning (ignored in transform mode) |
| occlude | `boolean \| 'raycast' \| 'blending' \| React.RefObject<Object3D>[]` | — | Hide behind geometry |
| onOcclude | `(hidden: boolean) => void` | — | Called when visibility changes, also when the object goes behind the camera |
| pointerEvents | CSS `pointer-events` value | `'auto'` | Used in transform mode |
| eps | `number` | `0.001` | Change in screen position or zoom before the position is updated (not used in transform mode) |
| material | `React.ReactNode` | — | Material of the occlusion plane (`'blending'`) |
| geometry | `React.ReactNode` | — | Geometry of the occlusion plane (`'blending'`) |
| castShadow | `boolean` | — | Occlusion plane casts shadows (`'blending'`) |
| receiveShadow | `boolean` | — | Occlusion plane receives shadows (`'blending'`) |

`group` props and `div` attributes are also accepted.

## Notes

- The published text says hiding sets the opacity of the innermost div. In v10.7.9 the element gets `display: none`, and when `onOcclude` is given the display is left unchanged.
- The occlusion plane exists only for `occlude="blending"`, so `material`, `geometry`, `castShadow` and `receiveShadow` have no effect with `occlude={true}`; the two examples are adapted for this.
- `occlude="blending"` also changes the canvas style (`z-index`, `position: absolute`, `pointer-events: none`).
- The published text spells the shadow prop `recieveShadow`; the prop is `receiveShadow`.
- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- In the first published example, the bare `wrapperClass` passes `true` to a string prop, the `calculatePosition` value is a type signature rather than a function, and `<Grid>` is a layout tag of the docs site (drei's `Grid` is a 3D object, not a DOM child). They are written as `"wrapper"`, a variable and `<p>`.
- Outside transform mode, visibility is tested only in frames where the projected position or the camera zoom changes by more than `eps`. If only the occluding object moves, `onOcclude` is not called until then.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/Html.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/html.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
