---
source: https://dev.meta.ai/docs/muse-code/subscriptions#contributor-mode
---

# Contributor Mode

Muse Code subscriptions default to Contributor mode. In Contributor mode, you get more usage from your plan in exchange for letting Meta use your content to train future Meta models.

## Signature / Usage

Turn Contributor mode on or off for a single run without changing your saved setting by passing `--contributor-mode on` or `--contributor-mode off` to `muse` or `muse exec`:

```bash
muse exec --contributor-mode off "Summarize the changes on this branch"
```

You can also set the environment variable `MUSE_CONTRIBUTOR_MODE` to `1` (on) or `0` (off) for a run. If you set both, the flag wins.

To change the saved setting from an interactive session:

1. Type `/settings`.
2. Under **Model**, select the **Contributor mode** row.
3. Press Enter to switch it on or off. The row text changes to show the new state.

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `--contributor-mode` | `on` \| `off` | Per-run override for `muse` or `muse exec`; wins over the environment variable. |
| `MUSE_CONTRIBUTOR_MODE` | `1` \| `0` | Per-run override via environment (1 = on, 0 = off). |

## Notes

- You can turn it off at any time; your future content is then not used to train Meta models (unless you turn it back on in your settings).
- Muse Wonder and Muse Wonder Full are each available in either mode on the plans that include them.
- The change applies from your next request. Muse Code saves the setting on the computer you're using, so change it on each computer. On a new computer, your first interactive session turns Contributor mode on and shows a notice that says so.
- Headless runs (`muse exec`) use the same saved setting. On a computer with no settings file, a headless run has Contributor mode off. If the settings file exists but the setting has never been saved, a headless run can have Contributor mode on. To control headless runs in scripts and CI, set it on every run with the flag or environment variable.
- While a per-run override is active, the **Contributor mode** row in `/settings` shows **(run override)**. Switching the row then saves your setting for later runs, but the current run keeps the override.
- The row appears only while you're signed in with an active Muse Code subscription. It doesn't appear if you use pay-as-you-go billing, your account has Zero Data Retention (ZDR), or your organization manages the setting through its managed configuration (Contributor mode then stays off, and the flag and environment variable have no effect).
- The model IDs `muse-spark-1.3-contributor` and `muse-spark-1.2-contributor` were removed from Model API and Muse Code pay-as-you-go on December 16, 2026, and requests to them fail. Use `muse-spark-1.3` or `muse-spark-1.2` there instead.
- Source: https://dev.meta.ai/docs/muse-code/subscriptions (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/pricing-rate-limits (retrieved 2026-12-24)

## Related

- [Subscriptions](./subscriptions.md)
