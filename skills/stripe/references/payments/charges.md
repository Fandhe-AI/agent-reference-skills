# Charges

Represents a single attempt to move money into your Stripe account. For new integrations, charges are typically created automatically by confirming a PaymentIntent rather than calling the Charges API directly.

## Signature / Usage

```bash
# Legacy direct charge creation (prefer PaymentIntent for new integrations)
curl https://api.stripe.com/v1/charges \
  -u "sk_test_YOUR_SECRET_KEY:" \
  -d amount=2000 \
  -d currency=usd \
  -d source=tok_visa \
  -d description="My First Test Charge (created for API docs)"
```

## Options / Props

### Create (`POST /v1/charges`)

| Name | Type | Description |
|------|------|-------------|
| `amount` | integer (required) | Amount in smallest currency unit (e.g., 2000 = $20.00 USD) |
| `currency` | string (required) | Lowercase ISO 4217 currency code |
| `payment_method` | string | ID of a PaymentMethod to charge |
| `customer` | string | Customer ID to associate the charge with |
| `description` | string | Arbitrary string for internal reference |
| `capture` | boolean | Whether to capture immediately. Default: `true` |
| `statement_descriptor` | string | Custom text on the customer's card statement |
| `receipt_email` | string | Email address to send the receipt to |
| `metadata` | object | Arbitrary key-value pairs |
| `on_behalf_of` | string | Connected account ID (Stripe Connect) |
| `application_fee_amount` | integer | Fee amount for Connect platforms |

### Object Attributes

| Name | Type | Description |
|------|------|-------------|
| `id` | string | Unique identifier (e.g., `ch_...`) |
| `amount` | integer | Charged amount in smallest currency unit |
| `amount_captured` | integer | Amount actually captured (supports partial captures) |
| `amount_refunded` | integer | Total amount refunded so far |
| `currency` | enum | ISO currency code |
| `status` | string | `succeeded`, `pending`, or `failed` |
| `paid` | boolean | `true` if charge succeeded or was authorized |
| `captured` | boolean | Whether the charge was captured |
| `refunded` | boolean | Whether any refund was issued |
| `disputed` | boolean | Whether the charge has been disputed |
| `payment_method` | string | ID of the payment method used |
| `payment_method_details` | object | Snapshot of payment method details at transaction time |
| `billing_details` | object | Billing address, email, name, phone |
| `outcome` | object | Authorization result: `type`, `risk_level` (0–100), `network_status` |
| `failure_code` | string | Error code if charge failed |
| `failure_message` | string | Human-readable failure explanation |
| `balance_transaction` | string | ID of the balance transaction |
| `receipt_url` | string | URL to the charge receipt |
| `metadata` | object | Custom key-value pairs |

### Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/v1/charges` | Create a charge |
| GET | `/v1/charges/:id` | Retrieve a charge |
| POST | `/v1/charges/:id` | Update description or metadata |
| GET | `/v1/charges` | List all charges |
| POST | `/v1/charges/:id/capture` | Capture a previously uncaptured charge |
| GET | `/v1/charges/search` | Search charges with advanced filters |

## Notes

- For new integrations, use **PaymentIntent** instead of creating Charges directly — it provides better handling of 3DS, SCA, and authentication flows.
- A PaymentIntent may have multiple Charge objects (one per attempt); only one can succeed.
- `outcome.risk_level` values: `normal`, `elevated`, `highest`, `not_assessed`, `unknown` (from Stripe Radar).
- `capture=false` authorizes the card but does not move funds; call `/capture` later (typically within 7 days).
- Webhook events: `charge.succeeded`, `charge.failed`, `charge.captured`, `charge.refunded`, `charge.updated`.
- Breaking (`2026-09-30.endive`): for India recurring card payments, `payment_method_details.card.mandate` returns the mandate ID even when registration failed and the mandate is `inactive` (previously `null`); the same applies to `mandate` on SetupIntents. Check the mandate's status before relying on it, because an off-session payment with an `inactive` mandate fails. (Source: https://docs.stripe.com/changelog/endive/2026-09-30/surface-india-card-mandate-even-when-inactive)
- Link funding sources (`2026-11-18.endive`, non-breaking): optional `funding_sources` array at `payment_method_details.link.funding_sources` (or `payment_method_details.card.wallet.link.funding_sources` for card payments with a Link wallet). Only card-funded Link payments return it (the `card` hash mirrors `payment_method_details.card`), and it is available to eligible businesses with access enabled. (Source: https://docs.stripe.com/changelog/endive/2026-11-18/adds-card-details-for-link-payments-to-the-charge-object, retrieved 2026-12-10)
- PayPay fingerprint (`2026-11-18.endive`, non-breaking): read-only `payment_method_details.paypay.fingerprint` on Charges, Payment Attempt Records and Payment Records identifies a PayPay account (string or null). (Source: https://docs.stripe.com/changelog/endive/2026-11-18/fingerprint-property-paypay-payments, retrieved 2026-12-10)
- Link funding source group (`2026-12-16.endive`, non-breaking): `payment_method_details.card.wallet.link.funding_source_group` on Charge, PaymentAttemptRecord and PaymentRecord holds the funding source group of a Link card payment, or null. Previously it was a preview feature; existing permissions still apply. (Source: https://docs.stripe.com/changelog/endive/2026-12-16/link-card-funding-source-group, retrieved 2026-12-24)
- Pix bank transaction ID (`2026-12-16.endive`, non-breaking): `payment_method_details.pix.bank_transaction_id` is generally available (Charges, Payment Attempt Records, Payment Records). The changelog marks it as changed from optional to required, while the Charge API reference still lists it as nullable, so check for null before using it. (Source: https://docs.stripe.com/changelog/endive/2026-12-16/pix-payment-details-qr-code-preview-removal, https://docs.stripe.com/api/charges/object, retrieved 2026-12-24)

## Related

- [PaymentIntents](./payment-intents.md)
- [Refunds](./refunds.md)
- [Disputes](./disputes.md)
