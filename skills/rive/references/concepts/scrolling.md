# Scrolling

Two constraints that work with Layouts: **Scroll** makes the content of a Layout scrollable when it overflows its parent, and **Scroll Bar Thumb** turns a Layout into a draggable scroll bar thumb that stays in sync with it.

## Signature / Usage

**Content scrolling** hierarchy: a Scroll view Layout (defines the visible scroll area) containing a Scroll content Layout containing the Scroll items. Add the **Scroll** constraint to the Scroll content Layout. Its size sets how far the content can scroll, so set it to hug its contents or to a fixed size larger than the scroll view. If the Scroll content holds text directly, such as a long block of text, hugging also needs **Hug past bounds** so it can grow larger than the scroll view; Scroll content made of child Layouts doesn't need this.

**Scroll bar** hierarchy: a Scroll bar Layout (track) containing a Scroll thumb Layout. Add a **Scroll Bar Thumb** constraint to the thumb, then use the target button in its options to select the Layout with the Scroll constraint.

People can scroll by dragging, with a mouse wheel or trackpad, or you can drive scrolling from an animation or Data Binding.

## Options / Props

| Property | Description |
| --- | --- |
| Direction | `Vertical`, `Horizontal`, or `All` |
| Interactive | Lets the viewer scroll the content by dragging; turn off to scroll only from an animation or Data Binding. On by default |
| Wheel / Trackpad | Also scrolls with a mouse wheel or trackpad; turn off to make the scroll view drag-only. On by default; no effect when Interactive is off |
| Threshold | How far, in units, the pointer must move before a drag starts scrolling; raise it so taps on scroll items aren't mistaken for drags |
| Drag Multiplier | Scales how far the content moves for each drag or wheel movement. Default 1 |
| Scroll Percent X / Y | Scroll position as a percentage (0% is top or left). Each appears only when the direction allows that axis. Keyable and bindable |
| Scroll Index | Scrolls to an item by its zero-based index; only with `Vertical` or `Horizontal`. Keyable and bindable |
| Physics: Elastic | Decelerates after a flick and rubber-bands at the edges; tuned with Friction, Speed Multiplier and Elastic Factor |
| Physics: Clamped | Content moves with the pointer and stops at the edges, with no momentum |
| Snap | Content always comes to rest with an item aligned to the top or left. Off by default |
| Scroll Active (read-only) | True while the content is being dragged or is still moving. Bindable |
| Velocity X / Y (read-only) | Current scroll speed on each axis. Bindable |
| Virtualize (lists only) | Creates components only for visible items; **Buffer** keeps extra items ready on each side. Stack layouts can't be virtualized; a grid can be only if every child of the scroll content is a list |
| Carousel (lists only) | The list loops endlessly in both directions; also turns on Virtualize |
| Direction (Scroll Bar Thumb) | The axis the thumb moves along |
| Auto Size (Scroll Bar Thumb) | Resizes the thumb to show how much content is visible; when off, the thumb keeps the size you set |

## Notes

- For a Data Binding list, put a single list inside the scroll content instead of separate scroll items.
- Scroll Percent and Scroll Index both set the same scroll offset. Use only one at a time; for example, don't key both on the same frame.
- To combine keyed scroll positions with dragging, transition to an empty "reset" state as soon as the viewer interacts with the scroll view, for example with a **Pointer Down** listener; otherwise the keyed value overrides the drag.
- Wheel / trackpad with nested scroll views: each gesture scrolls the view that matches its direction, and a flick that starts in the inner view keeps scrolling the inner view instead of passing to the outer one.
- Drag with nested scroll views (web runtime 2.61.0+, on by default): one view takes the drag and keeps it until the pointer lifts. With a vertical list inside a vertical list, the innermost view that can still move scrolls; with a horizontal carousel inside a vertical list, whichever direction the drag moves first wins; a view already at its end leaves the next drag to the view around it. Files with nested scroll views scroll differently than before (https://github.com/rive-app/rive-wasm/releases/tag/2.61.0).
- Source: https://rive.app/docs/editor/constraints/scroll-constraint.md (fetched 2026-12-23)
- Source: https://rive.app/docs/editor/layouts/scrolling.md (fetched 2026-12-23)

## Related

- [Layout](./layout.md)
- [Lists](./data-binding-lists.md)
