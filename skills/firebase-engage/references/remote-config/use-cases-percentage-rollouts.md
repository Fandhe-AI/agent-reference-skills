---
source: https://firebase.google.com/docs/remote-config/use-cases/percentage-rollouts
---

# Percentage rollout with a random percentage condition

Enable a feature for a random share of users and raise the share step by step.

## Signature / Usage

Condition expression for 10% of the users, with a seed. Snippet taken from https://firebase.google.com/docs/remote-config/condition-reference

```text
percent('keyName') <= 10
```

## Options / Props

| Step | What to do |
| --- | --- |
| 1 | Edit the feature flag parameter, for example `new_search_feature_flag` |
| 2 | Add a condition with the rule User in random percentage and set the slider to 0-10 |
| 3 | Set the conditional value to `true` and the default to `false`, then publish |
| 4 | When the feature is stable, raise the range to 30%, 50%, and finally 100% |

## Notes

- Use the seed to define several conditions on ranges of the same randomized users; see [Client parameters and conditions](./parameters-client.md).
- Add a real-time listener so that the flag changes soon after you publish; see [Real-time updates on web](./web-real-time.md).
- Remote Config [rollouts](./rollouts.md) add a control group and result comparison, but their monitoring covers only iOS and Android apps. A percentage condition also works on web.
- Source: https://firebase.google.com/docs/remote-config/use-cases/percentage-rollouts (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Condition reference](./condition-reference.md)
- [Use cases](./use-cases.md)
