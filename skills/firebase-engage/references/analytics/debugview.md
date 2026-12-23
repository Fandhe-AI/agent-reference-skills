---
source: https://firebase.google.com/docs/analytics/debugview
---

# DebugView and error codes

See events of a development device in near real time, and look up why an event or parameter was rejected.

## Signature / Usage

Web: install the [Google Analytics Debugger](https://chrome.google.com/webstore/detail/google-analytics-debugger/jnkmfdileelhofjcijamephohjechhna) Chrome extension, enable it, and refresh the page.

Android device:

```bash
adb shell setprop debug.firebase.analytics.app PACKAGE_NAME
```

Turn debug mode off again:

```bash
adb shell setprop debug.firebase.analytics.app .none.
```

Apple: pass `-FIRDebugEnabled` on launch in Xcode, later `-FIRDebugDisabled`.

## Options / Props

| Code | Cause | Result |
| --- | --- | --- |
| 2 | Event name invalid | Event ignored |
| 3 | Parameter name invalid | Parameter replaced by `firebase_error` |
| 4 | Parameter value too long | Parameter dropped |
| 5 | More than 25 parameters | Extra parameters dropped |
| 6, 7 | User property name invalid, value too long | Change ignored |
| 8 | More than 500 event types in one app instance | Extra events dropped |
| 9 | More than 25 user properties | Change ignored |
| 10 | Daily conversion limit exceeded | Logged as a normal event |
| 11, 12 | Blocked event, blocked user property | Ignored |
| 13, 14, 15 | Reserved event, parameter, or user property name | Event or change ignored; parameter replaced |
| 17 | Array longer than 200 | Truncated to 200 items |
| 18 | `value` missing or of an invalid type | `value` dropped |
| 19 | `currency` missing on a conversion event | `value` dropped |
| 20, 21, 22 | Array parameter name invalid, not supported by the event, or nested in an item | Parameter replaced by `firebase_error` |
| 23 | Item cannot contain custom parameters | Custom parameters dropped |
| 25 | Item array not supported by Google Play services (Android) | Array dropped |
| 28 | Item has more than 27 custom parameters | Extra parameters dropped |

| Area of the report | Shows |
| --- | --- |
| Seconds stream | Events of the last 60 seconds; click one for its parameters |
| Minutes stream | The last 30 minutes |
| Top events, current user properties | Totals and state of the selected device |

## Notes

- Without debug mode, events are uploaded in batches about every hour.
- The SDK logs an `error` event for ignored events and properties. For other problems the original event carries `firebase_error`; you must click the event to see it. `firebase_error_value` names the culprit.
- The official page states that debug events are included in the daily BigQuery export by default. Only an active developer traffic [data filter](https://support.google.com/analytics/answer/10108813) keeps them out of reports and exports.
- The error codes come from a page that is not specific to one platform; which of them the web SDK reports was not verified.
- Source: https://firebase.google.com/docs/analytics/debugview (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/analytics/errors (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Log events](./web-events.md)
- [Overview and reports](./overview.md)
