---
source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/adding-developers-your-api-product
---

# Registering app developers

Register and manage app developers (Distribution > Developers in the Apigee UI, or the Developer APIs). App registration is a separate process. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Describe a developer

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/developers/describe (gcloud 593.0.0 help)

```bash
gcloud apigee developers describe larry@example.com \
  --organization=my-org --format=json
```

### Export publishing data

Prerequisites: a Cloud Storage bucket, read access to the data you export, and read + write access to the bucket. On the Developers, Apps or API Products page click Export, enter the bucket name and the format (JSON or CSV), and click Save; a long-running operation starts and its status is shown in the Notification icon; when it finishes click Download.

### Manage developers with the API

Use the Developer APIs (`organizations.developers`) of the Apigee API.

## Options / Props

### Developer details

| Detail | Description |
|---|---|
| Details | Developer first and last name, username and email; registration status and duration; developer ID. |
| Custom attributes | Custom attributes defined for the developer (up to 18). |
| Apps | Apps registered by the developer. |

### Export notes

| Item | Value |
|---|---|
| Formats | CSV or JSON |
| Structure | Follows the proto definitions exactly (Developers, Apps, API Products REST resources). |
| CSV | Does not list repeated or nested proto fields; use JSON export to get them. |
| File name | `ExportFinal_{hash}` |

## Notes

- Applicability: Apigee and Apigee hybrid; Apigee Edge is documented separately.
- Warning from the source: API security, traffic management and developer/app analytics depend on proper proxy configuration (policies such as API key validation or OAuth access token verification, quota enforcement). Open APIs that do not check for API keys or access tokens are strongly discouraged because you lose API security, traffic control and analytics data.
- Registration methods: with a paid Apigee account developers can self-register through a developer portal; administrators can register developers using the API or the UI. For the integrated portal, after a user creates an app the user account is synced to Apigee (Developers page) and associated by email address; for portals using teams, a unique auto-generated email address identifies the developer team (beta).
- Apigee recommends managing user accounts directly on your developer portal; for the integrated portal this is the only way to keep user accounts on the portal and Apigee in sync. For Drupal portals, changes made in Apigee are not propagated to the portal; you must synchronize them from the portal administrator side (Drupal documentation is external). With Drupal, adding a developer in Apigee sends no email and cannot set the portal password, so the developer must reset the password.
- Apigee keeps OAuth access tokens, KMS entities (Apps, Developers, API Products) and custom attributes in cache for a minimum of 180 seconds after they are accessed; the OAuth v2 `ExpiresIn` element cannot expire a token in less than 180 seconds. Avoid concurrent update requests for the same resource.
- An inactive developer can still sign in to the portal and create apps, but none of the corresponding API keys work; apps and keys keep their status. A deactivation can take a few minutes to reach all message processors, so some calls may still succeed; repeat the steps if the developer is in multiple organizations.
- Deleting a developer completely removes them and related artifacts (apps and API keys). Consider deactivating instead; try deletion in a disposable organization first.
- The source also shows the Console steps for adding, editing, activating and deleting developers.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/adding-developers-your-api-product (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/developers/describe (gcloud 593.0.0 help; the source page has no code of its own).

## Related

- [creating-apps-surface-your-api.md](./creating-apps-surface-your-api.md)
- [build-integrated-portal.md](./build-integrated-portal.md)
- [publishing-overview.md](./publishing-overview.md)
