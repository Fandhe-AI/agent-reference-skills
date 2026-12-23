---
source: https://firebase.google.com/docs/perf-mon/page-load-traces
---

# Page load traces

Automatic trace for each page load of a web app, with Core Web Vitals and loading times.

## Signature / Usage

No code besides the initialization is needed. Snippet taken from https://firebase.google.com/docs/perf-mon/get-started-web

```javascript
// Initialize Performance Monitoring and get a reference to the service
const perf = getPerformance(app);
```

## Options / Props

| Metric | Measures |
| --- | --- |
| Largest contentful paint | Until the largest image, text, or video is shown |
| Interaction to next paint | Longest time from an interaction to the next paint |
| Cumulative layout shift | Score of unexpected layout shifts |
| First paint | Until any visual change |
| First contentful paint | Until the first text or image |
| `domInteractive` | Until the page is considered interactive |
| `domContentLoadedEventEnd` | Until the HTML is loaded and parsed |
| `loadEventEnd` | Until the load event completes |

| Attribute | Identifies |
| --- | --- |
| Largest contentful paint element | The element behind the metric |
| Longest interaction to next paint | The element the user interacted with |
| Largest layout shift target | The element that moved |

## Notes

- These traces cannot have custom metrics or attributes.
- Interaction to next paint is missing if the user does not interact with the page.
- First input delay is deprecated. It needs a legacy polyfill, and it is recorded only when the user clicks on the page within 5 seconds of the page load.
- Source: https://firebase.google.com/docs/perf-mon/page-load-traces (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./get-started-web.md)
- [Alerts](./alerts.md)
