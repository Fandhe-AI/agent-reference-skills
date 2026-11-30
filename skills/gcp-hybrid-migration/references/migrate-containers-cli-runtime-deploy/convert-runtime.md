---
source: https://docs.cloud.google.com/migrate/containers/docs/convert-runtime
---

# Upgrade container workloads for enhanced runtime

If you have existing container workloads created using Migrate to Containers versions 1.7.x and 1.8.x, you can convert them to use the simplified Linux service manager, which lets you run these containers on GKE Autopilot clusters. Converting a container workload created by using Migrate to Containers versions previous to 1.7.0 is not supported. The conversion edits the Dockerfile and the `deployment_spec.yaml` file created by the original migration.

## Signature / Usage

### What changes

- Dockerfile: set the Migrate to Containers version to 1.15.0, insert two `ADD` commands to copy the `logs.yaml` file to the container image, and insert a `RUN` command for the `servicemanager_generate_config` utility.
- `deployment_spec.yaml`: delete the `hostPath` and `volumeMounts` definitions for `/sys/fs/cgroup`, the `securityContext` definition and the `readinessProbe` definition. You can leave the `mountPath` and `configMap` definitions for `logs-config`, however logging does not currently work with the simplified Linux service manager. Other source pages describe logging with the simplified Linux service manager through `logs.yaml`, which the two `ADD` commands copy into the image; the Linux plan page says that if `logs.yaml` exists, the `ConfigMap` logging settings are ignored (see Notes).
- Stateful workloads (`StatefulSet`) often mount additional volumes in `spec.template.spec.containers[].volumeMounts`: retain those `volumeMounts` definitions and remove only the ones for `/sys/fs/cgroup`.

### Convert a stateless workload

Edit the Dockerfile in the directory that contains your existing migration artifacts, including `deployment_spec.yaml`:

```text
...
# Set the product version to 1.15.0:
FROM anthos-migrate.gcr.io/v2k-run-embedded:v1.15.0 as migrate-for-anthos-runtime

...

ADD blocklist.yaml /.m4a/blocklist.yaml
# Insert the ADD commands to copy the `logs.yaml` file to the container image:
ADD logs.yaml /code/config/logs/logsArtifact.yaml
ADD logs.yaml /code/config/logs/logs.yaml

# Insert the RUN command for servicemanager_generate_config:
RUN /servicemanager_generate_config build-all -o /.m4a/

# Migrate to Containers image includes entrypoint
ENTRYPOINT [ "/.v2k.go" ]
```

Open `deployment_spec.yaml` and delete the indicated lines (the `...` line stands for the omitted lines between `metadata` and the Pod template `spec`, `spec.template.spec`):

```text
apiVersion: apps/v1
kind: Deployment
metadata:
  creationTimestamp: null
  name: IMAGE_NAME
     ...
    spec:
      containers:
      - image: gcr.io/PROJECT_NAME/IMAGE_NAME:LABEL
        name: IMAGE_NAME
# Delete the following lines:
        readinessProbe:
          exec:
            command:
            - /code/ready.sh
        resources: {}
        securityContext:
          privileged: true
        volumeMounts:
        - mountPath: /sys/fs/cgroup
          name: cgroups
        - mountPath: /code/config/logs
          name: logs-config
      volumes:
      - hostPath:
          path: /sys/fs/cgroup
          type: Directory
        name: cgroups
      - configMap:
          name: suitecrm-crddefault-logs
        name: logs-config
# Stop the delete here.
```

If you are using Migrate to Containers 1.10 or later, skip the next step. Otherwise add the `HC_V2K_SERVICE_MANAGER` environment variable:

```yaml
spec:
  containers:
  - image: gcr.io/PROJECT_NAME/IMAGE_NAME:LABEL
    name: IMAGE_NAME
# Add the following lines:
    env:
      - name: HC_V2K_SERVICE_MANAGER
        value: "true"
```

Ensure the target cluster has read access to the Docker image registry, then build and push the updated image with an updated version tag to an Artifact Registry repository (allow enough time for the build to finish; the image is in the current directory). `LOCATION` is the repository location and `REPOSITORY` the repository name. Set the `image:` of the container in `deployment_spec.yaml` to the same path before you deploy:

Adapted (not in the official docs): the image is tagged with an Artifact Registry path, `LOCATION-docker.pkg.dev/PROJECT_NAME/REPOSITORY/IMAGE_NAME:LABEL`, instead of `gcr.io/PROJECT_NAME/IMAGE_NAME:LABEL`, because Container Registry is shut down.

```bash
gcloud builds submit --timeout 4h --tag LOCATION-docker.pkg.dev/PROJECT_NAME/REPOSITORY/IMAGE_NAME:LABEL .
```

