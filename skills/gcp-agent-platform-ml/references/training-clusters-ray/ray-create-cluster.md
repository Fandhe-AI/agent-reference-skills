---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster
---

# Create a Ray cluster

Create a Ray cluster on Gemini Enterprise Agent Platform with the Google Cloud console or the Ray on Agent Platform SDK for Python. This page also covers cluster lifecycle states, custom images, public and private connectivity (VPC peering, Private Service Connect interface), NFS mounts, and the Ray dashboard with VPC-SC.

## Signature / Usage

### Create a cluster with the SDK

Adapted (not in the official docs): the `custom_image` URIs add the Artifact Registry repository segment (`us-docker.pkg.dev/my-project/my-repo/ray-custom.2-9.py310:latest`).

```python
import ray
import vertex_ray
from google.cloud import aiplatform
from vertex_ray import Resources
from vertex_ray.util.resources import NfsMount

# Define a default CPU cluster, machine_type is n1-standard-16, 1 head node and 1 worker node
head_node_type = Resources()
worker_node_types = [Resources()]

# Or define a GPU cluster.
head_node_type = Resources(
  machine_type="n1-standard-16",
  node_count=1,
  custom_image="us-docker.pkg.dev/my-project/my-repo/ray-custom.2-9.py310:latest",  # Optional. When not specified, a prebuilt image is used.
)

worker_node_types = [Resources(
  machine_type="n1-standard-16",
  node_count=2,  # Must be >= 1
  accelerator_type="NVIDIA_TESLA_T4",
  accelerator_count=1,
  custom_image="us-docker.pkg.dev/my-project/my-repo/ray-custom.2-9.py310:latest",  # When not specified, a prebuilt image is used.
)]
# Optional. Create cluster with Network File System (NFS) setup.
nfs_mount = NfsMount(
    server="10.10.10.10",
    path="nfs_path",
    mount_point="nfs_mount_point",
)
aiplatform.init()
# Initialize Agent Platform to retrieve projects for downstream operations.
# Create the Ray cluster on Agent Platform
CLUSTER_RESOURCE_NAME = vertex_ray.create_ray_cluster(
  head_node_type=head_node_type,
  network=NETWORK, #Optional
  worker_node_types=worker_node_types,
  python_version="3.10",  # Optional
  ray_version="2.47",  # Optional
  cluster_name=CLUSTER_NAME, # Optional
  service_account=SERVICE_ACCOUNT,  # Optional
  enable_metrics_collection=True,  # Optional. Enable metrics collection for monitoring.
  labels=LABELS,  # Optional.
  nfs_mounts=[nfs_mount],  # Optional.

)
```

The output shows the cluster state until it changes to `RUNNING` (for example `Cluster State = State.PROVISIONING`, then `State.RUNNING`).

### Private Service Connect interface

```python
from google.cloud import aiplatform
import vertex_ray

# Initialization
aiplatform.init()

# Create a default cluster with network attachment configuration

psc_config = vertex_ray.PscIConfig(network_attachment=NETWORK_ATTACHMENT_NAME)
cluster_resource_name = vertex_ray.create_ray_cluster(
   psc_interface_config=psc_config,
)
```

### Ray dashboard and interactive shell with VPC-SC and VPC peering

Configure `peered-dns-domains`:

Adapted (not in the official docs): quote the shell variables (`"$VPC_NAME"`, `"$REGION.aiplatform-training.cloud.google.com."`).

```bash
{
  VPC_NAME=NETWORK_NAME
  REGION=LOCATION
  gcloud services peered-dns-domains create training-cloud \
  --network="$VPC_NAME" \
  --dns-suffix="$REGION.aiplatform-training.cloud.google.com."

  # Verify
  gcloud beta services peered-dns-domains list --network "$VPC_NAME";
}
```

Configure the DNS managed zone (reuses `$VPC_NAME` from the previous block):

