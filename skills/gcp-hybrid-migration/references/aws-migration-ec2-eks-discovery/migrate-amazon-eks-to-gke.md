---
source: https://docs.cloud.google.com/architecture/migrate-amazon-eks-to-gke
---

# Migrate from Amazon EKS to GKE

Design guide for migrating from Amazon Elastic Kubernetes Service (Amazon EKS) to Google Kubernetes Engine (GKE). It focuses on Amazon EKS on EC2, not the other EKS deployment options (EKS on AWS Outposts, EKS Anywhere). It follows the four-phase Migrate to Google Cloud framework and is part of the AWS-to-Google-Cloud series. GKE offers Standard and Autopilot modes, a Pod SLA with Autopilot in multiple zones, node auto-provisioning and multi-cluster networking.

## Signature / Usage

### Assess

Build inventories of clusters, Namespaces / security objects, and workloads, then assess supporting services, and deployment and operational processes (same artifact, Terraform and runtime-configuration topics as the EC2 guide).

Tools:

- Discover EKS clusters with KubeScan and refine with Migration Center, which discovers EKS clusters and nodes and gives rightsizing recommendations for GKE.
- Inventory Kubernetes objects with KubeScan; assess them with Gemini CLI.
- Beyond Migration Center data, record EKS-specific aspects: private clusters, cluster endpoint access control, secret encryption, tags, custom AMIs, EKS Managed Prometheus, OpenID Connect configuration, AWS IAM for EKS, and networking.

Snippet taken from https://docs.cloud.google.com/migration-center/docs/discover-aws-assets (EKS is a supported `--services` value, in Preview):

Adapted (not in the official docs): removed the stray spaces after the line-continuation backslashes and the square brackets (bash reads them as globs); `--services` and `--region` are optional flags and can be omitted.

```bash
./mcdc discover aws --host-config --services eks --region AWS_REGION
```

### Plan and build the foundation

Resource hierarchy, IAM, billing, network connectivity, security, logging / monitoring / alerting. For multi-tenancy choose one project per tenant, one shared project with multiple GKE clusters, or Kubernetes Namespaces (isolation versus complexity trade-off). Review GKE access control, the GKE network model, networking best practices and IP planning, and Google Cloud Observability integration.

### Migrate data and deploy workloads

Ten steps: provision and configure the GKE environment; configure clusters; refactor workloads; refactor deployment and operational processes; migrate data; deploy workloads; validate; expose workloads; shift traffic; decommission the source.

- Provisioning: enable needed features at cluster creation time because some cannot be enabled later. Consider cluster count and size, mode (Autopilot or Standard), private clusters, VPC-native or router-based networking, versions and release channels, node pools and node auto-provisioning, node bootstrap, scalability plans, Cloud Service Mesh and Backup for GKE. For many clusters use fleet management; for multi-cluster networking use Multi-Cluster Service Discovery, multi-cluster gateways, or a multi-cluster mesh on managed Cloud Service Mesh.
- Configure clusters: Config Sync (GitOps) and Policy Controller (policies and constraints).
- Refactor workloads: review source-specific features, adopt GKE alternatives for the most critical ones, apply the least change needed; Gemini CLI can assist.
- Migrate data (stateful workloads): configure StorageClass provisioners, StorageClasses, PersistentVolumes and PersistentVolumeClaims, then copy data. Use workload-level tools if available; otherwise a tool such as Rackware SWIFT or Velero.
  - EBS to GKE PersistentVolumes directly: attach EBS volumes to EC2, create Compute Engine instances with empty persistent disks, copy with a tool such as rsync, detach the disks, decommission the instances, configure the disks as GKE `PersistentVolume` resources. Or migrate the EC2 instances and EBS volumes to Compute Engine with Migrate for Virtual Machines, then detach the disks.
  - Via interim media (an Amazon S3 or Cloud Storage bucket): upload, then download into `PersistentVolume` resources.
