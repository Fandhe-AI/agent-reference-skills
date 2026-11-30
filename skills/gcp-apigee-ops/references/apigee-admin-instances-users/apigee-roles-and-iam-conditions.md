---
source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/apigee-roles
---

# Apigee roles and IAM Conditions

This page applies to Apigee and Apigee hybrid. Apigee provides predefined (curated) IAM roles for users (these are not the roles assigned to service accounts). They allow, among other permissions, getting and listing Apigee organizations, Apigee environments and Google Cloud projects. Roles can be granted at the project level (all Apigee organizations and environments in the project) or at the environment level (using `SetIamPolicy` on the environment resource, for example **API Reader** for one environment only). IAM Conditions give granular control over named Apigee resources.

## Signature / Usage

A role binding as it appears in an IAM policy (the shape returned by a `getIamPolicy` call on an Apigee Space; roles on other Apigee resources use the same `bindings` structure):

```json
{
  "version": "0",
  "bindings": [
    {
      "role": "roles/apigee.spaceContentEditor",
      "members": [
        "group:blue-team@acme.com",
        "user:user-a@acme.com",
        "user:user-b@acme.com",
        "user:user-c@acme.com"
      ]
    }
  ]
}
```

Manage the roles in the console under **Identity & Access > Roles**. A custom role created there must include the permission `apigee.projectorganizations.get`.

## Options / Props

### Primary Apigee roles

| Role | Description |
|---|---|
| `Analytics Editor` | Creates and analyzes reports on API proxy traffic for an organization; can edit queries and reports. |
| `API Admin` (V2) | Developer that creates and tests API proxies; full read/write access to API products and apps, API proxies, shared flows and KVMs. Replaces the deprecated `API Creator` role. |
| `API Reader` (V2) | Read-only access to most Apigee features (API products, environment groups, environments, KVMs, proxies, shared flows). It includes `apigee.proxyrevisions.deploy` and `apigee.sharedflowrevisions.deploy` but only the read-specific aspects. |
| `Analytics Viewer` | Views analytics data for an organization; can get environment stats. |
| `Environment Admin` | Full read/write access to environment resources (flow hooks, keystores, KVMs, shared flows, target servers). |
| `Developer Admin` | Manages developer access to apps: reads API products, edits app keys, developer apps and developers; also manages AppGroups. |
| `Org Admin` | Super user with full access to all Apigee resources in the organization; the only role that can create, delete or update organizations. |
| `Read Only Admin` | Runs reports and views everything in the organization without changing anything. Your Google Cloud project's service account is assigned this role during setup and installation. |

### IAM Conditions: supported resource types

| Resource | Resource type |
|---|---|
| API proxy | `apigee.googleapis.com/Proxy` |
| API proxy revision | `apigee.googleapis.com/ProxyRevision` |
| API proxy key-value map | `apigee.googleapis.com/KeyValueMap` |
| API product | `apigee.googleapis.com/ApiProduct` |
| API product attributes | `apigee.googleapis.com/ApiProductAttribute` |
| Developer | `apigee.googleapis.com/Developer` |
| Developer attributes | `apigee.googleapis.com/DeveloperAttribute` |
| Developer app | `apigee.googleapis.com/DeveloperApp` |
| Developer app attributes | `apigee.googleapis.com/DeveloperAppAttribute` |
| Key value entries (API proxy scope) | `apigee.googleapis.com/KeyValueEntry` |
| Rate plan | `apigee.googleapis.com/RatePlan` |
| SharedFlow | `apigee.googleapis.com/SharedFlow` |
| SharedFlow revision | `apigee.googleapis.com/SharedFlowRevision` |

### Example conditions

| Condition | Permissions provided |
|---|---|
| `resource.name.startsWith("organizations/{org-name}/apis/catalog-") \|\| resource.type == "cloudresourcemanager.googleapis.com/Project"` | List all proxies; Get, Create, Update, Delete on API proxies whose name starts with `catalog-`; all operations on the `Revision` and `KeyValueMap` resources of the `catalog-*` proxies. |
| `(resource.name.startsWith("organizations/{org-name}/apis/catalog-proxy/keyvaluemaps") && resource.type == "apigee.googleapis.com/KeyValueMap") \|\| resource.type == "cloudresourcemanager.googleapis.com/Project"` | Get, Create, Update, Delete on KeyValueMaps in the `catalog-proxy` API proxy. |
| `resource.type == "apigee.googleapis.com/Proxy" \|\| resource.type == "cloudresourcemanager.googleapis.com/Project"` | List, Get, Create, Update, Delete on all API proxies. |

## Notes

- Deploying an API proxy needs two permissions: `apigee.deployments.create` (granted by Environment Admin at the environment level) and `apigee.proxyrevisions.deploy` (included in API Reader). API Reader is an organization-level role, so you must grant it in the console at the project level.
- Source inconsistency: the source says "you can grant a user the **API Reader** role for a specific environment", and later "Because API Reader is an organization-level role, you must grant it in the Google Cloud console at the project level." Both are kept as the source writes them.
- Every condition must include `resource.type == "cloudresourcemanager.googleapis.com/Project"` so the Apigee UI can enforce IAM conditions properly. Users also need `apigee.deployments.get`, `apigee.deployments.list`, `apigee.environments.get` and `apigee.environments.list` to view proxy deployments in the UI when access is limited by conditions.
- To control access at a granular level, name resources by a convention (for example a `marketing-` prefix gives URIs beginning `organizations/{org}/apiproducts/marketing-`). Resource URI example: `organizations/{org}/apiproducts/{apiproduct}`. Also check whether a resource or its children require parent-only permissions.
- You also apply Google Cloud roles such as Logs Writer and Storage Object Admin to your users. The complete role and permission list is in the IAM roles reference for Apigee (https://docs.cloud.google.com/iam/docs/roles-permissions/apigee).
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/spaces/create-spaces (the pages merged here contain no code of their own; Space roles are `roles/apigee.spaceContentEditor`).
- Distance: IAM conditions, custom roles and IAM in general are covered by `gcp-foundation`; the machine-generated Apigee IAM role pages are in `gcp-apigee`.
- Sources, retrieved 2026-11-30 (CC BY 4.0, code samples Apache 2.0):
  - https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/apigee-roles
  - https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/add-iam-conditions

## Related

- [users-and-roles.md](./users-and-roles.md)
- [spaces.md](./spaces.md)
