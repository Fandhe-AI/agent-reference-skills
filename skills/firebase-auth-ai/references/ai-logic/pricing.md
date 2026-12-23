---
source: https://firebase.google.com/docs/ai-logic/pricing
---

# Pricing

Using Firebase AI Logic is free of charge. Your Gemini API usage costs, and whether your Firebase project needs the pay-as-you-go [Blaze pricing plan](https://firebase.google.com/pricing), depend on the Gemini API provider and the Firebase AI Logic features you use.

## Signature / Usage

To manage costs, the official page recommends estimating token size with `countTokens` before sending requests and reading `usageMetadata` in responses.

Snippet taken from <https://firebase.google.com/docs/ai-logic/thinking>

Adapted (not in the official docs): read the response from `result.response`.

```javascript
// ...

const result = await model.generateContent("Why is the sky blue?");
const response = result.response;

if (response?.usageMetadata?.thoughtsTokenCount != null) {
    console.log(`Thoughts Token Count: ${response.usageMetadata.thoughtsTokenCount}`);
}
```

## Options / Props

| Provider / tier | Firebase plan and Cloud Billing | What you get |
| --- | --- | --- |
| Gemini Developer API "free tier" | Do **not** link a Cloud Billing account (no-cost Spark plan); no payment method | Limited access to certain models, access to many basic features |
| Gemini Developer API "paid tiers" | Link a Cloud Billing account (Blaze plan) | Higher volumes, more models and advanced features |
| Agent Platform Gemini API | Billing **always** required (Blaze plan) | All usage is pay-as-you-go |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/pricing (retrieved 2026-12-23)
- Adapted: in `@firebase/ai` 3.2.0 `generateContent` resolves to `{ response }`, so `usageMetadata` is read from `result.response`.
- Pricing is largely based on the model and features you use. With the Gemini Developer API, some models (especially preview and media-generating models) might require billing.
- This is a high-level overview. See the [Gemini Developer API pricing](https://ai.google.dev/gemini-api/docs/pricing) and [billing FAQ](https://ai.google.dev/gemini-api/docs/billing), or the [Agent Platform pricing](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing).

### Gemini Developer API billing

- **Prepayment usually required:** after linking a Cloud Billing account, most projects must provide a prepayment to access the API (especially with a new Cloud Billing account). To check for extra setup requirements, "import" your Firebase project into Google AI Studio ([Projects page](https://aistudio.google.com/projects), button at the top right). See [billing setup](https://ai.google.dev/gemini-api/docs/billing#setup-billing).
- After linking, **all usage** of the Gemini Developer API is pay-as-you-go, including usage through the Firebase AI Logic SDKs. Other Firebase and Google Cloud services (like Cloud Firestore) keep their own no-cost usage levels.

### Budgets and free trial credits

- Strongly recommended when linking a Cloud Billing account: set up [budget alerts](https://firebase.google.com/docs/projects/billing/budget-alerts) and [spend caps](https://firebase.google.com/docs/projects/billing/spend-caps) for the Gemini Developer API or the Agent Platform API. API budgets are not specific to Firebase AI Logic (they also apply to use via a GenAI server SDK or Genkit in the same Google Cloud project).
- New Firebase and Google Cloud users may be eligible for [$300 of welcome credits](https://firebase.google.com/support/faq#pricing-free-trial) and a Free Trial Cloud Billing account. The credits **cannot** be used toward Gemini Developer API costs, and as of **November 16, 2026** their [applicability changed for the Agent Platform Gemini API](./faq-and-troubleshooting-2.md).

### Other costs on the Blaze plan

- [Other Firebase products](https://firebase.google.com/pricing) may incur costs: some App Check attestation providers, Firebase Authentication beyond the no-cost levels, and Firebase database products beyond their no-cost levels.
- Agent Platform page only: Cloud Storage for Firebase used to send files in multimodal requests, beyond the no-cost levels.
- AI monitoring in the Firebase console is free itself, but you may pay if you exceed the no-cost levels of the underlying [Google Cloud Observability Suite](https://cloud.google.com/products/observability/pricing) products.

### Recommendations to manage costs

- Avoid surprise bills: [monitor costs and usage](./monitoring.md), set up budget alerts, and set up spend caps.
- [Count tokens](./count-tokens.md) with `countTokens` before sending (**not supported for Live API and TTS models**), and read `usageMetadata` in responses (**except Live API models**). On Agent Platform, [Agent Studio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/quickstart) also estimates tokens and visualizes text prompt tokenization.
- Set an appropriate [thinking level](./thinking.md) (except Live API and TTS models) and `maxOutputTokens` (except Nano Banana models) in the [model configuration](./model-parameters.md).
- Corrected: the official pricing page excepts only Live API models from these two recommendations. The official [speech page](./generate-speech.md) says that `countTokens` is not supported, and the official [thinking page](./thinking.md) says that TTS models do not support thinking.
- [Enable AI monitoring](./monitoring.md) for Firebase console dashboards, including token counts.

## Related

- [Quotas](./quotas.md)
- [Supported models](./models.md)
- [Count tokens](./count-tokens.md)
- [Monitoring](./monitoring.md)
