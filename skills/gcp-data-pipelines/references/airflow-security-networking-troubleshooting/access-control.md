---
source: https://docs.cloud.google.com/composer/docs/composer-3/access-control
---

# Access control for Managed Airflow (Gen 3)

Managed Airflow (Gen 3) uses IAM for access control. This page describes the two service account types (Managed Airflow Service Agent and the environment's service account), how to grant roles to users, the predefined roles, API method permissions, cross-project service accounts, and how to keep Airflow UI access working with Google Workspace, Context-Aware Access and VPC Service Controls ingress rules.

## Signature / Usage

### List Context-Aware Access bindings (Airflow UI login loop)

If Chrome Enterprise Premium Context-Aware Access bindings use access levels that rely on device or location attributes and the Apache Airflow in Managed Airflow app is not exempted, the Airflow UI cannot be opened because of a login loop. The steps below exempt the app's OAuth client. Preserve the existing `scopedAccessSettings` section in `binding.yaml` first.

```bash
gcloud access-context-manager cloud-bindings list \
  --organization ORGANIZATION_ID
```

Append this list item to `binding.yaml` (after copying the existing `scopedAccessSettings` section, or after an empty `scopedAccessSettings:` line if the binding has none):

```yaml
- scope:
    clientScope:
      restrictedClientApplication:
        clientId: 431403837536-q0odo3nmtfjocv7q291cnmedr0hnlbkh.apps.googleusercontent.com
  activeSettings:
    accessLevels:
    - ACCESS_LEVEL_WITHOUT_DEVICE_AND_LOCATION_ATTRIBUTES
```

```bash
gcloud access-context-manager cloud-bindings update \
  --binding=BINDING_ID \
  --binding-file='binding.yaml'
```

## Options / Props

### Recommended role sets for users

| Goal | Grant |
|------|-------|
| View, create, update, upgrade, hibernate, delete environments; manage objects in environment buckets; Airflow web interface; Airflow CLI; DAG UI | Environment and Storage Object Administrator (`composer.environmentAndStorageObjectAdmin`, ID `roles/composer.environmentAndStorageObjectAdmin`), plus Service Account User (`iam.serviceAccountUser`, ID `roles/iam.serviceAccountUser`; narrowest: on the environment's service account) and the `iam.serviceAccounts.actAs` permission on that service account |
| Same, without bucket object management | Composer Administrator (`composer.admin`, ID `roles/composer.admin`), plus Service Account User (`roles/iam.serviceAccountUser`) and `iam.serviceAccounts.actAs` as above |
| View environments, Airflow web interface, DAG UI; manage objects in environment buckets | Environment User and Storage Object Viewer (`composer.environmentAndStorageObjectViewer`, ID `roles/composer.environmentAndStorageObjectViewer`) plus Storage Object Admin (`storage.objectAdmin`, ID `roles/storage.objectAdmin`) |
| View environments, Airflow web interface, DAG UI; view bucket objects | Environment User and Storage Object Viewer (`roles/composer.environmentAndStorageObjectViewer`) |
| View environments, view and trigger DAGs from the DAG UI, Airflow web interface | Composer User (`composer.user`, ID `roles/composer.user`) |

### Predefined roles

Permission lists per role are long and omitted here (see the source page).

| Role | ID | Description |
|------|----|-------------|
| Composer Administrator | `roles/composer.admin` | Provides full control of Managed Airflow resources. Lowest-level resource: Project |
| Composer Editor | `roles/composer.editor` | Editor role for Composer |
| Composer User | `roles/composer.user` | Provides the permissions necessary to list and get Managed Airflow environments and operations. Lowest-level resource: Project |
| Composer Viewer | `roles/composer.viewer` | Viewer role for Composer |
| Cloud Composer v2 API Service Agent Extension | `roles/composer.ServiceAgentV2Ext` | Supplementary role required to manage Composer v2 environments (`iam.serviceAccounts.getIamPolicy`, `iam.serviceAccounts.setIamPolicy`) |
| Environment and Storage Object Administrator | `roles/composer.environmentAndStorageObjectAdmin` | Full control of Managed Airflow resources and of the objects in all project buckets. Lowest-level resource: Project |
| Environment and Storage Object User | `roles/composer.environmentAndStorageObjectUser` | Read and use access to Cloud Composer resources and read access to Cloud Storage objects |
| Environment and Storage Object Viewer | `roles/composer.environmentAndStorageObjectViewer` | List and get environments and operations; read-only access to objects in all project buckets. Lowest-level resource: Project |
| Composer Shared VPC Agent | `roles/composer.sharedVpcAgent` | Assign to the Composer Agent service account in the Shared VPC host project |
| Composer Worker | `roles/composer.worker` | Permissions necessary to run a Managed Airflow environment VM. Intended for service accounts. Lowest-level resource: Project |
| Cloud Composer API Service Agent | `roles/composer.serviceAgent` | Can manage environments. Grant service agent roles only to service agents |

### Basic roles

| Role | Effect |
|------|--------|
| Owner (`owner`, ID `roles/owner`) | Full control of Managed Airflow resources |
| Editor (`editor`, ID `roles/editor`) | Full control of Managed Airflow resources |
| Viewer (`viewer`, ID `roles/viewer`) | List and get Managed Airflow resources |

### Permissions for API methods

| Method | Permission |
|--------|------------|
| `environments.create` | `composer.environments.create`, and `iam.serviceAccounts.actAs` on the environment's service account. |
| `environments.delete` | `composer.environments.delete` |
| `environments.get` | `composer.environments.get` |
| `environments.list` | `composer.environments.list` |
| `environments.update` | `composer.environments.update` |
| `environments.executeAirflowCommand` | `composer.environments.executeAirflowCommand` |
| `environments.stopAirflowCommand` | `composer.environments.executeAirflowCommand` |
| `environments.pollAirflowCommand` | `composer.environments.executeAirflowCommand` |
| `operations.delete` | `composer.operations.delete` |
| `operations.get` | `composer.operations.get` |
| `operations.list` | `composer.operations.list` |

### Permissions for working with DAGs from Google Cloud console

| Permission | Description |
|------------|-------------|
| `composer.dags.list` | View the list of DAGs on the Environment details page. |
| `composer.dags.get` | Get detailed information about DAGs, DAG runs, and tasks on the DAG details page. |
| `composer.dags.getSourceCode` | Get source code of DAGs on the DAG details page. |
| `composer.dags.execute` | Pause, unpause and trigger DAGs from the DAG details page. |

### Roles for a user-managed service account from another project

`SERVICE_PROJECT_NUMBER` is the project number of the project where the environment is created.

| Project | Resource | Principal | Role |
|---------|----------|-----------|------|
| Project of the user-managed service account | The service account | `service-SERVICE_PROJECT_NUMBER@cloudcomposer-accounts.iam.gserviceaccount.com` (Cloud Composer Service Agent) | Service Account User (`iam.serviceAccountUser`, ID `roles/iam.serviceAccountUser`) |
| *(Managed Airflow (Gen 2) only)* Project of the user-managed service account | The service account | `service-SERVICE_PROJECT_NUMBER@cloudcomposer-accounts.iam.gserviceaccount.com` (Managed Airflow Service Agent) | Cloud Composer v2 API Service Agent Extension (`roles/composer.ServiceAgentV2Ext`) |
| Project of the user-managed service account | The service account | `service-SERVICE_PROJECT_NUMBER@container-engine-robot.iam.gserviceaccount.com` (Kubernetes Engine Service Agent) | Service Account User (`iam.serviceAccountUser`, ID `roles/iam.serviceAccountUser`) |
| Project of the user-managed service account | The service account | `SERVICE_PROJECT_NUMBER@cloudservices.gserviceaccount.com` (Google APIs Service Agent) | Service Account User (`iam.serviceAccountUser`, ID `roles/iam.serviceAccountUser`) |
| Project of the user-managed service account | The service account | `service-SERVICE_PROJECT_NUMBER@compute-system.iam.gserviceaccount.com` (Compute Engine Service Agent) | Service Account Token Creator (`roles/iam.serviceAccountTokenCreator`) |
| Project of the environment | Project | The user-managed service account | Required roles, for example Composer Worker (`roles/composer.worker`) in a Public IP configuration |

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/access-control (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- This is the Managed Airflow (Gen 3) page. Managed Airflow is the new name of Cloud Composer; the gcloud group stays `composer` and roles stay `roles/composer.*`. Gen 2 and Legacy Gen 1 have separate pages.
- Managed Airflow Service Agent: one per project, used for all environments. By default it has only the Cloud Composer API Service Agent role; keep it. Keep the default Project Editor permissions of the Google APIs Service Agent (Cloud Services Service Account).
- The environment's service account is set at creation and cannot be changed afterwards. It runs Airflow component Pods, executes DAGs, builds images for custom PyPI packages, reads and writes the environment bucket, and runs KubernetesPodOperator / GKEStartPodOperator Pods.
- Deleting the environment's service account makes all environments that use it stop working and they cannot be recovered, even if a service account with the same name is created again. Data in the environment buckets stays accessible.
- Recommended: a user-managed service account with the Composer Worker (`composer.worker`, ID `roles/composer.worker`) role; add extra permissions only when DAGs need them. Using the default Compute Engine service account is possible but usually grants more permissions than necessary.
- Permissive paths: anyone who can write DAGs or other objects (such as Python dependencies) to the environment bucket runs code with all permissions of the environment's service account, even without Managed Airflow roles. `composer.environments.update` (PyPI installation and environment variables can execute code) and `composer.environments.executeAirflowCommand` (Airflow CLI) are equally powerful; grant them only to trusted users. Project Editor can execute all environment operations but is broad; prefer Managed Airflow roles.
- Corrected from the official docs: the source writes the permission as `composer.environments.executeairflowcommand` in the API-method table (rows `environments.executeAirflowCommand`, `environments.stopAirflowCommand`, `environments.pollAirflowCommand`) and in one sentence of its security recommendations, and as `composer.environments.executeAirflowCommand` elsewhere on the same page. The IAM roles reference lists only `composer.environments.executeAirflowCommand` (https://docs.cloud.google.com/iam/docs/roles-permissions/composer, retrieved 2026-11-28), so this page uses that form.
- DAG UI in Google Cloud console requires both IAM and Airflow UI Access Control permissions. The Airflow UI checks only Airflow UI Access Control permissions. The `composer.dags.*` permissions only affect Google Cloud console.
- Managed Airflow Agent in Google Cloud console uses your user credentials and the Conversational Analytics API (`geminidataanalytics.googleapis.com`). An agentic upgrade check needs `composer.environments.update` (to open the Environment version upgrade panel; the check is read-only), `composer.environments.get`, `composer.dags.list`, `composer.dags.getSourceCode`, and `storage.objects.list` / `storage.objects.get` on the environment bucket; reading logs needs access such as `roles/logging.viewer`.
- Cross-project service account: the org policy must permit service account impersonation across projects, and the Composer API must be enabled in the service account's project. Google Cloud console cannot select a service account from another project; use gcloud CLI, API or Terraform.
- Shared VPC networking needs extra roles for service accounts in service and host projects (see the Shared VPC configuration page, https://docs.cloud.google.com/composer/docs/composer-3/configure-shared-vpc).
- Google Workspace: if "Don't allow users to access any third-party apps" is enabled and the app is not allowed, add the app using the OAuth Client ID `431403837536-q0odo3nmtfjocv7q291cnmedr0hnlbkh.apps.googleusercontent.com`, select Apache Airflow in Managed Airflow, and set Access to Google data to Limited.
- Context-Aware Access exemption relaxes the original restriction for the Airflow app only; cached access in the browser must expire before blocking takes effect. Create a custom access level without device and location attributes (CEL expression `true` if there are no other conditions). The Exempt allowlisted apps option must be selected when assigning access levels to apps. If you do not preserve the existing `scopedAccessSettings` section, the binding's configuration can be lost on update. Try this in a disposable organization or binding first.
- VPC Service Controls ingress rules using `ANY_SERVICE_ACCOUNT` or `ANY_USER_ACCOUNT` for the Managed Airflow service cause a login loop; use `ANY_IDENTITY`, a list of specific identities and groups, or an access level.
- gcloud `access-context-manager` commands are kept verbatim from the source and were not checked against gcloud 593.0.0 help (not in the help set).
- The source also shows Console steps and full permission lists per role (omitted).

## Related

- [composer-security-overview.md](./composer-security-overview.md)
- [configure-vpc-sc.md](./configure-vpc-sc.md)
- [lineage-integration.md](./lineage-integration.md)
