---
source: https://docs.cloud.google.com/apigee/docs/api-platform/integration/using-application-integration
---

# Using Application Integration with Apigee

For existing Apigee customers who want to use Application Integration in the same Google Cloud project: Apigee subscription users who had enabled the Apigee Integrations add-on were redirected to Application Integration at no additional cost, and their existing integrations were synchronized automatically.

## Signature / Usage

### IAM permission format

Existing user accounts and principals were granted equivalent predefined Application Integration IAM permissions. Permissions use this format:

```text
integrations.integrationRESOURCE.ACTION
```

Example:

```text
integrations.integrationVersions.get
```

### Default service account

A new default service account with the Application Integration Service Agent role (`roles/integrations.serviceAgent`) is created in your project. It is used to run an integration, invoke a Cloud Function with the Cloud Function task, call an Integration Connector with the Connectors task, create service account tokens for Service account type authentication profiles, and encrypt and decrypt Cloud KMS keys for authentication profiles. Its email address has this format:

```text
service-PROJECT_NUMBER@gcp-sa-integrations.iam.gserviceaccount.com
```

Example:

```text
service-46733320069@gcp-sa-integrations.iam.gserviceaccount.com
```

## Options / Props

### What has changed

| Apigee resource/feature | Change |
|---|---|
| IAM permissions | Integrations use the predefined Application Integration IAM roles. |
| Service account | A new default service account is used for all integrations. |
| REST APIs | Use the Application Integration REST API. |
| Send Email task and Approval task | The sender email address changed for all outgoing emails. |

### REST resource

| | Apigee Integration (including Apigee proxy) | Application Integration |
|---|---|---|
| REST Resource | `projects/PROJECT_ID/locations/REGION/products/apigee/integration/INTEGRATION_NAME` | `projects/PROJECT_ID/locations/REGION/integration/INTEGRATION_NAME` |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/integration/using-application-integration (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Existing integrations configured in the `US multi-region(us)` location are not available in Application Integration. Existing resource paths continue to work in Application Integration.
- Custom IAM role limitation: Apigee proxies using a service account with custom IAM roles containing Apigee Integration permissions might fail; update custom IAM roles with the Application Integration IAM permissions.
- Apigee continues to use its existing default service account `service-PROJECT_NUMBER@gcp-sa-apigee.iam.gserviceaccount.com` for other Apigee resources and operations.
- The Send Email task and Approval task send from `noreply-application-integration@google.com`, and approval request emails link to Application Integration.
- The source also shows the Console redirect from the Apigee UI to the Application Integration page. `gcp-integration` covers Application Integration and Integration Connectors.

## Related

- [organization-structure.md](./organization-structure.md)
