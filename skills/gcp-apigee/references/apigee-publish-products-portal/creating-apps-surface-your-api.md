---
source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/creating-apps-surface-your-api
---

# Registering apps and managing API keys

App registration is the primary way to control who can access your APIs. When registering an app the developer selects API products and Apigee provides a single API key for them; you can revoke the key at any time. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). You must be an organization administrator or have a role with the appropriate permissions to register apps and manage API keys.

## Signature / Usage

### List the apps of a developer

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/applications/list (gcloud 593.0.0 help)

```bash
gcloud apigee applications list --developer=horse@example.com \
  --organization=my-org --format=json
```

### Register apps and manage keys with the API

Use the Apps API, the Developer apps API (`organizations.developers.apps`) and the Developer app keys API (`organizations.developers.apps.keys`) of the Apigee API; see also the page on importing existing consumer keys and secrets.

## Options / Props

### App details (Distribution > Apps > Create)

| Field | Description | Required? |
|---|---|---|
| Name | Name of the app; cannot be changed after creation; used in Apigee API calls. | Required |
| Display Name | Display name in the Apigee UI and developer portal. | Optional |
| Developer | Developer name from the drop-down (not all developers are listed; type the name or email to refine). | Required |
| Callback URL | Typically the URL of an app designated to receive an authorization code on behalf of the client app; not required for all API products. | Optional |
| Notes | Descriptive notes. | Optional |

### Credentials

| Field | Description |
|---|---|
| Expiry | An expiration duration or date, or never expires. |
| Products | One or more API products for the API key (at least one is required). Status per product is Approved or Revoked; a product requiring manual approval shows `Pending approval status`. |

## Notes

- Applicability: Apigee and Apigee hybrid; Apigee Edge is documented separately.
- Warning from the source: always make sure the app includes at least one API product in which at least one API proxy and/or resource path is specified. Otherwise the app's key can be used to call any API proxy in your Apigee organization (a "skeleton key").
- Apps can be registered by an app developer via the portal or by an administrator in Apigee (you decide how to deliver the key to the developer). App ID is viewable and editable only from the API. Custom attributes: maximum 18 per app.
- Apps that belong to AppGroups appear in the list; you can view their details and delete them, but not create or edit them in the Apps view.
- Apigee keeps OAuth access tokens, Key Management Service entities (Apps, Developers, API Products) and custom attributes on OAuth tokens and KMS entities in cache for a minimum of 180 seconds after they are accessed, so the OAuth v2 policy `ExpiresIn` element cannot expire a token in less than 180 seconds. Avoid concurrent update requests for the same resource.
- As the overall app count increases, load time of the Apps view increases; use filters.
- Generating a new credential (for example for key rotation or a compromised key): existing keys continue to work until they expire or you revoke them.
- Revoking an API key (for all or a single product) makes the key and secret invalid for the associated product(s); you can re-approve it at any time. Revoking an app makes all its approved keys unusable; re-approving makes approved and valid keys usable again. If the app is registered in other organizations, revoke it in each; it can take a few minutes for message processors to recognize the change.
- Deleting an app invalidates all its client keys. Deletion is asynchronous: the app is deleted immediately, but app keys or access tokens can take seconds to minutes to be deleted. Revoking is an alternative if you may reinstate the app. Try deletion in a disposable organization first.
- API products marked Internal only or Private do not appear to developers on the portal; add them manually to a developer's app with the Apigee API.
- The source also shows the Console steps for registering, editing, approving, revoking and deleting apps.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/creating-apps-surface-your-api (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/applications/list (gcloud 593.0.0 help; the source page has no code of its own).

## Related

- [create-api-products.md](./create-api-products.md)
- [adding-developers-your-api-product.md](./adding-developers-your-api-product.md)
- [what-api-product.md](./what-api-product.md)
