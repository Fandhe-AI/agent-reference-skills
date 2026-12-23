# motion

Drop-in replacement for HTML and SVG elements that adds declarative animation and gesture props to Vue components.

## Signature / Usage

```vue
<script setup>
import { motion } from "motion-v"
</script>

<template>
  <motion.div
    class="box"
    :animate="{ scale: 2 }"
    :whileInView="{ opacity: 1 }"
    layout
    :style="{ x: 100 }"
  />
</template>
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `animate` | target \| variants | Animation target on enter and update |
| `initial` | target \| variants \| false | Initial visual state of component |
| `exit` | target \| variants | Animation when component is removed (requires `AnimatePresence`) |
| `transition` | object | Default transition settings (duration, easing, spring) |
| `whileHover` | target \| variants | Animation state while hovering |
| `whilePress` | target \| variants | Animation state while pressing |
| `whileFocus` | target \| variants | Animation state while focused |
| `whileInView` | target \| variants | Animation state while in viewport |
| `whileDrag` | target \| variants | Animation state while dragging |
| `drag` | boolean \| "x" \| "y" | Enable dragging |
| `dragConstraints` | object \| ref | Define draggable area boundaries |
| `layout` | boolean \| "position" \| "size" | Animate layout changes |
| `layoutId` | string | Shared element transition identifier |
| `variants` | object | Named animation states |
| `layoutAnchor` | `{ x, y }` \| `false` | Where on the parent a layout animation is anchored; `false` disables relative projection (forwarded to `motion` components since motion-v 2.10.0, release notes: https://github.com/motiondivision/motion-vue/releases/tag/v2.10.0; not on the Vue docs page) |
| `style` | object | Supports motion values and independent transforms |
| `onAnimationStart` / `onAnimationComplete` | function | Animation lifecycle callbacks |

## Notes

- The component being removed must be a direct child of `AnimatePresence` for exit animations to work.
- SVG `transform` attributes require DOM measurements for calculation.
- For pan gestures on touch input, disable scrolling via the `touch-action` CSS rule.
- Calling `motion.create()` inside templates creates new components every render, breaking animations — define it outside the render scope.
- motion-v 2.13.0 added a Boolean `fx` prop for marking elements with an `fx` attribute (release notes: https://github.com/motiondivision/motion-vue/releases/tag/v2.13.0; not described on the motion.dev Vue page).
- motion-v 2.14.0 (depends on `framer-motion` / `motion-dom` ~15.0.2): animated SVG values are written to `style` instead of SVG attributes, `pathLength` / `pathOffset` defaults match CSS, `drag` relative `dragConstraints` resolve correctly after `onMeasureDragConstraints`, and transform animations with different durations compose into fewer WAAPI animations (https://github.com/motiondivision/motion-vue/releases/tag/v2.14.0). See `guides/upgrade-guide.md` for the Motion 15 SVG changes.
- motion-v 2.14.1: `Motion` state unmounts for elements leaving through Vue's `<Transition>` or `<TransitionGroup>`, motion components accept Vue's native `onDrag` and `style` attribute types, and children entering in a later batch no longer inherit a stale entering set, keeping `delayChildren` delays correct (release notes: https://github.com/motiondivision/motion-vue/releases/tag/v2.14.1).
- motion-v 2.15.0 (depends on `framer-motion` / `motion-dom` ~15.0.3): WAAPI animations are grouped where possible; unitless SVG values such as `cx` and `r` animate as `px` in Firefox, timeline `playTo` stops markers at the target on overshoot, the animation loop keeps running after a callback throws, a fixed body scroll lock preserves layout coordinates, and shared layout exits no longer throw (release notes: https://github.com/motiondivision/motion-vue/releases/tag/v2.15.0).
- Auto-import via `unplugin-vue-components` does not currently support the `<motion />` component; import it manually.

## Related

- [directive (v-motion)](./directive.md)
- [overview](./overview.md)
- [layout-animations](./layout-animations.md)
- [transitions](./transitions.md)
