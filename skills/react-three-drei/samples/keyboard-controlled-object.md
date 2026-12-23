---
source: https://github.com/pmndrs/drei/blob/v10.7.9/.storybook/stories/KeyboardControls.stories.tsx
---

# Keyboard-controlled object

Move a cone with the arrow keys or WASD, and toggle its color with the space bar.

Adapted (not in the official docs): the import comes from `@react-three/drei`, the story's `map` argument is written inline, and opposite keys pressed together cancel each other out.

```tsx
import { useFrame } from '@react-three/fiber'
import * as React from 'react'
import { useRef } from 'react'
import { MathUtils, Mesh, Vector3 } from 'three'
import { Cone, KeyboardControls, useKeyboardControls } from '@react-three/drei'

enum Controls {
  forward = 'forward',
  left = 'left',
  right = 'right',
  back = 'back',
  color = 'color',
}

function KeyboardControlsScene() {
  const [color, setColor] = React.useState('green')

  return (
    <KeyboardControls
      map={[
        { name: Controls.forward, keys: ['ArrowUp', 'KeyW'] },
        { name: Controls.back, keys: ['ArrowDown', 'KeyS'] },
        { name: Controls.left, keys: ['ArrowLeft', 'KeyA'] },
        { name: Controls.right, keys: ['ArrowRight', 'KeyD'] },
        { name: Controls.color, keys: ['Space'] },
      ]}
      onChange={(name, pressed, _state) => {
        // Test onChange by toggling the color.
        if (name === Controls.color && pressed) {
          setColor((color) => (color === 'green' ? 'red' : 'green'))
        }
      }}
    >
      <Player color={color} />
    </KeyboardControls>
  )
}

const _velocity = new Vector3()
const speed = 10

type PlayerProps = { color: string }

const Player = ({ color }: PlayerProps) => {
  const ref = useRef<Mesh>(null)
  const [, get] = useKeyboardControls<Controls>()

  useFrame((_s, dl) => {
    if (!ref.current) return
    const state = get()
    _velocity.x = Number(state.right) - Number(state.left)
    _velocity.z = Number(state.back) - Number(state.forward)

    ref.current.position.addScaledVector(_velocity, speed * dl)

    ref.current.rotateY(4 * dl * _velocity.x)
  })

  return (
    <Cone ref={ref} args={[1, 3, 4]} rotation={[-90 * MathUtils.DEG2RAD, 0, 0]}>
      <meshLambertMaterial color={color} />
    </Cone>
  )
}
```

## Notes

- Render `<KeyboardControlsScene />` inside a `<Canvas>` with a light; the story looks down from `[0, 10, 0]`.
- `Player` reads the keys through the non-reactive getter inside `useFrame`, so moving does not re-render it.
- `onChange` fires again for every repeated `keydown` while a key is held; set `up: false` on the `color` entry to get one call per press (its state then stays `true` after the key is released).
- Adapted: the story sets the velocity with one `if` per case and has none for both keys of an axis, so the cone keeps its last velocity while both are held.
- Adapted: the story imports from `../../src`, which exists only in the Drei repository, and receives `map` through Storybook.
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/.storybook/stories/KeyboardControls.stories.tsx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [KeyboardControls](../references/controls/keyboard-controls.md)
