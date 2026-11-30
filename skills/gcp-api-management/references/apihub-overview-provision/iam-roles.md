---
source: https://docs.cloud.google.com/apigee/docs/apihub/iam-roles
---

# API hub IAM roles and IAM conditions

Predefined IAM roles for API hub and how to apply IAM Conditions to API hub resources. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

### Example 1: prefix or tag based access

Grants access to API resources whose name starts with a prefix (including versions, deployments, specifications, operations and definitions under it) or that carry a tag, plus default role-based access to other API hub resources.

```text
  (
    resource.name.startsWith("projects/PROJECT_ID/locations/LOCATION/apis/API_ID_PREFIX") ||
    resource.matchTagId("tagKeys/TAG_KEY", "tagValues/TAG_VALUE") ||
    (
      resource.type != "apihub.googleapis.com/Api" &&
      resource.type != "apihub.googleapis.com/Version" &&
      resource.type != "apihub.googleapis.com/Spec" &&
      resource.type != "apihub.googleapis.com/ApiOperation" &&
      resource.type != "apihub.googleapis.com/Definition"
    )
  )
```

### Example 2: several APIs by resource type

```text
  (
    resource.service == "apihub.googleapis.com" &&
    resource.type == "apihub.googleapis.com/Api" &&
    resource.name.startsWith("projects/PROJECT_ID/locations/LOCATION/apis/API1_ID_PREFIX")
  ) ||
  (
    resource.service == "apihub.googleapis.com" &&
    resource.type == "apihub.googleapis.com/Version" &&
    resource.name == "projects/PROJECT_ID/locations/LOCATION/apis/API2_ID/versions/API2_VERSION_ID"
  ) ||
  (
    resource.service == "apihub.googleapis.com" &&
    resource.type == "apihub.googleapis.com/Spec" &&
    resource.name == "projects/PROJECT_ID/locations/LOCATION/apis/API3_ID/versions/API3_VERSION_ID/specs/API3_SPEC_ID"
  ) ||
  (
    resource.type != "apihub.googleapis.com/Api" &&
    resource.type != "apihub.googleapis.com/Version" &&
    resource.type != "apihub.googleapis.com/Spec" &&
    resource.type != "apihub.googleapis.com/ApiOperation" &&
    resource.type != "apihub.googleapis.com/Definition"
  )
```

## Options / Props

### Predefined roles

| Role | ID | Description |
|---|---|---|
| Cloud API Hub Admin | `roles/apihub.admin` | Full access to all API hub resources. |
| Cloud API Hub Editor | `roles/apihub.editor` | Edit access to most of Cloud API Hub resources. |
| Cloud API Hub Viewer | `roles/apihub.viewer` | View access to all Cloud API hub resources. |
| Cloud API hub Addons Admin | `roles/apihub.addonsAdmin` | Full access to all Cloud API hub addon resources. |
| Cloud API hub Insights Viewer | `roles/apihub.apiInsightsViewer` | View API hub insights dashboards. |
| Cloud API hub Attributes Admin | `roles/apihub.attributeAdmin` | Full access to all Cloud API hub attribute's resources. |
| Cloud API hub Plugins Admin | `roles/apihub.pluginAdmin` | Full access to all Cloud API hub plugin's resources. |
| Cloud API hub Provisioning Admin | `roles/apihub.provisioningAdmin` | Full access to Cloud API hub provisioning related resources. |
| Cloud API hub Runtime Project Attachment Editor | `roles/apihub.runTimeProjectAttachmentsEditor` | Access to add/delete project as a runtime project attachment to API hub host project. |

### Service agent role

| Role | ID | Description |
|---|---|---|
| API-Hub Runtime Project Service Agent | `roles/apihub.runtimeProjectServiceAgent` | Gives API-Hub Service Account access to runtime project resources. |

### IAM condition attributes supported in API hub

| Attribute | Use |
|---|---|
| `resource.service` | Limit access by Google Cloud service, for example `apihub.googleapis.com`. |
| `resource.type` | Limit access by resource type, for example `apihub.googleapis.com/Api`. |
| `resource.name` | Limit access by all or part of a resource name. |
| Resource tags | Grant a role only for resources with a tag attached, for example `env: prod`. |

### Replacement values for the examples

| Name | Description |
|---|---|
| `PROJECT_ID`, `LOCATION` | Your Google Cloud project ID and the API hub location. |
| `API_ID_PREFIX`, `API1_ID_PREFIX` | Prefix of the API resource name. |
| `TAG_KEY`, `TAG_VALUE` | Key and value of the tag used for conditional access. |
| `API2_ID`, `API2_VERSION_ID`, `API3_ID`, `API3_VERSION_ID`, `API3_SPEC_ID` | IDs of the second and third API resources, versions and spec. |

## Notes

- The per-role permission lists (for example `apihub.*` under `roles/apihub.admin`) are not reproduced; see the full table at https://docs.cloud.google.com/iam/docs/roles-permissions/apihub.
- Warning (source): do not grant service agent roles to any principals except service agents.
- Permissive: `roles/apihub.admin` gives full access to all API hub resources; `roles/apihub.provisioningAdmin` covers instance, host project registration and runtime attachment management.
- The deprovision source page writes the admin role as `roles/apiHub.admin`; this page and the IAM reference write `roles/apihub.admin`, and `deprovision.md` is corrected to `roles/apihub.admin`.
- The source also shows the Console steps for adding an IAM condition to an existing principal (**+ Add IAM Condition**, Condition builder or Condition editor with CEL). The CEL expressions above are fragments, shown as `text`. IAM in general belongs to `gcp-foundation`.
- Snippet-level note: the source marks both expressions with the code type `html`; they are CEL conditions.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/iam-roles (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/add-iam-conditions (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [provision-cli.md](./provision-cli.md)
- [manage-project-associations.md](./manage-project-associations.md)
- [vpc-service-control.md](./vpc-service-control.md)
