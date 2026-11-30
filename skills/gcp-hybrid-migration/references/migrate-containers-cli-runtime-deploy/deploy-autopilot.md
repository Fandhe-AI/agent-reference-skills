---
source: https://docs.cloud.google.com/migrate/containers/docs/deploy-autopilot
---

# Enhanced runtime overview and deployment to GKE Autopilot clusters

The simplified Linux service manager replaces the original Linux service manager of Migrate to Containers (which relied on `sysv init` and `systemd`) with a simplified, container friendly alternative. It lets you deploy migrated container workloads to GKE Autopilot clusters and Cloud Run, and it removes the need to define a `hostpath` for `/sys/fs/cgroup` in `deployment_spec.yaml` and to create privileged containers. To deploy to Autopilot you use the same migration procedure as for the existing architecture, except that `v2kServiceManager` must be `true` in the migration plan before you generate the container artifacts and you review the new `services-config.yaml` file. This page also merges the source's "New enhanced runtime" overview (`autopilot-overview`).

## Signature / Usage

### Migrate and deploy to an Autopilot cluster

Install Migrate to Containers version 1.15.0, add a migration source and create a migration as you do with the existing runtime, then download the migration plan (represented by `AppXGenerateArtifactsFlow`), for example for a migration named "my-migration":

```bash
migctl migration get my-migration
```

Open `my-migration.yaml`. The `v2kServiceManager` flag is `true` by default. If Migrate to Containers detects a system service not supported by the service manager, it alerts you and sets the flag to `false` (the migration then uses a legacy runtime that supports your service). The alert reads:

```text
Service is not supported by v2k service manager, therefore legacy runtime
will be used instead of v2k service manager, and migrated workload would
not fit running on Autopilot clusters of Cloudrun.
```

To enable the new service manager, reset the flag to `true`:

```yaml
v2kServiceManager: true
```

Upload the edited migration plan:

```bash
migctl migration update my-migration --main-config my-migration.yaml
```

Generate and review the migration artifacts, edit `services-config.yaml` (save and rebuild the container image to apply the changes), then deploy to the Autopilot cluster using `kubectl`:

```bash
kubectl apply -f deployment_spec.yaml
```

### Example: Quickstart container on an Autopilot cluster

In step 3 of the Quickstart's "Migrating the VM", set `v2kServiceManager` to `true` in the migration plan and save it:

```yaml
v2kServiceManager: true
```

In "Deploying the migrated workload", create and connect to a GKE Autopilot cluster before you deploy the container.

Adapted (not in the official docs): added the missing `\` line continuations; the source writes each flag on its own line without them, so the shell would run them as separate commands. The subnetwork path uses the cluster's `REGION` instead of `us-central1`.

```bash
gcloud container clusters create-auto "CLUSTER_NAME" \
--project "PROJECT_NAME"  --region "REGION" --release-channel "regular" \
--subnetwork "projects/PROJECT_NAME/regions/REGION/subnetworks/default"
```

Adapted (not in the official docs): added the missing `\` line continuation; the region is passed with `--region` instead of `--zone`.

```bash
gcloud container clusters get-credentials CLUSTER_NAME \
  --region REGION --project PROJECT_NAME
```

`kubectl` needs `gke-gcloud-auth-plugin` to use the GKE credentials: check with `gke-gcloud-auth-plugin --version` and install it with `gcloud components install gke-gcloud-auth-plugin` (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, `gcp-gke`).

### Readiness probe of the simplified Linux service manager

When you enable the simplified Linux service manager, no readiness probe is added to `deployment_spec.yaml` (the current runtime adds one). An HTTP readiness probe is recommended. You can add the simplified Linux service manager readiness probe to the container in `deployment_spec.yaml` (under `spec.template.spec.containers[]`; the source says "to your Service definition", but a Kubernetes Service has no probes), but it might return a false negative result:

Adapted (not in the official docs): the command is split into two list items, `/.m4a/gamma` and `status`. An `exec` probe runs the first item as the program and the rest as its arguments, so `/.m4a/gamma status` in one item names a program that does not exist.

```yaml
readinessProbe:
  exec:
    command:
    - /.m4a/gamma
    - status
