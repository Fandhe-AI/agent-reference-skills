---
source: https://opencode.ai/docs/console/go/
---

# OpenCode Go

OpenCode Go gives you reliable access to popular open coding models, with three plans:

| Plan | Price | Included usage |
| --- | --- | --- |
| **Go** | **$10/month** | Lower-cost access to the models below |
| **Go Plus** | **$40/month** | Higher usage limits across the models below |
| **Go Teams** | **$20/member/month** | Every member gets their own limits, $5/month higher than Go on every model |

Go and Go Plus also come in 3-, 6-, and 12-month terms, up to 10% cheaper per month. See [Billing cycles](#billing-cycles).

Go works like any other provider in OpenCode. It's **completely optional** and you don't need it to use OpenCode.

The service is designed primarily for international users and provides stable global access.

## Signature / Usage

1. Sign in to the [OpenCode Console](https://opencode.ai/console), open **Go subscription**, and choose Go, Go Plus, or Go Teams.
2. Run `/connect` in the TUI, select **OpenCode**, and sign in with your OpenCode account.

   ```text
   /connect
   ```

3. Run `/models` to select a model available through Go.

   ```text
   /models
   ```

Go and Go Plus cover the member who subscribes and the workspace's API keys. Other members you invite use free models or the workspace balance. Either can upgrade to Go Teams at any time. The unused share of the current month and what you paid per month for each unstarted month of the term are credited. Go Teams covers every member of the workspace at $20 per member per month, starting from one member. A member who joins mid-period is charged a prorated share of $20 for the days left in the cycle (minimum $1) and gets a matching share of the monthly allowance, then renews at $20 with a full allowance. Service accounts are not covered by Go Teams.

See the [current list of models](https://opencode.ai/console/go#models). It may change as we test and add new ones.

### Enable restricted models

Workspace privacy settings apply to Go. By default, paid endpoints that train on request data are blocked, and allowed regions are **Europe & United States**. Workspaces without saved privacy settings also allow **Global** for requests from China.

In **Settings › Privacy**, an owner or admin can enable:

- **DeepSeek V4.1 Flash 1214 and V4 Pro:** select **Global** under **Regions**.
- **LongCat 2.5:** select **Global** under **Regions**.
- **Beam Contributor:** turn on **Allow paid endpoints that train on request data**.

See [Privacy](./go-privacy.md) for each model's training and retention terms.

### Pay with credit

Owners and admins can pay for Go, including renewals and upgrades, from the workspace's credit. Choose **Credit** as the payment method when you subscribe. To change it later, open **Go subscription** and use the **⋯** menu beside **Subscription**. This is separate from [Use balance](./go-usage-limits.md#usage-beyond-limits), which pays for usage past your limits.

- The full price comes from your credit balance. If the balance is short, you can add credit first.
- Renewals take the price from your credit when the period ends. If there isn't enough, Go stays active while the renewal retries 1, 3, and 7 days after the period ends, and again as soon as enough credit is added. If the last retry fails, Go ends.
- Workspaces on [invoiced billing](https://opencode.ai/docs/console/billing/#invoiced-billing) can't pay for Go with credit.
- A refund of a Go payment made with credit goes back to your credit and ends that Go period.

### Billing cycles

Go Teams is monthly only. Go and Go Plus also come in 3-, 6-, and 12-month terms, which cost 5%, 7.5%, and 10% less than paying monthly:

| Plan | 1 month | 3 months | 6 months | 12 months |
| --- | --- | --- | --- | --- |
| **Go** | $10 | $28.50 ($9.50/mo) | $55.50 ($9.25/mo) | $108 ($9/mo) |
| **Go Plus** | $40 | $114 ($38/mo) | $222 ($37/mo) | $432 ($36/mo) |

- Your usage limits reset every month, so a longer term does not change them.
- You can switch billing length at any time. The new length starts when your current paid term ends.
- Cancelling stops the next renewal and keeps access until the paid term ends.
- Upgrading to Go Plus or Go Teams credits the unused share of the current month and what you paid per month for each unstarted month of the term.
- In India, a 6- or 12-month Go Plus term costs more than UPI AutoPay's ₹15,000 limit including tax, so you pay once and the term does not renew automatically.
- In Brazil, Pix renews every month, quarter, half year, or year, matching your term.
- We email a reminder 3 days before a monthly renewal, 7 days before a 3- or 6-month renewal, and 30 days before a 12-month renewal.

### Gift Go

You can buy 1, 3, 6, or 12 months of Go for someone else as a one-off gift from the **Go subscription** page or **Billing › Gifts**. Gifts are paid once up front in Checkout (not from workspace balance), never auto-renew for the giver, and cost the same as a Go term of the same length: **$10** for 1 month, **$28.50** for 3 (5% off), **$55.50** for 6 (7.5% off), or **$108** for 12 (10% off), plus applicable tax.

We're starting to roll Go gifting out, so it isn't widely available yet. Availability and which gift lengths are offered depend on your account and payment history.

- **Sending:** Workspace owners and admins can send up to 5 gifts every 30 days, with up to 5 unclaimed at a time (and 1 active 12-month gift at a time). You can't gift Go to your own email address. 12-month gifts are card only and require a quick email confirmation code.
- **Claiming:** We email the recipient a link. They sign in or sign up with that exact verified email address and pick an eligible workspace where they're an owner or admin (not Go Teams, Go Plus, or [invoiced billing](../workspace/billing.md#invoiced-billing)). If their account already has Go, the gifted months stack after their current paid period (up to 12 queued gift months).
- **Resends & expiry:** Unclaimed gifts send reminders automatically and refund in full if not accepted within 30 days. You can resend the gift email from **Billing › Gifts**.
- **Refunds:** Unclaimed gifts can be cancelled for a full refund at any time from **Billing › Gifts** or the receipt email, or declined by the recipient (cancelled gifts still count toward your 5 gifts in 30 days). Once accepted, gifts are final, except in some jurisdictions where buyers can withdraw within 14 days from **Billing › Gifts** for a refund of what hasn't been used.

### Where can I use it?

OpenCode Go is designed for [OpenCode](https://opencode.ai) and other coding agents that produce similar types of requests. Traffic is monitored for abuse that degrades the experience for other users.

Your client should:

1. Send typical coding agent traffic
2. Identify itself with its own user agent, such as `my-coding-agent/1.0`, rather than a generic SDK or HTTP-library name.
3. Send a stable session ID in `x-opencode-session` for each conversation so we can optimize routing and prompt caching.

[Decision](./go-endpoints.md#decision-models) and [embedding](./go-endpoints.md#embedding-models) requests don't need `x-opencode-session`, so any client, such as a RAG library, a memory provider or a script, can call them with your Go key.

See [Harnesses](https://opencode.ai/docs/console/harnesses/) to set up Go in Claude Code, Codex, Hermes, OpenClaw, Pi, and Raycast.

#### Validated clients

Besides OpenCode, the following clients have been validated to work properly with OpenCode Go, although we do not guarantee that they will continue to work in the future.

| Client | Session support |
| --- | --- |
| **Hermes** | Update to **v0.21.6 or later**, which sends the header on main and auxiliary OpenCode requests ([PR #101864](https://github.com/NousResearch/hermes-agent/pull/101864)). |
| **Claude Code** | Go recognizes its native session header. No custom-header wrapper is needed. |
| **Codex** | Go recognizes its native session header. Some versions and proxy setups still omit it; preserve the session header when forwarding requests. |
| **ZCode** | Go recognizes its native session header. Our [request for `x-opencode-session`](https://github.com/zai-org/feedback/issues/492) remains open, but it is no longer necessary to send that specific header. |
| **Pi** | Current builds send session information for OpenCode. Update older installations. |
| **jcode** | Update to **v0.81.6 or later**, which includes the [session-header fix](https://github.com/1jehuang/jcode/issues/1167). |
| **OpenClaw** | Current builds send `x-opencode-session` on Go requests. Browser sign-in needs **2026.11.7 or later**. |
| **Kilo Code CLI** | Builds containing [PR #13752](https://github.com/Kilo-Org/kilocode/pull/13752) restore OpenCode session headers. This fix covers the CLI, not the VS Code extension. See [issue #13723](https://github.com/Kilo-Org/kilocode/issues/13723). |
| **MiMo Code** | Update to **v0.1.16 or later**, which sends `x-opencode-session` on Go requests ([PR #2655](https://github.com/XiaomiMiMo/MiMo-Code/pull/2655)). |

#### Known problematic clients

These clients have missing or incomplete session support in the versions we investigated. The linked reports track fixes and workarounds.

| Client | Status and tracking |
| --- | --- |
| **DeepSeek Harness** | Session information arrives on some model paths, but is missing on others. We recognize its native header; the remaining work is to send it across all adapters. [Discussion #5495](https://github.com/deepseek-ai/deepseek-harness/discussions/5495). |
| **GitHub Copilot Chat** | Automatic session-header support is requested in [VS Code issue #334186](https://github.com/microsoft/vscode/issues/334186). |
| **Kimi Code** | The session-header request in [issue #3506](https://github.com/MoonshotAI/kimi-code/issues/3506) was closed as not planned. |

### Background

Open models have gotten really good. They now reach performance close to proprietary models for coding tasks. Because many providers can serve them competitively, they are usually far cheaper.

However, getting reliable, low latency access to them can be difficult. Providers vary in quality and availability.

We tested a select group of models and providers that work well with OpenCode.

To fix this, we did a couple of things:

1. We tested a select group of open models and talked to their teams about how to best run them.
2. We worked with a few providers to make sure these were being served correctly.
3. We benchmarked the combination of the model/provider and came up with a list that we feel good recommending.

Go, Go Plus, and Go Teams all provide access to these models; choose the plan that fits how much you use them, or Go Teams to cover your whole team.

### Goals

We created OpenCode Go to:

1. Make AI coding **accessible** to more people with a low cost subscription.
2. Provide **reliable** access to the best open coding models.
3. Curate models that are **tested and benchmarked** for coding agent use.
4. Have **no lock-in** by allowing you to use any other provider with OpenCode as well.

## Notes

- Source: https://opencode.ai/docs/console/go/ (anomalyco/opencode tag v2.6.7, commit e78283a, retrieved 2026-12-23)
- OpenCode Go is a Console subscription name, not the Go programming language (go-echo covers the Go web framework).
- Claude Code, Codex, Hermes and OpenClaw appear here only as validated clients; those tools themselves are covered by the anthropic-claude-code, openai-codex and hermes-agent skills.
- Since v2.5.1 the docs no longer list the per-model monthly limits, token prices and AI SDK packages for Go; they moved to the live Console Go page (https://opencode.ai/console/go) and the `/inference/go/v1/models` endpoint (see [Model list API](../api/models.md)).
- Go pages: [usage limits](./go-usage-limits.md), [endpoints](./go-endpoints.md), [privacy](./go-privacy.md).

## Related

- [Go usage limits](./go-usage-limits.md)
- [Go endpoints](./go-endpoints.md)
- [Go privacy](./go-privacy.md)
- [Harnesses](../harnesses/overview.md)
- [Billing](../workspace/billing.md)
