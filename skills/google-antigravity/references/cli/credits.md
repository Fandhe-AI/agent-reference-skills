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

- Quota tracking: when `useG1Credits` is on and your balance is above `0`, the right side of the CLI status line shows `AI Credits: <N>`, switching to a bold warning (`AI: <N> (/credits to add more)`) when your balance drops below `1000`.
- Query balance with the AI credits command (`/credits`), which opens a credits panel with detailed usage. Purchasing credits or upgrading opens a panel with pricing and subscription portal links.
- Interactive setting: run `/config` or `/settings` and set **Use AI Credits** to **on** to let the CLI use your personal credits when plan quotas are exhausted, or **off** to restrict fallback billing. See the overages section of https://antigravity.google/docs/plans#overages.
- Baseline quotas, credit consumption, and plan eligibility are explained on the Plans page (https://antigravity.google/docs/plans).
- Related commands: `/credits`, and the model quotas command `/usage`.
- Source: https://antigravity.google/docs/cli/credits (retrieved 2026-12-26)

## Related

- [reference-settings.md](./reference-settings.md)
- [statusline.md](./statusline.md)
