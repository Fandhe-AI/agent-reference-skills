# Speed

In ChatGPT Work and Codex, Fast and Ultrafast generate tokens faster than Standard on the same model, in exchange for more of your plan's allowance or credits.

## Signature / Usage

```text
/fast
/ultrafast
/statusline
```

```toml
# config.toml
service_tier = "fast"
[features]
fast_mode = true
ultrafast_mode = true
```

In ChatGPT Work on the web or the Codex desktop app, open the model or effort picker at the bottom of the composer. If Ultrafast is available, select the lightning bolt to open the speed menu; if your only options are Standard and Fast, the lightning bolt switches between them. In the advanced picker, select **Speed**. In the CLI, type `/` to see the commands available for your model.

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `/fast` \| `/ultrafast` | CLI command | Choose a speed; repeat the active command to return to Standard. The CLI saves the selection. |
| `/statusline` | CLI command | Show Fast mode in the footer. |
| `service_tier = "fast"` | config.toml | Persists Fast mode as the default (the `service_tier` value is "fast" or another supported service tier id). |
| `[features].fast_mode` | boolean (config.toml) | Fast mode controls advertised by the active model (stable, on by default); independent of `ultrafast_mode`. |
| `[features].ultrafast_mode` | boolean (config.toml) | Ultrafast mode controls (stable, on by default); independent of `fast_mode`. |

## Notes

- **Fast mode:** available with GPT-6.3 Astra, GPT-6.2 Sol in Codex, and GPT-6.2 Sol Work in ChatGPT; the full model list and usage rates are on the Fast pricing page. The 2026-12-23 page does not name GPT-6.2 Astra in this Fast mode sentence (check the pricing page); its Ultrafast section still covers GPT-6.2 Astra. GPT-6.3 Astra does not support Ultrafast (see https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra). With ChatGPT sign-in, Fast also works in the Codex CLI and IDE extension.
- **Ultrafast mode:** on GPT-6.2 Astra and supported versions of GPT-6.2 Sol, Ultrafast generates tokens at up to 4.5 times the speed of Standard on the same model. GPT-6 Astra and GPT-6.1 Sol also support Ultrafast on Pro $500 and eligible Enterprise and Edu plans; in Codex, GPT-6 Astra generates tokens at up to eight times its Standard speed with Ultrafast.
- Plans: on Pro $200, Ultrafast is available only with GPT-6.2 Sol in Codex; on Pro $500, both GPT-6.2 models are available. Ultrafast uses your included allowance first, then any available credits. Enterprise and Edu: both models support Ultrafast in eligible workspaces.
- Enterprise workspaces need a credit-based or USD usage-based agreement; Edu workspaces need a credit-based plan. Workspace owners must enable the GPT-6.2 models they want members to use; Ultrafast is a separate permission, off by default, enabled for selected users or the whole workspace in workspace permissions. Per-user spend controls apply. For the app-server `fast_mode` / `ultrafast_mode` requirements, see ../security-automation/app-server.md.
- Inference residency: for GPT-6.2 Astra, GPT-6.2 Sol, and GPT-6 Astra, Ultrafast supports the United States only; for GPT-6.1 Sol it also supports Europe (EEA and Switzerland).
- Usage multipliers relative to Standard (from the pricing page as retrieved 2026-12-10, not re-checked): Fast is 2x included usage and 2x credits / pay-as-you-go for GPT-6.2 Astra / Sol, and 2.5x included usage and 2x credits / pay-as-you-go for GPT-6.1 Sol / Terra and GPT-6 Astra / Sol / Luna. Ultrafast is 6x included usage and 3x credits / pay-as-you-go (6x from 2027-03-01 Pacific time) for GPT-6.2 Astra / Sol, and 8x included usage and 6x credits / pay-as-you-go for GPT-6 Astra and GPT-6.1 Sol. These 2026-12-10 rates do not cover GPT-6.3 Astra (its multiplier was not checked); use the Fast pricing page.
- ChatGPT Work and Codex share pricing, credits, and usage limits. With an API key, Codex uses API token pricing and ChatGPT credit multipliers don't apply; see "Ultrafast mode in the API" (https://developers.openai.com/api/docs/guides/ultrafast-mode).
- Retirement and migration: `gpt-5.3-codex-spark` (Codex-Spark) retired on 2026-09-14 (see ../getting-started/models.md). GPT-5.5 retired from Codex with ChatGPT sign-in on October 14, 2026, at noon PDT (19:00 UTC); API-key sessions aren't affected.
- Superseded: earlier versions of this page documented `/fast on` / `/fast off` / `/fast status`; the current page says `/fast` and `/ultrafast` toggle the speed (repeat to return to Standard).
- Source: https://learn.chatgpt.com/docs/agent-configuration/speed (retrieved 2026-12-23). Multipliers: https://learn.chatgpt.com/docs/pricing#speed-multipliers (retrieved 2026-12-10). Config keys: https://learn.chatgpt.com/docs/config-file/config-reference (retrieved 2026-12-10). Codex-Spark retirement: https://learn.chatgpt.com/docs/changelog#codex-2026-09-14-codex-spark-deprecation

## Related

- [Subagents](./subagents.md)
- [Models](../getting-started/models.md)
