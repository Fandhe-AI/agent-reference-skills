# Configuring Apps for Web Distribution

Distribute an approved app in eligible EU regions directly from your company website, without an alternative marketplace.

## Overview

You can distribute approved apps in eligible regions from your company website. Use this API to set up your app for web distribution.

## Signature / Usage

1. **Establish an alternative distribution key** — create a public/private key pair for your app ([Alternative Distribution Keys](./alternative-distribution-keys.md))
2. **Add an alternative distribution domain** — `POST /v1/alternativeDistributionDomains` for your app's base web domain, from which all traffic must flow; enabled for all apps on your account

Adapted (not in the official docs): `curl` request built from the OpenAPI schema, with placeholder values.

```sh
curl -X POST "https://api.appstoreconnect.apple.com/v1/alternativeDistributionDomains" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
        "data": {
          "type": "alternativeDistributionDomains",
          "attributes": {
            "domain": "downloads.example.com",
            "referenceName": "exampleREF"
          }
        }
      }'
```

3. **Obtain and distribute your alternative distribution package**
   - If already approved: `POST /v1/alternativeDistributionPackages`
   - If not yet approved: the package is created automatically once the app reaches `Pending Developer Release`, `Pending Apple Release`, or `Ready for Distribution`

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

4. Set up your web server so users can download and install the app from your website

## Notes

- The distribution domain is where users download and install the web distribution app
- Web distribution apps must still be approved by App Review and notarized by Apple
- `POST /v1/alternativeDistributionDomains` requires the `domain` and `referenceName` attributes and takes no relationships; `POST /v1/alternativeDistributionPackages` requires the `appStoreVersion` relationship
- Source: https://developer.apple.com/documentation/appstoreconnectapi/post-v1-alternativedistributiondomains , https://developer.apple.com/documentation/appstoreconnectapi/post-v1-alternativedistributionpackages , https://developer.apple.com/sample-code/app-store-connect/app-store-connect-openapi-specification.zip (version 4.6.1) (fetched 2026-12-24)

## Related

- [Alternative Distribution Keys](./alternative-distribution-keys.md)
- [Alternative Distribution Domains](./alternative-distribution-domains.md)
- [Alternative Distribution Packages](./alternative-distribution-packages.md)
