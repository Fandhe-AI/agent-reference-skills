# Billing Lifecycle (TUI)

Map from each billing and subscription state, and each typed refusal from the Nous portal service (NAS), to what the terminal renders and how the user recovers. No state or typed refusal falls through to a generic toast; an unknown code still shows the server's message.

## Signature / Usage

```text
/billing topup       # balance, card, auto-reload, monthly cap; "Add funds"
/billing upgrade     # tier picker -> preview -> confirm -> apply (paid admin/owner, interactive)
/portal              # log in or re-authorize the terminal
```

## Options / Props

### Refusal codes

| `error` code | What it means and how to recover |
| --- | --- |
| `insufficient_scope` | Remote Spending not yet allowed: start a top-up to allow it, then retry |
| `remote_spending_revoked` / `session_revoked` | Stopped for this terminal or logged out: run `/portal` again |
| `cli_billing_disabled` / `remote_spending_disabled` | Off for the account: a billing admin turns it on in the portal |
| `role_required` | Needs owner, admin or finance admin, or use the portal |
| `consent_required` | One-time card confirmation and consent on the portal |
| `org_access_denied` | Token not bound to a manageable org: sign in with the right one |
| `upgrade_cap_exceeded` | Daily plan-change limit (5 per org) reached |
| `auto_top_up_disabled_failures` | Auto-reload turned off after repeated failures: fix the card, re-enable |
| `idempotency_conflict` | Charge key already used for another amount: start a fresh top-up |
| `no_payment_method` | No saved card (one-time credit buys do not save a reusable card) |
| `monthly_cap_exceeded` | Monthly spend cap reached |
| `rate_limited` / `temporarily_unavailable` / `stripe_unavailable` | Not a payment failure; retry later |

### Charge settlement

- Polling runs every 2 s with a 5-minute cap; `rate_limited` and similar back off by `retry_after` (default 5 s, capped at 30 s).
- `settled` is success. `failed` carries `authentication_required` (3DS on the portal), `payment_method_expired`, `card_declined` or `processing_error`.
- A poll timeout, a lost transport or a revocation during polling means the outcome is unconfirmed, never "failed": check the balance or history before retrying.

### Subscription preview and upgrade

| Preview `effect` | Behavior |
| --- | --- |
| `charge_now` | Upgrade, prorated amount charged now |
| `scheduled` | Takes effect on a date; no charge now |
| `no_op` | Already on the target |
| `blocked` | Manage on the portal |

- An upgrade `reason` of `authentication_required` or `subscription_payment_intent_requires_action` means verify the card in the portal. `reason` is checked before `status`.
- A transport failure on the charging route is ambiguous (the card may have been charged): check the plan with `/billing upgrade` before retrying.
- After `upgraded`, state is polled every 2 s up to 15 times; if it has not flipped the screen reads `Still applying`, not failed.

## Notes

- A failed `billing.state` fetch is fail-closed: the overlay never opens and no state is assumed. When logged out, `/billing topup` asks you to run `/portal`.
- Without a billing role, or with remote spending off for the org, the menu collapses to `Manage on portal` / `Cancel`.
- In the CLI, `/billing upgrade` on a Free plan prints the plan catalog and opens the portal deep link with `plan=<tier_id>`; members and non-interactive contexts get the portal link and are never prompted.
- Card-health codes (`card_paused`, `card_expired`, `card_mismatch`) are not yet typed in the client and take the default path.
- Source: https://hermesagent.com/docs/developer-guide/billing-lifecycle (v1.0.8, retrieved 2026-12-24; condensed)

## Related

- [Gateway internals](./gateway-internals.md)
