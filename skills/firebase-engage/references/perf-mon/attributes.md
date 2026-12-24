---
source: https://firebase.google.com/docs/perf-mon/attributes
---

# Attributes

Filter performance data by default attributes, or by custom attributes on custom code traces.

## Signature / Usage

`perf` is the instance from `getPerformance(app)`; see [Get started on web](./get-started-web.md).

```javascript
import { trace } from "firebase/performance";

const t = trace(perf, "test_trace");
t.putAttribute("experiment", "A");

// Update scenario
t.putAttribute("experiment", "B");

// Reading scenario
const experimentValue = t.getAttribute("experiment");

// Delete scenario
t.removeAttribute("experiment");

// Read attributes
const traceAttributes = t.getAttributes();
```

## Options / Props

| Platform | Default attributes |
| --- | --- |
| Web | Browser, country, effective connection type, page URL, service worker status, visibility state |
| Apple, Android | App version, country, OS level, device, radio, carrier; network traces also MIME type |

| Custom attribute | Rule |
| --- | --- |
| Number | 5 per trace |
| Name | At most 32 characters, `A-Z`, `a-z`, and `_`, no leading `_`, no spaces |
| Value (web SDK) | 1 to 100 characters |

## Notes

- Set attributes before `stop()`; that call sends the trace.
- The web SDK throws for an invalid name or value, and for names that start with `firebase_`, `google_`, or `ga_`. It accepts up to 40 characters and digits, but keep to the documented rule.
- Never store data that identifies a person, such as an email address. Such data can be deleted without notice.
- Automatic traces cannot have custom attributes.
- Source: https://firebase.google.com/docs/perf-mon/attributes (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Custom code traces](./custom-code-traces.md)
- [Console](./console.md)
