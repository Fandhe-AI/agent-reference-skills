---
source: https://docs.grok.com/developers/rest-api-reference/management
---

# Management REST API overview

The Management API allows you to perform operations on your team programmatically. The base URL for all endpoints is `https://management-api.x.ai`.

## Signature / Usage

```
https://management-api.x.ai
```

## Options / Props

| Name | Description | Path |
| --- | --- | --- |
| Accounts and Authorization | API keys, ACLs, models, management key validation | [auth-api-keys-create.md](./auth-api-keys-create.md), [auth-api-keys-list.md](./auth-api-keys-list.md), [auth-api-keys-update.md](./auth-api-keys-update.md), [auth-api-keys-rotate.md](./auth-api-keys-rotate.md), [auth-api-keys-delete.md](./auth-api-keys-delete.md), [auth-api-keys-propagation.md](./auth-api-keys-propagation.md), [auth-models-list.md](./auth-models-list.md), [auth-endpoints-acl-list.md](./auth-endpoints-acl-list.md), [auth-management-keys-validate.md](./auth-management-keys-validate.md) |
| Billing Management | Billing info, invoices, payment methods, spending limits, prepaid credit, usage | [billing-info-get.md](./billing-info-get.md), [billing-info-set.md](./billing-info-set.md), [billing-invoices-list.md](./billing-invoices-list.md), [billing-payment-methods-list.md](./billing-payment-methods-list.md), [billing-payment-method-default-set.md](./billing-payment-method-default-set.md), [billing-postpaid-invoice-preview.md](./billing-postpaid-invoice-preview.md), [billing-spending-limits-get.md](./billing-spending-limits-get.md), [billing-spending-limits-set.md](./billing-spending-limits-set.md), [billing-prepaid-balance-list.md](./billing-prepaid-balance-list.md), [billing-prepaid-top-up.md](./billing-prepaid-top-up.md), [billing-usage.md](./billing-usage.md) |
| Audit Logs | Audit and model audit events | [audit-events-list.md](./audit-events-list.md), [audit-model-events-list.md](./audit-model-events-list.md) |

## Notes

- You need a management key to use this API. In Grok Console, make sure your account has `Management Keys` Read + Write permission (ask your team administrator otherwise), and obtain your Management API key on the settings page.
- The API lets developers and teams provision API keys, handle access controls, perform team-level operations like creating, listing, updating, or deleting keys and associated access control lists (ACLs), and oversee billing, including prepaid credit balances and usage deductions.
- See [management-api-guide.md](./management-api-guide.md) for curl examples.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management (retrieved 2026-12-07)

## Related

- [overview.md](./overview.md)
- [management-api-guide.md](./management-api-guide.md)
