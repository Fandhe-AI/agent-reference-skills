---
source: https://drei.docs.pmnd.rs/abstractions/use-animations
---

# useAnimations

A hook that abstracts [AnimationMixer](https://threejs.org/docs/#api/en/animation/AnimationMixer).

## Signature / Usage

```jsx
const { nodes, materials, animations } = useGLTF(url)
const { ref, mixer, names, actions, clips } = useAnimations(animations)
useEffect(() => {
  actions?.jump.play()
})
return (
  <mesh ref={ref} />
```

The hook can also take a pre-existing root (which can be a plain object3d or a reference to one):

```jsx
const { scene, animations } = useGLTF(url)
const { actions } = useAnimations(animations, scene)
return <primitive object={scene} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| clips | `AnimationClip[]` | required | First argument: animation clips |
| root | `React.RefObject<Object3D> \| Object3D` | — | Second argument: pre-existing root; without it, attach the returned `ref` |

### Return value

| Name | Type | Description |
| --- | --- | --- |
| ref | `React.RefObject<Object3D>` | Root of the animated objects |
| mixer | `AnimationMixer` | Mixer, updated every frame by the hook |
| names | `string[]` | Clip names |
| actions | `{ [name]: AnimationAction \| null }` | Actions, created lazily on access |
| clips | `AnimationClip[]` | The clips passed in |

## Notes

- `useGLTF` in the examples is a Drei loader hook (not covered by this skill yet).
- The first example elides the closing parenthesis of `return (`, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/useAnimations.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/use-animations.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
