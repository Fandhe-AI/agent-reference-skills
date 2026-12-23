# Configuring Alternative Marketplaces and Alternative Marketplace Apps

Set up an alternative app marketplace in the EU: connect it to the apps it distributes, configure webhooks, domains, and search, then process distribution packages.

## Overview

Use the Alternative Marketplaces and Web Distribution API to create and configure alternative marketplaces. Once you create a marketplace app record in App Store Connect, you can add configurations for:

- Alternative distribution domains
- Search detail URLs
- Webhook endpoint URLs

## Signature / Usage

**1. Connect your marketplace to the apps it distributes**

1. Create a new app record (or use an existing one) in App Store Connect for the marketplace app
2. Create a public/private key pair for the marketplace ([Alternative Distribution Keys](./alternative-distribution-keys.md))
3. Upload the public key with the marketplace's app Apple ID via `POST /v1/alternativeDistributionKeys`
4. Create a signed JWT (private key + app developer's Developer ID + marketplace's app Apple ID) for the app developer to upload in App Store Connect
5. The app developer selects which apps to associate with the marketplace and may enable webhook notifications

```sh
curl -X POST "https://api.appstoreconnect.apple.com/v1/alternativeDistributionKeys" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
        "data": {
          "type": "alternativeDistributionKeys",
          "attributes": {
            "publicKey": "'"$(base64 -i marketplace_public_key.pem)"'"
          },
          "relationships": {
            "app": { "data": { "type": "apps", "id": "6737412987" } }
          }
        }
      }'
```

**2. Set up the marketplace**

| Step | Endpoint | Description |
|------|----------|-------------|
| Configure webhooks | `POST /v1/webhooks` | Register the server `url`, `secret` and `eventTypes` to listen for notifications (replaces the deprecated `POST /v1/marketplaceWebhooks`) |
| Add a distribution domain | `POST /v1/alternativeDistributionDomains` | Base web domain from which all marketplace traffic flows |
| Set up search details | `POST /v1/marketplaceSearchDetails` | Sitemap URL so Apple can crawl and surface apps in Spotlight |

Adapted (not in the official docs): the official `POST /v1/webhooks` payload rewritten as `curl`, with alternative distribution event types and the secret read from an environment variable.

```sh
curl -X POST "https://api.appstoreconnect.apple.com/v1/webhooks" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
        "data": {
          "type": "webhooks",
          "attributes": {
            "enabled": true,
            "eventTypes": [
              "ALTERNATIVE_DISTRIBUTION_PACKAGE_VERSION_CREATED",
              "ALTERNATIVE_DISTRIBUTION_PACKAGE_AVAILABLE_UPDATED",
              "ALTERNATIVE_DISTRIBUTION_TERRITORY_AVAILABILITY_UPDATED"
            ],
            "name": "ALTERNATIVE_DISTRIBUTION_EVENTS",
            "secret": "'"$WEBHOOK_SECRET"'",
            "url": "https://marketplace.example.com/webhooks/apple"
          },
          "relationships": {
            "app": { "data": { "type": "apps", "id": "6737412987" } }
          }
        }
      }'
```

Verify each delivery's `x-apple-signature` header with the same secret; see [Configuring and Parsing Webhook Notifications](../asc-webhooks/configuring-webhook-notifications.md).

**3. Process alternative distribution packages**

- If the app is already approved: the app developer generates a package via `POST /v1/alternativeDistributionPackages`
- If the app is not yet in `Pending Developer Release`, `Pending Apple Release`, or `Ready for Distribution`, the package is created automatically after App Review approval
- Once created, the marketplace ingests the package files (via webhook notification or developer-provided ID)

Adapted (not in the official docs): the official example request wrapped in `curl`.

```sh
curl -X POST "https://api.appstoreconnect.apple.com/v1/alternativeDistributionPackages" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
        "data": {
          "type": "alternativeDistributionPackages",
          "relationships": {
            "appStoreVersion": { "data": { "type": "appStoreVersions", "id": "3fb74833-4bf4-4c34-9cfd-f9dc4978ea45" } }
          }
        }
      }'
```

## Notes

- Apps can be distributed on the App Store, an alternative marketplace, or both — see `AppStoreVersionUpdateRequest.Data.Attributes.reviewType`
- Requires agreeing to the Alternative Terms Addendum for Apps in the EU (DMA compliance)
- All apps distributed via alternative marketplaces must still be notarized by Apple
- The webhook `curl` example is adapted from the official `POST /v1/webhooks` payload; the sources below do not say which app ID the `app` relationship takes for alternative distribution events, so `6737412987` is a placeholder
- Apple's guide for this flow still names the deprecated marketplace webhook endpoint (`deprecatedAt` 4.0.1); the 4.2 release notes direct you to webhook notifications
- `POST /v1/alternativeDistributionPackages` requires the `appStoreVersion` relationship
- Source: https://developer.apple.com/documentation/appstoreconnectapi/configuring-alternative-marketplaces-and-alternative-marketplace-apps , https://developer.apple.com/documentation/appstoreconnectapi/configuring-webhook-notifications , https://developer.apple.com/documentation/appstoreconnectapi/post-v1-alternativedistributionpackages , https://developer.apple.com/documentation/appstoreconnectapi/app-store-connect-api-4-2-release-notes , https://developer.apple.com/sample-code/app-store-connect/app-store-connect-openapi-specification.zip (version 4.6.1) (fetched 2026-12-24)

## Related

- [Alternative Distribution Keys](./alternative-distribution-keys.md)
- [Alternative Distribution Domains](./alternative-distribution-domains.md)
- [Marketplace Search Configurations](./marketplace-search-configurations.md)
- [Notifications](./notifications.md)
- [Configuring and Parsing Webhook Notifications](../asc-webhooks/configuring-webhook-notifications.md)
- [Alternative Distribution Packages](./alternative-distribution-packages.md)
