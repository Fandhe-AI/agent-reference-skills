---
source: https://firebase.google.com/docs/ab-testing/abtest-with-console
---

# Notification experiments

Test variants of one notification from the Notifications composer on Android and Apple apps.

## Signature / Usage

The limit of 300 experiments is shared with Remote Config. If the project reaches it, the official page names the console or this command to delete old Remote Config experiments. Snippet taken from https://firebase.google.com/docs/remote-config/automate-rc

```bash
firebase remoteconfig:experiments:delete EXPERIMENT_ID
```

## Options / Props

| Step in the console | Choice |
| --- | --- |
| Start | **DevOps & Engagement > A/B Testing > Create experiment > Notifications** |
| Targeting | App, version, audience, user property, country, language, first open, last engagement |
| Percentage of target users | 0.01 to 100% |
| Variants | Message text per variant; leave the baseline empty to send it nothing |
| Goals | Goal metric and other metrics |
| Delivery | **Send now** or **Scheduled**, plus advanced options for all variants |

| Metric | Meaning |
| --- | --- |
| Purchase revenue | All `purchase` and `in_app_purchase` events |
| Estimated total revenue | Purchase and estimated ad revenue |
| Retention (1 day, 2-3, 4-7, 8-14, 15+ days) | Users who return in that period |
| Crash-free users | Users without errors detected by Crashlytics |
| `notification_receive`, `notification_dismiss` | Android only |

## Notes

- The CLI asks for confirmation before it deletes. The command calls the Remote Config API; whether it accepts notification experiments was not verified. Delete those in the console.
- Validate a draft with **Manage test devices**: enter the FCM registration token of a test device and choose the variant. The examples that print the token are for mobile apps and are not copied.
- Data after at least 7 days indicates a leader. **Roll out variant** then sends the message to the targeted users who were not part of the experiment.
- An experiment that is too small can be expanded: raise the percentage in **Edit running experiment**.
- Analytics events appear as metrics only after the app has sent them once. Type the name and click **Create event** to add one earlier.
- Source: https://firebase.google.com/docs/ab-testing/abtest-with-console (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Overview](./overview.md)
- [Send with the Firebase console](../cloud-messaging/send-firebase-console.md)
