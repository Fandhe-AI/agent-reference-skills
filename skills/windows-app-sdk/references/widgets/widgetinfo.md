# WidgetInfo

Sealed class containing status information for a widget, including the visual template, data template, custom state, last update time, and host context.

## Signature / Usage

```csharp
public sealed class WidgetInfo
```

```csharp
var runningWidgets = WidgetManager.GetDefault().GetWidgetInfos();
foreach (var widgetInfo in runningWidgets)
{
    var widgetContext = widgetInfo.WidgetContext;
    var widgetId = widgetContext.Id;
    var customState = widgetInfo.CustomState;
}
```

## Options / Props

| Property | Type | Description |
|------|------|-------------|
| `CustomState` | `String` | The current custom state string stored for the widget. |
| `Data` | `String` | The current Adaptive Card JSON data template for the widget. |
| `IsPlaceholderContent` | `Boolean` | Whether the content of the update is placeholder content (Windows App SDK 1.6.6+). |
| `LastUpdateTime` | `DateTimeOffset` | The time the widget was last updated. |
| `Rank` | `Int32` | The rank of the widget relative to other widgets from the same package identity. |
| `Template` | `String` | The current Adaptive Card JSON visual template for the widget. |
| `WidgetContext` | `WidgetContext` | Configuration information about the widget within the widget host. |

## Notes

- Package: `Microsoft.Windows.Widgets.Providers`.
- Obtained via `WidgetManager.GetWidgetInfo(String)` or `WidgetManager.GetWidgetInfos()`.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/widgets/widget-providers (docs commit 9faccce, page ms.date 10/23/2026; fetched 2026-12-23)
- Source: https://learn.microsoft.com/en-us/windows/windows-app-sdk/api/winrt/microsoft.windows.widgets.providers.widgetinfo (page updated_at 2026-07-28; fetched 2026-12-23)

## Related

- [WidgetManager](./widgetmanager.md)
- [WidgetContext](./widgetcontext.md)
- [WidgetUpdateRequestOptions](./widgetupdaterequestoptions.md)
