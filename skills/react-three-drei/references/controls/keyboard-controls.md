---
source: https://drei.docs.pmnd.rs/controls/keyboard-controls
---

# KeyboardControls

A rudimentary keyboard controller which distributes your defined data-model to the `useKeyboard` hook. It's a rather simple way to get started with keyboard input.

## Signature / Usage

You start by wrapping your app, or scene, into `<KeyboardControls>`.

Adapted (not in the official docs): render your scene instead of `App` itself.

```tsx
enum Controls {
  forward = 'forward',
  back = 'back',
  left = 'left',
  right = 'right',
  jump = 'jump',
}
function App() {
  const map = useMemo<KeyboardControlsEntry<Controls>[]>(()=>[
    { name: Controls.forward, keys: ['ArrowUp', 'KeyW'] },
    { name: Controls.back, keys: ['ArrowDown', 'KeyS'] },
    { name: Controls.left, keys: ['ArrowLeft', 'KeyA'] },
    { name: Controls.right, keys: ['ArrowRight', 'KeyD'] },
    { name: Controls.jump, keys: ['Space'] },
  ], [])
  return (
    <KeyboardControls map={map}>
      <Scene />
    </KeyboardControls>
```

You can either respond to input reactively, it uses zustand (with the `subscribeWithSelector` middleware) so all the rules apply:

```tsx
function Foo() {
  const forwardPressed = useKeyboardControls<Controls>(state => state.forward)
```

Or transiently, either by `subscribe`, which is a function which returns a function to unsubscribe, so you can pair it with useEffect for cleanup, or `get`, which fetches fresh state non-reactively.

```tsx
function Foo() {
  const [sub, get] = useKeyboardControls<Controls>()

  useEffect(() => {
    return sub(
      (state) => state.forward,
      (pressed) => {
        console.log('forward', pressed)
      }
    )
  }, [])

  useFrame(() => {
    // Fetch fresh data from store
    const pressed = get().back
  })
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| map | `KeyboardControlsEntry[]` | required | A map of named keys |
| children | `React.ReactNode` | required | All children will be able to useKeyboardControls |
| onChange | `(name: string, pressed: boolean, state: KeyboardControlsState) => void` | — | Optional onchange event |
| domElement | `HTMLElement` | `window` | Optional event source |

### KeyboardControlsEntry

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| name | `T extends string` | required | Name of the action |
| keys | `string[]` | required | The keys that define it, you can use either event.key, or event.code |
| up | `boolean` | `true` | If the event receives the keyup event |

`KeyboardControlsState<T>` is `{ [K in T]: boolean }`.

## Notes

- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- The public hook is `useKeyboardControls`; the introduction calls it `useKeyboard`.
- The published type marks `onChange` as required; in the implementation it is optional.
- The `App` example is adapted: the published component renders `<App />` inside itself, which recurses without end. `<Scene />` stands for your own scene component. Elided closing braces in the `App` and reactive `Foo` examples are left as published.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/KeyboardControls.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/controls/keyboard-controls.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
