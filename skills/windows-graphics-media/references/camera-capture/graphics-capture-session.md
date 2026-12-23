# GraphicsCaptureSession

Allows the application to take screen captures — starts and manages an active screen/window capture bound to a `Direct3D11CaptureFramePool` and `GraphicsCaptureItem`.

## Signature / Usage

```csharp
public sealed class GraphicsCaptureSession : System.IDisposable
```

```csharp
GraphicsCaptureSession session = framePool.CreateCaptureSession(item);
session.IsCursorCaptureEnabled = false;
session.IsBorderRequired = true;
session.StartCapture();

// later
session.Dispose();
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `IsCursorCaptureEnabled` | `Boolean` | Whether the cursor is included in the captured content. |
| `IsBorderRequired` | `Boolean` | Whether a colored border must be drawn around the captured window/display to indicate capture is in progress. |
| `IncludeSecondaryWindows` | `Boolean` | Whether secondary windows are included in the capture. |
| `ConfigurationIteration` | `UInt64` | Read-only. No description in the official reference; listed for `winrt-26100` and later. |
| `MinUpdateInterval` | `TimeSpan` | No description in the official reference; listed for `winrt-26100` and later. |
| `DirtyRegionMode` | `GraphicsCaptureDirtyRegionMode` | No description in the official reference; listed for `winrt-26100` and later. |

## Methods

| Name | Description |
|------|-------------|
| `StartCapture()` | Starts the capture session, allowing frames to be produced into the bound frame pool. |
| `IsSupported()` (static) | Returns whether screen capture is supported on the current device. |
| `Close()` / `Dispose()` | Closes the session and releases resources. |

## Notes

- Namespace: `Windows.Graphics.Capture` (WinRT).
- Created via `Direct3D11CaptureFramePool.CreateCaptureSession(GraphicsCaptureItem)`.
- `IsBorderRequired` requires Windows 10, version 2104 (10.0.20348.0) or later.
- Before the system disables the border, the app must declare the `graphicsCaptureWithoutBorder` capability in its package manifest and get user consent with `GraphicsCaptureAccess.RequestAccessAsync(GraphicsCaptureAccessKind.Borderless)`, which displays a prompt. If the user denies access, setting `IsBorderRequired = false` succeeds but is ignored and the border is displayed.
- The border is also displayed if another app on the device sets `IsBorderRequired` to `true` for the same window or display.
- Source: https://learn.microsoft.com/en-us/uwp/api/windows.graphics.capture.graphicscapturesession (fetched 2026-12-23)
- Source: https://learn.microsoft.com/en-us/uwp/api/windows.graphics.capture.graphicscapturesession.isborderrequired (fetched 2026-12-23)
- Source: https://learn.microsoft.com/en-us/uwp/api/windows.graphics.capture.graphicscapturesession.configurationiteration (fetched 2026-12-23)
- Source: https://learn.microsoft.com/en-us/uwp/api/windows.graphics.capture.graphicscapturesession.minupdateinterval (fetched 2026-12-23)
- Source: https://learn.microsoft.com/en-us/uwp/api/windows.graphics.capture.graphicscapturesession.dirtyregionmode (fetched 2026-12-23)
- Source: https://learn.microsoft.com/en-us/uwp/api/windows.graphics.capture.graphicscaptureaccess.requestaccessasync (fetched 2026-12-23)

## Related

- [GraphicsCaptureItem](./graphics-capture-item.md)
- [Direct3D11CaptureFramePool](./direct3d11-capture-frame-pool.md)
