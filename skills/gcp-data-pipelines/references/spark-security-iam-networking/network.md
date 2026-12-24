---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/network
---

# Managed Service for Apache Spark cluster network configuration

Connectivity requirements (routes, firewall rules, Private Google Access), creating a cluster on your own VPC network or Shared VPC network, internal-IP-only clusters, and VPC Service Controls limitations. Clusters on image version 2.2 and later provision VMs with internal-IP-only addresses by default.

## Signature / Usage

### Use your VPC network

The `--network` flag uses the subnetwork with the same name as the network in the cluster region (an auto mode VPC network name works because auto networks have a same-named subnet in each region).

```text
gcloud dataproc clusters create CLUSTER_NAME \
    --network NETWORK_NAME \
    --region=REGION \
    ... other args ...
```

The `--subnet` flag takes the full resource path of the subnet.

Adapted (not in the official docs): the source writes `CLUSTER_NAMEW`, a typo for the `CLUSTER_NAME` placeholder used in the other examples on the page.

```text
gcloud dataproc clusters create CLUSTER_NAME \
    --subnet projects/PROJECT_ID/regions/REGION/subnetworks/SUBNET_NAME \
    --region=REGION \
    ... other args ...
```

### Internal-IP-only cluster (pre-2.2 image versions)

```text
gcloud dataproc clusters create CLUSTER_NAME \
    --no-address \
    --network NETWORK_NAME \
    --region=REGION \
    ... other args ...
```

```text
gcloud dataproc clusters create cluster-name \
    --no-address \
    --subnet projects/project-id/regions/region/subnetworks/subnetwork-name \
    --region=region \
    ... other args ...
```

REST fragment of a `clusters.create` request (`GceClusterConfig.internalIpOnly`):

```text
POST /v1/projects/my-project-id/regions/us-central1/clusters/
{
  "projectId": "my-project-id",
  "clusterName": "example-cluster",
  "config": {
    "configBucket": "",
    "gceClusterConfig": {
      "subnetworkUri": "custom-subnet-1",
      "zoneUri": "us-central1-b",
      "internalIpOnly": true
    },
    ...
```

## Options / Props

### Default route required by the Dataproc control API

| Rule | Type | Destination IP range | Priority | Scope limits | Next hop |
|---|---|---|---|---|---|
| `default-route-[id]` | Static | `0.0.0.0/0` | `1000` | - | Default internet gateway |

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/network (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Formerly Dataproc on Compute Engine (renamed Managed Service for Apache Spark, https://docs.cloud.google.com/managed-spark/docs/release-notes, retrieved 2026-11-28). The gcloud group stays `dataproc`.
- The cluster VPC network must have a route to the internet gateway for the agent on cluster VMs to talk to the Dataproc control API, also for internal-IP-only clusters. Managed Service for Apache Spark automatically enables Private Google Access (PGA) on the cluster subnet, so traffic to Google APIs does not traverse the public internet and does not leave Google data centers.
- Deleting the default route to the internet gateway is not recommended; use firewall rules or policies to control internet access. If you deleted it, add a default route with destination `0.0.0.0/0`, because the control API IP ranges are not static.
- Egress from cluster VMs to the control API and other VMs is allowed by the implied egress allow-all rule; add an egress allow rule only if you added overriding egress deny rules. Response traffic is allowed because the VPC firewall is stateful. VM-to-VM ingress is denied by the implied ingress deny rule, so you must create an ingress allow rule.
- Ingress allow firewall rule (VM to VM): sources identify all cluster VMs by IP address range (the primary range of the cluster subnet), network tags, or service accounts associated with the VMs; targets are all VMs in the VPC network, a target network tag, or a target service account; protocols and ports TCP (all ports, 0 through 65535), UDP (all ports, 0 through 65535) and ICMP; priority higher than any ingress deny rule that applies to the same sources and targets.
- Egress allow firewall rule: destination IP range `0.0.0.0/0` (the control API IP addresses are not static); same targets and protocols / ports as the ingress rule; priority higher than any egress deny rule that applies to the same destinations and targets.
- Diagnose firewall rules: create two low priority (`65534`) deny rules, an ingress deny rule (sources `0.0.0.0/0`, all protocols, all targets in the VPC network) and an egress deny rule (destinations `0.0.0.0/0`, all protocols, all targets in the VPC network), and enable firewall rules logging on them to log packets not processed by higher priority rules.
- Source parameter warning: do not omit a source specification. If you omit source IP ranges, source tags, or source service accounts, the rule uses `0.0.0.0/0` as the source; with external IP addresses the VMs can accept traffic from anywhere on the internet. Define the source as narrow as possible.
- Best practices: use network tags (or the service account as target) to restrict the firewall rules to cluster VMs; use secure tags instead of network tags for more secure access.
- When using an Assured Workloads environment, the cluster, its VPC network and its Cloud Storage buckets must be contained within it.
- Shared VPC: a principal with the Shared VPC Admin role must enable the host project, attach the cluster (service) project, and grant the Dataproc service agent (`service-[project-number]@dataproc-accounts.iam.gserviceaccount.com`) the Compute Network User role (`roles/compute.networkUser`) on the host project (or on the specific subnetwork for subnetwork-level control; also granting Compute Network Viewer (`roles/compute.networkViewer`), which includes `compute.subnetworks.list`, is recommended so Managed Service for Apache Spark can validate permissions). In clusters created with image versions prior to 2.0.58, 2.1.4, or 2.2.1 (released in 2023) also grant the role to the Google APIs Service Agent service account (`PROJECT_NUMBER@cloudservices.gserviceaccount.com`).
- The "Create an internal-IP-only cluster" section applies to pre-`2.2` image version clusters; for 2.2 and later internal IP only is the default.
- REST: specify either the `networkUri` or `subnetworkUri` `GceClusterConfig` field as part of a `clusters.create` request; use `GceClusterConfig.internalIpOnly` to create a cluster with internal IP addresses only.
- Internal-IP-only clusters have no internet access by default: jobs that download dependencies, such as Spark dependency packages from Maven Central, fail. Workarounds: use Cloud NAT to enable cluster access to the internet; create a custom image that includes the dependencies (for example Spark dependency packages in `/usr/lib/spark/jars/`); or upload the dependencies to a Cloud Storage bucket and use an initialization action to download them during cluster creation.
- VPC Service Controls: to install components outside the perimeter, pre-install them in a custom image and create the cluster from it. See the VPC Service Controls supported-products table for special steps.
- Corrected from the official docs: the `--subnet` example writes `gcloud dataproc clusters create CLUSTER_NAMEW \`; `CLUSTER_NAMEW` was changed to the `CLUSTER_NAME` placeholder used by the other examples on the page.
- The first REST example in the source (`subnetworkUri` with unquoted `CLUSTER_NAME` and `SUBNET_NAME` and a trailing comma) is not valid JSON and is not reproduced; the REST fragment above is shown as `text` because the source truncates it with `...`. The `gcloud` examples contain `... other args ...` as in the source, so they are also shown as `text`.
- The source also shows Console steps and tells you to use the Console "Equivalent Command Line / Equivalent REST" links.
- If the Dataproc service agent isn't offered as a principal, you might need to create it manually (https://docs.cloud.google.com/iam/docs/create-service-agents, retrieved 2026-12-24).

## Related

- [service-accounts.md](./service-accounts.md)
- [security-best-practices.md](./security-best-practices.md)
- [iam.md](./iam.md)
