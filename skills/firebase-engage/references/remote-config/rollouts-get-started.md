---
source: https://firebase.google.com/docs/remote-config/rollouts/get-started
---

# Get started with Remote Config rollouts

Instrument the app, then create and publish a rollout in the Firebase console.

## Signature / Usage

Check the published rollout with the Firebase CLI. Snippet taken from https://firebase.google.com/docs/remote-config/automate-rc

```bash
firebase remoteconfig:rollouts:list
```

## Options / Props

| Console step | Details |
| --- | --- |
| 1. Create | Remote Config, Rollouts page, Create rollout |
| 2. Parameter | Select an existing parameter or create one |
| 3. Target condition | Preferably a single app, which makes results easier to compare |
| 4. Enabled value | Value to release |
| 5. Random percentage | 50% or less, or 100%; applied to the users that match the condition |
| 6. Name and description | Save |
| 7. Publish changes | Review the changed parameters and confirm |

## Notes

- Prerequisites: Remote Config, Crashlytics, and Google Analytics in the app, with the versions listed in [Rollouts](./rollouts.md). The official page has instructions for Android and Apple platforms only.
- The percentage is relative to the condition: 50% of a version that 30% of the users have installed reaches 15% of all users.
- Real-time Remote Config is recommended, so that values are fetched as soon as they are published.
- Source: https://firebase.google.com/docs/remote-config/rollouts/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Rollouts](./rollouts.md)
- [About rollouts](./rollouts-about.md)
