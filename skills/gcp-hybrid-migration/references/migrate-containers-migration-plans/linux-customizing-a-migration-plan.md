---
source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/linux/customizing-a-migration-plan
---

# Customize migration plan for Linux VMs

Review and optionally edit the Migrate to Containers (`m2c` CLI) migration plan before you execute the migration. The plan is used to extract the workload's container artifacts from the source Linux VM and to generate the Kubernetes deployment files. This page covers the filters, image name, `systemServices`, `endpoints`, `nfsMounts`, `logPaths` and health probes sections.

## Signature / Usage

### Find the plan and exclude content

After the file system is copied and analyzed, the plan is at `ANALYSIS_OUTPUT_PATH/config.yaml`. `filters` holds rsync filter rules processed in YAML order; a leading minus sign excludes the item.

```yaml
global:
  # Files and directories to exclude from the migration, in rsync format.
  filters:
    - "- *.swp"
    - "- /etc/fstab"
    - "- /boot/"
    - "- /tmp/*"
    - "- /var/log/*.log*"
    - "- /var/log/*/*.log*"
    - "- /var/cache/*"

  ## The data folders below are too large to be included in the docker image.
  ## Consider uncommenting and placing them under either the global filters
  ## or the data folder section.
    # - '- /a' # (1.8GB, last access 2022-02-02 10:50:30, last modified 2020-02-02 10:50:30)
    # - '- /a/c' # (1.8GB, last access 2022-02-02 10:50:30, last modified 2020-02-02 10:50:30)

  ## Sparse files will fail the run of a docker image. Consider excluding the below
  ## detected files and any other sparse files by uncommenting and placing them in
  ## the global filters section, or export them to a persistent volume by specifying
  ## them in the data folder section.
    # - '- /a/b' # (1.8GB, last access 2022-02-02 10:50:30, last modified 2020-02-02 10:50:30)
    # - '- /a/d' # (1.8GB, last access 2022-02-02 10:50:30, last modified 2020-02-02 10:50:30)
```

### Set the image name

```yaml
image:
     # Review and set the name for runnable container image.
     name: linux-system
```

### Disable services

To disable a service, set `enabled` to `false`. You can also add services Migrate to Containers does not list (for example operating-system services such as `cron`).

```yaml
systemServices:
- enabled: true
  name: service1
  probed: false
- enabled: false
  name: service2
  probed: false
- enabled: false
  name: cron
  probed: false
```

Executing the migration writes `blocklist.yaml` with the services to disable:

```yaml
service_list:
- name: disabled-services
  services:
  # Because you used systemServices above to disabled service2 and cron:
  - service2
  - cron
```

### Customize service endpoints

Find listening ports on the source VM:

```text
sudo netstat --programs --listening --tcp --udp [--sctp]
```

Endpoint definition and a detected example (names combine the source VM name with the program name; duplicates get a `-2` style counter suffix):

```yaml
endpoints:
- port: PORT_NUMBER
  protocol: PORT_PROTOCOL
  name: PORT_NAME
```

```yaml
endpoints:
  - port: 80
    protocol: HTTP
    name: backend-server-nginx
  - port: 6379
    protocol: TCP
    name: backend-server-redis
```

### Customize NFS mounts

Generated from `fstab`; entries are disabled by default. Set `enabled` to `true` to generate volumes, volumeMounts, PersistentVolume and PersistentVolumeClaim in `deployment_spec.yaml`.

```yaml
nfsMounts:
- mountPoint: /mnt/test
  exportedDirectory: /vol1
  nfsServer: 10.49.232.26
  mountOptions:
     - rw
     - hard
  enabled: false
```

### Customize logging to Cloud Logging

`logPaths` is turned into `logs.yaml` when artifacts are generated.

```text
deployment:
    ...
    logPaths:
    - appName: tomcat
      globs:
      - /var/log/tomcat*/catalina.out
```

```yaml
logs:
  tomcat:
  - /var/log/tomcat*/catalina.out
```

### Health probes

Default probe configuration added after discovery; remove the `probes` section to disable probes. The liveness probe calls `/ko-app/service-manager-runtime /probe` by absolute path, while the readiness probe calls `gamma /probe` by bare name; the source does not say where `gamma` is in the generated image. If the readiness probe fails with an executable-not-found error and the pods never become Ready, check the probe command in the generated `deployment_spec.yaml` before you deploy.

