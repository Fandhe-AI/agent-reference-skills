---
source: https://docs.cloud.google.com/gemini/enterprise/docs/configure-identity-provider
---

# Configure an identity provider for Gemini Enterprise

To enforce data source access control in Gemini Enterprise (formerly Agentspace) you configure an identity provider: Google Identity (recommended) or a third-party provider through Workforce Identity Federation. Google uses it to identify the end user and decide which returned documents they may see. Users need `roles/discoveryengine.agentspaceUser` to access, manage and share apps.

## Signature / Usage

### Attribute mappings for Workforce Identity Federation

With third-party connectors, `google.subject` has to be the user's email: "the `google.subject` attribute must map to the email address field in the external identity provider" (Agent Search data source access control page, see [data-source-access-control.md](./data-source-access-control.md)), and this page's source says "We recommend mapping `google.subject` to the user's email address in lowercase, as license assignment is case sensitive." Not in the official docs: the examples below give different `google.subject` values (an email, a SAML attribute, the SAML subject) for the same provider; the Okta SAML mapping `assertion.subject.lowerAscii()` fits only where the SAML subject is the user's email. Pick one mapping per workforce pool, and in an existing pool keep the current subject mapping: changing `google.subject` after go-live, even its letter case, makes users new principals, and existing IAM grants and licenses don't carry over (see the `google.subject` note under Notes).

Not in the official docs: the following applies to every example below that maps an email address, the SAML `name` claim or the SAML `subject` to `google.subject`. Mapping such a value to `google.subject` is safe only if the trusted tenant issues each value to exactly one person, under its administrators' control, and users can't change it; otherwise a user who is issued a value that appears in someone else's IAM bindings or document ACLs inherits that access. Never reassign an email address to a different person; if an address must be reused, first revoke the old principal's IAM bindings and document ACL access. Before you use a mapping, check in your identity provider that the asserted value is assigned by administrators, can't be edited by users, and is unique even after lowercasing. Before you add another provider to a pool, confirm that the normalized `google.subject` values are unique across all providers in the pool, so that each value maps to one person pool-wide, because the single-user principal `principal://iam.googleapis.com/locations/global/workforcePools/POOL_ID/subject/USER_EMAIL` names the pool but not the provider; if that can't be guaranteed, put the provider in a separate pool. Group IDs mapped to `google.groups` must be admin-managed, immutable identifiers that are never reused, within one identity provider and across all providers in the pool: before a group ID is reused or a provider is added, remove the old document ACL entries (`group_id`) and IAM bindings for it, and if that can't be guaranteed, use a separate pool.

Entra ID with OIDC (the source: "This example uses the email to uniquely identify users."):

```text
google.subject=assertion.email.lowerAscii()
google.groups=assertion.groups
google.display_name=assertion.given_name
```

Entra ID with SAML:

```text
google.subject=assertion.attributes['http://schemas.xmlsoap.org/ws/2005/05/identity/claims/emailaddress'][0].lowerAscii()
google.groups=assertion.attributes['http://schemas.microsoft.com/ws/2008/06/identity/claims/groups']
google.display_name=assertion.attributes['http://schemas.xmlsoap.org/ws/2005/05/identity/claims/givenname'][0]
```

Okta with OIDC:

```text
google.subject=assertion.email.lowerAscii()
google.groups=assertion.groups
```

Okta with SAML (the subject of the SAML assertion identifies users):

```text
google.subject=assertion.subject.lowerAscii()
google.groups=assertion.attributes['groups']
```

### Verify the setup in audit logs