```

## Options / Props

### Workloads the simplified Linux service manager works best with

| Image | Operating system | Services |
|---|---|---|
| Compute Engine Ubuntu 12.04 | Ubuntu 12.04 | apache2 |
| Compute Engine Ubuntu 14.04 | Ubuntu 14.04 | redis, mysql, apache2 |
| Compute Engine Ubuntu 18.04 | Ubuntu 18.04 | apache2, mysql, redis-server, tomcat |
| RHEL SAP 7.4 | Red Hat | httpd |
| Bitnami | Ubuntu | bitnami |
| Compute Engine Memcached image | Debian 10.9 | bitnami |
| Compute Engine Marketplace wordpress | Debian 9.13 | apache2, mysql, php |
| Compute Engine Marketplace tomcat | Debian 9.13 | tomcat8 |
| Compute Engine Marketplace jenkins | Debian 10.9 | apache2, jenkins |
| Compute Engine Marketplace moodle | Debian 9.13 | apache2, mysql, php7.4 fpm, phpsessionclean |
| Compute Engine Marketplace Odoo | Debian 9.13 | odoo, nginx |
| Compute Engine Marketplace Opencart | Debian 9.13 | apache2, mysql, php7.0 fpm, supervisor, mariadb |
| Compute Engine Marketplace Erpnext | Debian 10.9 | nginx, redis-server, supervisor, mariadb |
| Compute Engine Marketplace wildfly | Debian 10.10 | wildfly, cron |

### Version history

| Version | Changes |
|---|---|
| 1.9.0 | Released for general availability, no longer in Public Preview; the procedure to convert existing container workloads to support Autopilot changed (edit both the Dockerfile and `deployment_spec.yaml`); `config.yaml` renamed to `services-config.yaml`. |
| 1.8.1 | Originally released in Public Preview as part of version 1.8. No longer set an annotation in the migration plan to enable it (set `v2kServiceManager`); `HC_GAMMA_RUNTIME` renamed to `HC_V2K_SERVICE_MANAGER`; `prestart` and `poststart` entries in `services-config.yaml` are populated automatically; environment variables can be specified at global or application level; logging support to customize log data written to Cloud Logging. |

## Notes

- Autopilot is supported for GKE clusters but is not supported for GKE Enterprise clusters. Cloud Run needs a stateless container workload (see "Developing your service" in the Cloud Run docs); the simplified Linux service manager also resolves compatibility issues with Kubernetes plugins.
- Prior to Migrate to Containers 1.10, use of the enhanced Linux service manager was disabled by default. With 1.9 or older, set `v2kServiceManager` to `true` in `my-migration.yaml`; if it is disabled for you, check `services.yaml` for comments about services that may not work with the new runtime, and contact your support channel to include any disabled service. If you control the migration with CRD files, set `v2kServiceManager` to `true` in the `AppXGenerateArtifactsFlow` CRD. You can keep an unsupported service in the image (where it may not run) or remove it from the migration plan.
- `services-config.yaml` is only created for a new migration with 1.15.0, not when you convert an existing migration. The simplified Linux service manager creates a Unix socket at `/dev/log` for syslog and forwards messages to `stdout` so Kubernetes records them as container logs.
- `systemd` limitations: service types `simple`, `exec` and `notify` are treated as `exec` (started when `exec` succeeds); notify sockets are supported for `sd_notify()` `READY=1` messages only; socket type unit files are not supported (sockets and their environment variables are not created).
- Source inconsistency: the services-config page (https://docs.cloud.google.com/migrate/containers/docs/services-config) says "`notify`: Same as `exec` except that for `systemd` the `NOTIFY_SOCKET` environment variable is not set so `sd_notify systemd` calls do not work.", while the enhanced runtime overview (https://docs.cloud.google.com/migrate/containers/docs/autopilot-overview) says "Notify sockets are supported for `sd_notify()` for `READY=1` messages only." and "If needed, you can provide other readiness checks. For example, HTTP check or other types of check." Do not rely on `sd_notify` for the readiness of a `notify` service; use another readiness check.
- Corrected from the official docs: the source shows the probe as `command:` / `- /.m4a/gamma status` and says to add it "to your Service definition". In a Kubernetes `exec` probe, `command` is the command line to run as a list of program and arguments (https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/), and probes belong to a container, not to a Service; the example splits the command and the text places it in the container spec.
- `migctl`: the migration steps on this page use the `migctl` commands the source shows for Migrate to Containers 1.15.0 (install: https://docs.cloud.google.com/migrate/containers/docs/install-overview), not the `m2c` CLI used on the other pages of this skill. The `m2c` CLI plan pages (`config.yaml`) show no `v2kServiceManager` field, and the sources document no `m2c` equivalent of these steps.
- With workload identity enabled on a cluster that is both processing and deployment cluster (for example on Google Distributed Cloud), configure the deployment environment and any init services accordingly, as described in the "Deploying a Linux workload to a target cluster" page.
- Corrected from the official docs: `gcloud container clusters create-auto "CLUSTER_NAME"` followed by lines starting `--project ...`, and `gcloud container clusters get-credentials CLUSTER_NAME` followed by `  --zone REGION --project PROJECT_NAME`, had no `\` continuations (the `--zone` flag is corrected below).
- Corrected from the official docs: the subnetwork path was `projects/PROJECT_NAME/regions/us-central1/subnetworks/default` while the cluster is created in `--region "REGION"`; subnets are regional resources (https://docs.cloud.google.com/vpc/docs/vpc, `gcp-networking`), so the path uses `REGION`. The get-credentials command passed the region as `--zone REGION`; in gcloud 593.0.0 `--zone` is the "Compute zone (e.g. us-central1-a) for a zonal cluster" and `--region` the "Compute region (e.g. us-central1) for a regional cluster" (`gcloud container clusters get-credentials`, `gcp-gke`), and `gcloud container clusters create-auto` gives its `--region` the same description ("for a regional cluster"), so the command uses `--region REGION`.
- Before you begin, the source points to a fit assessment tool that you run on a VM workload to determine its fit for migration to a container ("Using the fit assessment tool").
- Try the cluster creation in a disposable project first (Autopilot clusters are billed).
- Distance line: `gcp-gke` holds GKE and Autopilot clusters; `gcp-run` holds Cloud Run.
- Adapted from the official docs: the source does not mention `gke-gcloud-auth-plugin`; the GKE cluster access page says "`kubectl` and other clients require `gke-gcloud-auth-plugin`" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, `gcp-gke`), so the prerequisite is added next to `get-credentials`.
- Source: https://docs.cloud.google.com/migrate/containers/docs/deploy-autopilot and https://docs.cloud.google.com/migrate/containers/docs/autopilot-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploy-run.md](./deploy-run.md)
- [services-config.md](./services-config.md)
- [convert-runtime.md](./convert-runtime.md)
