---
source: https://docs.cloud.google.com/iam/docs/policy-types
---

# IAM Policy Types and Resource Hierarchy Inheritance

IAM offers four policy types (allow, deny, Principal Access Boundary, Unified Access Policies). Allow policies are set at any level of the resource hierarchy and inherited downward; the effective allow policy is the union of the policy on the resource and the one inherited from its parent.

## Signature / Usage

Permissions needed to view policies inherited from a parent (verbatim from the page):

```text
resourcemanager.organizations.getIamPolicy on the organization
resourcemanager.folders.getIamPolicy on the folder
resourcemanager.projects.getIamPolicy on the project
```

Predefined roles containing them:

```text
roles/resourcemanager.organizationAdmin  (organization)
roles/resourcemanager.folderAdmin        (folder)
roles/resourcemanager.projectIamAdmin    (project)
```

### Policy types

| Policy | Function | API | Relationship to targets | Attach method | Parent |
|---|---|---|---|---|---|
| Allow | Grant principals access | API of the resource itself (`setIamPolicy`) | One-to-one; one allow policy per resource | Specify resource at creation | The resource it is attached to |
| Deny | Block specific permissions | IAM v2 API | One-to-many; up to 500 deny policies per resource | Specify resource at creation | The resource it is attached to (project, folder, organization) |
| Principal Access Boundary (PAB) | Restrict which resources a principal is eligible to access | IAM v3 API | Many-to-many; up to 10 PAB policies per principal set | Policy binding to a principal set | The organization |
| Unified Access Policy (UAP, Preview) | Grant and deny access to resources of supported services in the same policy | IAM v3 API | Many-to-many; up to 5 resources per policy and 5 policies per resource | UAP binding to the resource | Project, folder, or organization where created |

### Evaluation order

Conceptually staged (IAM actually evaluates all types simultaneously):

1. PAB policies: if the principal is not eligible for the resource, access is denied. No PAB policies means continue.
2. Deny policies (attached and inherited) and UAP deny rules (UAPs bound to the resource and inherited): any matching deny blocks access.
3. Allow policies (attached and inherited) and UAP allow rules (UAPs bound to the resource and inherited): access only if the principal has the required permissions.

### Hierarchy levels

- Organization: roles inherited by everything under it.
- Folder: inherited by contained projects and folders.
- Project: trust boundary; inherited by resources within.
- Resource: some resources (Pub/Sub topics, Compute Engine instances) support lower-level roles.

## Notes

- Redundant grants: if an inherited role already contains the needed permissions, granting a same-or-smaller role on the child has no effect. Basic roles are concentric (Owner includes Editor includes Viewer).
- Examples from the page: Pub/Sub (Editor on project plus Publisher on `topic_a`), Cloud Storage (`roles/storage.objectAdmin` for the data processing expert, `roles/storage.objectCreator` for the `data-uploaders` group), Compute Engine (`roles/compute.networkAdmin` at organization level, `roles/compute.instanceAdmin` on `project_2`).
- In the console, a resource's IAM page shows inherited roles only if they are grantable on that resource.
- Best practices: mirror the organization structure; group resources by trust boundary per project; grant to groups; least privilege at the smallest scope; at least two Owners per project (or a group of at least two); grant cross-project roles at folder level; use labels; audit `setIamPolicy()` calls in audit logs; audit group ownership and membership; restrict project creation by granting Project Creator to a managed group.
- Granting `roles/owner` or broad roles at organization or folder level is high privilege; prefer narrow predefined roles.
- UAP rules have an effect (allow or deny), included and excluded principals, roles (allow rules only, predefined only) and permissions, and optional conditions. A UAP holds up to 100 rules and has no effect until it is bound to a resource. It can be bound to projects, folders, organizations, Agent Registry AI applications, and Network Services agent gateways, and is inherited by descendants.
- Google recommends continuing with allow and deny policies if you already use them. These are also supported in Policy Troubleshooter.
- Security: Owner, Admin, Security Admin, Organization Administrator, Folder IAM Admin, and Project IAM Admin include the permissions to grant access through UAPs. Principals with these roles can grant any permission that way unless they are denied permission to modify UAPs or bind them to resources, and custom organization policies that limit role granting do not apply. To prevent it, enforce `iam.managed.disableAccessPolicyBinding` or deny the UAP-related access change permissions.
- `iam.managed.disableAccessPolicyBinding` is in the official list of constraints whose Google-managed default behavior restricts operations, and the UAP guide says to make sure that it is disabled before you create a binding. The UAP overview and the release note only describe enforcing it, so check the effective policy of your organization.
- Source: https://docs.cloud.google.com/iam/docs/policy-types (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/iam/docs/unified-access-policies (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/iam/docs/unified-access-policies-create-apply (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/iam/docs/release-notes (November 2, 2026)
- Source: https://docs.cloud.google.com/iam/docs/resource-hierarchy-access-control
- Retrieved 2026-11-14 unless noted. Text CC BY 4.0, code samples Apache 2.0.

## Related

- [roles-overview.md](../role-types/roles-overview.md)
- [../policy-guardrails/deny-policies.md](../policy-guardrails/deny-policies.md) (deny policies)
- [../principal-access-boundary/principal-access-boundary-policies.md](../principal-access-boundary/principal-access-boundary-policies.md) (PAB policies)
