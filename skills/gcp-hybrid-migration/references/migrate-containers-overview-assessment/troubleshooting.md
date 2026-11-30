---
source: https://docs.cloud.google.com/migrate/containers/docs/troubleshooting/workload-fail
---

# Troubleshooting Migrate to Containers

Workarounds for a migrated workload that does not start and for issues with the Migrate to Containers CLI (`copy` permission errors, `gcloud` authentication under `sudo`, and the `analyze` command with the Snap version of Docker).

## Signature / Usage

### Workload does not start: missing image pull permission

If the pod details show `failed to pull and unpack image` and `403 forbidden`, the service account that pulls the image (the source names the **Default Compute Engine service account**) is missing read access to the registry. For an image in Artifact Registry, grant it the Artifact Registry Reader role (`roles/artifactregistry.reader`) on the repository or the project. The source grants the **Storage Object Viewer** role instead, which applied to Google Container Registry (GCR) images; Container Registry is shut down (see Notes). Then delete the pod from your cluster; a new pod is created automatically.

### Workload does not start: `v2kServiceManager: false` (legacy runtime, not for Autopilot)

The source calls this step "Disable GKE Autopilot clusters", but `v2kServiceManager` does not change the cluster mode. With `false`, the migration uses the legacy runtime, which the Autopilot deployment page says "would not fit running on Autopilot clusters" ([deploy-autopilot.md](../migrate-containers-cli-runtime-deploy/deploy-autopilot.md)). Use this step only when you deploy the workload to a cluster that is not Autopilot. To stay on Autopilot, keep `v2kServiceManager: true` and handle the services the service manager does not support: keep them on the generated image, where they may not run, or remove them from the migration plan ([deploy-autopilot.md](../migrate-containers-cli-runtime-deploy/deploy-autopilot.md)). See Notes.

For a cluster that is not Autopilot, edit the migration plan (`MIGRATION_NAME.yaml`), save it and reinitiate the migration. `v2kServiceManager` is a field of the plan that the `migctl` steps download and upload (`migctl migration get`, `my-migration.yaml`, `migctl migration update`; see deploy-autopilot.md in the `migrate-containers-cli-runtime-deploy` category). The `m2c` CLI plan pages of this skill (`config.yaml`) show no `v2kServiceManager` field. Change:

```yaml
  v2kServiceManager: true
```

to:

```yaml
  v2kServiceManager: false
```

### CLI: copy fails with permission errors

Exclude directories that even the superuser cannot read by adding a custom filter to the filters file, for example for `/var/lib/lxcfs`:

```text
- /var/lib/lxcfs
```

Typical error:

```text
E   rsync   rsync: send_files failed to open "/var/lib/lxcfs/cgroup/blkio/blkio.reset_stats": Permission denied (13)
...
E   rsync   rsync error: some files/attrs were not transferred (see previous errors) (code 23) at main.c(1865) [generator=3.2.7]
Error: failed to copy fs from GCP VM "petclinic-springboot": failed copying vm to "/tmp/copy-1411243774": exit status 23
```

### CLI: analyze fails with the Snap version of Docker

Typical error:

```text
I       Unpacking file system...
I       Running analysis...
Error: running analysis failed: failed to run container: Error response from daemon: invalid mount config for type "bind": bind source path does not exist: PATH
```

## Options / Props

### Symptoms and fixes

| Symptom | Cause | Workaround |
|---|---|---|
| Pod shows `failed to pull and unpack image` and `403 forbidden` | Missing permissions to pull the workload image (the source names Google Container Registry (GCR)) | For Artifact Registry, grant Artifact Registry Reader (`roles/artifactregistry.reader`) to the Default Compute Engine service account (the source grants Storage Object Viewer, for GCR), then delete the pod |
| Workload does not start with Autopilot | Use of GKE Autopilot clusters is enabled by default for new migrations unless specified otherwise | On Autopilot, keep `v2kServiceManager: true` and keep or remove the services the service manager does not support; set `v2kServiceManager` to `false` (legacy runtime) and re-run the migration only for a cluster that is not Autopilot |
| `copy` fails with `Permission denied (13)` / rsync exit status 23 | Even the superuser has no read access to some directories on the source machine | Add a custom filter to exclude the directory |
| `copy` with `gcloud` fails to authenticate (`Failed to retrieve TOKEN from the Google Compute Engine metadata service`) | `gcloud` runs as the same superuser as the CLI under `sudo`, which lacks the standard user's credentials | Run `copy` using `gcloud` without `sudo` |
| `analyze` fails with `invalid mount config for type "bind"` | Snap version of Docker | Install Docker again without Snap |

