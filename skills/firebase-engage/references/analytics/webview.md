---
source: https://firebase.google.com/docs/analytics/webview
---

# Analytics in a WebView

Forward events and user properties from JavaScript in a mobile WebView to the native Analytics SDK.

## Signature / Usage

```javascript
function logEvent(name, params) {
  if (!name) {
    return;
  }

  if (window.AnalyticsWebInterface) {
    // Call Android interface
    window.AnalyticsWebInterface.logEvent(name, JSON.stringify(params));
  } else if (window.webkit
      && window.webkit.messageHandlers
      && window.webkit.messageHandlers.firebase) {
    // Call iOS interface
    var message = {
      command: 'logEvent',
      name: name,
      parameters: params
    };
    window.webkit.messageHandlers.firebase.postMessage(message);
  } else {
    // No Android or iOS interface found
    console.log("No native APIs found.");
  }
}
```

Log an in-app purchase manually (iOS, Analytics SDK 12.5.0+):

```javascript
function logManualPurchaseEvent() {
  // For manually tracking in-app purchases within a WebView, log the in-app purchase event:
  logEvent("in_app_purchase", {
    currency: "USD",
    price: 0.99,
    product_id: "prod_123",
    product_name: "Product 123",
    quantity: 1,
    value: 0.99,
  });
}
```

## Options / Props

| Message field (iOS) | Android method | Content |
| --- | --- | --- |
| `command: 'logEvent'`, `name`, `parameters` | `logEvent(name, jsonParams)` | Event; Android gets the parameters as a JSON string |
| `command: 'setUserProperty'`, `name`, `value` | `setUserProperty(name, value)` | User property; build it like `logEvent` above |

## Notes

- The native app must provide the bridge: a `WKScriptMessageHandler` named `firebase` on iOS, and an object named `AnalyticsWebInterface` with `@JavascriptInterface` methods on Android. The [official page](https://firebase.google.com/docs/analytics/webview) and the [sample](https://github.com/firebase/analytics-webview) show the native code.
- On Android, the `@JavascriptInterface` bridge object is exposed to all frames of the WebView, and the app cannot verify which origin is calling ([Android: native bridges](https://developer.android.com/privacy-and-security/risks/insecure-webview-native-bridges)). Load only content you trust, and validate names and values in native code.
- The SDK does not remove duplicates between manual and automatic in-app purchase events.
- This `logEvent()` is your own function, not the one from `firebase/analytics`.
- Source: https://firebase.google.com/docs/analytics/webview (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Log events](./web-events.md)