Deploy the container and view the pods (loading the nodes and pulling the image might take a few minutes):

```bash
kubectl apply -f deployment_spec.yaml
```

```bash
kubectl get pods
```

### Convert a stateful workload

Edit the Dockerfile exactly as for a stateless workload, then locate the three sections of `deployment_spec.yaml` and delete only the indicated lines (remove only the `volumeMounts` and `volumes` definitions for `cgroups`). The data volume names in your generated file differ from the example; keep each remaining `volumeMounts[].name` equal to the `name` of a remaining `volumes` entry, as the `cgroups` mount and volume are paired here:

Adapted (not in the official docs): the retained data volume is named `data-pvc-0-1b12-d0af-48b3-9f5e-6c25fa5`, the name its `volumeMounts` entry refers to; `claimName` is unchanged. `containers` and `volumes` are nested under `spec.template.spec`, the Pod template of the StatefulSet.

```text
apiVersion: apps/v1
kind: StatefulSet
...
spec:
  ...
  template:
    spec:
      containers:
      - image: gcr.io/PROJECT_NAME/IMAGE_NAME:LABEL
        name: IMAGE_NAME
# Delete the following lines:
        readinessProbe:
          exec:
            command:
            - /code/ready.sh
        resources: {}
        securityContext:
          privileged: true
# Stop the delete here.
        volumeMounts:
# Delete the following lines:
        - mountPath: /sys/fs/cgroup
          name: cgroups
# Stop the delete here.
        - mountPath: /opt/suitecrm-7.10.5-0/mysql/data
          name: data-pvc-0-1b12-d0af-48b3-9f5e-6c25fa5
          subPath: opt/suitecrm-7.10.5-0/mysql/data
      volumes:
# Delete the following lines:
      - hostPath:
          path: /sys/fs/cgroup
          type: Directory
        name: cgroups
# Stop the delete here.
      - name: data-pvc-0-1b12-d0af-48b3-9f5e-6c25fa5
        persistentVolumeClaim:
          claimName: data-pvc-0-1a2-d0af-48b3-9f5e-605fa5
```

If you are using Migrate to Containers 1.10 or later, skip the `HC_V2K_SERVICE_MANAGER` step; otherwise add the same `env` entry shown for the stateless case (the source shows it again between the container `image` / `name` lines and the `volumeMounts`). Then build the image (`gcloud builds submit`), deploy (`kubectl apply -f deployment_spec.yaml`) and view the pods (`kubectl get pods`) with the same commands as above.

### Update services after conversion

Edit the Dockerfile so that `servicemanager_generate_config` updates the service configuration in `/.m4a/` inside the image based on changes made in `/etc/systemd` on the migrated workload. The source calls this file `services-config.yaml`; it is the configuration that `RUN /servicemanager_generate_config build-all -o /.m4a/` wrote during the conversion, not a `services-config.yaml` artifact file (the conversion does not create one, see Notes). Add the `servicemanager_generate_config` command directly to the Dockerfile; do not try to run it inside the container workload.

In the Dockerfile, replace the `build-all` line with `RUN /servicemanager_generate_config update -u /.m4a/` (see the options table; the source shows the full Dockerfile). Rebuild with the same `gcloud builds submit` command and a new `LABEL`, then deploy the newly built image. `IMAGE_NAME` here is the Deployment name and the container name in `deployment_spec.yaml` (both are `IMAGE_NAME` in the spec above); for a stateful workload, use `statefulset/` with the StatefulSet and container names in your `deployment_spec.yaml`:

Adapted (not in the official docs): the deprecated `--record` flag is removed; the Deployment and container names are the `IMAGE_NAME` of `deployment_spec.yaml` instead of `myWorkload` and `my-app`, and the image is the Artifact Registry path used in the build.

```bash
kubectl set image deployment/IMAGE_NAME IMAGE_NAME=LOCATION-docker.pkg.dev/PROJECT_NAME/REPOSITORY/IMAGE_NAME:LABEL
```

### Add services after conversion

This example adds the `redis-server` service; add one `RUN /servicemanager_generate_config` command per service:

```text
...
FROM anthos-migrate.gcr.io/v2k-run-embedded:v1.15.0 as migrate-for-anthos-runtime

...

ADD blocklist.yaml /.m4a/blocklist.yaml

# This example adds the redis-server service.
# Add the following lines to install redis-server.
RUN apt-get update && apt-get -y install redis-server

# Use the servicemanager_generate_config add command to add
# redis-server to the configuration:
RUN /servicemanager_generate_config add redis-server -u /.m4a/

# Migrate to Containers image includes entrypoint
ENTRYPOINT [ "/.v2k.go" ]
```

## Options / Props

### servicemanager_generate_config syntax

