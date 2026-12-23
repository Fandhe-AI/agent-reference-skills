---
source: https://firebase.google.com/docs/remote-config/rollouts
---

# Remote Config rollouts

Release a parameter value gradually and compare stability and business metrics with a control group.

## Signature / Usage

List and inspect rollouts with the Firebase CLI. Snippet taken from https://firebase.google.com/docs/remote-config/automate-rc

```bash
firebase remoteconfig:rollouts:list
firebase remoteconfig:rollouts:get rollout_new_checkout_flow
```

## Options / Props

| Capability | Description |
| --- | --- |
| Target by user attributes | User properties, app behavior, and other conditions |
| Staged rollouts | Increase the percentage over time |
| Monitor stability | Crashlytics: crashes, non-fatal errors, ANRs |
| Key metrics | Google Analytics: conversions, revenue, engagement |
| Rollback | Return to the previous value for all or some users |

| Component | Minimum version for monitoring |
| --- | --- |
| Remote Config | iOS SDK 10.24.0, Android SDK 21.6.0 (BoM 32.6.0) |
| Crashlytics | iOS SDK 10.24.0, Android SDK 18.6.0 (BoM 32.6.0) |
| Google Analytics | Any version |

## Notes

- Monitoring is listed only for iOS and Android. For a web app, use a [percentage condition](./use-cases-percentage-rollouts.md).
- Crashlytics and Analytics are optional but provide the metrics.
- Rollouts and A/B Testing experiments share a limit of 24 running at the same time.
- Example: release a new LLM prompt stored in a JSON parameter to a small percentage, watch conversions and crashes, then roll back, adjust, or increase to 100%.
- When you publish a template with the backend APIs, keep the `rolloutValue` entries; removing them stops the rollout. See [Modify templates programmatically](./automate-rc.md).
- Source: https://firebase.google.com/docs/remote-config/rollouts (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [About rollouts](./rollouts-about.md)
- [Get started with rollouts](./rollouts-get-started.md)
- [Personalization](./personalization.md)
