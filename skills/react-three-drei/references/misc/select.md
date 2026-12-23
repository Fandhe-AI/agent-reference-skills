---
source: https://drei.docs.pmnd.rs/misc/select
---

# Select

This component allows you to select/unselect objects by clicking on them. It keeps track of the currently selected objects and can select multiple objects (with the shift key). Nested components can request the current selection (which is always an array) with the `useSelect` hook. With the `box` prop it will let you shift-box-select objects by holding and dragging the cursor over multiple objects. Optionally you can filter the selected items as well as define in which shape they are stored by defining the `filter` prop.

## Signature / Usage

```jsx
<Select box multiple onChange={console.log} filter={items => items}>
  <Foo />
  <Bar />
</Select>

function Foo() {
  const selected = useSelect()
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| multiple | `boolean` | — | Allow multi select |
| box | `boolean` | — | Allow box select |
| border | `string` | `'1px solid #55aaff'` | Custom CSS border of the box |
| backgroundColor | `string` | `'rgba(75, 160, 255, 0.1)'` | Custom CSS color of the box |
| onChange | `(selected: THREE.Object3D[]) => void` | — | Callback for selection changes |
| onChangePointerUp | `(selected: THREE.Object3D[]) => void` | — | Callback for selection changes once the pointer is up |
| filter | `(selected: THREE.Object3D[]) => THREE.Object3D[]` | identity | Filter the selection |

Other `group` props are passed through.

## Notes

- Box selection needs both `box` and `multiple`.
- In v10.7.9 `onChange` is called only for selection changes while a box drag is in progress; other changes, including click selection, call `onChangePointerUp`.
- The example elides the end of `Foo`, as published.
- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/Select.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/select.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
