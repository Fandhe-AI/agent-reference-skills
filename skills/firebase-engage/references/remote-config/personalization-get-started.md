---
source: https://firebase.google.com/docs/remote-config/personalization/get-started
---

# Get started with Remote Config personalization

Instrument the app with Analytics and Remote Config, then configure the personalization in the Firebase console.

## Signature / Usage

Check that assignments are logged, after BigQuery export is enabled. Snippet taken from https://firebase.google.com/docs/remote-config/personalization/bigquery

```sql
# Select all personalization_assignment events
SELECT *
FROM `PROJECT_ID.analytics_ANALYTICS_PROPERTY_ID.events_DATE_SHARD`
WHERE event_name = 'personalization_assignment'
LIMIT 10
```

## Options / Props

| SDK | Minimum version |
| --- | --- |
| iOS | 7.5.0 |
| Android | 20.0.3 (BoM 26.4.0) |
| C++ | 7.1.1 |
| Unity | 7.1.0 |

| Console step | Details |
| --- | --- |
| 1. Edit the parameter | Remote Config, pencil icon, Add new, Personalization |
| 2. Alternative values | Two or more, matching the parameter's data type |
| 3. Objective | A prebuilt objective, or a custom Analytics event name |
| 4. Aggregation | COUNT (number of events) or SUM (sum of an event parameter, usually `value`) |
| 5. Additional metrics | Optional, up to two |
| 6. Targeting condition | Only matching users are personalized; User exists targets everyone |
| 7. Save and publish | Values arrive within a few hours; learning takes up to 14 days |

## Notes

- The web SDK is not in the list of supported SDKs.
- Log an event when the user completes the objective action, and log other relevant events that are not collected automatically; they improve the model.
- For SUM the event parameter must be an `int`, `double`, or `float`.
- Check the exact event name in Analytics, Events; dynamic or custom events may be missing from the list.
- Best results: at least 10,000 users and 1,000 successful outcomes per week, clearly different alternatives, and an objective that covers the whole behavior you want.
- Source: https://firebase.google.com/docs/remote-config/personalization/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Personalization](./personalization.md)
- [About personalization](./personalization-about.md)
- [Use cases](./personalization-use-cases.md)
