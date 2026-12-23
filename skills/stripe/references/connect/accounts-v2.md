# Accounts v2 API

Create connected accounts with a unified identity across Stripe. v2 `Account` objects use role-based configurations (`merchant`, `customer`, `recipient`) instead of the fixed shape of v1 `Account`.

## Signature / Usage

```bash
curl -X POST https://api.stripe.com/v2/core/accounts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "contact_email": "jenny.rosen@example.com",
    "display_name": "Jenny Rosen",
    "dashboard": "full",
    "identity": {
        "business_details": {
            "registered_name": "Furever"
        },
        "country": "us",
        "entity_type": "company"
    },
    "configuration": {
        "merchant": {
            "capabilities": {
                "card_payments": {
                    "requested": true
                }
            }
        }
    },
    "defaults": {
        "currency": "usd",
        "responsibilities": {
            "fees_collector": "stripe",
            "losses_collector": "stripe"
        },
        "locales": [
            "en-US"
        ]
    },
    "include": [
        "configuration.merchant",
        "identity",
        "requirements"
    ]
  }'
```

Using Accounts as customers: any request with a `customer` parameter also accepts `customer_account` (ID of a v2 `Account` with the `customer` configuration).

```bash
curl https://api.stripe.com/v1/setup_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d customer_account=acct_123 \
  -d payment_method=pm_card_visa \
  -d "automatic_payment_methods[enabled]=true" \
  -d confirm=true \
  --data-urlencode "return_url=https://example.com/return" \
  -d usage=off_session
```

## Options / Props

Common configurations:

| Name | Type | Description |
|------|------|-------------|
| `merchant` | configuration | Accept payments from customers. Includes `card_payments` and `stripe_balance.payouts` (replacing v1 `payouts`) capabilities |
| `customer` | configuration | Lets your platform charge an `Account` as a customer; usable instead of a `Customer` object for subscriptions or invoices |
| `recipient` | configuration | Receive funds transfers. Includes `stripe_balance.stripe_transfers` (replacing v1 `transfers`), required for indirect charges |

## Notes

