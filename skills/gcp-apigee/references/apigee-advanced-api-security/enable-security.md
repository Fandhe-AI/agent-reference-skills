---
source: https://docs.cloud.google.com/apigee/docs/api-security/enable-security
---

# Enable Advanced API Security and required roles

How to get started with Advanced API Security for Subscription, Pay-as-you-go and evaluation organizations, and the roles each task needs. Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately. The API calls below need an OAuth 2.0 access token (`$TOKEN`).

## Signature / Usage

### Get your Apigee add-ons configuration (Subscription organizations)

The call returns the organization profile, including an `addonsConfig` section; it also tells you whether Advanced API Security is already enabled.

```bash
curl "https://apigee.googleapis.com/v1/organizations/ORG" \
  -X GET \
  -H "Content-type: application/json" \
  -H "Authorization: Bearer $TOKEN"
```

`ORG` is the name of your organization. If the `addonsConfig` section contains the following entry, Advanced API Security is already enabled:

```text
"apiSecurityConfig": {
          "enabled": true
      }
```

### Enable Advanced API Security (Subscription organizations)

Issue a `POST` to `organizations/ORG:setAddons` with the default configuration. The source's example starts from a current add-ons configuration of `integrationConfig` and `monetizationConfig` (both enabled) and includes them in the request so they are not overwritten:

```bash
curl "https://apigee.googleapis.com/v1/organizations/ORG:setAddons" \
  -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-type: application/json" \
  -d '{
    "addonsConfig": {
      "apiSecurityConfig": {
          "enabled": true
      },
      "integrationConfig": {
          "enabled": true
      },
      "monetizationConfig": {
          "enabled": true
      }
    }
  }'
```

The call starts a long-running operation; the response looks like this:

```json
{
  "name": "organizations/apigee-docs-d/operations/0718a945-76e0-4393-a456-f9929603b32c",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.apigee.v1.OperationMetadata",
    "operationType": "UPDATE",
    "targetResourceName": "organizations/apigee-docs-d",
    "state": "IN_PROGRESS"
  }
}
```

### Other organization types

- Pay-as-you-go: enable the add-on for your Intermediate or Comprehensive Apigee environments; see "Manage the Advanced API Security add-on" (https://docs.cloud.google.com/apigee/docs/api-platform/reference/manage-security-add-on).
- Evaluation (trial) organizations: the add-on is included automatically but you must enable it with the same `setAddons` request as above.

## Options / Props

### Roles for security reports

| Task | Required role(s) |
|---|---|
| Enable or disable Advanced API Security | `roles/apigee.admin` |
| Create reports | `roles/apigee.admin`, `roles/apigee.securityAdmin` |
| View reports | `roles/apigee.securityViewer`, `roles/apigee.securityAdmin` |

### Roles for risk assessment

| Task | Required role(s) |
|---|---|
| Create, update, delete a custom security profile | `roles/apigee.securityAdmin`, `roles/apigee.admin` |
| Attach or detach a security profile | `roles/apigee.securityAdmin`, `roles/apigee.admin` |
| View security scores | `roles/apigee.securityAdmin`, `roles/apigee.securityViewer`, `roles/apigee.admin` |
| List all security profiles or get a profile | `roles/apigee.securityAdmin`, `roles/apigee.securityViewer`, `roles/apigee.admin` |
| Create, update, delete a security monitoring condition | `roles/apigee.securityAdmin`, `roles/apigee.admin` |
| List and view security monitoring conditions | `roles/apigee.securityAdmin`, `roles/apigee.securityViewer`, `roles/apigee.admin` |
| List and view security monitoring condition metrics | `roles/monitoring.admin`, `roles/monitoring.editor` |
| Create, update, delete monitoring alerts | See "Required roles" in the Security alerts page |
| View monitoring alerts | See "Incidents for metric-based alerting policies: Before you begin" in the Cloud Monitoring docs |

### Roles and permissions for abuse detection

| Task | Required role(s) and permission(s) |
|---|---|
| View incidents in the Abuse detection UI | `roles/apigee.securityAdmin`, `roles/apigee.securityViewer`, `roles/apigee.admin` |
| Opt an organization in or out of machine learning models for abuse detection | `apigee.securitySettings.update` permission; `roles/apigee.securityAdmin`, `roles/apigee.admin` |

### Roles for security actions

| Task | Required role(s) |
|---|---|
| Create, edit, delete security action configurations | `roles/apigee.securityAdmin`, `roles/apigee.admin` |
| View or list security actions | `roles/apigee.securityAdmin`, `roles/apigee.securityViewer`, `roles/apigee.admin` |
| Check the state of enforcement | `roles/apigee.securityAdmin`, `roles/apigee.securityViewer`, `roles/apigee.admin` |

### Terraform resources

| Functionality | Terraform resource |
|---|---|
| Risk Assessment v2 security profiles | `google_apigee_security_profile_v2` |
| Risk Assessment v2 security monitoring conditions | `google_apigee_security_monitoring_condition` |
| Abuse detection exclusion lists | `google_apigee_security_feedback` |
| Security actions | `google_apigee_security_action` |

## Notes

- Subscription: Advanced API Security must be part of your Subscription entitlements (see Apigee entitlements); to add it, contact Apigee Sales. Trial organizations can include an Advanced API Security trial for the trial period.
- Caution (source): the `setAddons` call overwrites the current add-ons configuration. Include the current configuration of all add-ons in the request, or they are overwritten.
- If you create a new environment after enabling Advanced API Security, run the enable request again for the new environment; it is not necessary to disable first. Detaching and later reattaching an environment does not require running it again.
- After enabling, it can take up to a day for scores for existing proxies and targets to be reflected in an environment.
- The source also shows a disable request (`apiSecurityConfig` with `enabled` set to `false`, which likewise overwrites the add-ons configuration and must include the current configuration) and a generic enable template with a placeholder for the other add-ons entries. Those blocks are left out because they contain placeholders that are not valid JSON; the concrete example above shows the shape. The disable call returns an `IN_PROGRESS` long-running operation. To disable, view the current add-ons configuration with the organization `get` call first so the other add-ons are not overwritten.
- The source also shows Console steps and the Terraform Registry links; resource names start with `google_apigee_security`.
- If you are unsure whether the organization is Subscription or Pay-as-you-go, contact your Apigee organization administrator.
- Distance line: `roles/apigee.admin` is an admin-level role; grant the narrower `roles/apigee.securityAdmin` / `roles/apigee.securityViewer` where the table allows. General IAM is covered by `gcp-foundation`; Apigee IAM administration by `gcp-apigee-ops`.
- Try enabling and disabling in a disposable organization first; the overwrite behavior affects other add-ons.
- REST reference: https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations/setAddons
- Source inconsistency: this page's source says "it can take up to a day for the scores for existing proxies and targets to be reflected in an environment"; the security scores page (https://docs.cloud.google.com/apigee/docs/api-security/security-scores, retrieved 2026-11-30) says both "expect 30 to 90 minutes for Subscription organizations and less time for Pay-as-you-go organizations" and "it can take up to 6 hours for the scores for existing proxies and targets to be reflected in an environment". See [security-scores.md](./security-scores.md).
- Source: https://docs.cloud.google.com/apigee/docs/api-security/enable-security (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [aas-apigee-overview.md](./aas-apigee-overview.md)
- [security-scores.md](./security-scores.md)
- [abuse-detection.md](./abuse-detection.md)
- [security-actions.md](./security-actions.md)
