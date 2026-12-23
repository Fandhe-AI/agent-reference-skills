---
source: https://firebase.google.com/docs/crashlytics/crash-free-metrics
---

# Crash-free metrics

Percentage of users and sessions without a crash, for mobile apps only.

## Signature / Usage

```text
CRASH_FREE_USERS_PERCENTAGE = 1 - (CRASHED_USERS / ALL_USERS)
CRASH_FREE_SESSIONS_PERCENTAGE = 1 - (CRASHED_SESSIONS / ALL_SESSIONS)
```

## Options / Props

| Term | Meaning |
| --- | --- |
| User | One installation of the app on one device |
| Session | Continuous use; a new one starts with a cold start, or when the app returns after at least 30 minutes in the background |
| Crash-free users | Users who had no crash in the period. Suited to long, casual use and established user bases |
| Crash-free sessions | Sessions that did not end in a crash. Suited to short, intense use, new releases, and apps where a crash has serious consequences |

| Example, three users | Monday | Tuesday | Wednesday |
| --- | --- | --- | --- |
| Engaged | A, B, C | A, B, C | A, B |
| Crashed | C | B | A |

Crash-free users: 50% for Wednesday, 33.3% for the last two days, and 0% for all three days.

## Notes

- Web apps have no crash-free metrics; the dashboard shows errors per session and error trends.
- Only fatal events count (for Unity and Flutter also uncaught exceptions reported as fatals). A filter for non-fatal events or ANRs leaves the charts empty.
- Both values are aggregated over the period, not averaged. Do not compare crash-free users over periods of different length: the value is likely to be lower for longer periods.
- Minimum SDK versions: Apple 10.8.0, Android 18.6.0 (BoM 32.6.0), Flutter 3.4.5, Unity 11.7.0.
- Opt-in reporting limits the data to users who agreed. With automatic collection disabled, `sendUnsentReports` sends crashes but no sessions, so the charts show low or zero values.
- Source: https://firebase.google.com/docs/crashlytics/crash-free-metrics (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [BigQuery example queries](./bigquery-run-queries.md)
- [Troubleshooting](./troubleshooting.md)
