---
source: https://dev.meta.ai/docs/muse-code/auth#billing
---

# Billing and Plans

Muse Code supports pay-as-you-go billing and a monthly subscription. Every subscription plan includes 3D asset creation. It isn't available with pay-as-you-go API keys. Video creation works with both: on a subscription it counts towards your usage allowance, and with a pay-as-you-go API key it's billed at Muse Video 2's rates (https://dev.meta.ai/docs/pricing-rate-limits#muse-video-pricing).

The setup and payment details below cover pay-as-you-go billing.

## Signature / Usage

Pay-as-you-go uses a Meta API key. Provide it in the environment, then run Muse Code:

```bash
export META_API_KEY="<your-key>"
```

### Billing setup

With pay-as-you-go billing, reasoning-model requests are billed for the tokens they consume. Step-by-step instructions are in the Help Center: https://dev.meta.ai/help/billing/set-up-billing and https://dev.meta.ai/help/billing/download-invoice.

### How to add payment

A team admin needs to complete two steps:

1. **Add a payment method.** Go to Billing (https://dev.meta.ai/billing) and add a payment method. See How to set up billing (https://dev.meta.ai/help/billing/set-up-billing) for detailed instructions.
2. **Create an API key.** See Authentication (https://dev.meta.ai/docs/authentication) for instructions.

Only team admins can manage payment methods and business information.

### How billing works

Pay-as-you-go reasoning-model requests are billed for:

- **Input tokens**: your prompt, system instructions, and conversation history.
- **Output tokens**: the text the model generates. Output tokens typically cost more than input tokens.

Costs may vary by model. For current per-model rates, see Pricing and rate limits (https://dev.meta.ai/docs/pricing-rate-limits).

### When you're charged

Charges accrue as you use the API. Your payment method is charged in one of two situations:

- **Payment threshold reached.** Whenever your current balance reaches your payment threshold amount, your payment method is charged for that amount. As you make successful payments, your payment threshold may be raised until your account reaches a final threshold amount.
- **Monthly bill date.** Any remaining balance is automatically charged on the first of each month.

If you have a current balance, you can use **Pay now** on the Billing page to make an early payment before you reach your payment threshold or monthly bill date.

## Notes

- A token is roughly 3-4 characters of English text. Non-English text and code often use more tokens per word, so equivalent requests can cost more depending on the language and content type. Use the Usage dashboard (https://dev.meta.ai/usage) to see how many tokens your requests consume.
- Usage through any additional API keys you create is billed pay-as-you-go; the subscription applies to the Muse Code API key that is automatically connected in the Muse Code CLI onboarding process.
- With Muse models from your cloud provider, Google Cloud or Azure bills you, and neither pay-as-you-go nor a subscription applies. See [Cloud Providers](./cloud-providers.md).
- Source: https://dev.meta.ai/docs/muse-code/auth (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/subscriptions (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/cloud-providers (retrieved 2026-12-24)

## Related

- [Authentication](./authentication.md)
- [Subscriptions](./subscriptions.md)
- [Cloud Providers](./cloud-providers.md)
