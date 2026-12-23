# Web widget providers

Widget providers can populate a widget's content with HTML served from a URL instead of defining its body with Adaptive Cards. The provider still supplies an Adaptive Card JSON payload that specifies the content URL, and must still implement `IWidgetProvider` when it adds `IWidgetResourceProvider` or `IWidgetProviderMessage`.

## Signature / Usage

```json
{
    "type": "AdaptiveCard",
    "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
    "version": "1.6",
    "body": [
        {
            "type": "TextBlock",
            "text": "Open the app to view this content.",
            "wrap": true
        }
    ],
    "metadata": {
        "webUrl": "https://contoso.com/widgetprovider.html"
    }
}
```

```csharp
internal class WidgetProvider : IWidgetProvider, IWidgetResourceProvider
```

```csharp
void IWidgetResourceProvider.OnResourceRequested(WidgetResourceRequestedArgs args)
{
    if (args.Request.Uri == "https://contoso.com/logo-image")
    {
        var imageUri = new System.Uri("ms-appx:///Assets/image.png");
        var content = RandomAccessStreamReference.CreateFromUri(imageUri);
        var response = new WidgetResourceResponse(content, "OK", 200);
        response.Headers.Add("Content-Type", "image/png");
        args.Response = response;
    }
}
```

```csharp
internal class WidgetProvider : IWidgetProvider, IWidgetProviderMessage
```

```csharp
public void OnMessageReceived(WidgetMessageReceivedArgs args)
{
    System.Console.WriteLine($"Message received from widget {args.WidgetContext.Id}: {args.Message}");
}
```

```csharp
private static void SendLocationToWidget(WidgetContext widgetContext, string location)
{
    string message = System.Text.Json.JsonSerializer.Serialize(
        new { current_location = location });
    WidgetManager.GetDefault().SendMessageToContent(widgetContext.Id, message);
}
```

## Options / Props

| Piece | Description |
|------|-------------|
| `metadata.webUrl` | Field of the Adaptive Card payload passed to `WidgetManager.UpdateWidget`; points to the URL supplying the widget's HTML content. |
| `body` | Fallback content for hosts that don't support loading web content. |
| `IWidgetResourceProvider.OnResourceRequested` | Intercepts resource requests matching the *WebRequestFilter* declared on the widget's `Definition`; set `WidgetResourceRequestedArgs.Response` to a `WidgetResourceResponse`, or leave it unset to let the system fetch from the web. |
| `IWidgetProviderMessage.OnMessageReceived` | Receives string messages posted from the web content via `window.chrome.webview.postMessage`. |
| `WidgetManager.SendMessageToContent(widgetId, message)` | Sends a string message to the web content; pass the instance ID (`WidgetContext.Id`), not the definition ID. |

## Notes

- **Availability: only to users in the European Economic Area (EEA).**
- The resource and messaging APIs were introduced in Windows App SDK 1.6.3.
- Use the `$host.isWebSupported` template property to further adapt the fallback presentation.
- The *WebRequestFilter* uses the Match Patterns format (Punycode where necessary) and must match the origin of `webUrl`. All matching content types are redirected, so limit the filter to resources your provider handles.
- If `OnResourceRequested` awaits work before setting the response, call `GetDeferral` before the callback returns and complete it in a `finally` block.
- You can modify `args.Request.Headers` before the system fetches a resource. Only add credentials to requests for origins you trust; a filter match alone isn't authorization to send a token.
- Serialize structured messages (`JsonSerializer`) rather than building JSON with string interpolation, and parse the string in the web content.
- Web widget providers aren't feed providers.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/widgets/web-widget-providers (docs commit 9faccce, page ms.date 10/23/2026; fetched 2026-12-23)

## Related

- [IWidgetProvider](./iwidgetprovider.md)
- [widget-provider-manifest](./widget-provider-manifest.md)
- [implement-widget-provider](./implement-widget-provider.md)