## Notes

- Console check for the pull failure: in the Google Cloud console open the **Object browser** page, select your cluster, select **Pod** in **Object Kinds**, open the pod of your workload and look for the banner. The source also shows these Console steps.
- If the workload still does not start after this step, the source tells you to contact your support channel.
- The `gcloud` authentication failure prints a multi-line `gcloud auth login` / `gcloud config set account ACCOUNT` hint; the source's long error output is omitted here.
- Source inconsistency: the Autopilot section says "As of Migrate to Containers, use of GKE Autopilot clusters is enabled by default" with no version, and it points at `MIGRATION_NAME.yaml` and `v2kServiceManager`; left as written. It links to the `customizing-a-migration-plan#edit_the_migration_plan` page and to the earlier `migrate/anthos` path for re-executing a migration, not to the `m2c` CLI pages; the body names the `migctl` plan flow, where `v2kServiceManager` appears.
- Deleting the pod only replaces it; do the workaround in a disposable project first.
- Deprecated: the pull-failure workaround names Google Container Registry (GCR) and Storage Object Viewer as the source writes them, but "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr.md.txt). The successor is Artifact Registry (`gcp-devops`). The Storage Object Viewer role (`roles/storage.objectViewer`) carries no `artifactregistry.*` permission; Artifact Registry Reader (`roles/artifactregistry.reader`, "Access to read repository items.") carries `artifactregistry.repositories.downloadArtifacts` (https://docs.cloud.google.com/iam/docs/roles-permissions/storage and https://docs.cloud.google.com/iam/docs/roles-permissions/artifactregistry, retrieved 2026-11-14).
- Corrected from the official docs: the source says to add "a role called **Storage Object Viewer** to the **Default Compute Engine service account**". That role carries no `artifactregistry.*` permission, so it does not let the nodes pull from Artifact Registry; the body and table name `roles/artifactregistry.reader` for Artifact Registry images and keep Storage Object Viewer only as the source's GCR case. Granting roles is in `gcp-devops` (Artifact Registry access control) and `gcp-foundation` (IAM).
- Corrected from the official docs: the source says "Try disabling GKE Autopilot clusters and attempt to start your migration workload again." and "To disable GKE Autopilot clusters, perform these steps to set `v2kServiceManager` to `false`". The Autopilot deployment page says "When the flag is `false` the migration will use a legacy runtime which supports your service.", and its alert reads "legacy runtime will be used instead of v2k service manager, and migrated workload would not fit running on Autopilot clusters of Cloudrun."; for an unsupported service it says "you can either choose to keep the unsupported service on the generated image where it may not run or you can exclude the service by removing it from the migration plan" (https://docs.cloud.google.com/migrate/containers/docs/deploy-autopilot). The enhanced runtime overview says the simplified Linux service manager is what "lets you deploy your migrated container workloads to" GKE Autopilot clusters and Cloud Run (https://docs.cloud.google.com/migrate/containers/docs/autopilot-overview). The flag selects the runtime, not the cluster mode, so the text limits the `false` step to clusters that are not Autopilot.
- Source: https://docs.cloud.google.com/migrate/containers/docs/troubleshooting/workload-fail (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/containers/docs/troubleshooting/issues-with-m2c-cli (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [m2c-cli-copy-file-system.md](./m2c-cli-copy-file-system.md)
- [m2c-cli-prepare-and-compatibility.md](./m2c-cli-prepare-and-compatibility.md)
- [deploy-linux-application-container.md](./deploy-linux-application-container.md)
