# Payment Evaluations

Request Radar risk signals for a payment handled by any processor, at any point in the payment lifecycle.

## Signature / Usage

```bash
curl https://api.stripe.com/v1/radar/payment_evaluations \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "payment_details[payment_method_details][payment_method]={{PAYMENT_METHOD_ID}}" \
  -d "payment_details[amount]=100" \
  -d "payment_details[currency]=usd" \
  --data-urlencode "customer_details[email]=jane.diaz@stripe.com" \
  -d "client_device_metadata_details[radar_session]={{RADAR_SESSION_ID}}"
```

Request additional signals:

```bash
curl https://api.stripe.com/v1/radar/payment_evaluations \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-11-18.preview" \
  -d "payment_details[payment_method_details][payment_method]={{PAYMENT_METHOD_ID}}" \
  -d "payment_details[amount]=100" \
  -d "payment_details[currency]=usd" \
  --data-urlencode "customer_details[email]=jenny.rosen@example.com" \
  -d "client_device_metadata_details[radar_session]={{RADAR_SESSION_ID}}" \
  -d "requested_signals[]=fraudulent_payment" \
  -d "requested_signals[]=fraudulent_dispute" \
  -d "requested_signals[]=early_fraud_warning" \
  -d "requested_signals[]=bot" \
  -d "requested_signals[]=card_testing"
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `payment_details.payment_method_details.payment_method` | string | Tokenized PaymentMethod (`card`; `us_bank_account` is in private preview) |
| `payment_details.amount` / `payment_details.currency` | integer / string | Amount and currency of the payment |
| `customer_details.email` | string | Customer email, as used in the examples |
| `client_device_metadata_details.radar_session` | string | Radar Session ID |
| `requested_signals` | array | `fraudulent_payment`, `fraudulent_dispute`, `early_fraud_warning`, `bot`, `card_testing`; only `fraudulent_payment` is returned by default, and it must be included when requesting others |

## Notes

- Access to the Payment Evaluation API must be requested. Raw card details, masked card details and direct client device data each need separate approval; raw card details also require PCI DSS compliance.
- `bot` and `card_testing` signals (`2026-12-16.endive`, non-breaking): `bot` also requires a Radar Session and the Radar Pro plan. (Source: https://docs.stripe.com/changelog/endive/2026-12-16/payment-evaluations-card-testing-and-bot-signals, retrieved 2026-12-24)
- Name verification (`2026-12-16.endive`, non-breaking): with Radar Pro, `additional_details.name_verification.outcome` is `pass`, `partial_match`, `fail`, `not_provided` or `unavailable`. `additional_details` is optional, and `unavailable` is not a recommendation to accept or block. (Source: https://docs.stripe.com/changelog/endive/2026-12-16/name-verification-payment-evaluations, retrieved 2026-12-24)
- The additional signals example still sends `Stripe-Version: 2026-11-18.preview`, while the changelog lists the `bot` and `card_testing` signals under `2026-12-16.endive`. It is kept as published.
- When you also process the payment on Stripe, pass `radar_options.payment_evaluation_options` on PaymentIntent confirm to avoid a duplicate billed evaluation (see the guide).
- Source: https://docs.stripe.com/radar/multiprocessor (retrieved 2026-12-24)

## Related

- [Rules](./rules.md)
- [Account Signals](./account-signals.md)
- [PaymentIntents](../payments/payment-intents.md)
