---
source: https://docs.expo.dev/modules/v2/reference/events/
---

# Expo Modules API 2.0: Events

> **Warning**: Expo Modules API 2.0 is in beta and available in **SDK 59 and later**. Its API can still change.

Declare an event as a property with `@Event` and call the property to send it. Modules and shared objects can send events.

## Signature / Usage

### Declare and send (Kotlin and Swift)

```kotlin
@Record
data class ProgressEvent(val percent: Double)

@ExpoModule("MyModule")
class MyModule : Module() {
  @Event(name = "progress")
  private val onProgress = event<ProgressEvent>()

  private fun reportProgress(percent: Double) {
    onProgress(ProgressEvent(percent))
  }
}
```

```swift
@Record
struct ProgressEvent {
  var percent: Double
}

@ExpoModule("MyModule")
public final class MyModule: Module {
  @Event
  var onProgress: (ProgressEvent) -> Void

  private func reportProgress(percent: Double) {
    onProgress(ProgressEvent(percent: percent))
  }
}
```

```ts
const subscription = MyModule.addListener('progress', event => {
  console.log(event.percent);
});

// Later, to stop listening:
subscription.remove();
```

The JavaScript event name is the property name without the `on` prefix. Override it with `@Event(name = "didProgress")` (Kotlin) or `@Event("didProgress")` (Swift). An event can be sent from any thread.

### Start and stop observing

Swift overrides `didStartListening(event:)` / `didStopListening(event:)` (the argument is the JavaScript event name); Kotlin passes `onStartObserving` / `onStopObserving` to `event()`:

```kotlin
@Event(name = "batteryLevelDidChange")
private val onBatteryLevelChange = event<BatteryLevelEvent>(
  onStartObserving = ::registerBroadcastReceivers,
  onStopObserving = ::unregisterBroadcastReceivers
)
```

## Options / Props

| Swift option | Behavior |
| --- | --- |
| (none) | Scheduled on the JavaScript thread; listeners run later, even when sent on the JavaScript thread. |
| `.inline` | Listeners run before the call returns when sent on the JavaScript thread; scheduled otherwise. Never blocks. |
| `.blocking` | Listeners run before the call returns on any thread; another thread waits. |

```swift
@Event(.inline)
var onChange: (String) -> Void

@Event("tick", .blocking)
var onTick: () -> Void
```

In Kotlin, an event sent on the JavaScript thread runs listeners before the call returns; from another thread it is scheduled. Kotlin has no options.

## Notes

- Prefer `.inline`. `.blocking` can freeze the UI from the main thread, deadlock if the JavaScript thread waits on the caller, and block a cooperative pool thread from `async` code.
- With either option, the event can overtake earlier events sent without one, and listeners can call back into the module, so update state first.
- In Swift, a `() -> Void` event sends `undefined`. A payload that holds `Any` needs `sending`. An event sent by a shared object before it has a JavaScript object is dropped.
- The `isObserved` property tells whether JavaScript listens. In Kotlin, an event and a `@JS` member with the same JavaScript name are a build error.
- Source: https://docs.expo.dev/modules/v2/reference/events/ (docs/pages/modules/v2/reference/events.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Lifecycle and app context](./lifecycle.md)
- [Modules](./modules.md)
