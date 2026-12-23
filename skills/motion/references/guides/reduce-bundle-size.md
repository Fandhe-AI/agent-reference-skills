# Reduce Bundle Size

Replace the full `motion` component (about 33kb) with the slim `m` component plus `LazyMotion` to cut the initial bundle to just over 5kb, loading animation features on demand.

## Signature / Usage

### The m component + synchronous features

```tsx
import * as m from "motion/react-m"
import { LazyMotion, domAnimation } from "motion/react"

function App({ children }) {
  return (
    <LazyMotion features={domAnimation}>
      <m.div animate={{ opacity: 1 }} />
      {children}
    </LazyMotion>
  )
}
```

### Lazy loading (code-splitting)

```tsx
// features.js
import { domMax } from "motion/react"
export default domMax
```

```tsx
import { LazyMotion } from "motion/react"
import * as m from "motion/react-m"

const loadFeatures = () =>
  import("./features.js").then(res => res.default)

function App() {
  return (
    <LazyMotion features={loadFeatures}>
      <m.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} />
    </LazyMotion>
  )
}
```

### Strict mode

```tsx
<LazyMotion features={domAnimation} strict>
  {/* Throws if motion.div is used instead of m.div */}
</LazyMotion>
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `features` | `FeatureBundle \| LazyFeatureBundle` | `domAnimation` (+24kb), `domDrag`, `domLayout` or `domMax` (+38kb); or an async loader that returns the bundle. |
| `strict` | `boolean` | Throws an error if the full `motion` component is used inside `LazyMotion`, enforcing `m` usage. |

## Notes

- `m` works identically to `motion` but ships without preloaded features (animations, layout, drag).
- `domAnimation` (+24kb): animations, variants, exit animations, tap/hover/focus gestures.
- `domDrag`: `domAnimation` plus pan/drag gestures, without layout animations (about 11kb smaller than `domMax`).
- `domLayout`: `domAnimation` plus layout animations, without drag.
- `domMax` (+38kb): everything above. Use it when combining `drag` with `layout`, `layoutId`, `layoutScroll` or `Reorder`.
- 15.0: the plain `motion` component loads layout and drag code asynchronously the first time a component uses `layout`, `layoutId` or `drag`. Builds that write a single file and can't load code later should import `motion` from `motion/react-sync`, which has the same exports as `motion/react` with `motion` components that include all features. In tests, `await preloadFeatures()` from `motion/react` when features are needed synchronously (CommonJS builds already include them).
- Lazy loading defers feature code until after the initial render via a dynamic `import()`.
- If you use esbuild and only need hooks, try `import { useInView } from "motion/react-sync"`. This avoids shared layout and drag chunks that esbuild can include even with code splitting. For apps using `motion` components, `motion/react` lets the browser load those features on demand (https://github.com/motiondivision/motion/blob/v15.0.3/packages/motion/README.md).
- Source: https://motion.dev/docs/react-reduce-bundle-size (fetched 2026-12-10).

## Related

- [Installation](./installation.md)
- [Performance](./performance.md)
