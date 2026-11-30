---
source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/execute-the-migration-plan
---

# Generate migration artifacts, Linux system containers, clean up and usage statistics

After you customize the migration plan, `m2c generate` writes the artifacts used to deploy the workloads: one or more Dockerfiles, one or more Kubernetes deployment specs and a Skaffold configuration that builds and deploys all generated images in a single step. For Linux applications, a prebuilt Linux system container acts as a bootloader for the services the application needs. This page also covers cleaning up the local machine and the usage-statistics setting.

Skaffold notice (Migrate to Containers Windows build page, https://docs.cloud.google.com/migrate/containers/docs/windows/build-container-image): "Skaffold will be removed from gcloud CLI releases after January 15, 2027. Going forward, Skaffold can be installed following the instructions in the Installing Skaffold documentation." (https://skaffold.dev/docs/install/) "On January 29, 2027 the Skaffold GitHub repository will be archived. All existing releases will remain available to users."

## Signature / Usage

### Generate migration artifacts

```bash
./m2c generate -i ANALYSIS_PATH -o OUTPUT_ARTIFACTS_PATH
```

For WebSphere workloads also pass the `binaryAppScanner.jar` that you set up when you created the migration plan (it is at `/tmp/wamt/binaryAppScanner.jar` if you specified `/tmp` as the target directory):

```bash
./m2c generate \
  -i ANALYSIS_PATH \
  -o OUTPUT_ARTIFACTS_PATH \
  --volume PATH_TO_BINARYAPPSCANNER:/binaryAppScanner.jar
```

### Linux system container Dockerfile

Migrate to Containers discovers the source application files and processes and generates a Dockerfile, a Kubernetes manifest and a Skaffold configuration. A Linux system container Dockerfile usually looks similar to the following:

```dockerfile
# Please refer to the documentation:
# https://cloud.google.com/migrate/anthos/docs/dockerfile-reference

FROM us-docker.pkg.dev/migrate-modernize-public/modernize-plugins-prod/service-manager-runtime:1.0.0 as service-manager-runtime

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

ENTRYPOINT ["/ko-app/service-manager-runtime", "start", "-c", "/.m4a/"]
```

### Clean up the local machine (Linux)

Removes the directory that contains the copy of the source machine file system (`PATH_TO_COPIED_FILESYSTEM` is the copied file system directory):

```bash
./m2c cleanup --source PATH_TO_COPIED_FILESYSTEM
```

### Manage usage statistics

Turn off sending usage statistics:

```bash
./m2c config set deactivate_usage_reporting true
```

Turn on sending usage statistics:

```bash
./m2c config set deactivate_usage_reporting false
```

## Options / Props

### Generated artifact files

| File | Description |
|---|---|
| `deployment_spec.yaml` | The YAML file that configures your workload; use `kubectl apply` with it to deploy to another cluster such as a production or test cluster. Without a data migration it generates a `Deployment` object; with a data migration configured it generates a stateful set object |
| Dockerfile | Builds the image for your migrated VM; edit it like any other Dockerfile, for example to install a package and capture a new image, or to rebuild with the new Migrate to Containers CLI runtime after an upgrade |
| `migration.yaml` | (Linux system container) A copy of the migration plan, to verify what was done as part of the migration |
| `blocklist.yaml` | (Linux system container) The list of container services to disable based on the migration plan settings; edit to control the list of services |
| `logs.yaml` | (Linux system container) Log files detected on the source VM; data written to these files by the migrated workload is forwarded to Cloud Logging; edit to control log writing |

### Dockerfile statements that carry the VM data

| Statement | Effect |
|---|---|
| `ADD vmFiles.tar.gz /` | Adds the tar created by Migrate to Containers: the root file system of the source VM with everything provided in the filters of the migration plan, minus any folder provided in the data migration plan |
| `FROM us-docker.pkg.dev/migrate-modernize-public/modernize-plugins-prod/service-manager-runtime:1.0.0 as service-manager-runtime` | Imports the Migrate to Containers runtime from the Docker repository |
| `COPY --from=service-manager-runtime / /` | Copies the runtime into the Docker image |

## Notes

- Some plugins generate more than one Dockerfile and `deployment_spec.yaml` (for example a VM that runs several Tomcat servers at once). A Skaffold configuration is generated for all plugins.
- The runtime `/ko-app/service-manager-runtime` is an initialization system made for containers: it reads `/.m4a/services-config.yaml` and runs the specified binaries in order according to the specified run method (daemonize, not daemonize, wait for finish), and collects logs specified in `/code/config/logs/logsArtifact.yaml` and prints them to the container's `stdout`; for GKE it also ensures logs are sent to Cloud Logging.
- Maintenance: you can create a new pipeline for the application from the migrated artifacts, or keep the existing CI/CD pipeline and add steps that turn the generated executables into Linux system containers; the new image includes the Migrate to Containers runtime layer, is tested, then rolled out from development or test to production.
- The Dockerfile comment link `https://cloud.google.com/migrate/anthos/docs/dockerfile-reference` is part of the official sample; the path uses the earlier `anthos` naming.
- `cleanup` is supported on Linux machines only. On a Windows machine, manually remove all the disk images on the local machine.
- Usage statistics: the CLI sends pseudoanonymized usage information that helps Google prioritize modernization features; you can change the setting at any time. They are handled in accordance with the Google Cloud Privacy Notice (https://cloud.google.com/terms/cloud-privacy-notice).
- `cleanup` deletes the local copy of the file system; try the whole flow in a disposable project and directory first.
- The review page refers to the "Container Registry" for the upgraded runtime, as the source writes it.
- Deprecated: "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr.md.txt). The successor is Artifact Registry (`gcp-devops`).
- The generated Dockerfile's commented example `# RUN wget http://github.com` is kept as generated. If you add a real download, use `https://` and verify the downloaded file (for example against a published checksum) before you use it.
- Source: https://docs.cloud.google.com/migrate/containers/docs/windows/build-container-image (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0); the Skaffold notice only.
- Source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/execute-the-migration-plan (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/containers/docs/review-deployment-files (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/containers/docs/about-linux-system-containers (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/clean-up (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/usage-statistics (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [m2c-cli-create-migration-plan.md](./m2c-cli-create-migration-plan.md)
- [m2c-cli-migrate-data.md](./m2c-cli-migrate-data.md)
- [deploy-linux-application-container.md](./deploy-linux-application-container.md)
