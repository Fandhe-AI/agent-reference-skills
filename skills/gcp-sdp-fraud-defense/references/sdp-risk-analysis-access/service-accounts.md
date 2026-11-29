---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/access-control/service-accounts
---

# Service Agents for Sensitive Data Protection

Sensitive Data Protection uses the credentials of the Cloud Data Loss Prevention Service Agent to authenticate to other APIs and access resources in your project. A service agent is a Google-managed service account that acts as an identity for a Google Cloud service.

## Signature / Usage

### Service agent email

```text
service-PROJECT_NUMBER@dlp-api.iam.gserviceaccount.com
```

### Create the service agent in advance

The service agent is created when first needed. You can create it in advance by calling `InspectContent`. Replace `PROJECT_ID` with the project ID.

```bash
curl --request POST \
  "https://dlp.googleapis.com/v2/projects/PROJECT_ID/locations/us-central1/content:inspect" \
  --header "X-Goog-User-Project: PROJECT_ID" \
  --header "Authorization: Bearer $(gcloud auth print-access-token)" \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/json' \
  --data '{"item":{"value":"google@google.com"}}' \
  --compressed
```

## Notes

- The service agent is automatically granted common permissions on the project needed for inspecting resources and is listed in the IAM section of the Google Cloud console. It exists for the life of the project and is deleted only when the project is deleted. Sensitive Data Protection relies on it, so do not remove it.
- If you scan critical resources, such as those protected by additional custom IAM roles, assign those roles to the Cloud Data Loss Prevention Service Agent (for example, grant the appropriate role to inspect files restricted to a subset of individuals).
- Warning from the source: if you remove the service agent or revoke its roles, all jobs, job triggers and discovery operations that use it fail.
- Created service agents appear after you enable and use the API; Google often grants a predefined role with minimum permissions. The full list: https://docs.cloud.google.com/iam/docs/service-agents
- The service agent container and service agent for discovery are described at https://docs.cloud.google.com/sensitive-data-protection/docs/data-profiles#service-agent-container . Service accounts and ADC in general are in the `gcp-foundation` skill.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/access-control/service-accounts (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [access-control-iam.md](./access-control-iam.md)