Adapted (not in the official docs): quote the shell variables (`"$ZONE_NAME"`, `"$DNS_NAME"` and the `--networks` URL).

```bash
{
  PROJECT_ID=PROJECT_ID
  ZONE_NAME="$PROJECT_ID-aiplatform-training-cloud-google-com"
  DNS_NAME=aiplatform-training.cloud.google.com
  DESCRIPTION=aiplatform-training.cloud.google.com

  gcloud dns managed-zones create "$ZONE_NAME"  \
  --visibility=private  \
  --networks="https://www.googleapis.com/compute/v1/projects/$PROJECT_ID/global/networks/$VPC_NAME"  \
  --dns-name="$DNS_NAME"  \
  --description="Training $DESCRIPTION"
}
```

Record the DNS transaction:

Adapted (not in the official docs): quote the shell variables (`"$ZONE_NAME"`, `"$DNS_NAME."`, and `"*.$DNS_NAME."`, whose unquoted `*` is also a file name pattern for the shell).

```bash
{
  gcloud dns record-sets transaction start --zone="$ZONE_NAME"

  gcloud dns record-sets transaction add \
  --name="$DNS_NAME." \
  --type=A 199.36.153.4 199.36.153.5 199.36.153.6 199.36.153.7 \
  --zone="$ZONE_NAME" \
  --ttl=300

  gcloud dns record-sets transaction add \
  --name="*.$DNS_NAME." \
  --type=CNAME "$DNS_NAME." \
  --zone="$ZONE_NAME" \
  --ttl=300

  gcloud dns record-sets transaction execute --zone="$ZONE_NAME"
}
```

## Options / Props

### Lifecycle states

| Action | State | Billed? | Delete action available? | Cancel action available? |
|---|---|---|---|---|
| The user creates a cluster | PROVISIONING | No | No | No |
| The user manually scales up or down | UPDATING | Yes, per the real-time size | Yes | No |
| The cluster runs | RUNNING | Yes | Yes | Not applicable - you can delete |
| The cluster autoscales up or down | UPDATING | Yes, per the real-time size | Yes | No |
| The user deletes the cluster | STOPPING | No | No | Not applicable - already stopping |
| The cluster enters an Error state | ERROR | No | Yes | Not applicable - you can delete |
| Not applicable | STATE_UNSPECIFIED | No | Yes | Not applicable |

### NFS mount fields

| Field | Description |
|---|---|
| `server` | The IP address of your NFS server. This must be a private address in your VPC. |
| `path` | The NFS share path. This must be an absolute path that begins with `/`. |
| `mountPoint` | The local mount point. This must be a valid UNIX directory name. For example, if the local mount point is `sourceData`, then specify the path `/mnt/nfs/ sourceData` from your training VM instance. |

## Notes

