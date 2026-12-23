---
source: https://drei.docs.pmnd.rs/performances/performance-monitor
---

# PerformanceMonitor

This component will collect the average fps (frames per second) over time. If after a couple of iterations the averages are below or above a threshold it will trigger onIncline and onDecline callbacks that allow you to respond. Typically you would reduce the quality of your scene, the resolution, effects, the amount of stuff to render, or, increase it if you have enough framerate to fill.

Since this would normally cause ping-ponging between the two callbacks you define upper and lower framerate bounds, as long as you stay within that margin nothing will trigger. Ideally your app should find its way into that margin by gradually altering quality.

## Signature / Usage

A simple example for regulating the resolution. It starts out with 1.5, if the system falls below the bounds it goes to 1, if it's fast enough it goes to 2.

```jsx
function App() {
  const [dpr, setDpr] = useState(1.5)
  return (
    <Canvas dpr={dpr}>
      <PerformanceMonitor onIncline={() => setDpr(2)} onDecline={() => setDpr(1)} />
```

You can also use the `onChange` callback to get notified when the average changes in whichever direction. This allows you to make gradual changes. It gives you a `factor` between 0 and 1, which is increased by incline and decreased by decline. The `factor` is initially 0.5 by default. If your app starts with lowest defaults and gradually increases quality set `factor` to 0. If it starts with highest defaults and decreases quality, set it to 1. If it starts in the middle and can either increase or decrease, set it to 0.5.

The following starts at the highest dpr (2) and clamps the gradual dpr between 0.5 at the lowest and 2 at the highest. If the app is in trouble it will reduce `factor` by `step` until it is either 0 or the app has found its sweet spot above that.

Adapted (not in the official docs): the published `Math.floor(0.5 + 1.5 * factor, 1)` is replaced with rounding to one decimal place.

```jsx
const [dpr, setDpr] = useState(2)
return (
 <Canvas dpr={dpr}>
  <PerformanceMonitor factor={1} onChange={({ factor }) => setDpr(Math.round((0.5 + 1.5 * factor) * 10) / 10)} />
```

If you still experience flip flops despite the bounds you can define a limit of `flipflops`. If it is met `onFallback` will be triggered which typically sets a lowest possible baseline for the app. After the fallback has been called PerformanceMonitor will shut down.

```jsx
<PerformanceMonitor flipflops={3} onFallback={() => setDpr(1)} />
```

PerformanceMonitor can also have children, if you wrap your app in it you get to use `usePerformanceMonitor` which allows individual components down the nested tree to respond to performance changes on their own.

```jsx
;<PerformanceMonitor>
  <Effects />
</PerformanceMonitor>

function Effects() {
  usePerformanceMonitor({ onIncline, onDecline, onFallback, onChange })
  // ...
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| ms | `number` | `250` | Time in milliseconds to collect an average fps |
| iterations | `number` | `10` | Number of averages to collect |
| threshold | `number` | `0.75` | Share of iterations that are matched against the lower and upper bounds |
| bounds | `(refreshrate: number) => [lower: number, upper: number]` | `refreshrate > 100 ? [60, 100] : [40, 60]` | Margin where neither incline nor decline happens |
| flipflops | `number` | `Infinity` | How many times it can incline or decline before `onFallback` is called |
| factor | `number` | `0.5` | Initial factor between 0 and 1 |
| step | `number` | `0.1` | Added to or subtracted from the factor on each incline/decline |
| onIncline | `(api: PerformanceMonitorApi) => void` | — | Performance is at or above the upper bound |
| onDecline | `(api: PerformanceMonitorApi) => void` | — | Performance is below the lower bound |
| onChange | `(api: PerformanceMonitorApi) => void` | — | The factor changed |
| onFallback | `(api: PerformanceMonitorApi) => void` | — | The number of flipflops was exceeded |
| children | `React.ReactNode` | — | Children may use `usePerformanceMonitor` |

### PerformanceMonitorApi

| Name | Type | Description |
| --- | --- | --- |
| fps | `number` | Current fps |
| factor | `number` | Current performance factor, between 0 and 1 |
| refreshrate | `number` | Current highest fps, usable to determine the device refresh rate |
| frames | `number[]` | Fps samples taken over time |
| averages | `number[]` | Averages of frames taken over n iterations |

## Notes

- The published type marks `bounds` as required with `refreshrate > 90 ? [50, 90] : [50, 60]`. In v10.7.9 it is optional and defaults to `refreshrate > 100 ? [60, 100] : [40, 60]`.
- The published comment on `onDecline` says "lower than the upper bound"; the implementation compares against the lower bound.
- The fallback triggers when the flip count is greater than `flipflops`.
- `Math.floor` takes a single argument and returns an integer, hence the adapted `onChange` example.
- The first two examples elide their closing tags, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/PerformanceMonitor.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/performances/performance-monitor.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [AdaptiveDpr](./adaptive-dpr.md)
