# Account Signals

The Signals API (generally available in `2026-12-16.endive`) identifies and evaluates account fraud and abuse risk through three API v2 resource families: Account Evaluations, Account Activities and Account Signals.

## Signature / Usage

Evaluate multi-accounting risk at customer registration:

```bash
curl -X POST https://api.stripe.com/v2/signals/account_evaluations \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.endive" \
  --json '{
    "account_details": {
        "customer": "cus_123"
    },
    "requested_signals": [
        "user_multi_accounting"
    ],
    "account_activity_details": {
        "data": {
            "type": "registration_attempt",
            "registration_attempt": {
                "client_details": {
                    "radar_session": "rse_123"
                }
            }
        }
    }
  }'
```

Report your decision for an evaluation:

```bash
curl -X POST https://api.stripe.com/v2/signals/account_activities \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.endive" \
  --json '{
    "type": "registration_decision",
    "account_evaluation": "acctevl_123",
    "registration_decision": {
        "status": "blocked"
    }
  }'
```

Adapted (not in the official docs): removed `type[1]=merchant_delinquency`, which is not in the documented `type` enum for `2026-12-16.endive`.

```bash
curl -G https://api.stripe.com/v2/signals/account_signals \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d "account_details[account]=acct_1234567890" \
  -d "type[0]=fraudulent_merchant"
```

## Options / Props

### Resources

| Resource | Endpoint | Operations |
| --- | --- | --- |
| Account Evaluation | `/v2/signals/account_evaluations` | create, retrieve |
| Account Activity | `/v2/signals/account_activities` | create, retrieve, delete |
| Account Signal | `/v2/signals/account_signals` | list, retrieve |

### Signals

| Signal | Description |
| --- | --- |
| `user_multi_accounting` | User multi-accounting |
| `user_account_sharing` | User account sharing |
| `fraudulent_merchant` | Fraudulent merchant |
| `fraudulent_website` | Website risk; also requestable in an Account Evaluation |

### List Account Signals parameters

| Name | Type | Description |
| --- | --- | --- |
| `account_details` | object (required) | Exactly one of `account_details.account` or `account_details.customer` |
| `type` | array (required) | Signal types to filter by |
| `created` | object | Filter by creation time, applied before latest-per-type selection and pagination |
| `latest_per_type` | boolean | Defaults to true; set false to include historical signals |
| `limit` | integer | Defaults to 10 |
| `page` | string | Opaque page token |

### Events

| Event | Delivery |
| --- | --- |
| `v2.signals.account_evaluation.complete` | Event destinations |
| `v2.signals.account_signal.fraudulent_merchant_ready` | Event destinations |
| `v2.signals.account_signal.fraudulent_website_ready` | Event destinations |

## Notes

- General availability (`2026-12-16.endive`, non-breaking) changes from the preview version: `account_details` is required when listing signals; `latest_per_type` and `created` filters were added; `fraudulent_website` replaces `details` with `additional_details.explanation`; Create Account Evaluation no longer accepts `login_decision` / `registration_decision` in `account_activity_details.data.type` (Create Account Activity still does); Account Activities no longer have `account_details.data.identity`. Existing preview versions remain supported. (Source: https://docs.stripe.com/changelog/endive/2026-12-16/account-signals-api, retrieved 2026-12-24)
- Retention differs between official pages: the changelog and the list endpoint say signals older than 180 days are omitted, and the customer account evaluations guide says an evaluation can be retrieved for up to 180 days, while the account risk signals guide says 90 days. Check the current behavior before relying on either. (Source: https://docs.stripe.com/radar/account-risk-signals, https://docs.stripe.com/radar/customer-account-evaluations, retrieved 2026-12-24)
- The `fraudulent_website` signal has a monthly quota (`429` `fraudulent_website_quota_exceeded`); access to a signal type can be denied with `403` `signal_type_access_denied`.
- Adapted (not in the official docs): the list example drops `type[1]=merchant_delinquency`; the official list page uses `merchant_delinquency` in its request and response examples but does not include it in the `type` enum. (Source: https://docs.stripe.com/api/v2/signals/account-signals/list, retrieved 2026-12-24)
- Source: https://docs.stripe.com/api/v2/signals/account-evaluations/create, https://docs.stripe.com/api/v2/signals/account-activities/create, https://docs.stripe.com/api/v2/signals/account-signals/list (API version `2026-12-16.endive`, retrieved 2026-12-24)

## Related

- [Reviews](./reviews.md)
- [Payment Evaluations](./payment-evaluations.md)
- [Accounts v2 API](../connect/accounts-v2.md)