| Option | Description |
|---|---|
| `build-all -o /.m4a/` | Rebuilds the migration and writes the configuration to the `m4a` directory. Do not change the name of the directory. Use this form when you first convert your migration to use the simplified Linux service manager. |
| `update -u /.m4a/` | Update the list of existing services in the `m4a` directory. Do not change the name of the directory. |
| `add SERVICE_NAME -u /.m4a/` | Add service name to the migration and writes the configuration to the `m4a` directory. Do not change the name of the directory. To add multiple services, add multiple `RUN /servicemanager_generate_config` commands, one per service. |

## Notes

- Applying the deployment spec to an Autopilot cluster without the required `deployment_spec.yaml` changes produces the error: "Trying to run without root privileges is not possible. Did you try to use the new runtime? In that case please pass the environment variable HC_V2K_SERVICE_MANAGER=true to the pod".
- Applies to Migrate to Containers 1.7.x and 1.8.x workloads converted to version 1.15.0; the `services-config.yaml` file is created only for a new migration with 1.15.0, not by this conversion.
- The source repeats the stateless Dockerfile edit for the stateful case, the `env` block for the stateful case, the `update` Dockerfile example and the build / deploy / `kubectl get pods` commands for each procedure; those blocks are omitted here.
- Try the conversion, `kubectl apply` and `kubectl set image` in a disposable project and cluster first.
- Corrected from the official docs: the source writes `kubectl set image deployment/myWorkload my-app=gcr.io/PROJECT_NAME/IMAGE_NAME:LABEL --record`. kubectl v1.33.9 prints "Flag --record has been deprecated, --record will be removed in the future" for it, so the flag is removed. The spec on this page names the Deployment and its container `IMAGE_NAME`; against such a spec, kubectl v1.33.9 (`kubectl set image --local -f`) returns `error: unable to find container named "my-app"`, so the example uses `deployment/IMAGE_NAME IMAGE_NAME=...`.
- Deprecated: the source says "Build the updated image and push to Container Registry" and tags the image `gcr.io/PROJECT_NAME/IMAGE_NAME:LABEL`, but "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr.md.txt). The successor is Artifact Registry (`gcp-devops`).
- Corrected from the official docs: the source builds with `gcloud builds submit --timeout 4h --tag gcr.io/PROJECT_NAME/IMAGE_NAME:LABEL .` and deploys `gcr.io/PROJECT_NAME/IMAGE_NAME:LABEL`; writing to Container Registry is unavailable, so the build and `kubectl set image` examples use the Artifact Registry Docker path `LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY/IMAGE:TAG` (https://docs.cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling, `gcp-devops`). The `image:` lines in the `deployment_spec.yaml` fragments show the existing workload as the source writes them; change them to the new path.
- Source inconsistency: this page says "logging does not currently work with the simplified Linux service manager", while the enhanced runtime overview (https://docs.cloud.google.com/migrate/containers/docs/autopilot-overview) lists for version 1.8.1 "Added logging support that lets you customize log data written to Cloud Logging", and the Linux migration plan page (https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/linux/customizing-a-migration-plan) says that if `logs.yaml` exists, `ConfigMap` logging settings are ignored. The conversion copies `logs.yaml` into the image (`ADD logs.yaml /code/config/logs/logsArtifact.yaml`).
- Distance line: `gcp-gke` holds GKE Autopilot clusters; `gcp-devops` holds Cloud Build.
- Corrected from the official docs: the stateful spec mounts `name: data-pvc-0-1b12-d0af-48b3-9f5e-6c25fa5` under `volumeMounts` but defines the volume as `- name: data-pvc-2-d0af-48b3-9f5e09c25fa5` (with `claimName: data-pvc-0-1a2-d0af-48b3-9f5e-605fa5`), so after the `cgroups` lines are deleted the data mount refers to no volume in the spec; the `cgroups` mount and volume in the same spec share the name `cgroups`. The example renames the volume to the mount's name and keeps the `claimName`.
- Corrected from the official docs: the source says stateful workloads "mount additional volumes by using the `StatefulSet` in `spec.containers.volumeMounts`", and its stateful excerpt shows, after a `...` line, `spec:` at the left margin with `containers:` and `volumes:` directly under it and no `template:`. A StatefulSet's containers and volumes are in its Pod template (`spec.template.spec`), as in the StatefulSet example on https://docs.cloud.google.com/migrate/containers/docs/mounting-external-volumes, so the text names `spec.template.spec.containers[].volumeMounts` and the excerpt is nested under `spec.template.spec`.
- Source: https://docs.cloud.google.com/migrate/containers/docs/convert-runtime (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploy-autopilot.md](./deploy-autopilot.md)
- [services-config.md](./services-config.md)
- [mounting-external-volumes.md](./mounting-external-volumes.md)
