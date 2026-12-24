---
source: https://docs.cloud.google.com/assured-workloads/docs/manage-frameworks
---

# Manage frameworks in Assured Workloads

Applies only to Assured Workloads frameworks. A framework is a set of cloud controls that helps a folder or project meet security and regulatory requirements. Built-in frameworks (for example data boundaries) can be copied and modified, or you can create your own custom framework, then deploy it to a folder or project in Monitor mode or Monitor and prevent mode.

## Signature / Usage

The source documents these tasks in the Google Cloud console (**Frameworks** page) only: view, create (Create custom framework > Start from an existing framework or Start new), deploy (Actions > Apply to resources), edit, remove resource assignments, update to a newer release, and delete.

### List frameworks from the command line

To list all frameworks in organization `my-organization-id` and location `global`:

```bash
gcloud compliance-manager frameworks list \
    --organization=my-organization-id --location=global
```

## Options / Props

### Required IAM roles

| Role | ID | When needed |
|------|----|-------------|
| Assured Workloads Viewer | `roles/assuredworkloads.viewer` | View available frameworks (organization) |
| Assured Workloads Administrator | `roles/assuredworkloads.admin` | Deploy to a new folder or project, create or modify a custom framework, or set the organization-level personnel control (OLPC) mode, which is needed to deploy the IL5 framework in Monitor and prevent mode when no OLPC mode is configured (organization) |
| Assured Workloads Administrator and Folder Admin | `roles/assuredworkloads.admin` (organization), `roles/resourcemanager.folderAdmin` (folder) | Deploy or modify a deployment on an existing folder |
| Assured Workloads Administrator and Project Owner | `roles/assuredworkloads.admin` (organization), `roles/owner` (project) | Deploy or modify a deployment on an existing project |

### Deployment rules

| Rule | Detail |
|------|--------|
| Built-in preventive framework per resource | A single folder or project can have only one built-in preventive framework (such as a data boundary) deployed |
| Detective frameworks per resource | A single folder or project can have multiple detective frameworks |
| Same framework on several resources | Multiple separate folders or projects can have the same preventive or detective framework; nesting preventive deployments across a parent folder and its child folders or projects isn't supported |
| IL5 and ITAR | Custom frameworks can't be deployed, even in detective mode, to a folder or project that uses the Data Boundary for IL5 or ITAR framework, or to child resources under that folder |
| Changing the mode | A Monitor deployment can be converted to Monitor and prevent (**Enforce Prevention** on the assignment) unless the resource already has a preventive framework; a preventive deployment can't be converted to detective only |
| `europe` multi-region | The deployment must reference its framework and cloud controls in the `eu` location, for example `organizations/ORGANIZATION_ID/locations/eu/frameworks/FRAMEWORK_ID`; the console maps this automatically, the API doesn't |
| Inheritance | Folders and projects inherit the cloud controls of a framework deployed to a parent folder through the resource hierarchy |

### Deploy modes

| Mode | Behavior |
|------|----------|
| Monitor | Monitor for drift only |
| Monitor and prevent | Monitor for drift and actively prevent violations; can create a new folder or project to deploy to; shows an OLPC banner when the OLPC mode is Not set for Data Boundary for IL5 or when Strict IL5 blocks non-IL5 frameworks; final step is Enforce |

### Edit and delete limits

| Action | Limit |
|--------|-------|
| Edit | Only custom frameworks you created; built-in frameworks cannot be edited; the framework must not be assigned to a resource |
| Delete | Only custom frameworks you created; built-in frameworks cannot be deleted; the framework must not be assigned to a resource; type `DELETE` to confirm |
| Copy | A copied framework includes the latest releases of built-in cloud controls |
| Audit-only controls | Frameworks that include audit-only controls cannot be deployed; do not add them to a framework used for monitoring |

## Notes

- The Preview label and the allowlist sign-up that this page carried on 2026-11-18 are gone from the source on 2026-12-24.
- Existing projects: four preventive controls are evaluated only when the Compute Engine or App Engine API is first enabled, so on a project where it is already enabled they don't take effect and raise no violation: `builtin-disable-compute-instance-data-access`, `builtin-gce-zonal-dns-default`, `builtin-prevent-default-network-creation`, `builtin-prevent-default-service-accounts-auto-editor`. For all other cloud controls: some preventive ones take up to 24 hours to take effect, and some are forward-looking and apply only to resources created or updated afterwards.
- Key Access Justifications is enabled automatically when one of the following frameworks is deployed in Monitor and prevent mode with `builtin-require-cmek` enforced in preventive mode: EU or Switzerland Data Boundary with Access Justifications enrolls the entire organization, for Cloud EKM external keys only; Japan Data Boundary enrolls only the target folder or project, for all key types. Removing the assignment doesn't unenroll.
- Unassigning a framework deployed in Monitor and prevent mode doesn't remove the organization policies it applied; modify or delete them on the Organization policies page.
- Applying Monitor and prevent to an existing folder or project can disrupt workloads that conflict with the new policies; the source recommends deploying in Monitor mode first, or using a new folder or project.
- After deployment, violations can take approximately six hours to appear.
- Updating a deployed built-in framework to a newer release happens in place (**Manage resource assignments** > **Update** in the Update status column): target, location and existing parameters stay fixed, and the previous version is restored if the update can't be completed. Custom frameworks, including copies of built-in ones, get no update notification; edit them manually, which requires removing all assignments first and redeploying.
- Deleting a custom framework is irreversible ("You can't recover a framework after you delete it"); Monitor and prevent can block production changes. Try both on a disposable folder first.
- The source shows only Console steps for these tasks; no gcloud, REST or Terraform examples.
- Source: https://docs.cloud.google.com/assured-workloads/docs/manage-frameworks (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compliance-manager/frameworks/list (gcloud 593.0.0 help); the other `gcloud compliance-manager frameworks` and `framework-deployments` commands are in this skill's machine-generated gcloud reference.

## Related

- [monitor-frameworks.md](./monitor-frameworks.md)
- [manage-cloud-controls.md](./manage-cloud-controls.md)
- [write-rules-cloud-controls.md](./write-rules-cloud-controls.md)
