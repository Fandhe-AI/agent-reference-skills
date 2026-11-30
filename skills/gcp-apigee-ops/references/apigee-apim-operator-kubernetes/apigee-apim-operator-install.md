---
source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-install
---

# Install the Apigee Operator for Kubernetes

Steps to install and configure the Apigee Operator for Kubernetes: environment variables, required APIs, credentials, a workload identity, then the Helm charts for the CRDs and the operator (chart version `1.1.2`). This page applies to Apigee, but not to Apigee hybrid (Apigee Edge is documented separately). The Apigee environment steps are on [apigee-apim-operator-install-environment.md](./apigee-apim-operator-install-environment.md).

## Signature / Usage

### Set environment variables

In the Google Cloud project that contains your Apigee instance:

```bash
export PROJECT_ID=PROJECT_ID
export CLUSTER_NAME=CLUSTER_NAME
export REGION=REGION
export APIGEE_ORG=APIGEE_ORG
```

`APIGEE_ORG` is set to the same value as `PROJECT_ID`; `REGION` is the region of your GKE cluster.

### Enable required APIs

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud services list --project="${PROJECT_ID}"
```

If the APIs are missing from the output, enable them:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud services enable apigee.googleapis.com --project="${PROJECT_ID}"
gcloud services enable compute.googleapis.com --project="${PROJECT_ID}"
gcloud services enable networkservices.googleapis.com --project="${PROJECT_ID}"
gcloud services enable container.googleapis.com --project="${PROJECT_ID}"
```

### Retrieve and configure credentials

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud container clusters get-credentials "${CLUSTER_NAME}" --location="${REGION}" --project="${PROJECT_ID}"
```

Adapted (not in the official docs): adds `--project="${PROJECT_ID}"`; exporting `PROJECT_ID` does not change the gcloud default project, and the later bindings and Helm values refer to `apigee-apim-gsa@${PROJECT_ID}.iam.gserviceaccount.com`.

```bash
gcloud iam service-accounts create apigee-apim-gsa --project="${PROJECT_ID}"
```

Grant roles to the service account (Apigee Admin, service extension admin, networking admin, load balancer admin, and workload identity user):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects add-iam-policy-binding "${PROJECT_ID}" \
    --member "serviceAccount:apigee-apim-gsa@$PROJECT_ID.iam.gserviceaccount.com" \
    --role "roles/apigee.admin"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects add-iam-policy-binding "${PROJECT_ID}" \
    --member "serviceAccount:apigee-apim-gsa@$PROJECT_ID.iam.gserviceaccount.com" \
    --role "roles/networkservices.serviceExtensionsAdmin"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects add-iam-policy-binding "${PROJECT_ID}" \
    --member "serviceAccount:apigee-apim-gsa@$PROJECT_ID.iam.gserviceaccount.com" \
    --role "roles/compute.networkAdmin"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects add-iam-policy-binding "${PROJECT_ID}" \
    --member "serviceAccount:apigee-apim-gsa@$PROJECT_ID.iam.gserviceaccount.com" \
    --role "roles/compute.loadBalancerAdmin"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing; `roles/iam.workloadIdentityUser` is bound on the `apigee-apim-gsa` service account with `gcloud iam service-accounts add-iam-policy-binding` instead of on the whole project, so it does not reach other service accounts in the project.

```bash
gcloud iam service-accounts add-iam-policy-binding "apigee-apim-gsa@${PROJECT_ID}.iam.gserviceaccount.com" \
    --member "serviceAccount:apigee-apim-gsa@${PROJECT_ID}.iam.gserviceaccount.com" \
    --role "roles/iam.workloadIdentityUser"
```

### Create a workload identity

The Helm install creates a Kubernetes service account (KSA) named `apim-ksa` in the `apim` namespace, annotated to associate with the workload identity. Bind it to the Google service account:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud iam service-accounts add-iam-policy-binding "apigee-apim-gsa@${PROJECT_ID}.iam.gserviceaccount.com" --role roles/iam.workloadIdentityUser --member "serviceAccount:$PROJECT_ID.svc.id.goog[apim/apim-ksa]"
```

### Install the CRDs and the operator

```bash
kubectl create ns apim
```

```bash
helm install apigee-apim-crds -n apim \
  oci://us-docker.pkg.dev/apigee-release/apigee-k8s-tooling-helm-charts/apigee-apim-operator-crds \
  --version 1.1.2 \
  --atomic
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
helm install apigee-apim-operator -n apim \
  oci://us-docker.pkg.dev/apigee-release/apigee-k8s-tooling-helm-charts/apigee-apim-operator-helm \
  --version 1.1.2 \
  --set projectId="${PROJECT_ID}" \
  --set serviceAccount="apigee-apim-gsa@${PROJECT_ID}.iam.gserviceaccount.com" \
  --set apigeeOrg="${PROJECT_ID}" \
  --set generateEnv=ENV_GENERATION_MODE \
  --atomic
```

### Verify

```bash
helm list -n apim
```

```bash
kubectl describe serviceaccounts apim-ksa -n apim
```

```bash
kubectl get pods -n apim
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud config set project "${PROJECT_ID}"
```

