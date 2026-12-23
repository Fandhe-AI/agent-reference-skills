# FocusSessionManager

`Windows.UI.Shell.FocusSessionManager` detects whether a Windows 11 Focus session is currently active, so an app can reduce its own distracting behavior (auto-playing GIFs, animations, sounds) while the session is running. By default, a focus session turns on Do not disturb and hides taskbar flashing and badges; users can change these options.

## Signature / Usage

```csharp
private void UpdateStatusBar(string message)
{
    var focusActive = false;
    if (Windows.Foundation.Metadata.ApiInformation.IsTypePresent(
            "Windows.UI.Shell.FocusSessionManager") &&
        Windows.UI.Shell.FocusSessionManager.IsSupported)
    {
        var manager = Windows.UI.Shell.FocusSessionManager.GetDefault();
        focusActive = manager.IsFocusActive;
    }

    if (!focusActive)
    {
        StatusTextBlock.Text = message;
    }
}
```

Monitor state changes from a WinUI 3 `Page` (`SetAnimatedGifAutoPlay` is a helper you implement):

```csharp
// MainPage.xaml.cs
private Windows.UI.Shell.FocusSessionManager? _focusSessionManager;

protected override void OnNavigatedTo(NavigationEventArgs e)
{
    base.OnNavigatedTo(e);

    if (Windows.Foundation.Metadata.ApiInformation.IsTypePresent(
            "Windows.UI.Shell.FocusSessionManager") &&
        Windows.UI.Shell.FocusSessionManager.IsSupported)
    {
        _focusSessionManager = Windows.UI.Shell.FocusSessionManager.GetDefault();
        _focusSessionManager.IsFocusActiveChanged += Manager_IsFocusActiveChanged;
        SetAnimatedGifAutoPlay(!_focusSessionManager.IsFocusActive);
    }
}

protected override void OnNavigatedFrom(NavigationEventArgs e)
{
    if (_focusSessionManager is not null)
    {
        _focusSessionManager.IsFocusActiveChanged -= Manager_IsFocusActiveChanged;
        _focusSessionManager = null;
    }

    base.OnNavigatedFrom(e);
}

private void Manager_IsFocusActiveChanged(Windows.UI.Shell.FocusSessionManager sender, object args)
{
    if (!DispatcherQueue.TryEnqueue(() =>
        {
            if (_focusSessionManager is not null)
            {
                SetAnimatedGifAutoPlay(!_focusSessionManager.IsFocusActive);
            }
        }))
    {
        System.Diagnostics.Debug.WriteLine("Focus update wasn't queued because the dispatcher is shutting down.");
    }
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `IsSupported` | static property → `bool` | Whether `FocusSessionManager` is supported on the current device. Check before getting a manager instance. |
| `GetDefault()` | static method → `FocusSessionManager` | Returns the manager instance for the current app. |
| `IsFocusActive` | property → `bool` | Whether a Focus session is currently active on the device. |
| `IsFocusActiveChanged` | event | Raised when the device's Focus session state changes; read `sender.IsFocusActive` in the handler for the new value. |

## Notes

- Namespace: `Windows.UI.Shell` — a Windows Runtime API, not a `Microsoft.Windows.*` Windows App SDK type. The examples are WinUI 3 fragments built with Windows SDK 10.0.26100.0 or later.
- If the app runs on Windows versions that don't expose this API, check `ApiInformation.IsTypePresent` before accessing `FocusSessionManager`, then `IsSupported`. The presence of the Focus feature in Windows 11 doesn't guarantee that the API is available.
- The Focus session state isn't the same as the Do not disturb state: Do not disturb can be enabled independently and can remain on after a focus session ends.
- Marshal UI work through `DispatcherQueue` and unsubscribe from `IsFocusActiveChanged` when leaving the page (or in the window's `Closed` handler).
- `TryStartFocusSession` and `DeactivateFocus` are Limited Access Feature APIs that require approval and an unlock token; detecting state doesn't grant permission to control sessions.
- Source: https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/applifecycle/focus-session (docs commit 9faccce, page ms.date 10/23/2026; fetched 2026-12-23)

## Related

- [PowerManager](./power-manager.md)
