---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/install
---

# Install Kf: prepare a GKE cluster

How to set up a GKE cluster, service account, Workload Identity and Artifact Registry repository for Kf 2.11. The dependency installation and the Kf install steps from the same source page are in [install-kf-and-dependencies.md](./install-kf-and-dependencies.md); the clean-up steps are in [install-clean-up.md](./install-clean-up.md).

## Signature / Usage

### Set up environment variables (Linux and Mac)

Export these variables in your terminal or Cloud Shell; after you disconnect and reconnect, set them again.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export PROJECT_ID=YOUR_PROJECT_ID
export CLUSTER_PROJECT_ID=YOUR_PROJECT_ID
export CLUSTER_NAME=kf-cluster
export COMPUTE_ZONE=us-central1-a
export COMPUTE_REGION=us-central1
export CLUSTER_LOCATION="${COMPUTE_ZONE}" # Replace ZONE with REGION to switch
export NODE_COUNT=4
export MACHINE_TYPE=e2-standard-4
export NETWORK=default
```

### Set up the service account

Create a Google Cloud service account that is associated with a Kubernetes Service Account through Workload Identity, which avoids creating and injecting a service account key.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud iam service-accounts create "${CLUSTER_NAME}-sa" \
--project="${CLUSTER_PROJECT_ID}" \
--description="GSA for Kf ${CLUSTER_NAME}" \
--display-name="${CLUSTER_NAME}"
```

Create a custom IAM role:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud iam roles create serviceAccountUpdater \
--project="${CLUSTER_PROJECT_ID}" \
--title "Service Account Updater" \
--description "This role only updates members on a GSA" \
--permissions iam.serviceAccounts.get,iam.serviceAccounts.getIamPolicy,iam.serviceAccounts.list,iam.serviceAccounts.setIamPolicy
```

Allow the service account to modify its own policy (the Kf controller adds new namespaces to the policy for Workload Identity reuse):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. The custom role is bound on the service account itself with `gcloud iam service-accounts add-iam-policy-binding` instead of on the project, so `iam.serviceAccounts.setIamPolicy` applies only to this account's own policy.

```bash
gcloud iam service-accounts add-iam-policy-binding \
  "${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
  --project="${CLUSTER_PROJECT_ID}" \
  --member="serviceAccount:${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
  --role="projects/${CLUSTER_PROJECT_ID}/roles/serviceAccountUpdater"
```

Adapted (not in the official docs): the read permissions that the source's project-level binding also gave (`iam.serviceAccounts.get`, `getIamPolicy` and `list` on the project's service accounts) are granted separately on the project with the read-only View Service Accounts role.

```bash
gcloud projects add-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
  --member="serviceAccount:${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
  --role="roles/iam.serviceAccountViewer"
```

Grant write access to Cloud Monitoring and Cloud Logging:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects add-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
  --member="serviceAccount:${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
  --role="roles/monitoring.metricWriter"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects add-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
  --member="serviceAccount:${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
  --role="roles/logging.logWriter"
```

### Create the GKE cluster

The instructions use a zonal cluster for demonstration; a regional cluster is recommended for production.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud container clusters create "${CLUSTER_NAME}" \
  --project="${CLUSTER_PROJECT_ID}" \
  --zone="${CLUSTER_LOCATION}" \
  --num-nodes="${NODE_COUNT}" \
  --machine-type="${MACHINE_TYPE}" \
  --disk-size "122" \
  --network="${NETWORK}" \
  --addons HorizontalPodAutoscaling,HttpLoadBalancing,GcePersistentDiskCsiDriver \
  --enable-dataplane-v2 \
  --enable-stackdriver-kubernetes \
  --enable-ip-alias \
  --enable-autorepair \
  --enable-autoupgrade \
  --scopes cloud-platform \
  --release-channel=regular \
  --workload-pool="${CLUSTER_PROJECT_ID}.svc.id.goog" \
  --service-account="${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com"
```

Kf needs some firewall ports open: the master node must be able to communicate with pods on ports 80, 443, 8080, 8443 and 6443.

### Enable Workload Identity

Associate the cluster's identity namespace with the service account:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud iam service-accounts add-iam-policy-binding \
  --project="${CLUSTER_PROJECT_ID}" \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:${CLUSTER_PROJECT_ID}.svc.id.goog[kf/controller]" \
  "${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com"

gcloud iam service-accounts add-iam-policy-binding \
  --project="${CLUSTER_PROJECT_ID}" \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:${CLUSTER_PROJECT_ID}.svc.id.goog[cnrm-system/cnrm-controller-manager]" \
  "${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com"
```

### Target the cluster

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud container clusters get-credentials "${CLUSTER_NAME}" \
    --project="${CLUSTER_PROJECT_ID}" \
    --zone="${CLUSTER_LOCATION}"
