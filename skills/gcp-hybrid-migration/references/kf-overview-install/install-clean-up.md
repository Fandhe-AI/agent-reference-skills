---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/install#clean_up
---

# Kf install clean up

The clean-up steps of the Kf 2.11 install page. They remove all the components created in the "Create and prepare a new GKE cluster" section: the Google service account, IAM policy bindings, the container image repository, Kf itself and, optionally, the GKE cluster.

## Signature / Usage

Delete the Google service account:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud iam service-accounts delete "${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com"
```

Delete IAM policy bindings:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. The removal of `roles/iam.serviceAccountViewer` is added (see Notes).

```bash
gcloud projects remove-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
    --member="serviceAccount:${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
    --role="roles/iam.serviceAccountAdmin"
gcloud projects remove-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
    --member="serviceAccount:${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
    --role="roles/monitoring.metricWriter"
gcloud projects remove-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
    --member="serviceAccount:${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
    --role="roles/iam.serviceAccountViewer"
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
- Destructive: these commands delete the service account, its IAM bindings, the Artifact Registry repository with its images, Kf and (optionally) the whole cluster. Try them in a disposable project first.
- Source inconsistency: the IAM binding removal lists `roles/iam.serviceAccountAdmin`, but the install steps grant `projects/${CLUSTER_PROJECT_ID}/roles/serviceAccountUpdater`, `roles/monitoring.metricWriter` and `roles/logging.logWriter`; the source's clean-up removes only `roles/monitoring.metricWriter` of those. Kept as written.
- Adapted from the official docs: the install steps in this skill (see [install.md](./install.md)) bind `serviceAccountUpdater` on the service account itself, which goes away with the account, and grant `roles/iam.serviceAccountViewer` on the project; the removal of that project binding is added to the clean-up commands.
- The uninstall patch contains `'enabled': false, }` with a trailing comma exactly as the source writes it; kept verbatim.
- The uninstall patch replaces the whole `/spec/kf` value with `enabled: false`, so the `config` settings (container registry, secrets) are removed with it; set them again when you reinstall.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/install#clean_up (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [install.md](./install.md)
- [install-kf-and-dependencies.md](./install-kf-and-dependencies.md)
