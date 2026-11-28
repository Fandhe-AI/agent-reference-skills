---
source: https://docs.cloud.google.com/colab/docs/access-control
---

# Access control with IAM

Manage access to Colab Enterprise notebooks (IPYNB files) and runtimes with IAM. Colab Enterprise resources are managed through the Agent Platform API, so Agent Platform predefined roles apply.

## Signature / Usage

### Grant a role on a runtime template (gcloud)

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/colab/runtime-templates/add-iam-policy-binding (gcloud 593.0.0 help)

```bash
gcloud colab runtime-templates add-iam-policy-binding \
    my-runtime-template --region=us-central1 \
    --member=user:someone@example.com \
    --role=roles/aiplatform.notebookRuntimeUser
```

## Options / Props

### Service agents

| Name | Used for | Email address | Role |
|---|---|---|---|
| Vertex AI Service Agent | Agent Platform capabilities | `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com` | `roles/aiplatform.serviceAgent` |
| Vertex AI Colab Service Agent | Gives Colab Enterprise the proper permissions to function | `service-PROJECT_NUMBER@gcp-sa-vertex-nb.iam.gserviceaccount.com` | `roles/aiplatform.colabServiceAgent` |
| Vertex AI Notebook Service Agent | Run notebook-managed resources in the user project with restricted permissions | `service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com` | `roles/aiplatform.notebookServiceAgent` |

## Notes

- Predefined roles: Colab Enterprise resources are managed through the Agent Platform API, so principals get access through Agent Platform roles. For common Colab Enterprise operations the source points to Colab Enterprise Admin (`roles/aiplatform.colabEnterpriseAdmin`) and Colab Enterprise User (`roles/aiplatform.colabEnterpriseUser`); for runtime management to Notebook Runtime Admin (`roles/aiplatform.notebookRuntimeAdmin`) and Notebook Runtime User (`roles/aiplatform.notebookRuntimeUser`). Agent Platform Administrator (`roles/aiplatform.admin`), Agent Platform User (`roles/aiplatform.user`) and Agent Platform Viewer (`roles/aiplatform.viewer`) also include Colab Enterprise permissions.
- Types of IAM roles: predefined roles grant a set of related permissions to Colab Enterprise resources at the project level; basic roles (Owner, Editor, and Viewer) provide project-level access control and are common to all Google Cloud services ("you should use Colab Enterprise roles whenever possible"); custom roles let you choose a specific set of permissions and grant the role to users in your organization.
- Service agent roles should only be granted to service agents.
- Access can be granted at the project level or per notebook (see the "Manage access to a notebook" page of the source). Granting access to a notebook only covers notebook interactions (create, write code, delete); to run code that calls other Google Cloud services use a runtime with end-user credentials enabled, or authenticate in the notebook code.
- Don't remove default roles and permissions of default service accounts unless you are sure they are unnecessary; to turn off the Colab Enterprise service, turn off the relevant APIs instead of removing roles. Colab Enterprise can automatically reassign removed service agent roles.
- The source's table of all Agent Platform predefined roles with their permissions is not reproduced here; see the IAM roles documentation for `aiplatform` (https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform).
- Security: creators of a notebook are automatically granted `roles/dataform.codeOwner` on it at the resource level. Removing a user's project-level roles does not remove their resource-level roles on notebooks they created; to fully revoke access, remove the user's roles on each notebook or create an IAM Deny policy.
- Security: notebooks are stored in Dataform. Users with `dataform.repositories.list` (included in `roles/aiplatform.colabEnterpriseUser` and `roles/aiplatform.colabEnterpriseAdmin`) can see all notebooks in the project; to restrict visibility, create custom roles that exclude it. Those roles also include `dataform.repositories.create`, which lets users create or update Dataform repositories that reference resources shared with the Dataform service agent (Secret Manager secrets, Developer Connect Git repository links, Cloud Storage buckets). The source recommends restricting Dataform repository creation, edit, and compilation permissions to trusted users, enforcing `constraints/dataform.restrictGitRemotes`, and scoping the Dataform service agent's permissions.
- Former name: Vertex AI Colab Enterprise. General IAM is in `gcp-foundation`; this page keeps Colab Enterprise specifics.
- Source: https://docs.cloud.google.com/colab/docs/access-control (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/colab/runtime-templates/add-iam-policy-binding (gcloud 593.0.0 help; the source page has no code of its own).

## Related

- [create-runtime.md](./create-runtime.md)
- [create-runtime-template.md](./create-runtime-template.md)
- [runtimes.md](./runtimes.md)
