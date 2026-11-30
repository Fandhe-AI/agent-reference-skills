---
source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-create-private-cloud
---

# Creating a VMware Engine private cloud

A private cloud is an isolated VMware stack that consists of ESXi hosts, vCenter, vSAN, NSX, and HCX. Creating one gives you a single vSphere cluster and all the management VMs created in it. Before you can create a private cloud, the VMware Engine API must be enabled and your Google Cloud project must have VMware Engine node quota in the region (each private cloud needs a minimum of three nodes). The vSphere/vSAN subnets CIDR range must be unique and not overlap with any connected network. Creation takes 30 minutes to 2 hours; you receive an email when provisioning is complete.

## Signature / Usage

### Prerequisites: set defaults

```bash
gcloud config set project PROJECT_ID
```

```bash
gcloud config set compute/region REGION
```

```bash
gcloud config set compute/zone ZONE
```

### gcloud: create a VMware Engine network and a three-node private cloud

```bash
gcloud vmware locations list \
    --project=PROJECT_ID
```

```bash
gcloud vmware networks create NETWORK_NAME \
    --location=global \
    --type=STANDARD \
    --description="DESCRIPTION"
```

```bash
gcloud vmware operations describe OPERATION_ID \
    --location=global
```

Adapted (not in the official docs): removed the backticks around `IP_ADDRESS`, which the shell would run as a command substitution.

```bash
gcloud vmware private-clouds create PRIVATE_CLOUD_ID \
  --location=ZONE \
  --cluster=CLUSTER_ID \
  --node-type-config=type=NODE_TYPE,count=NODE_COUNT \
  --management-range=IP_ADDRESS \
  --vmware-engine-network=NETWORK_NAME
```

```bash
gcloud vmware operations describe OPERATION_ID \
    --location=ZONE
```

Retrieve the vCenter and NSX credentials:

```bash
gcloud vmware private-clouds vcenter credentials describe \
    --private-cloud=PRIVATE_CLOUD_ID \
    --location=ZONE
```

```bash
gcloud vmware private-clouds nsx credentials describe \
    --private-cloud=PRIVATE_CLOUD_ID \
    --location=ZONE
```

### REST

Adapted (not in the official docs): the enum value `"standard"` is written `"STANDARD"` (the `VmwareEngineNetwork.type` enum values in the v1 Discovery document are `STANDARD` and `LEGACY`).

```bash
curl -X POST -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json; charset=utf-8" https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/vmwareEngineNetworks?vmwareEngineNetworkId=NETWORK_NAME -d '{"type": "STANDARD"}'
```

Adapted (not in the official docs): the `-d` body is wrapped in single quotes instead of double quotes so the inner JSON quotes survive the shell.

```bash
curl -X POST -H "Authorization: Bearer TOKEN"  -H "Content-Type: application/json; charset=utf-8" https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds?privateCloudId=PRIVATE_CLOUD_ID -d '{
"networkConfig":{
  "vmwareEngineNetwork":"projects/PROJECT_ID/locations/global/vmwareEngineNetworks/NETWORK_NAME",
  "managementCidr":"10.241.0.0/22"
   },
"managementCluster":{
  "clusterId": "CLUSTER_ID",
  "nodeTypeConfigs": {
  "standard-72": {
    "nodeCount": NODE_COUNT
   }
  }
 }
}'
```

```bash
curl -X GET -H "Authorization: Bearer TOKEN"  -H "Content-Type: application/json; charset=utf-8" https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/operations/OPERATION_ID
```

```bash
curl -X GET -H "Authorization: Bearer TOKEN"  -H "Content-Type: application/json; charset=utf-8" "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID:showVcenterCredentials"
```

```bash
curl -X GET -H "Authorization: Bearer TOKEN"  -H "Content-Type: application/json; charset=utf-8" "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID:showNsxCredentials"
```

### Python (`pip install google-cloud-vmwareengine`)

```python
from google.api_core import operation
from google.cloud import vmwareengine_v1

DEFAULT_MANAGEMENT_CIDR = "192.168.0.0/24"
DEFAULT_NODE_COUNT = 3


def create_private_cloud(
    project_id: str, zone: str, network_name: str, cloud_name: str, cluster_name: str
) -> operation.Operation:
    """
    Creates a new Private Cloud using VMware Engine.

    Creating a new Private Cloud is a long-running operation and it may take over an hour.

    Args:
        project_id: name of the project you want to use.
        zone: the zone you want to use, i.e. "us-central1-a"
        network_name: name of the VMWareNetwork to use for the new Private Cloud
        cloud_name: name of the new Private Cloud
        cluster_name: name for the new cluster in this Private Cloud

    Returns:
        An operation object representing the started operation. You can call its .result() method to wait for it to finish.
    """
    request = vmwareengine_v1.CreatePrivateCloudRequest()
    request.parent = f"projects/{project_id}/locations/{zone}"
    request.private_cloud_id = cloud_name

    request.private_cloud = vmwareengine_v1.PrivateCloud()
    request.private_cloud.management_cluster = (
        vmwareengine_v1.PrivateCloud.ManagementCluster()
    )
    request.private_cloud.management_cluster.cluster_id = cluster_name

    node_config = vmwareengine_v1.NodeTypeConfig()
    node_config.node_count = DEFAULT_NODE_COUNT

    # Currently standard-72 is the only supported node type.
    request.private_cloud.management_cluster.node_type_configs = {
        "standard-72": node_config
    }

    request.private_cloud.network_config = vmwareengine_v1.NetworkConfig()
    request.private_cloud.network_config.vmware_engine_network = network_name
    request.private_cloud.network_config.management_cidr = DEFAULT_MANAGEMENT_CIDR

    client = vmwareengine_v1.VmwareEngineClient()
    return client.create_private_cloud(request)
```

