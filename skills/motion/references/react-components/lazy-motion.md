# LazyMotion

Reduces bundle size by loading Motion's animation features on demand, cutting the initial bundle from ~33kb to ~5kb when paired with the lightweight `m` component.

## Signature / Usage

```tsx
import { LazyMotion, domAnimation } from "motion/react"
import * as m from "motion/react-m"

export const MyComponent = () => (
  <LazyMotion features={domAnimation}>
    <m.div animate={{ opacity: 1 }} />
  </LazyMotion>
)
```

Use the `m` component (`motion/react-m`) instead of `motion` inside `LazyMotion` to gain the code-splitting benefit.

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `features` | feature bundle | Capabilities to load, e.g. `domAnimation`; can be passed synchronously or as an async loader to defer until after hydration |
| `strict` | boolean | When `true`, throws if a standard `motion` component is used inside, preventing accidental bundle regressions |

## Notes

- Always use `m` inside `LazyMotion`; mixing standard `motion` components undermines the optimization.
- Synchronous feature loading suits smaller subsets; async loading defers initialization until after site hydration.
- `domAnimation` provides a core feature set; larger feature bundles exist for more capabilities (`domDrag`, `domLayout`, `domMax`; see `guides/reduce-bundle-size.md`).
- 15.0: the plain `motion` component loads its layout and drag code on demand the first time a component uses `layout`, `layoutId` or `drag`; its first load is about 33kb (the `m` + `LazyMotion` route is about 5kb). `m` and `LazyMotion` are unchanged (https://motion.dev/docs/react-lazy-motion and https://motion.dev/docs/react-upgrade-guide, fetched 2026-12-10).
- motion-v 2.14.0 (Vue): a rejected async `features` load in `LazyMotion` no longer triggers an unhandled rejection (release notes: https://github.com/motiondivision/motion-vue/releases/tag/v2.14.0). The motion.dev React page does not describe this.
- `pinchFeatures` (`import { LazyMotion, motion, pinchFeatures } from "motion/react"`) loads the `pinch` / `whilePinch` props, which aren't part of the default `motion` bundle (https://motion.dev/docs/react-gestures, fetched 2026-11-14).
- 14.14.0 fixed an async-features hydration blink in `LazyMotion` (CHANGELOG: https://github.com/motiondivision/motion/blob/v15.0.3/CHANGELOG.md).
- 15.0.3: strict mode violation warnings are fixed, and motion values are correct when `LazyMotion` features load async (CHANGELOG 15.0.3: https://github.com/motiondivision/motion/blob/v15.0.3/CHANGELOG.md).
- When loading features asynchronously with `LazyMotion`, import `useAnimationControls` from `motion/react-m` to keep the animation engine in the deferred chunk, and pass the controls to an `m` component's `animate` prop. Calls made before the component subscribes are ignored. For manual subscribers without an animation feature, use the hook from `motion/react` (https://github.com/motiondivision/motion/blob/v15.0.3/packages/motion/README.md).

## Related

- [motion](./motion.md)
- [MotionConfig](./motion-config.md)
