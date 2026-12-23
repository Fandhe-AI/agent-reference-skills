# DispatcherQueueTimer

Executes a task on a `DispatcherQueue` periodically (or once) after a time interval elapses. Created via `DispatcherQueue.CreateTimer()`.

## Signature / Usage

```csharp
DispatcherQueueController controller = DispatcherQueueController.CreateOnDedicatedThread();
DispatcherQueue queue = controller.DispatcherQueue;

DispatcherQueueTimer repeatingTimer = queue.CreateTimer();
repeatingTimer.Interval = TimeSpan.FromSeconds(5);
repeatingTimer.IsRepeating = true; // defaults to true

repeatingTimer.Tick += (s, e) =>
{
    DoWork();
};

repeatingTimer.Start();
// ...
repeatingTimer.Stop();
```

A repeating timer on a new dedicated thread (C++/WinRT):

```cppwinrt
using namespace winrt::Microsoft::UI::Dispatching;

DispatcherQueueController queueController{
    DispatcherQueueController::CreateOnDedicatedThread()
};
DispatcherQueueTimer timer{ queueController.DispatcherQueue().CreateTimer() };

timer.Interval(std::chrono::seconds{ 1 });
timer.Tick([](auto const&, auto const&)
{
    // This handler runs on the dedicated DispatcherQueue thread.
});
timer.Start();
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `Interval` | `TimeSpan` (get/set) | The timer interval. |
| `IsRepeating` | `bool` (get/set) | Whether the timer fires repeatedly (`true`) or once (`false`). |
| `IsRunning` | `bool` (get) | Whether the timer is currently running. |
| `Start()` | method | Starts the timer. |
| `Stop()` | method | Stops the timer. |
| `Tick` | event | Raised when `Interval` elapses. |

## Notes

- Applies to WinUI 3 / Windows App SDK apps (`Microsoft.UI.Dispatching` namespace) — distinct from UWP/Win32 `Windows.System.Threading.ThreadPoolTimer` (see the thread pool page), which is not tied to a `DispatcherQueue`.
- The tick handler is guaranteed to run only after the interval expires, but may be delayed further by other pending items in the queue; timer tasks run at a priority lower than idle.
- Timers don't keep the `DispatcherQueue` event loop alive — a timer created after the event loop has stopped is never processed.
- Retain the controller and timer for as long as you need the timer. When you no longer need the queue, stop the timer and call `ShutdownQueueAsync`.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/dispatcherqueue (threading model section re-checked 2026-12-23).

## Related

- [DispatcherQueue](./dispatcher-queue.md)
- [DispatcherQueueController](./dispatcher-queue-controller.md)
- [Thread pool](./thread-pool.md)
