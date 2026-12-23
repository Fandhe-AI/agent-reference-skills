---
source: https://docs.grok.com/developers/faq/billing
---

# FAQ - billing

Billing questions: Indian payment cards, when you are charged, invoices, refunds and token counts.

## Signature / Usage

### I'm having payment issues with an Indian payment card

Due to regulatory requirements, Indian payment cards cannot be saved for later charges. Purchase prepaid credits via Guest Checkout instead. See [Prepaid credits](https://docs.grok.com/console/billing#prepaid-credits).

### When will I be charged?

- Prepaid Credits: If you choose to use prepaid credits, you’ll be charged when you buy them. These credits will be assigned to the team you select during purchase.

- Monthly Invoiced Billing: If you set your [invoiced spending limit](https://docs.grok.com/console/billing#monthly-invoiced-billing-and-invoiced-billing-limit) above $0, any usage beyond your prepaid credits will be charged at the end of the month.

- API Usage: When you make API requests, the cost is calculated immediately. The amount is either deducted from your available prepaid credits or added to your monthly invoice if credits are exhausted.

If you change your [invoiced spending limit](https://docs.grok.com/console/billing#monthly-invoiced-billing-and-invoiced-billing-limit) to be greater than $0, you will be charged at the end of the month for any extra consumption after your prepaid credit on the team has run out.

Your API consumption will be calculated when making the requests, and the corresponding amount will be deducted from your remaining credits or added to your monthly invoice.

Check out [Billing](https://docs.grok.com/console/billing) for more information.

### Can you retroactively generate an invoice with new billing information?

We are unable to retroactively generate an invoice. Please ensure your billing information is correct on [Grok Console](https://console.x.ai) Billing -> Payment.

### Can prepaid API credits be refunded?

Unfortunately, we are not able to offer refunds on any prepaid credit purchase unless in regions required by law. For details, please visit <https://spacexsi.com/legal/terms-of-service-enterprise>.

### My prompt token consumption from the API is different from the token count I get from Grok Console tokenizer or tokenize text endpoint

The inference endpoints add pre-defined tokens to help us process the request. Therefore, these tokens would be added to the total prompt token consumption. For more information, see:
[Tokenize text](https://docs.grok.com/developers/rest-api-reference/inference/other#tokenize-text).

### Related request

Snippet taken from https://docs.grok.com/developers/rest-api-reference/inference/other (`POST /v1/tokenize-text`, request body), for the token count question above.

```json
{
  "text": "Hello world!",
  "model": "latest"
}
```

## Notes

- Figures on the source page are not reproduced; tracking parameters were removed from links.
- Source: https://docs.grok.com/developers/faq/billing (retrieved 2026-12-23)

## Related

- [FAQ - general](./faq-general.md)