After enabling Data Access audit logs (**Admin Read** for the Security Token Service API) and detailed audit logging on the workforce pool provider (`--detailed-audit-logging` of `gcloud iam workforce-pools providers update-oidc` or `update-saml`; the source's console steps select the pool on the **Workforce Identity Pools** page and turn on the **Enable detailed audit logging** toggle), sign in and find the `google.identity.sts.SecurityTokenService.WebSignIn` entry. Its `metadata.mapped_attributes` should match your mapping. These are two separate settings: the first turns on the Data Access audit logs of the Security Token Service API, where the entries are logged, and the second, on the provider, adds debug information to them (the `iam` `v1` Discovery document, `WorkforcePoolProvider.detailedAuditLogging`: "If true, populates additional debug information in Cloud Audit Logs for this provider. Logged attribute mappings and values can be found in `sts.googleapis.com` data access logs."). The source also says "The Workforce Identity Federation extended groups feature for Microsoft Entra ID doesn't produce detailed audit logging information." If you turned on detailed audit logging only to check the mapping, turn it off afterwards (the provider update help: "Specify --no-detailed-audit-logging to disable it.").

Adapted (not in the official docs): commas are added after the `attributes.as_user_identifier_1` and `google.subject` members, which the source writes without them, so that the members are separated as in JSON.

```text
    "metadata": {
      "mapped_attributes": {
        "attributes.as_user_identifier_1": "alex@admin.altostrat.com",
        "google.subject": "alex@altostrat.com",
        "google.groups": "[123abc-456d, efg-h789-ijk]"
      }
    },
```

## Options / Props

### Identity provider type

| Type | When to use |
|---|---|
| Google Identity | Recommended. Supports all first-party Google data sources (ingestion or federation; required for Google Workspace data sources), all third-party data sources that use data federation (OAuth), and all third-party data sources that use data ingestion except Microsoft 365 (SharePoint, OneDrive, Outlook), which need Microsoft Entra ID and Workforce Identity Federation. A third-party provider used with Google Identity must support OIDC or SAML 2.0. |
| Third-party identity provider | Only third-party data sources and an existing OIDC / SAML 2.0 provider (Microsoft Entra ID, Okta, AD FS): either Google Identity or Workforce Identity Federation. Google recommends Google Identity for new setups; existing Workforce Identity Federation customers can stay. |

### Principal formats for `roles/discoveryengine.agentspaceUser` (third-party provider)

| Scope | Principal |
|---|---|
| All users in the pool (bulk access) | `principalSet://iam.googleapis.com/locations/global/workforcePools/POOL_ID/*` |
| Specific group | `principalSet://iam.googleapis.com/locations/global/workforcePools/POOL_ID/group/GROUP_ID` |
| Single user | `principal://iam.googleapis.com/locations/global/workforcePools/POOL_ID/subject/USER_EMAIL` (`USER_EMAIL` is the source's placeholder for the user's `google.subject` value; see Notes) |
| Custom attribute match | `principalSet://iam.googleapis.com/locations/global/workforcePools/POOL_ID/attribute.ATTRIBUTE_NAME/VALUE` |

### Identity setting changes and data stores

| Change type | Requires data store recreation |
|---|---|
| Switching between Google Identity and a third-Party identity provider | Yes |
| Completely changing to a new Workforce Identity Federation pool | Yes |
| Editing attribute mapping within the current identity provider | No |
| Switching to a new provider within the same Workforce Identity Federation pool. For example, using Entra instead of Okta. | No (not in the official docs: the single-user principal `principal://.../workforcePools/POOL_ID/subject/...` names no provider, so before adding or switching a provider in a pool, confirm that the normalized `google.subject` is unique across the pool and that providers issuing the same value mean the same person, and, because the group principal `principalSet://.../workforcePools/POOL_ID/group/GROUP_ID` names no provider either, that the `google.groups` values used in IAM bindings mean the same group across providers, and, because the custom attribute principal `principalSet://.../workforcePools/POOL_ID/attribute.ATTRIBUTE_NAME/VALUE` names no provider either, that the new provider can't assign any attribute value that existing IAM bindings grant on; if you can't confirm that, use a separate pool) |

### Limitations (data stores created through connectors)

| Limit | Detail |
|---|---|
| Readers per document | 3000; each principal (group or user) counts as a reader |
| Identity provider type | One per location (`global`, `us`, or `eu`); the workforce pool itself is created in `global` (`locations/global/workforcePools/WORKFORCE_POOL_ID`) |
| Changed identity provider type or workforce pool | Existing data stores don't update automatically; delete and recreate them, only for the changes marked **Yes** in the table above (editing attribute mapping or switching providers within the same pool needs no recreation). Not in the official docs: before deleting, record each data store's ingestion source, ACLs and app connections, confirm for each connected app how it gets the recreated data store back or that the app can be recreated (an app connected to a single data store can't replace its data store through `engines.patch`, see `references/gemini-enterprise-overview-apps/apps-data-stores.md` of this skill), and don't delete if neither is confirmed; plan how the old principals map to the new ones; after recreating, check that a representative user can search with the intended access. |
| Access-controlled setting | Chosen at data store creation; can't be changed on an existing data store |
| Preview | Sign in to the federated console or use the web app |

## Notes

- Granting access: with Google Identity, Google recommends creating a Google group that includes all employees who use the app (a Google Workspace administrator can add all users in the organization to a group) and granting the Gemini Enterprise User (`roles/discoveryengine.agentspaceUser`) role to users; granted on the project, it applies to every app in that project (the IAM policy for apps page: "If a user is granted the Gemini Enterprise User (`roles/discoveryengine.agentspaceUser`) role at the project level, they can access all apps in that project, regardless of any app-level permissions."), so to limit access to specific apps, grant `roles/discoveryengine.agentspaceRestrictedUser` on the project and `roles/discoveryengine.agentspaceUser` on each app, as in references/gemini-enterprise-agents-admin/iam-policy-for-apps.md. With a third-party identity provider, grant the same role to workforce pool users using one of the principal formats in the table above; Google recommends configuring group claims for third-party identities.
- Changing identity providers loses users' existing chat history: it is tied to the user ID from the original provider and can't be retrieved.
- Workforce identity pools are configured at the organization level and only support `global`; always create the pool or provider with `--location=global` even when the app lives in `eu` or `us`. A regional location fails with `INVALID_ARGUMENT: The location must be global.` Gemini Enterprise authentication is still configured per location (`global`, `us`, `eu`) under **Settings** > **Authentication**. With several Entra ID app registrations, add them as multiple providers within the same pool.
- Attribute mapping: for a new pool, map `google.subject` to the user's lowercase email (the source recommends it because license assignment is case sensitive); on a pool in use, changing the mapping, including adding lowercasing, gives users new principals, so follow the steps for a changed `google.subject` value below instead; never map it to the Entra ID object ID (GUID), which causes `403` sign-in errors and duplicate license consumption. Entra ID omits group IDs when a user belongs to more than 150 groups (SAML) or 200 groups (OIDC); restrict group claims to **Groups assigned to the application** or apply a group filter to avoid `403 Permission Denied`. For more than one identifier use `attribute.as_user_identifier_number` with a number between 1 and 50 (for example `attribute.as_user_identifier_1=assertion.preferred_username`). SCIM (Entra ID, Okta) is needed to fetch many groups and for autocomplete when sharing agents and notebooks.
- Workforce pool admin roles are powerful; see the security overview page. With Google Workspace connectors (People from Google Workspace, Google Groups) source ACLs are respected and permissions are managed in Google Workspace, not in the connector settings; there is no privilege escalation.
- A changed `google.subject` value (including a letter-case change) makes Gemini Enterprise treat the user as new: chat history, notebooks and agents of the old principal are not accessible or migrated, and licenses and IAM roles don't carry over. Before changing a UPN or email, ask the user to share private agents or notebooks, assign a license and roles to the new principal, and transfer ownership of shared agents. Not in the official docs: when the email is the subject, before the old address can be reused by another user in the pool, remove or update every IAM binding and document ACL that references the old principal (`principal://iam.googleapis.com/locations/global/workforcePools/POOL_ID/subject/` followed by the old value), and confirm that the old principal no longer has access; otherwise a new user who gets the old address inherits that access.
- Authentication `401` troubleshooting: clear browser state, check the signed-in account against the attribute mapping, synchronize the device clock, make sure proxies and TLS-inspecting gateways don't alter the `Authorization` header, check identity provider Conditional Access policies, and check Context-Aware Access (requests originate from Google's servers, so add an access level that allows the OAuth 2.0 client ID used by Gemini Enterprise combined with the IP-based level as OR). HAR files can contain cookies and tokens.
- The source also shows Console steps.
- Not in the official docs: in the single-user principal, `USER_EMAIL` must be the value that the provider's attribute mapping assigns to `google.subject` (the source: "the principal identifier includes the value that your attribute mapping assigns to `google.subject`"); it is the user's email only if the mapping uses the email, which the source recommends, while for example the Okta SAML mapping above uses `assertion.subject.lowerAscii()`.
- Corrected from the official docs: for the Okta SAML mapping the source says "This example uses the subject assertion of the JWT to uniquely identify" users; the mapping reads `assertion.subject` from a SAML assertion, so the page says "the subject of the SAML assertion".
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/data-source-access-control (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source says "Enable detailed logging in your workforce pool.", while in the gcloud CLI 593.0.0 help detailed audit logging is a provider setting: `--detailed-audit-logging` of `gcloud iam workforce-pools providers create-oidc`, `update-oidc`, `create-saml` and `update-saml` "Enables detailed audit logging for this provider, which populates additional debug information in STS Cloud Audit Logs. Specify --no-detailed-audit-logging to disable it."; `gcloud iam workforce-pools create` and `update` have no such flag (`gcloud iam workforce-pools update POOL_ID --location=global --detailed-audit-logging` fails to parse with that gcloud CLI), and the `iam` `v1` Discovery document defines the field on `WorkforcePoolProvider`, not on `WorkforcePool`. The body keeps the source's console steps, which start from the pool.
- Adapted from the official docs: the source's `mapped_attributes` log example has no comma between its members (`"attributes.as_user_identifier_1": "alex@admin.altostrat.com"`, `"google.subject": "alex@altostrat.com"`, `"google.groups": ...`); the example adds the two missing commas.
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/configure-identity-provider (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/iam-policy-for-apps (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://iam.googleapis.com/$discovery/rest?version=v1 (revision 20261023; retrieved 2026-11-14)

## Related

- [identity.md](./identity.md)
- [security-overview.md](./security-overview.md)
