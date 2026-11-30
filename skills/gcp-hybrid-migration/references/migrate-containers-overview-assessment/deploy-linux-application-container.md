---
source: https://docs.cloud.google.com/migrate/containers/docs/deploy-linux-application-container
---

# Deploy a Linux application container

Prepare the target cluster, choose a Docker registry and deploy the migrated Linux application container (or Linux system container) with Skaffold, which handles building, pushing and deploying. Linux, Tomcat, WebSphere, JBoss, Apache and WordPress support Skaffold artifact creation by default. Skaffold is the recommended approach but not required.

## Signature / Usage

### Build and deploy with Skaffold

Skaffold notice (Migrate to Containers Windows build page, https://docs.cloud.google.com/migrate/containers/docs/windows/build-container-image): "Skaffold will be removed from gcloud CLI releases after January 15, 2027. Going forward, Skaffold can be installed following the instructions in the Installing Skaffold documentation." (https://skaffold.dev/docs/install/) "On January 29, 2027 the Skaffold GitHub repository will be archived. All existing releases will remain available to users."

Run from the root folder of the generated artifacts, where `skaffold.yaml` is. `REPOSITORY_PATH` is the path to your artifact repository, for example `us-central1-docker.pkg.dev/PROJECT_ID/REPOSITORY_NAME`. The command builds the image, uploads it to the selected repository and deploys it to the default cluster.

```bash
skaffold run -d REPOSITORY_PATH
```

To build with Cloud Build:

```bash
skaffold run -d REPOSITORY_PATH -p cloudbuild
```

## Options / Props

### Before you begin

| Requirement | Detail |
|---|---|
| Migration | Complete the migration and have the generated artifacts; review the generated deployment files |
| Cluster | Create the cluster for the workload: zonal, regional or Autopilot |
| Access | Set up `kubectl` and connect to the cluster |
| Skaffold | Already installed in Cloud Shell; otherwise install Skaffold (https://skaffold.dev/docs/install/; see the Skaffold notice above) |
| Registry credentials | When Skaffold builds and pushes with your local Docker, configure Docker to authenticate to the Artifact Registry location, for example `gcloud auth configure-docker us-central1-docker.pkg.dev` (`gcp-devops`) |

### Docker registry choices

| Registry | Notes |
|---|---|
| Artifact Registry | Recommended, in the same project as the deployment cluster; GKE can access it by default |
| Any Docker registry that supports basic authentication | For a private registry, configure it to pull images from a private registry in Kubernetes |

## Notes

- Alternative to Skaffold: build directly with `docker build` and apply the changes with `kubectl`.
- The two source pages (Linux application container and Linux system container to a target cluster) give the same Skaffold steps; the system container page additionally lists "migrated the workload" and "reviewed the generate deployment files" as prerequisites.
- Deploying to a cluster creates billable resources: try it in a disposable project and delete the cluster afterwards. GKE is covered by `gcp-gke`, Artifact Registry and Cloud Build by `gcp-devops`.
- Adapted from the official docs: the "Registry credentials" row is not in the source; pushing to Artifact Registry with Docker needs credentials, and `gcloud auth configure-docker LOCATION-docker.pkg.dev` is the gcloud credential helper set-up (https://docs.cloud.google.com/artifact-registry/docs/docker/authentication, `gcp-devops`).
- Source: https://docs.cloud.google.com/migrate/containers/docs/windows/build-container-image (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0); the Skaffold notice only.
- Source: https://docs.cloud.google.com/migrate/containers/docs/deploy-linux-application-container (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/containers/docs/deploying-to-target-cluster (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [m2c-cli-generate-artifacts-and-cleanup.md](./m2c-cli-generate-artifacts-and-cleanup.md)
- [troubleshooting.md](./troubleshooting.md)
