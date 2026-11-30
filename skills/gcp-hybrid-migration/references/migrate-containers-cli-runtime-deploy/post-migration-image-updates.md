---
source: https://docs.cloud.google.com/migrate/containers/docs/post-migration-image-updates
---

# Post-migration image updates and monitoring migrated workloads

The container artifacts you generate are not only for deploying the migrated workload to the target cluster; you also need them for Day 2 maintenance operations: applying application and user-mode OS software updates, security patches, editing embedded configurations, adding or replacing files, and updating the Migrate to Containers runtime software. This page also merges the source's "Monitor migrated workloads" page (`monitoring-migrated-workloads`), covering logs and metrics for migrated workloads.

## Signature / Usage

### Review the generated Dockerfile

Maintenance uses the generated Dockerfile and the captured system image layer; combined with the Migrate to Containers runtime layer they build into an executable container image. The Dockerfile is a multi-stage build, and the generated artifacts are created with the build phase of a CI/CD pipeline in mind.

### Update the migrated workload components layer

Apply updates and modifications before the `ENTRYPOINT` directive. The example updates the `openssh` package of a container image migrated from a SUSE Enterprise Linux (SLES) VM using Cloud Build and the gcloud CLI. The generated Dockerfile includes commented examples (`RUN apt-get update`, `RUN yum update`) for other distributions.

Adapted (not in the official docs): the source shows the `RUN` line with markdown-escaped ampersands (`zypper ref -s \&\& zypper -n in openssh`), which would pass literal `\&\&` arguments to the shell; it is written here as `&&`.

```docker
FROM us-docker.pkg.dev/migrate-modernize-public/modernize-plugins-prod/service-manager-runtime:1.0.3 as service-manager-runtime

FROM scratch

# Tar containing data captured from the source VM
ADD vmFiles.tar.gz /

COPY --from=service-manager-runtime / /

ADD blocklist.yaml /.m4a/blocklist.yaml

ADD logs.yaml /code/config/logs/logsArtifact.yaml

ADD services-config.yaml /.m4a/

ADD tempfiles.yaml  /.m4a/

# If you want to update parts of the image, add your commands here.
# For example:
# RUN apt-get update
# RUN apt-get install -y \
#       package1=version \
#       package2=version \
#       package3=version
# RUN yum update
# RUN wget http://github.com

RUN zypper ref -s && zypper -n in openssh

ENTRYPOINT ["/ko-app/service-manager-runtime", "start", "-c", "/.m4a/"]
```

Then deploy the updated image to the cluster.

### Update the Migrate to Containers layer version

To update the Migrate to Containers software layer in a deployed workload image, edit the Dockerfile and change the version tag. Using the previous example, update from 1.0.3 to the hypothetical 1.0.4 by editing the `FROM` directive:

```docker
FROM us-docker.pkg.dev/migrate-modernize-public/modernize-plugins-prod/service-manager-runtime:1.0.4 as service-manager-runtime
```

After updating the Dockerfile, build a new workload container image version and apply it to existing deployments.

### View metrics and logs

In the Google Cloud console, open GKE Workloads and click the workload's name for details, including aggregate performance graphs across all Pods (Cloud Monitoring provides the tools). After you enable monitoring, open the workload's Deployment Details page and click **Container logs** on the **Logs** row to load Cloud Logging for this workload. You can view logs written to `stdout` by processes launched by `init`, the content of `var/log/syslog`, and optionally application logs written to the file system.

With `kubectl`, find the pod name (in the example `suitecrm-app-0`):

```text
kubectl get pods
NAME                       READY     STATUS    RESTARTS   AGE
csi-disk-controller-0   3/3       Running   4          4d
csi-disk-node-5t922     3/3       Running   3          4d
csi-disk-node-5tdcp     3/3       Running   3          4d
csi-disk-node-86c2t     3/3       Running   3          4d
csi-disk-node-8785n     3/3       Running   3          4d
suitecrm-app-0       1/1       Running   0          17h
```

View the pod's recent logs:

```text
kubectl logs [POD_NAME]
I0529 07:01:26.000000    12 hclog.py:48] [suitecrm-app-0] - Auto-detected template: centos
D0529 07:01:26.000000    12 hclog.py:42] [util] - SHELL OUTPUT: UNIT FILE                                     STATE
D0529 07:01:26.000000    12 hclog.py:42] [util] - SHELL OUTPUT: adservice.service                             enabled
```

## Notes

- The source also shows the Console steps and a CI/CD pipeline diagram; the original unmodified generated Dockerfile (same as above without the `RUN zypper` line) is omitted.
- You can run `bash` commands on the container with your migrated workload; the source points to its Troubleshooting topic. You can also monitor the progress of export from short-term to long-term storage with `kubectl`.
- Corrected from the official docs: `RUN zypper ref -s \&\& zypper -n in openssh` was written as `RUN zypper ref -s && zypper -n in openssh`.
- The Dockerfile example uses the `service-manager-runtime` image tags 1.0.3 and 1.0.4 as written; 1.0.4 is described by the source as hypothetical.
- The generated Dockerfile's commented example `# RUN wget http://github.com` is kept as generated. If you add a real download, use `https://` and verify the downloaded file (for example against a published checksum) before you use it.
- Distance line: `gcp-observability` holds Cloud Logging and Cloud Monitoring; `gcp-devops` holds Cloud Build; `gcp-gke` holds GKE workloads.
- Source: https://docs.cloud.google.com/migrate/containers/docs/post-migration-image-updates and https://docs.cloud.google.com/migrate/containers/docs/monitoring-migrated-workloads (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [custom-blocklist.md](./custom-blocklist.md)
- [convert-runtime.md](./convert-runtime.md)