```bash
kubectl run --rm -it --image google/cloud-sdk:slim \
  --namespace apim workload-identity-test \
  --overrides='{ "spec": { "serviceAccountName": "apim-ksa" } }'  \
  -- gcloud auth list
```

Expected: `helm list` shows `apigee-apim-crds` and `apigee-apim-operator` as `deployed` with chart `apigee-apim-operator-crds-1.1.2` / `apigee-apim-operator-helm-1.1.2` and app version `1.1.2`; the KSA annotation `iam.gke.io/gcp-service-account` names the Google service account; the operator pod is `1/1 Running`; `gcloud auth list` lists the Google service account as active.

## Options / Props

### Required APIs

| Name | Title |
|------|-------|
| `apigee.googleapis.com` | Apigee API |
| `compute.googleapis.com` | Compute Engine API |
| `networkservices.googleapis.com` | Network Services API |
| `container.googleapis.com` | Kubernetes Engine API |

### Required IAM roles for the installer (on the organization)

| Purpose | Role |
|---------|------|
| GKE cluster | `roles/container.admin` |
| Service accounts | `roles/iam.serviceAccountAdmin` |
| Service extensions | `roles/networkservices.serviceExtensionsAdmin` |
| Network endpoint groups | `roles/compute.instanceAdmin` |
| Backend services | `roles/compute.loadBalancerAdmin` |
| Apigee resources | `roles/apigee.admin` |
| Enable the APIs (`gcloud services enable`; not in the source's list, see Notes) | `roles/serviceusage.serviceUsageAdmin` |
| Grant project-level IAM bindings (`gcloud projects add-iam-policy-binding`; not in the source's list, see Notes) | `roles/resourcemanager.projectIamAdmin` |

### Helm values for `apigee-apim-operator-helm`

| Value | Description |
|-------|-------------|
| `projectId` | Project ID (`$PROJECT_ID`) |
| `serviceAccount` | Google service account `apigee-apim-gsa@$PROJECT_ID.iam.gserviceaccount.com` |
| `apigeeOrg` | Apigee organization (`$PROJECT_ID`) |
| `generateEnv` | `ENV_GENERATION_MODE`: `TRUE` makes the operator create a new Apigee environment on install; `FALSE` means you create the environment manually |

## Notes

- Adapted from the official docs: the source's role list has no role that grants `serviceusage.services.enable` (used by `gcloud services enable`) or `resourcemanager.projects.setIamPolicy` (used by `gcloud projects add-iam-policy-binding`). The IAM roles reference lists them in Service Usage Admin (`roles/serviceusage.serviceUsageAdmin`, https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage) and Project IAM Admin (`roles/resourcemanager.projectIamAdmin`, https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager) (both retrieved 2026-11-14), so those rows were added; Owner also has both.
- Adapted from the official docs: the source creates the service account with `gcloud iam service-accounts create apigee-apim-gsa` and no `--project`, before any `gcloud config set project`; `--project="${PROJECT_ID}"` is added so the account is created in the project that the IAM bindings and the Helm `serviceAccount` value (`apigee-apim-gsa@$PROJECT_ID.iam.gserviceaccount.com`) refer to.
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Workload identity changes can take a few minutes, "potentially 7 minutes or longer", to propagate.
- The service account receives broad roles (`roles/apigee.admin`, `roles/networkservices.serviceExtensionsAdmin`, `roles/compute.networkAdmin`, `roles/compute.loadBalancerAdmin`); the source lists them as required for this setup. Use a disposable project to try it first.
- Adapted from the official docs: the source grants `roles/iam.workloadIdentityUser` to `apigee-apim-gsa` at the project level (`gcloud projects add-iam-policy-binding $PROJECT_ID`). A project-level grant applies to every service account in the project, and the role contains `iam.serviceAccounts.getAccessToken` and `iam.serviceAccounts.getOpenIdToken` (https://docs.cloud.google.com/iam/docs/roles-permissions/iam, retrieved 2026-11-14). The command above binds it on `apigee-apim-gsa` only, the service account passed to the operator as `serviceAccount`; the source does not say which other service account the operator impersonates. The binding for the `apim-ksa` Kubernetes service account under "Create a workload identity" is also made on `apigee-apim-gsa` only.
- Next step in the source: create a traffic service extension with the official [Create an APIMExtensionPolicy](https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-apimextension) or [Create an ApigeeBackendService](https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-apigeebackendservice) page (neither is included in this skill), then enable security and quota on [apigee-apim-operator-security-quota.md](./apigee-apim-operator-security-quota.md).
- If the operator pod is not `1/1 Running`, the source points to the troubleshooting page.
- The source shows no `helm` flag other than `--version`, `--set` and `--atomic`; the chart version `1.1.2` is copied as written.
- The source also shows the output examples of `helm list`, `kubectl describe` and `kubectl get pods`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-install (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance: IAM role grants and service accounts belong to `gcp-foundation`; Workload Identity Federation for GKE to `gcp-gke`.

## Related

- [apigee-apim-operator-install-environment.md](./apigee-apim-operator-install-environment.md)
- [apigee-apim-operator-before-you-begin.md](./apigee-apim-operator-before-you-begin.md)
- [apigee-apim-operator-troubleshoot.md](./apigee-apim-operator-troubleshoot.md)
- [apigee-apim-operator-uninstall.md](./apigee-apim-operator-uninstall.md)
