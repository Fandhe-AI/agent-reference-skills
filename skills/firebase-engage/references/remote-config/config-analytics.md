---
source: https://firebase.google.com/docs/remote-config/config-analytics
---

# Remote Config with Google Analytics

Target Remote Config values with Analytics audiences, user properties, and first open time.

## Signature / Usage

Target users who first opened the app within a month. Snippet taken from https://firebase.google.com/docs/remote-config/condition-reference

```text
app.firstOpenTimestamp >= ('2022-11-01T00:00:00') && app.firstOpenTimestamp < ('2022-12-01T00:00:00')
```

## Options / Props

| Signal | Use |
| --- | --- |
| Audiences | Users grouped in Analytics |
| User properties | Properties you define, alone or combined, for example `Exercise_Interest`, `Preferred_Exercise_Duration`, `Preferred_Difficulty_Level` |
| First open time | New users, or users who joined in a specific period; also for personalizations and A/B Testing |

| Example segment | Rules |
| --- | --- |
| Yoga users in Canada on Android | `Exercise_Interest` exactly matches `yoga`, platform Android, country Canada |
| Weight training or weight loss, English UI, Apple | `Exercise_Interest` contains `weight`, platform iOS, language English |
| New US users before a sale | Country United States, First open After and Before |

## Notes

- Enable [Google Analytics data sharing](https://support.google.com/firebase/answer/6383877) for the project, and make sure that the app includes Analytics with data collection enabled.
- The names Age, Gender, and Interest are reserved by Google. An audience that uses them is not available for conditions. Automatically collected user properties are not available either.
- When a user property changes, the app behavior can change after the next fetch.
- On web it can take several hours until a property is available for targeting.
- First open targeting needs Analytics to be enabled during the first open. This page lists only Apple and Android SDKs; [Client parameters and conditions](./parameters-client.md) also lists web apps with JavaScript SDK 12.8.0 or later.
- Source: https://firebase.google.com/docs/remote-config/config-analytics (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Condition reference](./condition-reference.md)
- [Client parameters and conditions](./parameters-client.md)
- [Personalization](./personalization.md)
- [Rollouts](./rollouts.md)