```yaml
deployment:
  probes:
    livenessProbe:
      exec:
        command:
        - /ko-app/service-manager-runtime
        - /probe

    readinessProbe:
      exec:
        command:
        - gamma
        - /probe
      initialDelaySeconds: 60
      periodSeconds: 5

image:
  # Disable system services that do not need to be executed at the migrated workload containers.
  # Enable the 'probed' property to include system services in the container health checks.
  systemServices:
  - enabled: true
    name: apache2
    probed: true
  - enabled: true
    name: atd
    probed: false
```

## Options / Props

| Item | Description |
|------|-------------|
| Docker image size | Files larger than 1 GB are flagged in the YAML; Docker images greater than 15 GB are at risk of failure during migration |
| `filters` | rsync filter rules; `-` prefix excludes |
| `systemServices[].enabled` / `probed` | `enabled: false` disables the service; `probed: true` includes it in container health checks (all probing is disabled by default) |
| `endpoints[].protocol` | Plan value: HTTP, HTTPS, TCP or another protocol; a generated `Service` port with `protocol: HTTP` must be changed to `TCP` before you apply it (see Notes) |
| `nfsMounts[]` | `mountPoint`, `exportedDirectory`, `nfsServer`, `mountOptions`, `enabled`; NFS mounts for `/sys` and `/dev` and types other than `nfs` / `nfs4` are ignored |
| Probe mechanisms | Exactly one of `exec` (exit code 0), `grpc` (alpha), `httpGet` (status >= 200 and < 400), `tcpSocket` (port open); the Linux plan enables `exec` by default |

## Notes

- Source: https://docs.cloud.google.com/migrate/containers/docs/windows/build-container-image (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0); the Skaffold notice only.
- Source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/linux/customizing-a-migration-plan (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applies to Linux VMs migrated with the `m2c` CLI. Windows, Tomcat, WebSphere and WordPress have separate pages in this category.
- Logging via `logs.yaml` overrides ConfigMap-based logging from earlier releases: if `logs.yaml` exists, `ConfigMap` logging settings are ignored. You can edit `blocklist.yaml` directly after generating the artifacts and then build and deploy with Skaffold. Skaffold notice (Migrate to Containers Windows build page, https://docs.cloud.google.com/migrate/containers/docs/windows/build-container-image): "Skaffold will be removed from gcloud CLI releases after January 15, 2027. Going forward, Skaffold can be installed following the instructions in the Installing Skaffold documentation." (https://skaffold.dev/docs/install/) "On January 29, 2027 the Skaffold GitHub repository will be archived. All existing releases will remain available to users." If you edit `logs.yaml` directly and then regenerate the artifacts, you have to reapply your edits to `logs.yaml`; edits made in the migration plan are reflected in `logs.yaml` every time you generate the artifacts.
- NFS servers must be reachable from the deployment cluster; this is not validated, and a container with a connectivity issue cannot start.
- Source inconsistency: the section titled "Set Linux v2kServiceManager health probes" says "your Tomcat web server's migration plan" in its text.
- Source inconsistency: the default probes call `/ko-app/service-manager-runtime` (liveness) and `gamma` (readiness); the enhanced runtime overview (https://docs.cloud.google.com/migrate/containers/docs/autopilot-overview) writes its readiness probe as `/.m4a/gamma status`. Not confirmed: whether `gamma` is on the `PATH` of the generated image. The block is kept as the source shows the generated plan.
- The source also shows the generated `Service`, `volumeMounts`, PersistentVolume and PersistentVolumeClaim output, the `fstab` input, and the log line format; they are omitted here. The generated `Service` sample uses `protocol: HTTP`, which Kubernetes does not accept for a Service; it is left out rather than copied.
- Distance: `gcp-gke` covers GKE and Skaffold-based deployment; `gcp-observability` covers Cloud Logging.

## Related

- [tomcat-customizing-a-migration-plan.md](./tomcat-customizing-a-migration-plan.md)
- [windows-customizing-a-migration-plan.md](./windows-customizing-a-migration-plan.md)
- [wordpress-customizing-a-migration-plan.md](./wordpress-customizing-a-migration-plan.md)
