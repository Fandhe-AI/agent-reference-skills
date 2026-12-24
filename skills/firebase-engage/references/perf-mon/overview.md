---
source: https://firebase.google.com/docs/perf-mon
---

# Performance Monitoring overview

Collects traces of page loads, network requests, and your own code from web and mobile apps. The web SDK is a beta release.

## Signature / Usage

Monitoring starts when the SDK is initialized. Snippet taken from https://firebase.google.com/docs/perf-mon/get-started-web

```javascript
import { initializeApp } from "firebase/app";
import { getPerformance } from "firebase/performance";

// TODO: Replace the following with your app's Firebase project configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);


// Initialize Performance Monitoring and get a reference to the service
const perf = getPerformance(app);
```

## Options / Props

| Trace | Web | Apple, Android |
| --- | --- | --- |
| [Page load](./page-load-traces.md) | Automatic | No |
| [Network request](./network-traces.md) | Automatic | Automatic, plus custom network traces |
| [Custom code](./custom-code-traces.md) | Your code | Your code |
| [App start, foreground, background](./app-start-foreground-background-traces.md) | No | Automatic |
| [Screen rendering](./screen-traces.md) | No | Automatic |

| Term | Meaning |
| --- | --- |
| Trace | Report of data between two points in time |
| Metric | Number that is measured in a trace, such as duration |
| Attribute | String that segments the data, such as country |

## Notes

- URLs are stored without URL parameters, as aggregated patterns. Personally identifiable information in the URL path is still your responsibility.
- Do not put personally identifiable information into trace names or attributes.
- Source: https://firebase.google.com/docs/perf-mon (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./get-started-web.md)
- [Alerts](./alerts.md)
