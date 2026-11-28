---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/secrets-discovery
---

# Report Secrets in Environment Variables to Security Command Center

Sensitive Data Protection discovery can detect secrets (passwords, authentication tokens, Google Cloud credentials) in Cloud Run build and runtime environment variables and report them to Security Command Center (SCC) as `Secrets in environment variables` vulnerability findings. No data profiles are generated; findings are only available in SCC.

## Signature / Usage

### Example finding

Adapted (not in the official docs): removed the trailing comma after the last `finding` field (`resourceName`) so the JSON is valid.

```json
{
  "finding": {
    "canonicalName": "projects/PROJECT_NUMBER/sources/SOURCE_ID/findings/FINDING_ID",
    "category": "SECRETS_IN_ENVIRONMENT_VARIABLES",
    "compliances": [
      {
        "standard": "cis",
        "version": "1.3",
        "ids": [
          "1.18"
        ]
      }
    ],
    "createTime": "DATE_TIME",
    "description": "The affected resource is storing credentials or other secret information in its environment variables. This is a security vulnerability because environment variables are stored unencrypted, and accessible to all users who have access to the code.",
    "eventTime": "DATE_TIME",
    "findingClass": "VULNERABILITY",
    "findingProviderId": "organizations/ORGANIZATION_ID/firstPartyFindingProviders/dlp",
    "mute": "MUTE_STATUS",
    "name": "organizations/ORGANIZATION_ID/sources/SOURCE_ID/findings/FINDING_ID",
    "parent": "organizations/ORGANIZATION_ID/sources/SOURCE_ID",
    "parentDisplayName": "Sensitive Data Protection",
    "resourceName": "//cloudfunctions.googleapis.com/projects/PROJECT_ID/locations/REGION/functions/FUNCTION_ID"
  },
  "resource": {
    "name": "//cloudfunctions.googleapis.com/projects/PROJECT_ID/locations/REGION/functions/FUNCTION_ID",
    "display_name": "projects/PROJECT_ID/locations/REGION/functions/FUNCTION_ID",
    "type": "google.cloudfunctions.CloudFunction",
    "project_name": "//cloudresourcemanager.googleapis.com/projects/PROJECT_NUMBER",
    "project_display_name": "PROJECT_DISPLAY_NAME",
    "parent_name": "//cloudresourcemanager.googleapis.com/projects/PROJECT_NUMBER",
    "parent_display_name": "PARENT_DISPLAY_NAME"
  }
}
```

### List all `Secrets in environment variables` findings

```sql
state="ACTIVE"
AND NOT mute="MUTED"
AND category="SECRETS_IN_ENVIRONMENT_VARIABLES"
```

### List findings for a particular project

```sql
state="ACTIVE"
AND NOT mute="MUTED"
AND category="SECRETS_IN_ENVIRONMENT_VARIABLES"
AND resource.project_name="//cloudresourcemanager.googleapis.com/projects/PROJECT_NUMBER"
```

`PROJECT_NUMBER` is the numerical ID of the project.

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Discovery type: **Secrets/credentials vulnerabilities**. Supported resources: Cloud Run functions (including 1st gen Cloud Functions) and Cloud Run service revisions. Scope: organization or project; secrets discovery is only supported for projects that are part of an organization.
- At most one finding per resource: secrets in two environment variables of the same Cloud Run function give one finding.
- Latency: findings can start appearing in Security Command Center within a few minutes after you enable discovery; for larger organizations or specific configurations it can take up to 12 hours before initial findings appear. Later findings appear within a few minutes after each scan.
- Pricing: free of Sensitive Data Protection charges; Security Command Center charges may apply depending on the service tier. Sensitive Data Protection works with Security Command Center in all service tiers.
- The findings appear when you review Sensitive Data Protection findings or view or export a compliance report for the CIS 1.3 or CIS 2.0 standard (the example finding lists `cis` `1.3` id `1.18`).
- Organization-level setup: without Organization Administrator (`roles/resourcemanager.organizationAdmin`) or Security Admin (`roles/iam.securityAdmin`) you can still create a scan configuration, but someone with either role must grant discovery access to your service agent. If you don't have the permissions needed to create projects, the **Create a new project as a service agent container** option is disabled; select an existing project or ask for Project Creator (`roles/resourcemanager.projectCreator`).
- Storing secrets in environment variables isn't secure because they aren't encrypted and can be exposed in logs; the source recommends Secret Manager (Cloud Run and Cloud Run functions secrets configuration).
- Before you begin: SCC must be activated at the organization level (any tier) and **Sensitive Data Protection** enabled as an integrated service. If SCC is activated at project level only, findings won't appear.
- Data residency: the first scan configuration sets the region where all later configurations are stored (it can't be changed without deleting and recreating them). Cloud Run metadata is exported to that region, but the function or revision itself isn't.
- **Create scan in paused mode** is useful when the service agent still needs discovery access or when configurations should override each other.
- Adapted from the official docs: the example finding ends the `finding` object with `"resourceName": "//cloudfunctions.googleapis.com/projects/PROJECT_ID/locations/REGION/functions/FUNCTION_ID",` followed by `},`; the trailing comma was removed to make the JSON valid.
- The source also shows Console click-paths, which are omitted.
- Distance: SCC is covered by `gcp-security-compliance`; Secret Manager by `gcp-security`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/secrets-discovery (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [send-profiles-to-scc.md](./send-profiles-to-scc.md)
- [enable-discovery-actions.md](./enable-discovery-actions.md)
