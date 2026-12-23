---
source: https://firebase.google.com/docs/perf-mon/troubleshooting
---

# Performance Monitoring troubleshooting

Missing data on web, sampling, and delayed loading with the standalone SDK.

## Signature / Usage

Delay the initialization until the page has loaded, if Performance Monitoring is the only Firebase product in the app.

Adapted (not in the official docs): the placeholder for the SDK URL is replaced by the file that works with this script.

```javascript
(function(sa,fbc){function load(f,c){var a=document.createElement('script');
a.async=1;a.src=f;var s=document.getElementsByTagName('script')[0];
s.parentNode.insertBefore(a,s);}load(sa);
window.addEventListener('load',function(){firebase.initializeApp(fbc).performance()});
})('https://www.gstatic.com/firebasejs/13.5.1/firebase-performance-standalone-compat.js', firebaseConfig);
```

## Options / Props

| Symptom | Check |
| --- | --- |
| No request to `firebaselogging.googleapis.com` | Initialization, `instrumentationEnabled`, browser cache; close and reopen the tab |
| Console still says to add the SDK | `appId` in the config object; keep the page open for 10 seconds. Contact support after 2 hours |
| SDK detected, but no data | [Firebase Status Dashboard](https://status.firebase.google.com/); contact support after 24 hours |
| No custom traces | Name rules, `start()` and `stop()` (not needed with `record()`), `dataCollectionEnabled` |
| Requests missing | Failed requests and open connections are not reported |
| No first input delay | Replaced by interaction to next paint |
| Data is about 36 hours late | SDK older than 7.14.0 |

| Sampling | Effect |
| --- | --- |
| On the device | At most 300 events in 10 minutes |
| Dynamic | Only a share of the devices sends traces |
| On the server | Some events can be dropped |

## Notes

- Because of sampling, the number of traces can differ from the number of executions.
- Official example corrections: the page names two files for the script. In 13.5.1, `firebase-performance.js` is an ES module, which a classic `<script>` cannot load, and `firebase-performance-standalone.js` returns HTTP 404. `firebase-performance-standalone-compat.js` exists and defines the global `firebase` object. The script itself was not run.
- The `load` listener needs the SDK file to be loaded before the event fires; an `async` script in the document head normally delays the event.
- For most apps the modular SDK from npm is recommended; with a bundler it can be smaller than the standalone file.
- Include the Firebase App ID when you contact support.
- Source: https://firebase.google.com/docs/perf-mon/troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./get-started-web.md)
- [Custom code traces](./custom-code-traces.md)
