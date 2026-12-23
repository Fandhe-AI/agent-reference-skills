# PaymentMethods

Represents a customer's payment instrument. Combined with PaymentIntent or SetupIntent to create payments or save payment details for future use.

## Signature / Usage

```bash
# Create a PaymentMethod (use Stripe.js on the client side in production)
curl https://api.stripe.com/v1/payment_methods \
  -u "sk_test_YOUR_SECRET_KEY:" \
  -d type=card \
  -d "card[number]=4242424242424242" \
  -d "card[exp_month]=8" \
  -d "card[exp_year]=2026" \
  -d "card[cvc]=314"
```

## Options / Props

### Create (`POST /v1/payment_methods`)

| Name | Type | Description |
|------|------|-------------|
| `type` | enum (required) | Payment method type (e.g., `card`, `us_bank_account`, `sepa_debit`) |
| `billing_details` | object | Billing info: `name`, `email`, `phone`, `address` |
| `allow_redisplay` | enum | `always`, `limited`, or `unspecified` — controls reuse in checkout flows |
| `metadata` | object | Arbitrary key-value pairs |

Type-specific hashes (e.g., `card`, `us_bank_account`, `sepa_debit`) contain fields like `number`, `exp_month`, `exp_year`, `cvc`, `iban`, `routing_number`, etc.

### Object Attributes

| Name | Type | Description |
|------|------|-------------|
| `id` | string | Unique identifier (e.g., `pm_...`) |
| `object` | string | Always `"payment_method"` |
| `type` | enum | The payment method type |
| `customer` | string | Associated Customer ID if saved |
| `created` | timestamp | Unix timestamp of creation |
| `livemode` | boolean | `true` for live mode |
| `metadata` | object | Custom key-value pairs |

### Supported `type` Values (selected)

| Category | Types |
|----------|-------|
| Cards & wallets | `card`, `apple_pay`, `google_pay`, `link`, `paypal`, `amazon_pay`, `cashapp` |
| Bank debits | `us_bank_account`, `sepa_debit`, `bacs_debit`, `acss_debit`, `au_becs_debit` |
| Bank redirects | `ideal`, `bancontact`, `giropay`, `eps`, `p24`, `sofort`, `fpx`, `wero` |
| Buy Now Pay Later | `klarna`, `afterpay_clearpay`, `affirm` |
| Voucher / cash | `boleto`, `oxxo`, `konbini`, `multibanco` |
| Regional | `alipay`, `wechat_pay`, `paynow`, `promptpay`, `pix`, `upi`, `grabpay` |

## Notes

- Use **Stripe.js** (`stripe.createPaymentMethod()`) on the client to handle sensitive card data — never send raw card numbers through your server.
- **Immediate notification** payment methods (cards): PaymentIntent transitions to `succeeded` or `requires_payment_method` immediately.
- **Delayed notification** payment methods (ACH, some bank transfers): PaymentIntent stays `processing`; use webhooks to await `payment_intent.succeeded`.
- Listen to `payment_intent.processing`, `payment_intent.succeeded`, and `payment_intent.payment_failed` webhooks; do not poll.
- Reusable methods (cards, bank accounts) can be saved to a Customer for future charges without re-authorization.
- `payto` and its subfields `account_number`, `bsb_number`, `pay_id` were removed from PaymentMethod update (removed in 2026-09-30.endive). Previously accepted with `200` but never persisted; now the request returns an error. Other fields such as `billing_details` and `metadata` can still be updated on PayTo payment methods. (Source: https://docs.stripe.com/changelog/endive/2026-09-30/removed-payto-fields)
- Breaking (`2026-09-30.endive`): BLIK failures now return `code_invalid`, `code_expired`, `insufficient_funds`, `customer_declined`, `payment_limit_exceeded` or `partner_generic_decline` instead of `generic_decline`. Earlier API versions still receive `generic_decline`. (Source: https://docs.stripe.com/changelog/endive/2026-09-30/blik-granular-decline-codes)
- Breaking (`2025-09-30.clover`): the set of decline codes changed for Alma, Amazon Pay, Billie, Satispay and South Korean payment methods, with more granular reasons in `last_payment_error.decline_code`. (Source: https://docs.stripe.com/changelog/clover/2025-09-30/lpm-descriptive-decline-codes)
- BLIK recurring off-session payments in Poland (`2026-09-30.endive`): create Mandates with customers; PaymentIntents, SetupIntents and Checkout Sessions gain `payment_method_options.blik.mandate_options`, and Accounts gain the `blik_recurring_payments` capability. (Source: https://docs.stripe.com/changelog/endive/2026-09-30/blik-recurring-off-session-payments)
- PayPay (`2026-09-30.endive`): one-time online payments for eligible Japan-based accounts, via Payment Intents, Checkout, Payment Element, Payment Links and the iOS / Android Payment Sheets. Redirect authorization; full and partial refunds. Recurring, subscriptions and Terminal are not supported in this release. (Source: https://docs.stripe.com/changelog/endive/2026-09-30/paypay-payments-japan)
- Customer cash balance (`2026-10-28.endive`, non-breaking): `funded.bank_transfer.us_bank_transfer.network` on Cash Balance Transactions can now be `rtp` or `fednow` in addition to `ach`, `domestic_wire_us` and `swift`. It is an open enum, so handle unknown values. (Source: https://docs.stripe.com/changelog/endive/2026-10-28/rtp-fednow-support-us-bank-transfer-network-types, retrieved 2026-11-14)
- Wero (`2026-12-16.endive`, non-breaking): `wero` is a bank-redirect method (customer pays in their banking app or by scanning a QR code) for customers in Belgium, France, Germany, Luxembourg and the Netherlands; it supports manual capture. It can be used as PaymentMethod `type` and in `allowed_payment_method_types` on PaymentIntents. (Source: https://docs.stripe.com/changelog/endive/2026-12-16/adds-support-for-wero-a-pan-european-payment-method, retrieved 2026-12-24)
- The Wero guide still marks the listed business locations as "Preview", while the changelog lists the `wero` payment method type as generally available. (Source: https://docs.stripe.com/payments/wero, retrieved 2026-12-24)
- US bank account token (`2026-12-16.endive`, non-breaking): `us_bank_account.token` creates a `us_bank_account` payment method from a bank account token obtained through manual entry in a Financial Connections Session (Payment Intent, Setup Intent, Payment Method, test Confirmation Token and Treasury v1 Outbound Payment creation). It is distinct from the preview-only `us_bank_account.external_token` (Plaid processor token). (Source: https://docs.stripe.com/changelog/endive/2026-12-16/bank-account-token-to-payment-method, retrieved 2026-12-24)
- Bank transfer types (`2026-12-16.endive`, non-breaking): `gb_bank_transfer`, `mx_bank_transfer` and `us_bank_transfer` are now documented values of `bank_transfer.type` in customer cash balance funding instructions, alongside `eu_bank_transfer` and `jp_bank_transfer`. The API already returned them. (Source: https://docs.stripe.com/changelog/endive/2026-12-16/additional-ga-bank-transfer-types, retrieved 2026-12-24)

## Related

- [PaymentIntents](./payment-intents.md)
- [Charges](./charges.md)
