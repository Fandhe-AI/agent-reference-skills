---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/security-overview
---

# Kf security overview

Kf (2.11 documentation) builds a Cloud Foundry-like developer experience on top of Kubernetes, Istio and container registries. Kf should be used in a Google Cloud project dedicated to your evaluation. For security decisions Kf aims to provide complete solutions that are native to their component and can be augmented with other mechanisms.

## Signature / Usage

### Workload Identity

By default, Kf uses Workload Identity to deliver and rotate the Service Account credentials it uses to interact with your Google Cloud project. Workload Identity maps a Kubernetes Service Account (KSA) to a Google Service Account (GSA). The Kf controller runs in the `kf` namespace and uses a KSA named `controller` mapped to your GSA to:

1. Write metrics to Stackdriver.
2. When a new Kf space is created (`kf create-space`), create a new KSA named `kf-builder` in the new space and map it to the same GSA.
3. Let Tekton use the `kf-builder` KSA to push and pull container images to the Space's container registry (`spaceContainerRegistry`, an Artifact Registry repository in the install steps, see [install.md](./install.md)).

The mapping is created by bindings like these on the GSA (borrowed from the install steps):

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

## Options / Props

### Current limitations

| Limitation | Source guidance |
|------------|-----------------|
| A developer pushing an app can also create Pods (with `kubectl`) that can use the `kf-builder` KSA with the permissions of its associated GSA | None stated beyond the other limitations |
| Deploying to Kf requires write access to a container registry | Deploy Kf in a dedicated project without access to production resources; grant developers push access to the Artifact Registry repository by granting them Artifact Registry Writer (`roles/artifactregistry.writer`) |
| Kf uses the same Pod to fetch, build and store images | Assume that any credentials you provide can be known by the authors and publishers of the buildpacks you use |
| No quotas to protect against noisy neighbors | Use Kubernetes resource quotas |

Kf 2.11 provides predefined Kubernetes roles that are bound to subjects within the Namespace of a Space (`space-auditor`, `space-developer`, `space-manager`), and grants the cluster-scoped `SPACE_NAME-manager` and `kf-cluster-reader` roles automatically; see [role-based-access-control.md](./role-based-access-control.md).

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Snippet taken from https://docs.cloud.google.com/migrate/kf/docs/2.11/install (the page itself has no code block; these are the Workload Identity bindings of the install steps).
- Corrected from the official docs: the source says "grant developers push access to the Artifact Repository by granting them `roles/storage.admin` on the project or buckets that Artifact Repository uses" and links it to the Container Registry access control page (https://docs.cloud.google.com/container-registry/docs/access-control). Storage Admin (`roles/storage.admin`) carries no `artifactregistry.*` permission; Artifact Registry Writer (`roles/artifactregistry.writer`, "Access to read and write repository items.") carries `artifactregistry.repositories.uploadArtifacts` (https://docs.cloud.google.com/iam/docs/roles-permissions/storage and https://docs.cloud.google.com/iam/docs/roles-permissions/artifactregistry, retrieved 2026-11-14). The table therefore names Artifact Registry Writer. The Kf install page grants the same role on the repository to the cluster's Kf service account (see [install.md](./install.md)).
- Corrected from the official docs: "The `kf-builder` KSA is used by Tekton to push and pull container images to Google Container Registry (gcr.io)" — https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/security-overview. "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr); the successor is Artifact Registry (`gcp-devops`), and the Kf install steps set `spaceContainerRegistry` to an Artifact Registry repository (`${COMPUTE_REGION}-docker.pkg.dev/${CLUSTER_PROJECT_ID}/${CLUSTER_NAME}`). The list names the Space's container registry.
- Corrected from the official docs: the source lists "Kf doesn't provide pre-built RBAC roles. Until Kf provides this, use RBAC" under Current limitations. The Kf 2.11 role-based access control page (https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/role-based-access-control, retrieved 2026-11-30) says "Kf provides several predefined Kubernetes roles to help you provide access to different subjects that perform different roles" and lists `space-auditor`, `space-developer`, `space-manager`, `SPACE_NAME-manager` and `kf-cluster-reader`. The limitation is removed from the table and the predefined roles are described after it.
- Other resources the source links: GKE security overview, GKE cluster multi-tenancy, Workload Identity, GKE and IAM policies; recommended protections (protecting cluster metadata, role-based access control); advanced protections (GKE Sandbox, network policies).
- Distance line: GKE security, Workload Identity and IAM are covered by `gcp-gke` and `gcp-foundation`.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/security-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [role-based-access-control.md](./role-based-access-control.md)
- [kf-dependencies.md](./kf-dependencies.md)
- [install.md](./install.md)
