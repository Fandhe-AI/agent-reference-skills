# Notifications

Webhook configuration that alternative marketplaces use to receive notifications about changes to the apps they distribute.

## Overview

Alternative marketplaces can use the marketplace webhooks API to set up an `endpointURL` where the marketplace receives notifications about changes to apps that it distributes. Typical notifications include:

- A new app version is available
- A specific app version needs to be removed
- All versions of an app need to be removed

**Deprecated:** the marketplace webhooks endpoints and objects are deprecated (`deprecatedAt` 4.0.1), and the 4.2 release notes say "The alternative distribution Notifications are deprecated. Use Webhook notifications instead." For new setups, use [App Store Connect webhook notifications](../asc-webhooks/configuring-webhook-notifications.md) (`POST /v1/webhooks`) with the `ALTERNATIVE_DISTRIBUTION_*` [event types](../asc-webhooks/webhook-events.md).

## Signature / Usage

All four endpoints below are deprecated.

```
GET    /v1/marketplaceWebhooks
POST   /v1/marketplaceWebhooks
PATCH  /v1/marketplaceWebhooks/{id}
DELETE /v1/marketplaceWebhooks/{id}
```

## Options / Props

| Method | Path | Description |
|--------|------|-------------|
| GET (deprecated) | `/v1/marketplaceWebhooks` | Get the endpoint URL for alternative distribution package notifications |
| POST (deprecated) | `/v1/marketplaceWebhooks` | Add a new endpoint URL and secret for alternative distribution package notifications |
| PATCH (deprecated) | `/v1/marketplaceWebhooks/{id}` | Update the endpoint URL and secret for alternative distribution package notifications |
| DELETE (deprecated) | `/v1/marketplaceWebhooks/{id}` | Delete a specific marketplace notification endpoint URL |

## Notes

- Deprecated resource: `MarketplaceWebhook`; deprecated request types `MarketplaceWebhookCreateRequest` / `MarketplaceWebhookUpdateRequest`
- `endpointURL` is the spelling in the official overview prose; the API attribute is `endpointUrl`
- Apple's Notifications and Configuring alternative marketplaces guides still direct you to the deprecated marketplace webhook endpoint; this page follows the endpoint pages and the 4.2 release notes
- Developers must enable notifications in App Store Connect to receive them
- If a developer doesn't opt in, the alternative marketplace must instead be provided with the alternative distribution package ID to ingest the package
- Source: https://developer.apple.com/documentation/appstoreconnectapi/notifications , https://developer.apple.com/documentation/appstoreconnectapi/post-v1-marketplacewebhooks , https://developer.apple.com/documentation/appstoreconnectapi/marketplacewebhook , https://developer.apple.com/documentation/appstoreconnectapi/app-store-connect-api-4-2-release-notes , https://developer.apple.com/sample-code/app-store-connect/app-store-connect-openapi-specification.zip (version 4.6.1) (fetched 2026-12-24)

## Related

- [Configuring Alternative Marketplaces and Alternative Marketplace Apps](./configuring-alternative-marketplaces.md)
- [Alternative Distribution Packages](./alternative-distribution-packages.md)
- [Configuring and Parsing Webhook Notifications](../asc-webhooks/configuring-webhook-notifications.md)
- [Understanding Webhook Events](../asc-webhooks/webhook-events.md)
