---
source: https://docs.cloud.google.com/access-context-manager/docs/extended-session-length-for-workforce-identity-federation
---

# Extended session length for Workforce Identity Federation

Workforce Identity Federation sessions last at most 12 hours by default. With extended session length, an Access Context Manager Google Cloud access binding raises this to up to 90 days, for OAuth apps owned by a Google Cloud project (GA November 17, 2026) or for supported Google Cloud applications (GA December 14, 2026). User attributes and group memberships are synced from the external IdP in the background.

## Signature / Usage

### Enable the APIs

```bash
gcloud services enable \
    accesscontextmanager.googleapis.com \
    iam.googleapis.com
```

### Configure the OIDC workforce pool provider

Background attribute refresh uses either refresh tokens (`offline_access`) or SCIM provisioning. For refresh tokens with the authorization code flow, first configure the OIDC application in your external IdP and enable Offline Access so that a refresh token is returned; then add `offline_access` to the provider. Include the provider's existing additional scopes so they are not overwritten (omit `EXISTING_ADDITIONAL_SCOPES` if there are none), and configure offline access on **every** workforce pool in the organization; users of pools without it may be logged out before the configured session length.

```bash
gcloud iam workforce-pools providers update-oidc PROVIDER_ID \
    --workforce-pool=WORKFORCE_POOL_NAME \
    --location=global \
    --web-sso-additional-scopes="offline_access[,EXISTING_ADDITIONAL_SCOPES]"
```

Optional: with token-based attribute refresh, set the sync interval (default 30 minutes, `1800s`; allowed `1800s` to `43200s`). `--clear-attribute-sync-interval` restores the default.

```bash
gcloud iam workforce-pools providers update-oidc PROVIDER_ID \
    --workforce-pool=WORKFORCE_POOL_NAME \
    --location=global \
    --attribute-sync-interval=ATTRIBUTE_SYNC_INTERVAL
```

SAML providers, and OIDC providers with the implicit flow, need SCIM provisioning for users and groups, which is also an alternative to `offline_access` for the authorization code flow. Set `--scim-usage=enabled-for-users-groups` on the provider only after all users and groups are synced to Google Cloud; `enabled-for-groups` is not supported.

### Create the binding for a project's OAuth apps

`esl-binding.yaml`:

```yaml
scopedAccessSettings:
- scope:
    clientScope:
      restrictedProject:
        name: projects/PROJECT_NUMBER
  activeSettings:
    sessionSettings:
      sessionLength: 7776000s
      sessionLengthEnabled: true
      sessionReauthMethod: LOGIN
```

```bash
gcloud access-context-manager cloud-bindings create \
    --organization=ORG_ID \
    --federated-principal="principalSet://cloudresourcemanager.googleapis.com/organizations/ORG_ID/type/WorkforcePool" \
    --binding-file="esl-binding.yaml"
```

### Create the binding for Google Cloud applications

`esl-app-binding.yaml`:

```yaml
scopedAccessSettings:
- scope:
    clientScope:
      restrictedClientApplication:
        name: "Gemini Enterprise mobile Android"
  activeSettings:
    sessionSettings:
      sessionLength: 7776000s
      sessionLengthEnabled: true
      sessionReauthMethod: LOGIN
- scope:
    clientScope:
      restrictedClientApplication:
        name: "Gemini Enterprise mobile IOS"
  activeSettings:
    sessionSettings:
      sessionLength: 7776000s
      sessionLengthEnabled: true
      sessionReauthMethod: LOGIN
```

```bash
gcloud access-context-manager cloud-bindings create \
    --organization=ORG_ID \
    --federated-principal="principalSet://cloudresourcemanager.googleapis.com/organizations/ORG_ID/type/WorkforcePool" \
    --binding-file="esl-app-binding.yaml"
```

Only one such binding can exist per organization. If one already exists, update it instead of creating another, and pass `--append` to add scopes without replacing the existing ones (see Update).

### List and describe

