# WidgetUpdateRequestOptions

Sealed class providing data for calls to `WidgetManager.UpdateWidget`, used to push an updated visual template, data, custom state, and rank for a widget.

## Signature / Usage

```csharp
public sealed class WidgetUpdateRequestOptions
```

```csharp
WidgetUpdateRequestOptions updateOptions = new WidgetUpdateRequestOptions(widgetId);
updateOptions.Template = templateJson;
updateOptions.Data = dataJson;
updateOptions.CustomState = customState.ToString();
WidgetManager.GetDefault().UpdateWidget(updateOptions);
```

## Options / Props

| Member | Type | Description |
|------|------|-------------|
| `WidgetUpdateRequestOptions(String widgetId)` (constructor) | — | Initializes a new instance for the widget with the given ID. |
| `WidgetId` | `String` | The ID of the widget to be updated (read-only, set via constructor). |
| `CustomState` | `String` | Custom state string for the widget. |
| `Data` | `String` | Adaptive Card data template for the widget. |
| `IsPlaceholderContent` | `Boolean?` | Whether the content of the update is placeholder content (Windows App SDK 1.6.6+). |
| `Rank` | `Int32?` | Rank of the widget relative to other widgets from the same package identity. |
| `Template` | `String` | Adaptive Card visual template for the widget. |
| `UnsetValue` | (sentinel) | Sentinel value indicating that the associated property is unset. |

## Notes

- Package: `Microsoft.Windows.Widgets.Providers`.
- Any property not set on an instance is left unmodified on the widget host — only set the properties you intend to update.
- Setting a property to an empty string clears the stored value (e.g. setting `CustomState = ""` erases the widget's stored custom state).
- `IsPlaceholderContent` was added in Windows App SDK 1.6.6. Set it to `true` for content that isn't yet personalized or actionable (the host may prioritize other widgets with customized content), and `false` when you supply personalized content.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/widgets/implement-widget-provider-cs (docs commit 9faccce, page ms.date 12/03/2026; fetched 2026-12-23)
- Source: https://learn.microsoft.com/en-us/windows/windows-app-sdk/api/winrt/microsoft.windows.widgets.providers.widgetupdaterequestoptions (page updated_at 2026-07-28; fetched 2026-12-23)

## Related

- [WidgetManager](./widgetmanager.md)
- [WidgetInfo](./widgetinfo.md)
