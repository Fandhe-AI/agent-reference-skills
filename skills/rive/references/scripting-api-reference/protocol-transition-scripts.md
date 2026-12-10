# Transition Scripts

A Transition shows one child (a component instance) at a time, like a Solo. When the active child changes, a Transition script draws the change between the outgoing and incoming child, such as a crossfade, slide or wipe.

## Signature / Usage

New Transition scripts start with a crossfade:

```lua
type MyTransition = {
  t: number,
  duration: number,
}

function init(self: MyTransition, context: Context): boolean
  self.t = 1
  self.duration = 0.3
  return true
end

-- Called when the active child changes. `direction` is 1 when moving to a
-- higher index, -1 to a lower index (0 on first show). Reset the progress clock.
function changed(
  self: MyTransition,
  from: TransitionChild?,
  to: TransitionChild?,
  direction: number
)
  self.t = 0
end

-- Advance the transition. Return false to signal completion.
function advance(self: MyTransition, seconds: number): boolean
  if self.t >= 1 then
    return false
  end
  self.t = math.min(1, self.t + seconds / self.duration)
  return self.t < 1
end

-- Composite the outgoing (from) and incoming (to) children.
function draw(
  self: MyTransition,
  renderer: Renderer,
  from: TransitionChild?,
  to: TransitionChild?
)
  if from then
    renderer:save()
    renderer:modulateOpacity(1 - self.t)
    from:draw(renderer)
    renderer:restore()
  end
  if to then
    renderer:save()
    renderer:modulateOpacity(self.t)
    to:draw(renderer)
    renderer:restore()
  end
end

-- Return a factory function that Rive uses to build the Transition instance.
return function(): Transition<MyTransition>
  return {
    t = 1,
    duration = 0.3,
    init = init,
    changed = changed,
    advance = advance,
    draw = draw,
  }
end
```

## Notes

- Setup: create a script with type **Transition**, add it to the artboard like other scripts, then add component instances as children of the Transition (only component instances can be switched between; other children stay in place). Use **Active** in the Inspector to choose the shown child; changing it plays the script, and it can be keyed or data bound. The script only animates the change while the artboard is playing; in design mode the Transition switches children instantly.
- A Transition can also take children from a view model list: bind **Source** in the Inspector, and each list item becomes an extra child after the component instances added in the Hierarchy.
- `changed` runs when the active child changes (reset progress here). `advance` runs every frame while the transition runs; return `false` when done and the Transition goes back to drawing the active child normally. `draw` composites the two children; wrap each `child:draw(renderer)` in renderer state (opacity, transforms, clipping) to build the effect.
- Distinct from [protocol-transition-condition-scripts.md](./protocol-transition-condition-scripts.md), which decide when a State Machine moves between states. The `Transition` / `TransitionChild` interface members are in [interface-misc.md](./interface-misc.md); `TransitionChild.artboard` returns an [ArtboardView](./artboard-view.md).
- Source: https://rive.app/docs/scripting/protocols/transition-scripts.md (fetched 2026-12-10)

## Related

- [protocol-overview.md](./protocol-overview.md)
- [interface-misc.md](./interface-misc.md)
- [renderer.md](./renderer.md)