## Options / Props

### Limits and inputs

| Item | Value in the source |
|------|---------------------|
| Minimum nodes per private cloud (quota page) | 3 nodes |
| vSphere/vSAN subnets CIDR prefix | minimum `/24`, maximum `/20` |
| Node quota scope | per Google Cloud project per region, plus a global node quota across regions |
| Single-node private cloud (console step) | deleted after 60 days |

### Console fields

| Field | Description |
|-------|-------------|
| Name | Permanent unique identifier of the private cloud |
| Description | Extra information shown on the private cloud details page |
| Region / Zone | Region where VMware Engine hosts the private cloud; a zone is a single failure domain |
| Primary cluster name | Initial vSphere cluster; VMware management appliances run on it |
| Node type | Hardware configuration of nodes in the primary cluster |
| Nodes | Number of nodes in the primary cluster |
| Management IP address range | Used for vCenter Server, NSX Manager, ESXi hosts and other infrastructure; not for workload VMs; must not overlap your VPC network or any connected network |
| VMware Engine network | Network resource that handles private cloud connections according to a network policy |

## Notes

- Quota: "You assign VMware Engine node quota per Google Cloud project, per region. Additionally, your Google Cloud project has a global node quota that represents the total quota across all regions." Increases need a request and approval (see the Quotas and limits page, https://docs.cloud.google.com/vmware-engine/quotas).
- Merged: the short "Requesting API access and quota" twin (https://docs.cloud.google.com/vmware-engine/docs/quickstart-prerequisites) is folded into this page. It says you must enable the corresponding VMware Engine API and have node quota before creating private clouds; the networking inputs are in [networking-requirements.md](./networking-requirements.md).
- Console steps (type "Standard private cloud", location, cluster name, node type, node count, optional **Customize Cores** toggle, management CIDR) are omitted here. For production workloads create the private cloud with at least 3 nodes; VMware Engine deletes private clouds that contain only 1 node after 60 days. Custom core counts are described in `overview.md` and node types in `node-types.md` of the vmware-engine-overview-concepts category.
- Source inconsistency: the source says VMware Engine "deletes private clouds that contain only 1 node after 60 days", and the single node page (https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-create-single-node-private-cloud) says it "expires after 60 days"; the private cloud concepts page (https://docs.cloud.google.com/vmware-engine/docs/concepts-private-cloud) says "VMware Engine permits single-node private clouds without a time limit." The Discovery document (`vmwareengine` v1, `PrivateCloud.type` = `TIME_LIMITED`) describes a "Time limited private cloud" that "Will be deleted after defined period of time".
- If you want global address resolution using Cloud DNS, enable the Cloud DNS API and complete Cloud DNS setup before creating the private cloud.
- After creation, connect the VMware Engine network to your VPC by peering (https://docs.cloud.google.com/vmware-engine/docs/networking/howto-vpc-peering). The vCenter / NSX credential commands return sign-in secrets; handle the output as secrets.
- Costly and long-running: private clouds are billed while they exist; try the steps in a disposable project first.
- Corrected from the official docs: the source writes `--management-range=\`IP_ADDRESS\`` (backticks) in the gcloud command, `{"type": "standard"}` in the network request, and a `-d "{ ... }"` body in double quotes with unescaped inner quotes. The source also shows the Python legacy-network, get-operation and credential helpers, and a `curl ... Bearer \"$TOKEN\"` test request, which are left out (the get-operation helper uses `Operation` without importing it).
- Source inconsistency: the Python comment says "Currently standard-72 is the only supported node type", while [manage-private-cloud.md](./manage-private-cloud.md) restrictions refer to `ve2` nodes such as `ve2-standard-128`. Node type and generation (ve1 / ve2) conditions are in the overview-concepts category.
- Distance line: the machine-generated `gcloud vmware` / REST `vmwareengine` / IAM `vmwareengine` pages are in this skill; VPC peering and Cloud DNS belong to `gcp-networking`.
- Source: https://docs.cloud.google.com/vmware-engine/docs/private-clouds/howto-create-private-cloud (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/quickstart-prerequisites (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-single-node-private-cloud.md](./create-single-node-private-cloud.md)
- [manage-private-cloud.md](./manage-private-cloud.md)
- [networking-requirements.md](./networking-requirements.md)