```

`kubectl` needs `gke-gcloud-auth-plugin` to use the GKE credentials: check with `gke-gcloud-auth-plugin --version` and install it with `gcloud components install gke-gcloud-auth-plugin` (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, `gcp-gke`).

### Create an Artifact Registry repository

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud artifacts repositories create "${CLUSTER_NAME}" \
  --project="${CLUSTER_PROJECT_ID}" \
  --repository-format=docker \
  --location="${COMPUTE_REGION}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud artifacts repositories add-iam-policy-binding "${CLUSTER_NAME}" \
  --project="${CLUSTER_PROJECT_ID}" \
  --location="${COMPUTE_REGION}" \
  --member="serviceAccount:${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
  --role='roles/artifactregistry.writer'
```

## Options / Props

### GKE cluster requirements

| Requirement | Detail |
|-------------|--------|
| Cluster mode | Standard GKE cluster; Autopilot GKE clusters are not currently able to run Kf |
| Dedicated cluster | Optional, but recommended: install only Kf and its dependencies so the compatibility matrix is maintained |
| Nodes | At least four nodes |
| Machine type | At least four vCPUs, such as `e2-standard-4` |
| Release channel | Optional, but recommended: enroll the cluster in a release channel |
| Workload Identity | Must be enabled |

### Kf requirements

| Component | Note |
|-----------|------|
| Artifact Registry | Required |
| Cloud Service Mesh | Required; versions are listed in the Kf dependency matrix (https://docs.cloud.google.com/migrate/kf/docs/2.11/downloads#dependency_matrix) |
| Config Connector | Required starting with Kf v2.4.0 |
| Tekton | Used by Kf; not a user-facing service |
| Google Service Account | A dedicated service account |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- The source also shows the Console links to enable the Compute Engine, Artifact Registry and Google Kubernetes Engine APIs, the `gcloud components update` and default `compute/region` / `compute/zone` advice, and a Windows PowerShell variant of the environment variables (omitted here).
- Read the Workload Identity security implications in the Kf security overview (see [security-overview.md](./security-overview.md)).
- Corrected from the official docs: the source says "Allow the service account to modify its own policy", but binds the custom `serviceAccountUpdater` role (`iam.serviceAccounts.get`, `iam.serviceAccounts.getIamPolicy`, `iam.serviceAccounts.list`, `iam.serviceAccounts.setIamPolicy`) on the project with `gcloud projects add-iam-policy-binding "${CLUSTER_PROJECT_ID}"`. A project-level binding lets the account change the IAM policy of every service account in the project, and the account is shared through Workload Identity with the namespaces the Kf controller adds to its policy (see [security-overview.md](./security-overview.md)), so its credentials could grant impersonation of other service accounts. The example binds the role on the account itself with `gcloud iam service-accounts add-iam-policy-binding SERVICE_ACCOUNT --member=PRINCIPAL --role=ROLE` (gcloud 593.0.0 help: "Adding a binding to a service account grants the specified member the specified role on the service account."; `gcp-foundation`), and grants the read part on the project with View Service Accounts (`roles/iam.serviceAccountViewer`, "Read access to service accounts, metadata, and keys.", no `setIamPolicy`; https://docs.cloud.google.com/iam/docs/roles-permissions/iam, retrieved 2026-11-14). The project-level viewer role keeps `iam.serviceAccounts.list` on the project. The custom role creation is kept as the source writes it.
- `--scopes cloud-platform` gives the node access scope for all Google Cloud APIs; the permissions actually granted are those of the node service account `${CLUSTER_NAME}-sa`.
- Run this in a disposable project first: the steps create billable GKE nodes, a service account, IAM bindings and an Artifact Registry repository.
- Distance line: GKE itself is covered by `gcp-gke`; Artifact Registry by `gcp-devops`; Workload Identity Federation for GKE and IAM by `gcp-foundation`.
- Adapted from the official docs: the source does not mention `gke-gcloud-auth-plugin`; the GKE cluster access page says "`kubectl` and other clients require `gke-gcloud-auth-plugin`" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, `gcp-gke`), so the prerequisite is added next to `get-credentials`.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/install (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Deprecated: the gcloud 593.0.0 help for `gcloud container clusters create` marks `--enable-stackdriver-kubernetes` (used in the cluster creation example as the source writes it) as deprecated: "The --enable-stackdriver-kubernetes flag is deprecated and will be removed in an upcoming release. Please use --logging and --monitoring instead." The flag still parses in 593.0.0.

## Related

- [install-kf-and-dependencies.md](./install-kf-and-dependencies.md)
- [install-clean-up.md](./install-clean-up.md)
- [outside-gcp-install.md](./outside-gcp-install.md)
- [kf-dependencies.md](./kf-dependencies.md)
