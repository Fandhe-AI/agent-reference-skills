---
source: https://reactnative.dev/docs/0.89/react-native-devtools
---

# React Native DevTools

The built-in debugger for React Native, based on the Chrome DevTools frontend, with Console, Sources, Network, Performance, Memory, React Components, React Profiler and React Suspense panels.

## Signature / Usage

```text
Open: Dev Menu > "Open DevTools", or press j from the CLI.
Quick breakpoint from the editor: a `debugger;` statement (reaches the device via Fast Refresh).
Console: Ctrl + L clears the console view.
Sources: Cmd + P / Ctrl + P navigates to a source file.
```

## Notes

- Designed for debugging React app concerns, not to replace native tools. To inspect underlying platform layers (e.g. while developing a Native Module), use Android Studio and Xcode.
- Console: view and filter messages, evaluate JavaScript, inspect object properties. Tips: filter box / log levels, Live Expressions, Preserve Logs.
- Sources and breakpoints: click the line-number column to add a breakpoint; step through code with the controls at the top right. A "Paused in Debugger" overlay appears on the device; tap it to resume. Conditional Breakpoints and Logpoints are supported.
- Network panel: requests are recorded automatically when DevTools is open. Captured: `fetch()`, `XMLHttpRequest`, `WebSocket` and `<Image>`. WebSocket connections show their handshake headers plus each message sent and received; unlike HTTP requests, WebSocket events are not shown in the Performance panel. Not supported: network response mocking, simulated network throttling. From Expo SDK 59, apps using Expo use the full Network panel, and requests made through `expo/fetch`, `expo-image` and `expo-asset` are additionally recorded. Response previews are cached in an on-device buffer of at most 100MB; oldest previews are evicted first (metadata is kept). The Initiator tab shows the call stack of a request, and network events also appear in the Network track of the Performance panel.
- Performance panel: records JavaScript execution, React Performance tracks, Network events and custom User Timings in one timeline. Annotations (shift-drag) label a trace; use the `PerformanceObserver` API in your app to observe performance events at runtime.
- Memory panel: take heap snapshots and view JavaScript memory usage over time; an allocation timeline report helps identify leaks.
- React Components panel: inspect and update the rendered component tree; props and state can be modified at runtime. Components optimized with React Compiler are annotated with a "Memo ✨" badge. "Highlight updates when components render" (View Settings) shows re-renders.
- React Profiler panel: record performance profiles of component renders and React commits.
- React Suspense panel: inspect the `<Suspense>` boundaries in your app and see what caused each one to suspend. The boundary map lays out each boundary as it appears on screen, and the timeline below it steps through the order in which they revealed their content; selecting a boundary shows what it was suspended by, such as a `React.lazy()` component or a promise read with `use()`. Source inconsistency: the 0.89 docs page labels this section "Since 0.90", while the 0.89 release blog presents the Suspense panel (React DevTools 8) as a 0.89 feature.
- Reconnecting: DevTools can disconnect when the app is closed, rebuilt, crashes natively, Metro is quit, or a physical device is disconnected. A "Debugging connection was closed" dialog offers Dismiss or "Reconnect DevTools".
- Distinct from the browser Chrome DevTools used for web apps and from React DevTools browser extension; the React panels here are integrated (react).
- 0.89: the Performance panel gains a Frames track and an optional Screenshots toggle (the app records screenshots for changed frames, shown in a filmstrip with frame duration and other metadata); the Network panel records WebSocket events; React DevTools 8 adds the Suspense panel ([0.89 release blog](https://reactnative.dev/blog/2026/12/09/react-native-0.89)). The 0.89 docs integrated panel list is Components, Profiler and Suspense, and drop the "Since 0.83" labels and the "Expo Network" panel differences. The release blog also states these features are available to agents debugging over CDP.
- 0.89.1: the `react-devtools-core` dependency is upgraded to 8.0.0 (react-native 0.89.0 `package.json` declares `^6.1.5`) ([0.89.1 release notes](https://github.com/react/react-native/releases/tag/v0.89.1)).

## Related

- [Debugging Basics](./debugging.md)
- [Debugging Native Code](./debugging-native-code.md)
- [Profiling](./profiling.md)
- [Other Debugging Features](./other-debugging-features.md)
