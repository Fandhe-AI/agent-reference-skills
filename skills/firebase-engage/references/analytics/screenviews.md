---
source: https://firebase.google.com/docs/analytics/screenviews
---

# Screenviews

Log `screen_view` events manually, for example in single-page web apps.

## Signature / Usage

```javascript
import { getAnalytics, logEvent } from "firebase/analytics";

const analytics = getAnalytics();
logEvent(analytics, 'screen_view', {
  firebase_screen: screenName, 
  firebase_screen_class: screenClass
});
```

## Options / Props

| Parameter | Meaning |
| --- | --- |
| `firebase_screen` | Screen name |
| `firebase_screen_class` | Screen class; mobile SDKs use the name of the view controller or activity |

## Notes

- `screenName` and `screenClass` are your own strings. The type definitions require both parameters for this event.
- Automatic screen tracking exists only in the Apple and Android SDKs.
- `setCurrentScreen()` is deprecated in the web SDK. Use this event instead.
- Source: https://firebase.google.com/docs/analytics/screenviews (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Log events](./web-events.md)
