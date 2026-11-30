---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/registering-client-apps
---

# Registering client apps

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). To participate in OAuth 2.0 flows on Apigee, client apps must be registered. Registration lets Apigee (the authorization server) uniquely identify the app, and returns a client ID and client secret that the app needs when negotiating access tokens.

## Signature / Usage

The source describes the Google Cloud console steps: go to **Apigee > Distribution > Apps**, click **Create**, enter the app details, add a credential (expiry and API products), set each product to **Approved** or **Revoked**, click **Create**, then open the app to see the **Key** (client ID) and **Secret** (client secret).

The registered client ID and secret are then sent as a Base64-encoded Basic Authorization header when requesting tokens:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export CREDENTIALS="$(echo -n 'ns4fQc14Zg4hKFCNaSzArVuwszX95X:ZIjFyTsNgQNyxI' | base64)"
```

## Options / Props

### App details

| Field | Description | Required? |
|---|---|---|
| App Name | Name of the app. You can't change the name once the app is created. Used in Apigee API calls. | Required |
| Display Name | Display name for the app in the Apigee UI and the developer portal. | Optional |
| Developer | Developer name from the drop-down. For performance reasons not all developers are displayed; type the name or email in the search box to refine. | Required |
| Callback URL | Typically the URL of an app designated to receive an authorization code on behalf of the client app. Not required for all API products. | Optional |
| Notes | Descriptive notes for the app. | Optional |

### Credentials

| Field | Description |
|---|---|
| Expiry | Select an expiration duration or date, or set the API key to never expire. |
| Products | Associate one or more API products with the API key (click **Add products**, select, **OK**, **Add**). At least one API product must be selected. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- An API product that requires manual approval shows `Pending approval status`; otherwise it shows `Approved`. You can change the approval status with **Approve** or **Revoke**.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/registering-client-apps (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/access-tokens (the source page has no code). The values shown are the source's example values, not real credentials; keep real client secrets out of shell history and source control.
- The app details also include an App ID which is only viewable and editable from the API, not the UI (REST resource `organizations.developers.apps`: https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.developers.apps#DeveloperApp).
- The source also shows the Console steps in more detail; more on app registration: https://docs.cloud.google.com/apigee/docs/api-platform/publish/creating-apps-surface-your-api and https://docs.cloud.google.com/apigee/docs/api-platform/publish/what-api-product.

## Related

- [api-keys.md](./api-keys.md)
- [oauth-introduction.md](./oauth-introduction.md)
- [access-tokens.md](./access-tokens.md)
