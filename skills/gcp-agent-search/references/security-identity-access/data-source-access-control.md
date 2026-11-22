---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/data-source-access-control
---

# Data source access control for Agent Search apps

Preview. Data source access control limits the documents users can see in a search app's results: Google uses your identity provider to identify the end user and decide whether they may access each returned document. It is available for Cloud Storage, BigQuery, Google Drive and all third-party data sources, and turning it on is a one-time procedure. The data store must be created with access control enabled (`aclEnabled`) and the documents must carry `acl_info` metadata.

## Signature / Usage

Prerequisite for both the Cloud Storage and the BigQuery sections below: turn on access control when you create the data store, with `"aclEnabled": true` (a JSON boolean) in the JSON payload of the API request, or by selecting **This data store contains access control information** in the console; it can't be changed afterwards (see "Access-controlled setting" under Limitations).

### ACL metadata for Cloud Storage (unstructured data)

```json
{
   "id": "<your-id>",
   "jsonData": "<JSON string>",
   "content": {
     "mimeType": "<application/pdf or text/html>",
     "uri": "gs://<your-gcs-bucket>/directory/filename.pdf"
   },
   "acl_info": {
     "readers": [
       {
         "principals": [
           { "group_id": "group_1" },
           { "user_id": "user_1" }
         ]
       }
     ]
   }
 }
```

For structured data the same `acl_info` object is used without `content`. On import set `GcsSource.dataSchema` (v1alpha reference) to `document` and upload the metadata from the same bucket as the data.

### Predefined BigQuery schema (structured data)

