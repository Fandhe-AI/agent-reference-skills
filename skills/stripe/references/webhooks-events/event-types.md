# Event Types

Stripe generates `Event` objects when API resource states change. Events follow a `resource.event` naming pattern and are delivered to configured event destinations.

## Signature / Usage

```javascript
// Handle specific event types in a webhook handler
switch (event.type) {
  case 'payment_intent.succeeded':
    const paymentIntent = event.data.object;
    // fulfill order
    break;
  case 'invoice.payment_failed':
    const invoice = event.data.object;
    // notify customer
    break;
  default:
    // unexpected event type
}
```

## Options / Props

### Event object (v1 snapshot)

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Unique event identifier |
| `object` | string | Always `"event"` |
| `type` | string | Event type string, e.g. `charge.succeeded` |
| `created` | timestamp | Unix timestamp |
| `livemode` | boolean | `true` in live mode |
| `data.object` | object | The API resource snapshot at event time |
| `data.previous_attributes` | object | Prior values of changed fields (`.updated` events only) |
| `api_version` | string | Stripe API version used to render `data` |
| `request.id` | string | API request that triggered the event; `null` for automatic events |
| `request.idempotency_key` | string | Idempotency key of the triggering request |
| `pending_webhooks` | integer | Count of webhooks not yet successfully delivered |
| `account` | string | Connected account that originated the event (Connect only) |

### Event formats

| Format | Payload size | Versioning | API origin | Access pattern |
|--------|-------------|------------|------------|----------------|
| Snapshot (v1) | Large — full object | Versioned (tied to `api_version`) | v1 and v2 endpoints | `event.data.object` directly |
| Thin (v2) | Lightweight | Unversioned | v2 endpoints, and supported API v1 resources (GA in `2026-09-30.endive`; event names use the `v1.` prefix) | Fetch via `fetchRelatedObject()` / `fetchEvent()` |

### Common event types by category

| Category | Key event types |
|----------|----------------|
| Charges | `charge.succeeded`, `charge.failed`, `charge.refunded`, `charge.dispute.created` |
| Payment Intents | `payment_intent.succeeded`, `payment_intent.payment_failed`, `payment_intent.requires_action` |
| Customers | `customer.created`, `customer.updated`, `customer.deleted` |
| Subscriptions | `customer.subscription.created`, `customer.subscription.updated`, `customer.subscription.deleted`, `customer.subscription.trial_will_end` |
| Invoices | `invoice.created`, `invoice.paid`, `invoice.payment_failed`, `invoice.finalized` |
| Checkout | `checkout.session.completed`, `checkout.session.expired` |
| Payment Methods | `payment_method.attached`, `payment_method.detached` |
| Payouts | `payout.created`, `payout.paid`, `payout.failed` |
| Refunds | `refund.created`, `refund.updated`, `refund.failed` |

## Notes

- Events are retained for **30 days**. Full payload + resend available for the first 15 days.
- Stripe does **not** guarantee event delivery order — handlers must be idempotent.
- Some events require **explicit opt-in** to receive: `identity.verification_session.redacted`, `issuing_authorization.request`, `reporting.report_type.updated`.
- Subresource events do not bubble up — `customer.subscription.updated` does not fire `customer.updated`.
- Some actions trigger multiple events (e.g., creating a subscription fires both `customer.subscription.created` and `charge.succeeded`).
- Log processed event IDs to detect and skip duplicate deliveries.
- Use `stripe trigger <event-type>` (Stripe CLI) to send test events.
- Thin events for API v1 resources are generally available (`2026-09-30.endive`, non-breaking). Subscribe with the `v1.` prefix (for example `v1.customer.created` instead of `customer.created`), choose **Thin** as the event format on the event destination, and subscribe to the supported `v1.*` types. (Source: https://docs.stripe.com/changelog/endive/2026-09-30/thin-events-for-api-v1-resources-generally-available)
- A thin event's `related_object` identifies the affected resource and its API path, which you use to retrieve the resource's latest state. The `snapshot_event` property on a v2 Event identifies the corresponding v1 Snapshot event. When available, `changes` holds the before / after values, equivalent to `previous_attributes` on v1 Events.
- Semantic thin events (`2026-10-28.endive`, non-breaking): about 50 new thin event types for subscriptions (for example `v1.customer.subscription.active`, `v1.customer.subscription.item_added`), invoicing (`v1.invoice.line_item_added`, `v1.invoice.discount_removed`) and Financial Connections (`v1.financial_connections.account.balance_refresh_succeeded` / `balance_refresh_failed`). Each carries only the event type and a reference to the object, so retrieve the resource separately. Existing integrations need no change. (Source: https://docs.stripe.com/changelog/endive/2026-10-28/semantic-thin-events-subscriptions-invoicing-financial-connections, retrieved 2026-11-14)
- Standalone 3DS (`2026-10-28.endive`, non-breaking): Stripe sends events when a 3DS Authentication changes status (for example `three_d_secure.authentication.succeeded`) and when the cardholder loads the challenge page. The new error code `three_d_secure_authentication_upstream_error` is retryable; a card without 3DS2 support yields an Authentication with `status` `error` and `outcome` `not_supported`. (Source: https://docs.stripe.com/changelog/endive/2026-10-28/standalone-3ds-error-messages-and-webhook-events, retrieved 2026-11-14)
- Semantic thin events (`2026-12-16.endive`, non-breaking): over 100 more semantic thin v2 events for specific resource milestones, delivered through event destinations, so integrations can stop filtering broad `*.updated` events. Examples: `v1.customer.subscription.past_due`, `v1.account.requirements_changed`. See the changelog page for the full list. (Source: https://docs.stripe.com/changelog/endive/2026-12-16/adds-semantic-events, retrieved 2026-12-24)
- Terminal deploy events (`2026-12-16.endive`, non-breaking): `terminal.device_asset_version.app_review_approved`, `terminal.device_asset_version.app_review_rejected`, `terminal.reader.deployment_deferred`, `terminal.reader.deployment_failed`, `terminal.reader.deployment_succeeded`. (Source: https://docs.stripe.com/changelog/endive/2026-12-16/launches-the-terminal-deploy-api-for-general-availability, retrieved 2026-12-24)

## Related

- [Webhook Endpoints](./webhook-endpoints.md)
- [Signature Verification](./signature-verification.md)
