---
source: https://docs.cloud.google.com/recaptcha/docs/access-control
---

# Access Control

Google Cloud Fraud Defense (formerly reCAPTCHA Enterprise) offers role-based access control with IAM and access control for the reCAPTCHA Enterprise API with VPC Service Controls. IAM gives granular access to specific resources and prevents unwanted access to other resources, such as logs and analytics. The API remains `recaptchaenterprise.googleapis.com` and the role prefix stays `roles/recaptchaenterprise.*`.

## Signature / Usage

Borrowed example of a call that needs the `recaptchaenterprise.keys.list` permission (listed under API permissions below):

Adapted (not in the official docs): the source starts the command with a `$ ` shell prompt, which a shell would run as a command named `$`; the prompt is removed.

```bash
gcloud recaptcha keys list
```

## Options / Props

### Roles and permissions

| Role | Description | Permissions |
|---|---|---|
| reCAPTCHA Enterprise Admin (`roles/recaptchaenterprise.admin`) | Access to view and modify reCAPTCHA Enterprise keys | `monitoring.timeSeries.list`, `recaptchaenterprise.*` (`assessments.annotate`, `assessments.create`, `firewallpolicies.create`, `firewallpolicies.delete`, `firewallpolicies.get`, `firewallpolicies.list`, `firewallpolicies.update`, `keys.create`, `keys.createTagBinding`, `keys.delete`, `keys.deleteTagBinding`, `keys.get`, `keys.list`, `keys.listEffectiveTags`, `keys.listTagBindings`, `keys.retrievelegacysecretkey`, `keys.update`, `metrics.get`, `policies.get`, `policies.update`, `projectmetadata.get`, `projectmetadata.update`, `relatedaccountgroupmemberships.list`, `relatedaccountgroups.list`), `resourcemanager.projects.get`, `resourcemanager.projects.list` |
| reCAPTCHA Enterprise Editor (`roles/recaptchaenterprise.editor`) | Editor role for reCAPTCHA Enterprise | `monitoring.timeSeries.list`, `recaptchaenterprise.assessments.*` (`annotate`, `create`), `recaptchaenterprise.firewallpolicies.*` (`create`, `delete`, `get`, `list`, `update`), `recaptchaenterprise.keys.create`, `keys.delete`, `keys.get`, `keys.list`, `keys.listEffectiveTags`, `keys.listTagBindings`, `keys.retrievelegacysecretkey`, `keys.update`, `recaptchaenterprise.metrics.get`, `recaptchaenterprise.policies.*` (`get`, `update`), `recaptchaenterprise.projectmetadata.*` (`get`, `update`), `recaptchaenterprise.relatedaccountgroupmemberships.list`, `recaptchaenterprise.relatedaccountgroups.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list` |
| reCAPTCHA Enterprise Viewer (`roles/recaptchaenterprise.viewer`) | Access to view reCAPTCHA Enterprise keys and metrics | `monitoring.timeSeries.list`, `recaptchaenterprise.firewallpolicies.get`, `firewallpolicies.list`, `keys.get`, `keys.list`, `keys.listEffectiveTags`, `keys.listTagBindings`, `metrics.get`, `policies.get`, `projectmetadata.get`, `relatedaccountgroupmemberships.list`, `relatedaccountgroups.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list` (each `recaptchaenterprise.` prefixed except `monitoring` and `resourcemanager`) |
| reCAPTCHA Enterprise Agent (`roles/recaptchaenterprise.agent`) | Access to create and annotate reCAPTCHA Enterprise assessments | `recaptchaenterprise.assessments.*` (`annotate`, `create`), `recaptchaenterprise.firewallpolicies.list`, `recaptchaenterprise.relatedaccountgroupmemberships.list`, `recaptchaenterprise.relatedaccountgroups.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list` |

### API permissions

Permissions the caller needs for each method of `recaptchaenterprise.googleapis.com/v1`.

| Method (REST/RPC) | Required permission | For resource type |
|---|---|---|
| `recaptchaenterprise.assessments.annotate` / `AnnotateAssessmentRequest` | `recaptchaenterprise.assessments.annotate` | project |
| `recaptchaenterprise.assessments.create` / `CreateAssessmentRequest` | `recaptchaenterprise.assessments.create` | project |
| `recaptchaenterprise.keys.create` / `CreateKeyRequest` | `recaptchaenterprise.keys.create` | project |
| `recaptchaenterprise.keys.delete` / `DeleteKeyRequest` | `recaptchaenterprise.keys.delete` | project |
| `recaptchaenterprise.keys.get` / `GetKeyRequest` | `recaptchaenterprise.keys.get` | project |
| `recaptchaenterprise.keys.list` / `ListKeysRequest` | `recaptchaenterprise.keys.list` | project |
| `recaptchaenterprise.keys.update` / `UpdateKeyRequest` | `recaptchaenterprise.keys.update` | project |

### Custom roles

| Role description | Action |
|---|---|
| Only grants permissions for the reCAPTCHA Enterprise API | Choose from the permissions in the API permissions section |
| Grants permissions for the reCAPTCHA Enterprise API and console | Choose permission groups in the Roles and permissions section |
| Grants the ability to create and annotate assessments | Include the permissions of `roles/recaptchaenterprise.agent` |

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/recaptcha/keys/list (gcloud 593.0.0 help)
- Corrected from the official docs: the help example is written `$ gcloud recaptcha keys list` with a leading shell prompt.
- Creating and annotating assessments is what the Agent role grants ("Access to create and annotate reCAPTCHA Enterprise assessments"; https://docs.cloud.google.com/recaptcha/docs/create-assessment-website lists it as the required role). The Admin and Editor roles also grant key and policy changes, including `recaptchaenterprise.keys.delete` and `recaptchaenterprise.keys.retrievelegacysecretkey`.
- VPC Service Controls supports Fraud Defense for additional access control on the reCAPTCHA APIs; see https://docs.cloud.google.com/vpc-service-controls/docs/supported-products#table_recaptcha_enterprise. VPC Service Controls itself is covered by the `gcp-security` skill and IAM in general by `gcp-foundation`.
- Grant roles as in https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access; custom roles: https://docs.cloud.google.com/iam/docs/creating-custom-roles.
- Source: https://docs.cloud.google.com/recaptcha/docs/access-control (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-assessment-website.md](./create-assessment-website.md)
- [annotate-assessment.md](./annotate-assessment.md)
