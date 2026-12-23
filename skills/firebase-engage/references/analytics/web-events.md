---
source: https://firebase.google.com/docs/analytics/web/events
---

# Log events on web

Log recommended and custom events with `logEvent()`.

## Signature / Usage

```javascript
import { getAnalytics, logEvent } from "firebase/analytics";

const analytics = getAnalytics();
logEvent(analytics, 'select_content', {
  content_type: 'image',
  content_id: 'P12453'
});
```

A custom event:

```javascript
import { getAnalytics, logEvent } from "firebase/analytics";

const analytics = getAnalytics();
logEvent(analytics, 'goal_completion', { name: 'lever_puzzle'});
```

## Options / Props

| Parameter | Purpose |
| --- | --- |
| Prescribed parameters | Defined for each [recommended event](https://support.google.com/analytics/answer/9267735) |
| Custom parameters | Dimensions or metrics after you register them under **Analytics > Custom Definitions** |
| `value` | General purpose number, such as revenue, distance, time, or points |

| `options` field | Meaning |
| --- | --- |
| `global` | `true` sends the event to all measurement IDs on the page instead of only the Firebase one |

## Notes

- Some events are logged automatically.
- Event names are case-sensitive. The limit is 500 event types per app (2,000 with Google Analytics 360); the volume is not limited.
- `logEvent()` returns nothing. The SDK writes failures to the console, so check events in [DebugView](./debugview.md).
- For `select_content`, the type definitions of the SDK declare `item_id`, not `content_id`. `content_id` is accepted as an additional parameter.
- Do not send personally identifiable information in parameters.
- Source: https://firebase.google.com/docs/analytics/web/events (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Measure ecommerce](./measure-ecommerce.md)
- [Screenviews](./screenviews.md)
