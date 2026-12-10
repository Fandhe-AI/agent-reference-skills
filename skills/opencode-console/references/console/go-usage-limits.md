---
source: https://opencode.ai/docs/console/go/#usage-limits
---

# OpenCode Go usage limits

How Go's 5-hour, weekly and monthly usage limits work, and what happens when you reach them.

## Signature / Usage

Snippet taken from https://opencode.ai/docs/console/go/#usage (checking your current usage with the Go key):

```bash
curl https://opencode.ai/inference/go/v1/usage \
  -H "Authorization: Bearer <token>"
```

The paid models you use on Go share one allowance. On Go Teams, each member has their own allowance across models.

- The **5-hour limit** is 20% of your monthly allowance. The window starts when you first use your allowance and lasts five hours.
- The **weekly limit** is 50% of your monthly allowance. It resets on Monday at 00:00 UTC.
- Your **monthly allowance** resets every month of your billing cycle.

Switching models draws from the same allowance. If you reach a limit, you can use a free model or turn on [Extra Usage](#usage-beyond-limits) to use your Console credits until you have allowance available again.

Each model's [monthly limit](https://opencode.ai/console/go#limits) shows how much usage your plan covers if you use only that model over the month. For example, $1.50 of usage on a model with a $15 limit uses 10% of your monthly allowance. So does $6 on a model with a $60 limit. Go responses report how much each request counted in [`opencode.allowance`](https://opencode.ai/docs/console/api/inference/#cost).

[Token prices](https://opencode.ai/console/go#pricing) are per 1M tokens and are the same for Go, Go Plus, and Go Teams.

[Decision](./go-endpoints.md#decision-models) and [embedding](./go-endpoints.md#embedding-models) models come at list price, with no Go discount: their monthly limit matches what you pay, $10 on Go and $40 on Go Plus. On Go Teams it's $15, $5 higher than Go as on every model.

**Beam Contributor:** Free. Not available in Angola, Belarus, Cambodia, China (including Hong Kong and Macau), Cuba, the Democratic Republic of the Congo, Equatorial Guinea, Iran, Iraq, Laos, Libya, Nigeria, North Korea, Russia, Syria, Turkmenistan, Uzbekistan, Venezuela, or the Crimea, Donetsk, and Luhansk regions of Ukraine.

**SubQ Savant 1.4 Free:** Free for a limited time.

**Muse Ember 1.1 Free:** Free for a limited time. Availability is limited to regions permitted by Meta's [Geographic Use Policy](https://ai.developer.meta.com/legal/geographic-use-policy).

### Estimated requests

Console's Go page [estimates requests per 5 hours](https://opencode.ai/console/go#limits) for each model, based on typical Go usage patterns. Actual usage varies.

You can track your current usage in the [console](https://opencode.ai/console), or with the [usage endpoint](./go-endpoints.md#usage).

If you reach the usage limit, you can continue using the free models.

Usage limits may change as we learn from early usage and feedback.

### Usage beyond limits

If you also have credits in your Console balance, you can turn on **Extra Usage** on the **Go** page. When enabled, Go will fall back to your [pay-as-you-go balance](https://opencode.ai/docs/console/models/#pricing) after you've reached your usage limits instead of blocking requests.

Go Teams starts with **Extra Usage** on, and you can turn it off or on again on the **Go** page.

### Why some models have lower usage

With Go, the included monthly usage varies by model.

For most models, we make this work through bulk discounts and reserved GPU capacity. We then pass those savings on to you as higher monthly usage.

For some models, we haven't had the opportunity to negotiate a discount or host them at a lower cost, either because the model is new or because their public pricing is already discounted.

For these models, you still get a little more than if you paid the model providers directly; this is why their included monthly usage is lower.

## Notes

- Source: https://opencode.ai/docs/console/go/#usage-limits (anomalyco/opencode tag v2.5.1, commit d98c6c1, retrieved 2026-12-10)
- OpenCode Go is a Console subscription name, not the Go programming language (go-echo covers the Go web framework).
- Since v2.5.1 the docs no longer include the per-plan tables of monthly limits, token prices and estimated requests per model (they were in this section up to v2.3.0). They moved to the live Console Go page (https://opencode.ai/console/go#limits and #pricing); the models endpoint (`/inference/go/v1/models`) also returns each model's monthly usage limit per plan in its `go` object. See [Model list API](../api/models.md).
- "Estimated requests", "Usage beyond limits" and "Why some models have lower usage" are H3 headings under "Usage limits" in the source; their anchors were not measured, so `source` points at `#usage-limits`.

## Related

- [OpenCode Go](./go-overview.md)
- [Go endpoints](./go-endpoints.md)
- [Model pricing](./models-pricing.md)
- [Billing](../workspace/billing.md)