With access control turned on at data store creation (see the prerequisite above), use exactly this schema (no custom schema) and include the ACL metadata as a column in the table. On import through the API set `BigQuerySource.dataSchema` to `document`. In the console, choose BigQuery as the data source and select the table that holds the ACL metadata column ("Include your ACL metadata as a column in your BigQuery table."), and for the kind of data choose **BigQuery table with metadata**, the BigQuery option that the official BigQuery connector page names (see `references/gemini-enterprise-connectors-data-stores/connect-bigquery.md` in this skill; this source's own wording is quoted in Notes).

```json
[
  {
    "name": "id",
    "mode": "REQUIRED",
    "type": "STRING",
    "fields": []
  },
  {
    "name": "jsonData",
    "mode": "NULLABLE",
    "type": "STRING",
    "fields": []
  },
  {
    "name": "acl_info",
    "type": "RECORD",
    "mode": "NULLABLE",
    "fields": [
      {
        "name": "readers",
        "type": "RECORD",
        "mode": "REPEATED",
        "fields": [
          {
            "name": "principals",
            "type": "RECORD",
            "mode": "REPEATED",
            "fields": [
              {
                "name": "user_id",
                "type": "STRING",
                "mode": "NULLABLE"
              },
              {
                "name": "group_id",
                "type": "STRING",
                "mode": "NULLABLE"
              }
            ]
          }
        ]
      }
    ]
  }
]
```

### Workforce pool attribute mappings (third-party identity providers)

For third-party connectors, the source says "the `google.subject` attribute must map to the email address field in the external identity provider" (see Notes). Not in the official docs: the Microsoft Entra ID SAML example (`.../claims/name`) and the Okta SAML example (`assertion.subject`) fit only where those values are the user's email address. The examples come from different source pages and give different `google.subject` values for the same provider (a different claim, with or without `.lowerAscii()`, and configure-identity-provider.md shows other forms), so pick one mapping per workforce pool and use exactly the same value form, including letter case, in document ACLs and IAM bindings; in an existing pool, keep the current subject mapping, because a different value, even a letter-case change, is a different principal and existing IAM grants and licenses don't carry over (see the `google.subject` note in [configure-identity-provider.md](./configure-identity-provider.md)).

Not in the official docs: the following applies to every example below that maps an email address, the SAML `name` claim or the SAML `subject` to `google.subject`. Mapping such a value to `google.subject` is safe only if the trusted tenant issues each value to exactly one person, under its administrators' control, and users can't change it; otherwise a user who is issued a value that appears in someone else's IAM bindings or document ACLs inherits that access. Never reassign an email address to a different person; if an address must be reused, first revoke the old principal's IAM bindings and document ACL access. Before you use a mapping, check in your identity provider that the asserted value is assigned by administrators, can't be edited by users, and is unique even after lowercasing. Before you add another provider to a pool, confirm that the normalized `google.subject` values are unique across all providers in the pool, so that each value maps to one person pool-wide, because the single-user principal `principal://iam.googleapis.com/locations/global/workforcePools/POOL_ID/subject/USER_EMAIL` names the pool but not the provider; if that can't be guaranteed, put the provider in a separate pool. Group IDs mapped to `google.groups` must be admin-managed, immutable identifiers that are never reused, within one identity provider and across all providers in the pool: before a group ID is reused or a provider is added, remove the old document ACL entries (`group_id`) and IAM bindings for it, and if that can't be guaranteed, use a separate pool.

Not in the official docs: these mapping examples differ from the ones in [configure-identity-provider.md](./configure-identity-provider.md) (lowercasing with `.lowerAscii()`, and the SAML `name` claim instead of `emailaddress`); for a new pool, use one mapping consistently, and for an existing pool, keep the mapping already in use and check the actual `google.subject` values (for example in the detailed audit log described there) before you use them in IAM bindings or document ACLs.

Microsoft Entra ID with OIDC:

```text
google.subject=assertion.email
google.groups=assertion.groups
```

Microsoft Entra ID with SAML:

```text
google.subject=assertion.attributes['http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name'][0]
google.groups=assertion.attributes['http://schemas.microsoft.com/ws/2008/06/identity/claims/groups']
```

Okta with OIDC:

```text
google.subject=assertion.email
google.groups=assertion.groups
```

Okta with SAML:

```text
google.subject=assertion.subject
google.groups=assertion.attributes['groups']
```

## Options / Props

### Limitations

| Limit | Value |
|---|---|
| Readers per document | 3000; each principal (group or individual user) counts as a reader |
| Identity providers | One per Agent Search-supported location |
| Access-controlled setting | Chosen at data store creation; can't be turned on or off for an existing data store |
| Console | **Data** > **Documents** tab shows no data for access-controlled data sources |
| Preview of results | Sign in to the Workforce Identity Federation console (**Preview with federated identity**) |

### Permissions for a custom IAM role for searching users

| Permission |
|---|
| `discoveryengine.answers.get` |
| `discoveryengine.servingConfigs.answer` |
| `discoveryengine.servingConfigs.search` |
| `discoveryengine.sessions.get` |
| `discoveryengine.widgetConfigs.get` |

## Notes

- Supported authentication frameworks: Google Identity (case 1: all user identities and user groups are present and managed through Google Cloud; case 2: a third-party identity provider whose identities are synced with Google Identity, and end users authenticate with Google Identity; case 3: synced identities, but authentication still uses the third-party provider through SSO configured with Google Identity), or third-party identity provider federation (for example Microsoft Entra ID, Okta, or Ping without syncing identities into Google Cloud Identity), which requires setting up Workforce Identity Federation before you can turn on data source access control. If you use third-party connectors, the `google.subject` attribute must map to the email address field in the external identity provider.
- Connect the identity provider in the console under **AI Applications** > **Settings** > **Authentication** (edit the location, select the provider and, for third-party, the workforce pool). Google Drive and third-party data sources need no extra configuration at app creation.
- Caution from the source: Google previously recommended the Discovery Engine Viewer role; it can grant broader permissions than users need. It is suitable for initial testing; for production Google recommends the custom IAM role above, granted to a user group (a Google group for Google Identity, or a single group of the workforce pool for a third-party provider).
- Search widget on an access-controlled app: the source says to grant the Discovery Engine Viewer role to users who make search API calls, and to pass an authorization token to the widget (OAuth 2.0 access tokens for Google Identity; short-lived tokens for Workforce Identity Federation). Not in the official docs: following the caution above, use the Viewer role only for initial testing, and in production grant the custom IAM role with the permissions listed under Options / Props (it includes `discoveryengine.widgetConfigs.get`) instead.
- Left out: the unstructured BigQuery schema block in the source lacks a comma between the `content` and `acl_info` entries (invalid JSON), so it is omitted here; it is the structured schema above plus a `content` record (`mimeType`, `uri`).
- The source also shows Console steps and the structured Cloud Storage and unstructured BigQuery blocks.
- Corrected from the official docs: the source says to include the flag `"aclEnabled": "true"` (a string) in the JSON payload; `DataStore.aclEnabled` is `"type": "boolean"` in the `discoveryengine` `v1alpha` Discovery document, so the page writes `"aclEnabled": true`.
- Source inconsistency: for structured data from BigQuery, the source says to select **JSONL for structured data with metadata** when specifying the kind of data in the console, while the official Gemini Enterprise BigQuery connector page lists the BigQuery options as "**BigQuery table with your own schema** or **BigQuery table with metadata**" ("If using metadata, you must define a Google-specified schema during import."); the source does not show a BigQuery console step with its option name, so check which option the console offers for a BigQuery table with ACL metadata.
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-bigquery (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (revision 20261106; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/data-source-access-control (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [cmek.md](./cmek.md)
- [identity.md](./identity.md)
