---
source: https://firebase.google.com/docs/remote-config/rollouts/about
---

# About Remote Config rollouts

Group membership, the choice between rollouts and A/B Testing, and how to read the results.

## Signature / Usage

Show the details of one rollout with the Firebase CLI. Snippet taken from https://firebase.google.com/docs/remote-config/automate-rc

```bash
firebase remoteconfig:rollouts:get rollout_new_checkout_flow
```

## Options / Props

| Group | Value received | In the comparison |
| --- | --- | --- |
| Enabled | Rollout value | Yes |
| Control, same size as Enabled | Value the user would otherwise receive | Yes |
| Unassigned | Value the user would otherwise receive | No |

| Use a rollout for | Use A/B Testing for |
| --- | --- |
| Gradual release of a new feature with tight control | Comparing several versions of an element |
| Changes with unpredictable results or backend load | Optimizing one metric, for example banner placement for clicks |
| Releasing the winner of an A/B test | Finding the winner |

| Result section | Content |
| --- | --- |
| Summary | Percentage, configuration, change history, edit and roll back |
| Users | App instances in Enabled and Control that fetched the template, and the estimated target size |
| Crashlytics | Crashes, non-fatals, and ANRs (Android) per group |
| Analytics | Total revenue (USD), total conversions, total engagement time |

## Notes

- A rollout to 2% puts 2% in Enabled, 2% in Control, and leaves 96% unassigned. Because both groups have the same size, the percentage must be 50% or less, or 100%. At 100% there is no control group.
- Assignment is stable: after a reduction to 0% and a new increase, users return to their original group.
- Results can be filtered to the last 24 hours (default), since the last publish, or the last 7 days. They appear almost immediately after publishing.
- The Crashlytics and Analytics comparisons include every user who was ever exposed to the group.
- Source: https://firebase.google.com/docs/remote-config/rollouts/about (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Rollouts](./rollouts.md)
- [Get started with rollouts](./rollouts-get-started.md)
