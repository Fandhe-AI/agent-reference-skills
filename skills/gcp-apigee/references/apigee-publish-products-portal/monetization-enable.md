---
source: https://docs.cloud.google.com/apigee/docs/api-platform/monetization/enable
---

# Enable or disable Apigee monetization

Apigee monetization must be purchased and then enabled in your organization with the `setAddons` method of the Apigee API. It is supported for Apigee and Apigee hybrid environments (Apigee Edge is documented separately).

## Signature / Usage

### Enable monetization

Issue a `POST` request to the following API, passing the add-on configuration in the request body:

```text
https://apigee.googleapis.com/v1/organizations/ORG_NAME:setAddons
```

First read the existing add-on configuration from the organization profile (`organizations.get`), because the `setAddons` body fully replaces it:

```bash
curl "https://apigee.googleapis.com/v1/organizations/ORG_NAME" \
  -X GET \
  -H "Authorization: Bearer $TOKEN"
```

Copy every member of `addonsConfig` from the response other than `monetizationConfig` into the `addonsConfig` object of the body below, next to `monetizationConfig`. If the body contains only `monetizationConfig`, as shown, the other add-ons are removed from the configuration.

Adapted (not in the official docs): removed the line `<*Include existing add-on configuration*>` from the JSON body because it made the body invalid JSON; add your existing add-on configuration as further members of `addonsConfig`. `"enabled": "true"` (a string) changed to the boolean `"enabled": true`.

```bash
curl "https://apigee.googleapis.com/v1/organizations/ORG_NAME:setAddons" \
  -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-type: application/json" \
  -d '{
    "addonsConfig": {
      "monetizationConfig": {
          "enabled": true
      }
    }
  }'
```

Response while the operation is in progress:

```text
{
  "name": "organizations/ORG_NAME/operations/1ae3ed56-b38f-4cc1-ba33-e7d89557075d",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.apigee.v1.OperationMetadata",
    "operationType": "UPDATE",
    "targetResourceName": "organizations/ORG_NAME",
    "state": "IN_PROGRESS"
  }
}
```

Confirm in the organization profile:

```bash
curl "https://apigee.googleapis.com/v1/organizations/ORG_NAME" \
  -X GET \
  -H "Authorization: Bearer $TOKEN"
```

```text
{
    "name": ORG_NAME,
    ...
    "addonsConfig": {
    "monetizationConfig": {
      "enabled": true
    }
  }
}
```

### Disable monetization

Use the same `POST` to `https://apigee.googleapis.com/v1/organizations/ORG_NAME:setAddons`. As when enabling, read `addonsConfig` with `organizations.get` first and include the other add-ons in the body; the body fully replaces the existing configuration.

Adapted (not in the official docs): removed the line `<*Include existing add-on configuration*>` from the JSON body because it made the body invalid JSON; add your existing add-on configuration as further members of `addonsConfig`. `"enabled": "false"` (a string) changed to the boolean `"enabled": false`.

```bash
curl "https://apigee.googleapis.com/v1/organizations/ORG_NAME:setAddons" \
  -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-type: application/json" \
  -d '{
    "addonsConfig": {
      "monetizationConfig": {
          "enabled": false
      }
    }
  }'
```

### Error when monetization has not been purchased

```text
{
  "error": {
    "code": 400,
    "message": "failed to validate addons config: [Apigee Monetization] addon(s) are not entitled to the subscription",
    "status": "FAILED_PRECONDITION"
  }
}
```

## Options / Props

### Eligibility

| Organization type | Monetization |
|---|---|
| Subscription organizations | Contact Apigee Sales to purchase, then enable. |
| Pay-as-you-go organizations | Not available. |
| Eval organizations | Include an Apigee monetization trial for the trial period; no need to contact Sales. |

## Notes

- Applicability: Apigee and Apigee hybrid; Apigee Edge is documented separately.
- Corrected from the official docs: the request body in the source contained the line `<*Include existing add-on configuration*>` after the `monetizationConfig` object.
- Caution from the source: the add-on configuration in the request body overwrites the existing add-on configuration. View the existing configuration in the organization profile (`organizations.get`) and include it in the request payload, otherwise other add-ons may be changed.
- Known issue 355714868: an issue related to Apigee monetization recurring, setup and top-up fee data in hybrid environments (see the Apigee known issues page).
- `$TOKEN` is your OAuth 2.0 access token.
- Corrected from the official docs: the source writes `"enabled": "true"` and `"enabled": "false"` (strings) in the request bodies, while the source's response shows a boolean and the `apigee` v1 Discovery document types `GoogleCloudApigeeV1MonetizationConfig.enabled` as `boolean`. The bodies use `true` / `false`.
- Corrected from the official docs: the source shows the `organizations.get` call only after `setAddons`, to confirm the change. The Discovery description of `organizations.setAddons` says "The existing add-on configuration will be fully replaced.", so the page reads the existing configuration first and says in the body to merge it into the request.
- Source inconsistency: the source's disable response example is introduced as "showing monetization is enabled" although it shows `"enabled": false`.
- The two organization-profile response examples are not valid JSON as written (`"name": ORG_NAME,` and `...`), so they are shown in `text` fences.
- This changes billing-relevant organization settings; try it in a disposable organization first.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/monetization/enable (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [monetization-overview.md](./monetization-overview.md)
- [enforce-monetization-limits.md](./enforce-monetization-limits.md)