- Limits: a cluster can have up to 2,000 nodes, with an upper limit of 1,000 nodes within one worker pool; there is no limit on the number of worker pools, but a large number (for example 1,000 pools with one node each) can negatively affect cluster performance. A cluster might take 10-20 minutes to start up after you create it. The first node is the head node. TPU machine types aren't supported.
- Setting the logical CPU count to 0 on the Ray head node is enforced (OSS Ray best practice) to avoid running any workload on the head node.
- SDK placeholders: `CLUSTER_NAME` must be unique across your project; `NETWORK` (optional) is the full VPC network name `projects/PROJECT_ID/global/networks/VPC_NAME`, set to get a private endpoint instead of a public one; `SERVICE_ACCOUNT` (optional) runs Ray applications on the cluster and needs the required roles (see the persistent resource creation page); `LABELS` (optional) keys and values can be no longer than 64 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores and dashes (international characters are allowed). The default `Resources()` is `n1-standard-16` with 1 head node and 1 worker node; worker `node_count` must be >= 1. `NETWORK_ATTACHMENT_NAME` is the name you specified when setting up Private Service Connect resources in your user project.
- DNS placeholders: `NETWORK_NAME` is the peered network, `LOCATION` the desired location (for example `us-central1`), `PROJECT_ID` your project ID.
- Previously Ray on Vertex AI. You don't use `ray start` or `ray up`; Agent Platform manages machine and cluster provisioning.
- The head node should be a CPU node (recommended `n1-standard-16` or larger); configuring it as a GPU node for training is not recommended. Use worker nodes as GPU nodes.
- Public connectivity (the default) creates a public, secure endpoint for development or ephemeral use; only authorized users with at least Agent Platform User role (`roles/aiplatform.user`) permissions on the cluster's user project can access it. For private connections or VPC Service Controls, VPC peering is supported: select a VPC network at creation (it needs a private services connection). Clusters with a private endpoint are reachable only from a client in the peered VPC network. A private services connection has a limited number of IP addresses; use private connections for long-running clusters.
- With Private Service Connect interface egress and no VPC Service Controls, ingress for the Ray Client uses the secure public endpoint. With VPC Service Controls enabled, PSC interface ingress is used by default and the notebook must be in the user project VPC and subnetwork. PSC interface is the recommended way to a private endpoint; for NFS, the PSC interface network attachment is recommended over VPC Network Peering, and you don't select private service access mode when creating the Filestore.
- Prebuilt images are listed at https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks#ray. Custom images should use the Ray on Agent Platform prebuilt image as the base (it includes Python, Ubuntu, Ray, `python-json-logger`, `google-cloud-resource-manager`, `ca-certificates-java`, `libatlas-base-dev`, `liblapack-dev`, `g++`, `libio-all-perl`, `libyaml-0-2`). An Artifact Registry image in the same project needs no extra permissions.
- Shared responsibility: Agent Platform doesn't automatically upgrade existing Ray clusters and persistent resources; recreate them at least once every 30 days and configure custom images properly.
- The first SDK block assigns `head_node_type` and `worker_node_types` twice (default CPU, then GPU), as in the source; `NETWORK`, `SERVICE_ACCOUNT` and `LABELS` are placeholders you must define.
- The `gcloud services`, `gcloud beta services` and `gcloud dns` commands are not in the local help cache; they pass the gcloud 593.0.0 parse check. The DNS blocks assume the same shell session (`$VPC_NAME`, `$ZONE_NAME`, `$DNS_NAME`). The source's last step, submitting a training job with the interactive shell, VPC-SC and VPC Peering enabled, has no command.
- Permissive: the default public endpoint is accessible through the internet (authorized users only).
- Costly / destructive: clusters bill while `RUNNING` and `UPDATING`; delete clusters you no longer need. Try new network and NFS setups in a disposable project first.
- The source also shows Console steps for cluster creation, PSC network attachments and NFS mounts, and a Colab notebook link; these are omitted.
- VPC peering and Private Service Connect are covered by `gcp-networking`; Filestore by `gcp-storage`; VPC Service Controls by `gcp-security`; Cloud DNS commands by `gcp-networking`.
- Adapted from the official docs: the source writes the shell variables in the `peered-dns-domains`, DNS managed zone and DNS transaction blocks unquoted (for example `--network=$VPC_NAME`, `gcloud dns managed-zones create $ZONE_NAME`, `--name=*.$DNS_NAME.`); they are double-quoted here.
- Corrected from the official docs: both `custom_image` values in the SDK sample are `us-docker.pkg.dev/my-project/ray-custom.2-9.py310:latest`, which has no repository segment. Artifact Registry container image names have the form `LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY/IMAGE` or `LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY/IMAGE:TAG` (https://docs.cloud.google.com/artifact-registry/docs/docker/names, retrieved 2026-11-28); `my-repo` is the repository name used in that page's example `us-west1-docker.pkg.dev/my-project/my-repo`. Replace it with the repository that holds your image.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [ray-set-up.md](./ray-set-up.md)
- [ray-develop-application.md](./ray-develop-application.md)
- [ray-delete-cluster.md](./ray-delete-cluster.md)
