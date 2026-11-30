---
source: https://docs.cloud.google.com/migrate/containers/docs/getting-started
---

# Migrate to Containers overview

Migrate to Containers modernizes traditional applications away from virtual machine (VM) instances into native containers that run on Google Kubernetes Engine (GKE) or Cloud Run. Source VMs can run on VMware or Compute Engine. It supports modernization of IBM WebSphere, JBoss, Apache, Tomcat, WordPress and Windows IIS applications, as well as containerisation of Linux-based applications. The Migrate to Containers CLI (`m2c`) is a lightweight tool that runs on your local machine and generates artifacts that you can deploy to GKE or Cloud Run; its offline mode performs migrations of Linux-based workloads on your local network without pulling resources from the internet at run time.

## Signature / Usage

### Generate artifacts (the Generate phase of the CLI)

Snippet taken from https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/execute-the-migration-plan

```bash
./m2c generate -i ANALYSIS_PATH -o OUTPUT_ARTIFACTS_PATH
```

## Options / Props

### Migration targets

| Target | Notes |
|---|---|
| Google Kubernetes Engine (GKE) and Autopilot clusters | Also GKE Enterprise clusters |
| Cloud Run | Managed platform that runs stateless containers using web requests or Pub/Sub events; the simplified Linux service manager deploys migrated container workloads on it |

### Migrate to Containers CLI steps

| Step | Phases / contents |
|---|---|
| Transformation | Five phases: Copy (copy the file system of the target machine to the local machine); Analyze (analyze the file system to create a migration plan); Edit (edit the plan to modify the migration outputs); Generate (generate artifacts such as Docker files, Docker contexts, Kubernetes deployment files and Skaffold configuration); Migrate data (copy the data files into persistent volumes; optional) |
| Workload deployment | Deploy migrated container workloads on any GKE or GKE Enterprise cluster meeting the minimum requirements. Artifacts can include one or more Dockerfiles, one or more Kubernetes deployment specs and a Skaffold configuration file |
| Maintenance | Optimization and maintenance after migration. The extracted workload content and the generated Dockerfile can be integrated in a CI/CD pipeline for image-based maintenance |

Skaffold notice (Migrate to Containers Windows build page, https://docs.cloud.google.com/migrate/containers/docs/windows/build-container-image): "Skaffold will be removed from gcloud CLI releases after January 15, 2027. Going forward, Skaffold can be installed following the instructions in the Installing Skaffold documentation." (https://skaffold.dev/docs/install/) "On January 29, 2027 the Skaffold GitHub repository will be archived. All existing releases will remain available to users."

### Benefits of containers

| Benefit | Description |
|---|---|
| Density | Containers are much lighter than VMs since they don't contain the operating system, so they need considerably fewer compute and memory resources: greater workload density, fine-grained resource allocation and lower infrastructure costs |
| Security optimized node kernel | GKE and GKE Enterprise offer automatic operating system upgrades |
| Augment legacy apps with modern services | Use platform add-on services such as Istio on GKE or Cloud Service Mesh to automate network and security policies without changing application code; use Cloud Logging and Cloud Monitoring by changing configurations |
| Unified policy and integrated resource management | Declarative desired-state management with tagging strategies and selector policies |
| Modern image-based management and orchestration | Extracts an image from the VM workload and constructs a Docker image and related artifacts, enabling CI/CD integration (for example Cloud Build for day-2 maintenance), rolling updates, dynamic scaling and self-healing |

## Notes

- Migrate to Containers does not require access to source code, rewriting or rearchitecting applications.
- Lift and shift: workloads can also be migrated into Compute Engine VM instances with Migrate to Virtual Machines (covered by this skill, `gcp-hybrid-migration`); that method preserves the on-premises operational model and modernizes only the underlying infrastructure.
- Cloud Code integration: the Migrate to Containers integration with Cloud Code migrates applications from VMs to containers running on GKE directly in Visual Studio, using a Linux machine. It is integrated with the Migration Center discovery client CLI and the Migrate to Containers CLI and provides a guided replatforming journey, technical fit assessment and automated artifact generation. See https://docs.cloud.google.com/code/docs/vscode/replatform-apps-to-containers.
- GKE Enterprise core components named by the source: GKE clusters, Config Sync, Policy Controller, Config Controller, Cloud Service Mesh, GKE Enterprise security. GKE itself is covered by `gcp-gke`, Cloud Run by `gcp-run`; this page does not copy their content.
- Deprecated: Policy Controller is listed as the source writes it, but "Policy Controller is deprecated as of November 12, 2026, and reaches end of support on December 31, 2027. In version 1.39 and later, Google Kubernetes Engine (GKE) clusters don't support Policy Controller." (https://docs.cloud.google.com/kubernetes-engine/docs/deprecations/policy-controller, retrieved 2026-11-16; see `gcp-gke`).
- The source also links the Autopilot / Cloud Run pages (`autopilot-overview`, `services-manager`) and the migration journey phases (`migration-journey`), which are outside this category.
- Source: https://docs.cloud.google.com/migrate/containers/docs/windows/build-container-image (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0); the Skaffold notice only.
- Source: https://docs.cloud.google.com/migrate/containers/docs/getting-started (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/containers/docs/anthos-migrate-benefits (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/architecture (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/execute-the-migration-plan

## Related

- [planning-best-practices.md](./planning-best-practices.md)
- [m2c-cli-prepare-and-compatibility.md](./m2c-cli-prepare-and-compatibility.md)
- [m2c-cli-generate-artifacts-and-cleanup.md](./m2c-cli-generate-artifacts-and-cleanup.md)