`BINDING_NAME` in this and the following commands is the full resource name, for example `organizations/123456789012/gcpUserAccessBindings/b1234567890`.

```bash
gcloud access-context-manager cloud-bindings list \
    --organization=ORG_ID \
    --filter="principal:federatedPrincipal"
```

```bash
gcloud access-context-manager cloud-bindings describe \
    --binding=BINDING_NAME
```

### Update

Without `--append`, the file's scopes **replace** the binding's existing scopes. `updated-esl-binding.yaml`:

```yaml
scopedAccessSettings:
- scope:
    clientScope:
      restrictedProject:
        name: projects/PROJECT_NUMBER
  activeSettings:
    sessionSettings:
      sessionLength: 2592000s
      sessionLengthEnabled: true
      sessionReauthMethod: LOGIN
```

Replace the scoped access settings:

```bash
gcloud access-context-manager cloud-bindings update \
    --binding=BINDING_NAME \
    --binding-file="updated-esl-binding.yaml"
```

Append to the existing settings:

```bash
gcloud access-context-manager cloud-bindings update \
    --binding=BINDING_NAME \
    --binding-file="updated-esl-binding.yaml" \
    --append
```

### Delete

Deleting the binding disables extended session length for **all** workforce pools in the organization.

```bash
gcloud access-context-manager cloud-bindings delete \
    --binding=BINDING_NAME
```

## Options / Props

### Required roles

| Task | Role |
|---|---|
| Configure workforce identity pool providers | Workforce Pool Admin (`roles/iam.workforcePoolAdmin`) on the pool or organization |
| Manage cloud access bindings | Cloud Access Binding Admin (`roles/accesscontextmanager.gcpAccessAdmin`) on the organization |

### Binding constraints

| Item | Rule |
|---|---|
| Principal | `principalSet://cloudresourcemanager.googleapis.com/organizations/ORG_ID/type/WorkforcePool` (all workforce pools in the organization) |
| Scopes | `restrictedProject` (`projects/PROJECT_NUMBER`) or `restrictedClientApplication` (the application `name`) under `clientScope` in `scopedAccessSettings`; `clientId` is rejected |
| Application names (case-sensitive) | `Gemini Enterprise mobile Android`, `Gemini Enterprise mobile IOS`, `Gemini Enterprise Desktop` |
| Session length | 1 hour (`3600s`) to 90 days (`7776000s`); `sessionLengthEnabled` must be `true` |
| `sessionReauthMethod` | Unset or `LOGIN` |
| `useOidcMaxAge` / `maxInactivity` | Unset or `false` / unset (no idle timeout) |
| Not supported | Access levels (including dry run) and top-level `sessionSettings` on the binding |

## Notes

- Application-scoped policies do not apply to web applications such as the Gemini Enterprise web app or the Google Cloud console; those keep the workforce pool's `sessionDuration` (up to 12 hours, no background attribute refresh).
- If attributes cannot be refreshed from the IdP within 24 hours, the session is terminated. To sign a user out immediately, revoke the user's sessions.
- The guide also shows the equivalent REST calls (`gcpUserAccessBindings`, `updateMask=scopedAccessSettings`, `append=true`).
- Source inconsistency: the list filter is `principal:federatedPrincipal` in the `gcloud` command and `principal:federated_principal` in the REST URL.
- The generated schema page `rest-schemas/accesscontextmanager/accesscontextmanager.md` (Discovery document) still says that these bindings support only the `restricted_project` client scope; the guide also documents `restricted_client_application` (`restrictedProject` and `restrictedClientApplication` in the YAML and JSON).
- The guide's "at most one access binding per organization" in its listing section refers to the workforce pool binding; group and service account bindings are separate (see [manage-access-bindings.md](./manage-access-bindings.md)).
- Source: https://docs.cloud.google.com/access-context-manager/docs/extended-session-length-for-workforce-identity-federation (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/access-context-manager/docs/release-notes (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [manage-access-bindings.md](./manage-access-bindings.md)
- [overview.md](./overview.md)
