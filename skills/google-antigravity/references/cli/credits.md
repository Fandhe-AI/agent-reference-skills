---
source: https://antigravity.google/docs/cli/credits
---

# CLI AI credits

The Antigravity CLI integrates with your subscription to monitor and manage your AI Premium credits and usage quotas.

## Signature / Usage

Toggle credit use in `settings.json`:

```json
{
    "useG1Credits": true
}
```

## Notes

- Quota tracking: the right side of the CLI statusline shows your remaining credit count (for example, `AI Credits: 42`); the indicator highlights when remaining credits drop below the warning threshold.
- Query balance with the AI credits command (`/credits`), which opens a credits panel with detailed usage. Purchasing credits or upgrading opens a panel with pricing and subscription portal links.
- Interactive setting: run `/config` or `/settings` and set **Use AI Credits** to **on** to let the CLI use your personal credits when plan quotas are exhausted, or **off** to restrict fallback billing. See the overages section of https://antigravity.google/docs/plans#overages.
- Baseline quotas, credit consumption, and plan eligibility are explained on the Plans page (https://antigravity.google/docs/plans).
- Related commands: `/credits`, and the model quotas command `/usage`.
- Source: https://antigravity.google/docs/cli/credits (retrieved 2026-12-07)

## Related

- [reference-settings.md](./reference-settings.md)
- [statusline.md](./statusline.md)
