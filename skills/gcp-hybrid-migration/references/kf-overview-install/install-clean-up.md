---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/install#clean_up
---

# Kf install clean up

The [clean-up steps](https://docs.cloud.google.com/migrate/kf/docs/2.11/install#clean_up) of the Kf 2.11 install page ([install.md](./install.md)). They remove all the components created in the "Create and prepare a new GKE cluster" section: the IAM policy bindings, the Google service account, the custom IAM role, the container image repository, Kf itself and, optionally, the GKE cluster.

## Signature / Usage

Delete the IAM policy bindings first, while the service account still exists:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. The bindings are removed before the service account is deleted, and the removals are the project roles that the install steps grant (`roles/monitoring.metricWriter`, `roles/logging.logWriter` and `roles/iam.serviceAccountViewer`) instead of `roles/iam.serviceAccountAdmin` and `roles/monitoring.metricWriter` (see Notes).

```bash
gcloud projects remove-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
    --member="serviceAccount:${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
    --role="roles/monitoring.metricWriter"
gcloud projects remove-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
    --member="serviceAccount:${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
    --role="roles/logging.logWriter"
gcloud projects remove-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
    --member="serviceAccount:${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
    --role="roles/iam.serviceAccountViewer"
```

Delete the Google service account:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. The deletion is moved after the binding removals.

```bash
gcloud iam service-accounts delete "${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com"
```

Delete the custom role `serviceAccountUpdater` that the install steps create:

Adapted (not in the official docs): this step is not in the source's clean-up (see Notes).

```bash
gcloud iam roles delete serviceAccountUpdater --project="${CLUSTER_PROJECT_ID}"
```

Delete the container image repository:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. `--project="${CLUSTER_PROJECT_ID}"` is added, as in the create command.

```bash
gcloud artifacts repositories delete "${CLUSTER_NAME}" \
  --project="${CLUSTER_PROJECT_ID}" \
  --location="${COMPUTE_REGION}"
```

Uninstall Kf:

```bash
kubectl patch kfsystem kfsystem \
  --type='json' \
  -p="[{'op': 'replace', 'path': '/spec/kf', 'value': {'enabled': false, }}]"
```

(Optional) Delete the GKE cluster:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. `--project="${CLUSTER_PROJECT_ID}"` is added, as in the create command.

```bash
gcloud container clusters delete "${CLUSTER_NAME}" --project="${CLUSTER_PROJECT_ID}" --zone "${CLUSTER_LOCATION}"
```

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Adapted from the official docs: the source deletes the Artifact Registry repository (`gcloud artifacts repositories delete "${CLUSTER_NAME}" --location="${COMPUTE_REGION}"`) and the cluster (`gcloud container clusters delete "${CLUSTER_NAME}" --zone "${CLUSTER_LOCATION}"`) without `--project`, while the install steps (see [install.md](./install.md)) create both with `--project="${CLUSTER_PROJECT_ID}"`. Exporting `CLUSTER_PROJECT_ID` does not change the gcloud `core/project` property, so without the flag the commands act on the project gcloud is configured with; `--project` is added to both.
- Destructive: these commands delete the service account, its IAM bindings, the custom role `serviceAccountUpdater`, the Artifact Registry repository with its images, Kf and (optionally) the whole cluster. Try them in a disposable project first.
- Corrected from the official docs: the source deletes the service account first and then removes `roles/iam.serviceAccountAdmin` and `roles/monitoring.metricWriter` with `gcloud projects remove-iam-policy-binding "${CLUSTER_PROJECT_ID}" --member="serviceAccount:${CLUSTER_NAME}-sa@..."` — https://docs.cloud.google.com/migrate/kf/docs/2.11/install#clean_up. "Bindings for deleted principals get a `deleted:` prefix (service accounts also `?uid=numeric-id`)." (https://docs.cloud.google.com/iam/docs/allow-policies, `gcp-foundation`), so after the deletion the `serviceAccount:` member no longer names those bindings; the example removes the bindings first. The install steps (see [install.md](./install.md)) never grant `roles/iam.serviceAccountAdmin`, and they grant `roles/logging.logWriter`, which the source's clean-up leaves in place; the removals follow the project roles that the install steps grant (`roles/monitoring.metricWriter`, `roles/logging.logWriter`, `roles/iam.serviceAccountViewer`).
- The install steps bind the custom role `serviceAccountUpdater` and `roles/iam.workloadIdentityUser` on the service account itself, so those bindings go away with the account; the `roles/artifactregistry.writer` binding is on the repository and goes away with it.
- Adapted from the official docs: the install steps create the custom role with `gcloud iam roles create serviceAccountUpdater --project="${CLUSTER_PROJECT_ID}"`, which the source's clean-up keeps. The example deletes it with `gcloud iam roles delete ROLE_ID --project=PROJECT_ID`; `gcloud iam roles undelete ROLE_ID --project=PROJECT_ID` restores a deleted custom role (https://docs.cloud.google.com/iam/docs/creating-custom-roles, `gcp-foundation`). Not confirmed: whether `gcloud iam roles create serviceAccountUpdater` succeeds again in the same project after the deletion; if it fails on a reinstall, restore the role with `undelete` instead.
- The uninstall patch contains `'enabled': false, }` with a trailing comma exactly as the source writes it; kept verbatim.
- The uninstall patch replaces the whole `/spec/kf` value with `enabled: false`, so the `config` settings (container registry, secrets) are removed with it; set them again when you reinstall.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/install#clean_up (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [install.md](./install.md)
- [install-kf-and-dependencies.md](./install-kf-and-dependencies.md)
