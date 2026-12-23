# Widget templates (Adaptive Cards)

For an Adaptive Card widget, the UI and interactions are defined with an Adaptive Cards JSON template and, optionally, a separate JSON data payload, authored and previewed with the [Adaptive Cards Designer](https://adaptivecards.microsoft.com/designer).

## Signature / Usage

```json
{
    "type": "AdaptiveCard",
    "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
    "version": "1.6",
    "body": [
    {
      "type": "TextBlock",
      "text": "You have clicked the button ${count} times"
    },
    {
      "type": "TextBlock",
       "text": "Rendering Only if Small",
      "$when": "${$host.widgetSize==\"small\"}"
    },
    {
      "type": "TextBlock",
      "text": "Rendering Only if Medium",
      "$when": "${$host.widgetSize==\"medium\"}"
    },
    {
      "type": "TextBlock",
      "text": "Rendering Only if Large",
      "$when": "${$host.widgetSize==\"large\"}"
    }
    ],
   "actions": [
    {
      "type": "Action.Execute",
      "title": "Increment",
      "verb": "inc"
    }
  ]
}
```

## Options / Props

| Host property | Value | Description |
|------|------|-------------|
| `host.widgetSize` | `"small"` \| `"medium"` \| `"large"` | Size of the pinned widget; drive conditional layout via `$when`. |
| `host.hostTheme` | `"light"` \| `"dark"` | Current device theme. |
| `host.isSettingsPayload` | `true` \| `false` | `true` when the user clicked **Customize widget**; alternative signal to `IWidgetProvider2.OnCustomizationRequested`. |
| `host.isHeaderSupported` | `true` \| `false` | `true` when header customization is supported. |
| `host.isHeader` | `true` \| `false` | `true` when the host is requesting a payload for the widget header. |
| `host.isWebSupported` | `true` \| `false` | `false` when the host cannot render a widget's web content (fallback payload is shown). |
| `host.isUserContextAuthenticated` | `true` \| `false` | `false` restricts supported actions to `Action.OpenUrl`. |

## Notes

- `$host` properties are supplied by the Widgets Board at runtime and are separate from the provider's data payload; adding a `widgetSize` field to the sample data doesn't set `$host.widgetSize`.
- Data binding uses the Adaptive Cards Template Language (`${...}`, `$when` for conditional layout) against the data payload set via `WidgetUpdateRequestOptions.Data`.
- `Action.Execute` is forwarded to the provider's `OnActionInvoked`; the `verb` string is app-defined. `Action.OpenUrl` navigates to a URL and doesn't invoke that callback.
- When `$host.isUserContextAuthenticated` is false, only `Action.OpenUrl` is supported; don't offer `Action.Execute` interactions.
- The Designer uses its own renderer and host options and doesn't supply Windows-specific `$host` values. Check `$host.widgetSize` conditions in the Widgets Board, for each supported size and theme.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/widgets/widgets-create-a-template (docs commit 9faccce, page ms.date 10/27/2026; fetched 2026-12-23)

## Related

- [WidgetUpdateRequestOptions](./widgetupdaterequestoptions.md)
- [implement-widget-provider](./implement-widget-provider.md)