- Deploy workloads: GKE can provision Google Cloud resources from labels and annotations (for example an internal load balancer through an annotation on a `LoadBalancer` Service).
- Validate before exposing (integration, load, compliance, reliability tests; logs and metrics in Google Cloud Observability), then expose with Services, Gateway or a service mesh.
- Shift traffic gradually: DNS resolution policy; a manually configured Cloud Load Balancing load balancer with a standalone NEG (GKE) and a hybrid connectivity NEG (source); or a proxy in GKE with Cloud Service Mesh. Then cut over.
- Decommission: back up data and notify users first; decommission workloads, delete clusters, then delete associated resources (security groups, load balancers, virtual networks) in an order that avoids orphans.

### Optimize

Requirements: security, privacy and compliance (security posture dashboard, hardening, software supply chain security); reliability (prefer regional clusters, Backup for GKE); cost optimization (right-sizing, scale down off-peak, identify idle clusters); operational efficiency (fungible clusters, monitoring and alerting); performance (cluster autoscaling, node auto-provisioning, Horizontal and Vertical Pod autoscaling).

## Options / Props

### Migration option for data

| Consideration | Guidance |
|---------------|----------|
| Small amount of data | Tools such as rsync to Compute Engine persistent disks (quick, not for large volumes) |
| Large amount of data | Migrate to Virtual Machines (more complex, more reliable and scalable) |
| No direct connectivity between EC2 and Compute Engine | Use Amazon S3 or Cloud Storage as temporary storage (may cost less because instances need not run at the same time) |
| Limited bandwidth or large data, relaxed timeline | Transfer Appliance |

### Inventory topics

| Group | Items |
|-------|-------|
| Clusters | Number and type of nodes, internal or external exposure, multi-tenancy, Kubernetes version and upgrade cycle, node pools, node initialization, network configuration, compliance, quotas and limits, labels and tags |
| Namespaces and security | Namespaces, RBAC (ClusterRoles, ClusterRoleBindings), network policies, Pod security contexts, service accounts |
| Workloads | Pods and controllers, Jobs and CronJobs, autoscalers, stateless vs stateful, Kubernetes features, storage, ConfigMaps and Secrets, dependencies, Services, service mesh, taints / tolerations / affinity, authentication |
| Supporting services | StorageClasses and PersistentVolumes, VolumeSnapshots, CSI drivers, data storage, custom resources and add-ons, backup |

## Notes

- The source has no code of its own; the command above is borrowed, and `--services eks` and `--region` use values the Migration Center page documents. EKS discovery is in Preview.
- Corrected from the official docs (in the borrowed block): the original `./mcdc discover aws --host-config \ ` with `[--services AWS_SERVICE_NAMES] \ ` and `[--region AWS_REGION]` was rewritten as a single line.
- Distance lines: `gcp-gke` holds GKE, Config Sync, Policy Controller, Cloud Service Mesh and Backup for GKE; `gcp-storage` holds Transfer Appliance and Storage Transfer Service; `gcp-load-balancing` holds Cloud Load Balancing; `gcp-architecture` holds the Migrate to Google Cloud design guides.
- Deprecated: the Policy Controller step is as the source writes it, but "Policy Controller is deprecated as of November 12, 2026, and reaches end of support on December 31, 2027. In version 1.39 and later, Google Kubernetes Engine (GKE) clusters don't support Policy Controller." (https://docs.cloud.google.com/kubernetes-engine/docs/deprecations/policy-controller, retrieved 2026-11-16; see `gcp-gke`).
- Decommissioning deletes clusters and resources: the source tells you to back up data and notify users first. Try the flow in a disposable project first.
- Source: https://docs.cloud.google.com/architecture/migrate-amazon-eks-to-gke (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/migration-center/docs/discover-aws-assets

## Related

- [discover-aws-assets.md](./discover-aws-assets.md)
- [migrate-amazon-ec2-to-compute-engine.md](./migrate-amazon-ec2-to-compute-engine.md)
