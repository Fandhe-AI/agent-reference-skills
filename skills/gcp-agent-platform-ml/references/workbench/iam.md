---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/iam
---

# Workbench IAM roles and access mode

Workbench uses IAM to manage access to instances (project level or per instance) and an access mode to manage access to each instance's JupyterLab interface. Workbench resources are managed through the Notebooks API, so Notebooks roles define permissions and access to the use of Workbench. To manage access to Agent Platform resources see the Agent Platform access control page.

## Signature / Usage

The page shows no code. Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access (read an instance's IAM policy):

```bash
gcloud workbench instances get-iam-policy INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION
```

## Notes

- Predefined roles (role name, ID and description as in the source; the source's permission column, with hundreds of `aiplatform.*`, `compute.*`, `notebooks.*` and other permissions per role, is omitted; see the machine-generated IAM pages of this skill, `references/iam/notebooks-1.md` to `references/iam/notebooks-4.md`, and https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks):
  - Notebooks Admin (`roles/notebooks.admin`): Full access to Notebooks, all resources. Lowest-level resources where you can grant this role: Instance.
  - Notebooks Editor (`roles/notebooks.editor`): Editor role for notebooks.
  - Notebooks Viewer (`roles/notebooks.viewer`): Read-only access to Notebooks, all resources. Lowest-level resources where you can grant this role: Instance.
  - Notebooks Legacy Admin (`roles/notebooks.legacyAdmin`): Full access to Notebooks all resources through compute API.
  - Notebooks Legacy Viewer (`roles/notebooks.legacyViewer`): Read-only access to Notebooks all resources through compute API.
  - Notebooks Runner (`roles/notebooks.runner`): Restricted access for running scheduled Notebooks.
- Service agent role: AI Platform Notebooks Service Agent (`roles/notebooks.serviceAgent`): Provide access for notebooks service agent to manage notebook instances in user projects. The source warns: "Do not grant service agent roles to any principals except service agents."
- Types of IAM roles: predefined roles grant a set of related permissions to Workbench resources at the project level; basic roles (Owner, Editor, Viewer) provide project-level access control and are common to all Google Cloud services; custom roles let you choose a specific set of permissions and grant the role to users in your organization.
- Basic roles provide permissions across Google Cloud, not just for Workbench; the source says "you should use Agent Platform Workbench roles whenever possible."
- Access mode: set when you create the instance and can't be changed after the notebook is created. It determines who can use JupyterLab and which credentials are used when the instance interacts with other Google Cloud services. Granting full access to an instance doesn't grant the ability to use its JupyterLab interface.
- Project-level versus resource-level: a resource inherits all policies from its ancestry; a policy set at the resource level doesn't affect project-level policies. Example from the source: grant `roles/notebooks.viewer` at the project level and `roles/notebooks.admin` on a specific instance. Not all predefined roles and resources support resource-level policies. Changes to access take time to propagate.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/iam (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access

## Related

- [manage-access.md](./manage-access.md)
- [create.md](./create.md)
