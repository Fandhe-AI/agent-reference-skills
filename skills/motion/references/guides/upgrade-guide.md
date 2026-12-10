# Upgrade from Framer Motion

Framer Motion was renamed to Motion. Uninstall `framer-motion`, install `motion`, and update imports from `"framer-motion"` to `"motion/react"`.

## Signature / Usage

```bash
npm uninstall framer-motion
npm install motion
```

```tsx
// Before
import { motion } from "framer-motion"

// After
import { motion } from "motion/react"
```

## Notes

Breaking changes by major version:

- **15.0** — Most projects upgrade without code changes. Three behaviour changes (details below under "15.0 details"): SVG values are written to `style` instead of attributes where the browser supports them as CSS properties; an unset `pathSpacing` is now `1 - pathLength` (was `1` in 14); `AnimatePresence` adds `inert` to exiting children. In Motion for React the `motion` component also loads its layout and drag code on demand (tests may need `await preloadFeatures()`).
- **14.0** — No breaking changes in Motion for React or JavaScript. Deprecates some internal APIs and introduces stricter versioning between Motion's internal dependencies.
- **13.0** — No breaking changes for JavaScript users. In Motion for React, the optional dependency `@emotion/is-prop-valid` was removed in favour of explicit injection via `<MotionConfig isValidProp={isPropValid}>` (affects Styled Components / Emotion users).
- **12.0** — No breaking changes in Motion for React (see the JavaScript upgrade guide for vanilla JS changes).
- **11.0** — Multiple `MotionValue` updates in the same frame exclude intermediate values from velocity calc. Render scheduling moved from synchronous to microtask; Jest tests must `await nextFrame()` before asserting styles.
- **10.0** — Removed `IntersectionObserver` fallback for `whileInView`. Deprecated `exitBeforeEnter` now throws; use `mode="wait"`.
- **9.0** — Elements with tap listeners receive `tabindex="0"`; `whileFocus` mirrors `:focus-visible`.
- **8.0** — Removed mouse/touch event polyfills. Use `onPointerDown` instead of `onMouseDown` / `onTouchStart`.
- **7.0** — React 18 is the minimum supported version.
- **6.0** — 3D moved to a separate package (`framer-motion/three` → `framer-motion-3d`).

### 15.0 details

Motion for React and `animate` (JavaScript) share the SVG changes; the motion-v 2.14.0 release notes (https://github.com/motiondivision/motion-vue/releases/tag/v2.14.0) describe the same SVG change for Motion for Vue.

#### `pathSpacing` default

When `pathSpacing` isn't set, Motion now calculates it as `1 - pathLength`, matching `svgEffect`. In 14 it defaulted to `1`. A line drawn from `pathLength: 0` to `1` looks the same; the change is visible when animating `pathOffset` with `pathLength` below `1`, where a segment passing the end of the path now continues from the start. To keep the 14 behaviour set `pathSpacing: 1`. Motion also no longer writes `stroke-dashoffset` when `pathOffset` isn't set.

```tsx
<motion.circle
  initial={{ pathLength: 0.25, pathOffset: 0 }}
  animate={{ pathOffset: 1 }}
  transition={{ duration: 2, ease: "linear", repeat: Infinity }}
/>
```

```tsx
<motion.path
  initial={{ pathLength: 0.25, pathSpacing: 1, pathOffset: 0 }}
  animate={{ pathOffset: 1 }}
/>
```

#### SVG values are written as styles

Values such as `cx`, `r`, `fill` and `strokeWidth` are written to the element's `style` when supported as CSS properties (up to 20% faster). Values that aren't CSS properties (`viewBox`, `d`, `attrX`) are still attributes. Consequences: an inline style beats a stylesheet, so `circle { fill: red }` no longer overrides an animated `fill` (remove the value from the animation if you relied on the stylesheet); and the attribute keeps its first value, so read the current value with `getComputedStyle(element)` instead of `element.getAttribute()`.

#### Layout and drag load on demand (React)

The `motion` component loads its layout and drag code the first time a component uses `layout`, `layoutId` or `drag` (about 30% smaller first load). No code change is needed. For tests that need the features synchronously:

```tsx
import { preloadFeatures } from "motion/react"

beforeAll(async () => {
  await preloadFeatures()
})
```

The CommonJS build (Jest default) includes the layout and drag code, where `preloadFeatures` resolves immediately. Builds that write a single file can import from `motion/react-sync`. `m` and `LazyMotion` are unchanged.

#### Exiting elements are inert (React)

`AnimatePresence` adds the `inert` attribute to a child while it animates out. Update tests that find or click an element while it exits.

- Source: https://motion.dev/docs/react-upgrade-guide and https://motion.dev/docs/upgrade-guide (fetched 2026-12-10).

## Related

- [Installation](./installation.md)
- [Migrate from GSAP](./migrate-from-gsap.md)
