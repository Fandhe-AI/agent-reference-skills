---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-templates
---

# Sensitive Data Protection Templates

Templates create and persist configuration information for Sensitive Data Protection, decoupling what you inspect for and how you de-identify it from the implementation of your requests. There are two types: inspection templates (`InspectTemplate`) and de-identification templates (`DeidentifyTemplate`).

## Signature / Usage

An inspection request has two basic pieces of information: the data to scan (`"inspectJob"` in the source's conceptual summaries) and what to scan for (`"inspectConfig"`). A template holds the `"inspectConfig"` part, so adding a new infoType (for example email addresses) means editing one template instead of every job.

Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/inspect-sensitive-text-api (an `inspectConfig` that a template can replace):

```json
{
  "item": {
    "value": "My phone number is (800) 555-0123."
  },
  "inspectConfig": {
    "infoTypes": [
      {
        "name": "PHONE_NUMBER"
      },
      {
        "name": "US_TOLLFREE_PHONE_NUMBER"
      }
    ],
    "minLikelihood": "POSSIBLE",
    "limits": {
      "maxFindingsPerItem": 0
    },
    "includeQuote": true
  }
}
```

## Options / Props

### Template methods

| Operation | `organizations.deidentifyTemplates` | `organizations.inspectTemplates` | `projects.deidentifyTemplates` | `projects.inspectTemplates` |
|-----------|-----|-----|-----|-----|
| Create a new template | `create` | `create` | `create` | `create` |
| Update an existing template | [`patch`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/organizations.deidentifyTemplates/patch) | [`patch`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/organizations.inspectTemplates/patch) | [`patch`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.deidentifyTemplates/patch) | [`patch`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.inspectTemplates/patch) |
| Delete an existing template | [`delete`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/organizations.deidentifyTemplates/delete) | [`delete`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/organizations.inspectTemplates/delete) | [`delete`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.deidentifyTemplates/delete) | [`delete`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.inspectTemplates/delete) |
| Retrieve an existing template, including its configuration and status | [`get`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/organizations.deidentifyTemplates/get) | [`get`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/organizations.inspectTemplates/get) | [`get`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.deidentifyTemplates/get) | [`get`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.inspectTemplates/get) |
| List all existing job templates | [`list`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/organizations.deidentifyTemplates/list) | [`list`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/organizations.inspectTemplates/list) | [`list`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.deidentifyTemplates/list) | [`list`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.inspectTemplates/list) |

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- The source's methods table has a malformed header row (`organization.` / `project.` spanning two columns each); the column headers above are taken from the method URLs in each column.
- Template types: *Inspection templates* save configuration information for inspection scan jobs, including what predefined or custom detectors to use; *De-identification templates* save configuration information for de-identification jobs, including both infoType and structured dataset transformations.
- Template configuration fields: the template's name and display name, and a description; the `InspectConfig` or `DeidentifyConfig` object (the configuration information for the inspection or de-identification job); read-only timestamps for creation time (`"createTime"`) and a last updated time (`"updateTime"`).
- Use case, standardize governance across multiple projects: standardize inspection rules (such as organizational infoType detector sets) at the organization or folder level to enforce consistent data security across multiple teams.
- Use case, decouple security configuration from application code: allow security and compliance administrators to modify infoTypes or transformation rules without requiring developers to update API calls or redeploy applications.
- Use case, enforce separation of duties and access control: use IAM permissions to restrict who can edit sensitive transformation configurations (such as cryptographic keys used in de-identification) while granting broader teams permission to run jobs that reference the template.
- Use case, apply uniform protection across batch and streaming workloads: apply the same de-identification or inspection policies across both real-time content API calls and scheduled storage repository scans (such as BigQuery and Cloud Storage).
- Use case, streamline compliance updates: add newly mandated sensitive data types (such as a new national ID detector) to a single template so that all future inspection and profiling jobs automatically inherit the change.
- Templates are available for both inspection and de-identification configuration and can be used in both content API calls (text and images) and Sensitive Data Protection jobs (storage repositories).
- Management of templates can be restricted with IAM; see Sensitive Data Protection IAM roles (https://docs.cloud.google.com/sensitive-data-protection/docs/iam-roles) and IAM permissions (https://docs.cloud.google.com/sensitive-data-protection/docs/iam-permissions).
- Source REST objects: https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/organizations.inspectTemplates and https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/organizations.deidentifyTemplates.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-templates (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/inspect-sensitive-text-api

## Related

- [create-inspection-template.md](./create-inspection-template.md)
- [inspect-sensitive-text-api.md](./inspect-sensitive-text-api.md)
