---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/prerequisites
---

# Apigee hybrid v1.17 prerequisites and installation overview

What you must have before installing Apigee hybrid v1.17 (billing account, project, clock synchronization, software, hardware review), and the "before you begin" information for the runtime installation: supported platforms, permissions, and the Part 1 tasks. Merges the `prerequisites` and `install-before-begin` pages.

## Signature / Usage

The source pages have no code block. The snippet below is borrowed from the cluster step; it lists the node pools you review under the hardware prerequisite. `PROJECT_ID`, `CLUSTER_NAME` and `CLUSTER_LOCATION` are set in the cluster step (install-create-cluster.md).

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud container node-pools list \
  --cluster="${CLUSTER_NAME}" \
  --region="${CLUSTER_LOCATION}" \
  --project="${PROJECT_ID}"
```

## Options / Props

### Prerequisites checklist

| Prerequisite | Description |
|---|---|
| Google Cloud billing account | You must have a Google Cloud account with active billing. |
| Google Cloud project | Create a new Google Cloud project for the Apigee hybrid installation. Cloud Identity is optional for hybrid, but might be useful if you plan to use other Google Cloud services or have multiple members of your organization access the product. |
| Clock synchronization | Apigee hybrid uses the Cassandra database, and Cassandra relies on Network Time Protocol (NTP) synchronization to maintain data consistency. Before you begin your hybrid installation, we recommend you use Network Time Protocol (NTP) to synchronize the clocks on all nodes and application servers. If you plan to install hybrid into multiple regions, be sure they are synchronized with NTP across all regions. |
| Software | On your administrative machine: gcloud CLI (required for command line provisioning steps); after it is installed, run `gcloud components update` to get the latest gcloud components; `curl` (recommended); if you are installing Apigee hybrid on EKS and you are using Kubernetes 1.24 or newer, install the Kubernetes CSI driver for Amazon EBS. |
| Hardware | Review: Minimum cluster configurations; Configuring dedicated node pools; Configure Cassandra for production; Configuring authentication for Cassandra; StorageClass configuration; Secure ports usage. |

### Part 1 tasks to complete before the runtime installation

| Task | Official step |
|---|---|
| Meet the Prerequisites: a Google Cloud project, a billing account, and the `gcloud` CLI installed | Prerequisites |
| Enable the APIs for Google Cloud services | Part 1, Step 1: Enable APIs |
| Create an Apigee organization | Part 1, Step 2: Create an organization |
| Create an Apigee environment and environment group | Part 1, Step 3: Create an environment group |

### Installation steps that follow (v1.17)

| Step | Page |
|---|---|
| 1 | Create a cluster ([install-create-cluster.md](./install-create-cluster.md)) |
| 2 | Download the Helm charts (Helm 3.17.0 or later for hybrid 1.17, per the supported platforms page) |
| 3 | `install-create-namespace` ([install-create-namespace.md](./install-create-namespace.md)) |
| 4 | Set up service accounts ([install-service-accounts.md](./install-service-accounts.md)) |
| 5 | Set up service account authentication |
| 6 | `install-create-tls-certificates` |
| 7 | `install-create-overrides` |
| 8 | `install-enable-control-plane-access` ([install-enable-control-plane-access.md](./install-enable-control-plane-access.md)) |
| 9 | Install cert-manager ([install-cert-manager.md](./install-cert-manager.md)) |
| 10 | Install the CRDs ([install-crds.md](./install-crds.md)) |
| 11 | Install Apigee hybrid using Helm charts |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Supported platforms: you can install Apigee hybrid on Google Distributed Cloud (on bare metal or VMware), AWS, Bare Metal, EKS, Google Kubernetes Engine (GKE), OpenShift, and others; see [supported-platforms.md](./supported-platforms.md).
- Permissions: each supported platform has its own permission requirements for creating a cluster. As cluster owner, you can install the Apigee-specific components (including cert-manager and the Apigee runtime) into the cluster. To delegate the installation of the runtime components to another user, manage the necessary permissions through Kubernetes authn-authz (RBAC). The Kubernetes resources and custom resources used by Apigee installations are listed on the official "Kubernetes and custom resources used by Apigee" page.
- If you plan to enable Google Cloud VPC Service Controls with your Apigee hybrid installation, see "Using VPC Service Controls with Apigee and Apigee hybrid" before you proceed; the policy itself is in `gcp-security`.
- The Windows/Linux note of the Big Picture page applies to all steps: code samples are written for the Linux/UNIX/Mac shell.
- Source inconsistency: the Big Picture page says Helm "v3.14.2+", while the supported platforms page lists Helm "3.17.0 through 3.x.x" for hybrid 1.17.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/prerequisites (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-before-begin (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-cluster (retrieved 2026-11-30)
- GKE and Google Distributed Cloud cluster administration is covered by `gcp-gke`.

## Related

- [what-is-hybrid.md](./what-is-hybrid.md)
- [supported-platforms.md](./supported-platforms.md)
- [install-create-cluster.md](./install-create-cluster.md)
- Part 1 (official): https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/precog-overview