- v2 `Accounts` provide flexible configurations (each capability belongs to a configuration), centralized identity data (adding a configuration does not re-collect existing requirements), and a single API for connected accounts and customers (Customers API not needed in most cases).
- By default, Accounts v2 calls return values for certain properties and null for others regardless of actual values; request more with the `include` parameter. Specifying `requirements` in `include` returns default requirements for a new `Account`.
- Some features do not yet directly support v2 `Accounts`. Passing a v2 `Account` ID to an Accounts v1 endpoint returns a v1-structured `Account`, but updates still apply to the v2 object.
- With Accounts v1 you cannot pass an `Account` ID where a `Customer` ID is expected; charging connected accounts with subscriptions requires separate `Customer` objects.
- Existing platforms can use the v2 API to manage Accounts created with v1 (including assigning the `customer` configuration). Stripe discourages maintaining both versions indefinitely.
- Use Accounts v1 for: OAuth authentication of connected accounts; signing accounts to a recipient service agreement; requesting or managing `treasury`, `card_issuing_*`, deprecated capabilities (e.g. `legacy_payments`), deprecated payment methods, and certain payment methods in public or private preview.
- Use Global payouts for cross-border payouts.
- The official example omits `payment_method`; confirming a SetupIntent with `confirm=true` requires one (`pm_card_visa` above is a test PaymentMethod). Alternatively omit `confirm=true` and collect and confirm the payment method on the client.
- Source: https://docs.stripe.com/connect/accounts-v2 (retrieved 2026-10).
- Alternative requirements (`2026-10-28.endive`, non-breaking): `requirements.alternatives` and `future_requirements.alternatives` list `options`, each a set of `entries` that can satisfy the `original_entries`; complete any one option in full. (Source: https://docs.stripe.com/changelog/endive/2026-10-28/alternative-requirements-accounts-v2-api, retrieved 2026-11-14)
- Global Payouts (`2026-10-28.endive`, non-breaking): `configuration.recipient.capabilities.bank_accounts`, `bank_accounts.local` and `cards`, plus `defaults.payout_methods` (a per-currency map to a Payout Method ID). Migrate from `default_outbound_destination` to `defaults.payout_methods`. (Source: https://docs.stripe.com/changelog/endive/2026-10-28/global-payouts-capabilities-accounts-api-v2, retrieved 2026-11-14)
- Express accounts with Stripe-owned losses (`2026-11-18.endive`, non-breaking): with `dashboard` set to `express`, `defaults.responsibilities` can be `fees_collector=stripe` + `losses_collector=stripe` (Stripe-owned pricing) or `fees_collector=application` + `losses_collector=stripe` (platform-owned pricing); `fees_collector=stripe` requires `losses_collector=stripe`. These apply only to direct charges, are set when the merchant configuration is added and cannot be updated later, and the accounts can be closed with `POST /v2/core/accounts/:id/close`. (Source: https://docs.stripe.com/changelog/endive/2026-11-18/express-accounts-v2-stripe-owned-pricing-negative-balance-liability, retrieved 2026-12-10)
- New Accounts v2 merchant capabilities and settings (`2026-11-18.endive`, non-breaking): `paypay_payments` (settings `goods_type`, `specified_commercial_transactions_act_url`, `additional_files`, and `capabilities.paypay_payments.requested`; JPY, direct merchants in Japan), `pix_payments`, plus `billie_payments`, `mb_way_payments` and `nz_bank_account_becs_debit_payments` (these last three each require `card_payments`), and `configuration.merchant.konbini_payments.additional_material` (string, to remediate Konbini partner rejections). Each capability exposes `status` and `status_details`; update code that validates `capability` / `updated_capability` values accordingly. (Source: https://docs.stripe.com/changelog/endive/2026-11-18/paypay-payment-method-support-accounts-v2-api, https://docs.stripe.com/changelog/endive/2026-11-18/adds-pix-payments-capability-to-the-accounts-api, https://docs.stripe.com/changelog/endive/2026-11-18/billie-mb-way-nz-becs-direct-debit-capabilities-accounts-v2-api, https://docs.stripe.com/changelog/endive/2026-11-18/additional-material-parameter-for-konbini-payments-accounts-v2-api, retrieved 2026-12-10)
- Claimable Sandboxes API (`2026-11-18.endive`, non-breaking, API v2): the `ClaimableSandbox` resource lets app-building platforms create preconfigured sandboxes (create, retrieve with `include=sandbox_details.api_keys`, renew onboarding link). Statuses are `unclaimed`, `claimed`, `live` and `expired`, with `v2.core.claimable_sandbox.created` / `.claimed` / `.updated` / `.expiring` / `.expired` events and a `channel` of `public` or `testing`. (Source: https://docs.stripe.com/changelog/endive/2026-11-18/adds-the-claimable-sandboxes-api-for-platforms, retrieved 2026-12-10)
- Reject and unreject (`2026-12-16.endive`, non-breaking): new Reject (`POST /v2/core/accounts/:id/reject`) and Unreject methods and a `rejection` property, for platforms responsible for losses. A rejected account can still be updated. `preserve_operations: ["payouts"]` keeps payouts from the Stripe balance enabled (other payout restrictions still apply); calling Reject again replaces `reason` and `preserve_operations`, so include `payouts` every time. Unreject reverses only your platform's rejection (including one made with v1); restrictions applied by Stripe stay. Global Payouts recipients without the `merchant` configuration cannot be rejected. (Source: https://docs.stripe.com/changelog/endive/2026-12-16/v2-reject-unreject-apis, retrieved 2026-12-24)
- Reject parameters and error codes: https://docs.stripe.com/api/v2/core/accounts/reject (`2026-12-16.endive`, retrieved 2026-12-24).
- Non-controlled connected accounts (`2026-12-16.endive`, non-breaking): the API can list, retrieve and make limited updates to accounts your platform does not exclusively control. `defaults.responsibilities.application_controller` is `self`, `other` or `null`. **List results now include non-controlled accounts**, so check this property. Thin events `v2.core.account.connected` / `v2.core.account.disconnected` are sent for them; `v2.core.account.updated` for them carries no change details. (Source: https://docs.stripe.com/changelog/endive/2026-12-16/non-controlled-accounts-in-accounts-v2, retrieved 2026-12-24)
- Wero capability (`2026-12-16.endive`, non-breaking): request `configuration.merchant.capabilities.wero_payments.requested` on create or update; previously this required Accounts v1. (Source: https://docs.stripe.com/changelog/endive/2026-12-16/wero-v2-accounts, retrieved 2026-12-24)
- SEPA Instant (`2026-12-16.endive`, non-breaking): the SEPA Instant capability can be requested for the `recipient` configuration and tracked through `recipient` capability events. (Source: https://docs.stripe.com/changelog/endive/2026-12-16/global-payouts-sepa-instant-network-support, retrieved 2026-12-24)
- Serbian JMBG (`2026-12-16.endive`, non-breaking): `rs_jmbg` (13-digit Unique Master Citizen Number) is accepted as an ID number type in `identity.individual.id_numbers` (Accounts and Account Tokens) and `id_numbers` (Persons and Person Tokens). (Source: https://docs.stripe.com/changelog/endive/2026-12-16/adds-support-for-serbian-jmbg-as-a-person-id-number-type-in-the-accounts-v2-api, retrieved 2026-12-24)

## Related

- [connected-account-configuration.md](./connected-account-configuration.md)
- [accounts.md](./accounts.md)
- [account-links.md](./account-links.md)
