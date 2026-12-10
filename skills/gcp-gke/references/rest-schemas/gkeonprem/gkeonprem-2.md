---
source: https://gkeonprem.googleapis.com/$discovery/rest?version=v1
---

# GKE On-Prem API message schemas (gkeonprem) (part 2/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/gkeonprem/`.

### `VmwareIpBlock`

- Represents a collection of IP addresses to assign to nodes.
- Version: v1

### `VmwareLoadBalancerConfig`

- Specifies the locad balancer config for the VMware user cluster.
- Version: v1

### `VmwareManualLbConfig`

- Represents configuration parameters for an already existing manual load balancer. Given the nature of manual load balancers it is expected that said load balancer will be fully managed by users. IMPORTANT: Please note that the Anthos On-Prem API will not generate or update ManualLB configurations it can only bind a pre-existing configuration to a new VMware user cluster.
- Version: v1

### `VmwareMetalLbConfig`

- Represents configuration parameters for the MetalLB load balancer.
- Version: v1

### `VmwareNetworkConfig`

- Specifies network config for the VMware user cluster.
- Version: v1

### `VmwareNodeConfig`

- Parameters that describe the configuration of all nodes within a given node pool.
- Version: v1

### `VmwareNodePool`

- Resource VmwareNodePool represents a VMware node pool. ##
- Version: v1

### `VmwareNodePoolAutoscalingConfig`

- NodePoolAutoscaling config for the NodePool to allow for the kubernetes to scale NodePool.
- Version: v1

### `VmwarePlatformConfig`

- VmwarePlatformConfig represents configuration for the VMware platform.
- Version: v1

### `VmwareSeesawConfig`

- VmwareSeesawConfig represents configuration parameters for an already existing Seesaw load balancer. IMPORTANT: Please note that the Anthos On-Prem API will not generate or update Seesaw configurations it can only bind a pre-existing configuration to a new user cluster. IMPORTANT: When attempting to create a user cluster with a pre-existing Seesaw load balancer you will need to follow some preparation steps before calling the 'CreateVmwareCluster' API method. First you will need to create the user cluster's namespace via kubectl. The namespace will need to use the following naming convention : -gke-onprem-mgmt or -gke-onprem-mgmt depending on whether you used the 'VmwareCluster.local_name' to disambiguate collisions; for more context see the documentation of 'VmwareCluster.local_name'. Once the namespace is created you will need to create a secret resource via kubectl. This secret will contain copies of your Seesaw credentials. The Secret must be called 'user-cluster-creds' and contain Seesaw's SSH and Cert credentials. The credentials must be keyed with the following names: 'seesaw-ssh-private-key', 'seesaw-ssh-public-key', 'seesaw-ssh-ca-key', 'seesaw-ssh-ca-cert'.
- Version: v1

### `VmwareStaticIpConfig`

- Represents the network configuration required for the VMware user clusters with Static IP configurations.
- Version: v1

### `VmwareStorageConfig`

- Specifies vSphere CSI components deployment config in the VMware user cluster.
- Version: v1

### `VmwareVCenterConfig`

- Represents configuration for the VMware VCenter for the user cluster.
- Version: v1

### `VmwareVersionInfo`

- Contains information about a specific Anthos on VMware version.
- Version: v1

### `VmwareVipConfig`

- Specifies the VIP config for the VMware user cluster load balancer.
- Version: v1

### `VmwareVsphereConfig`

- VmwareVsphereConfig represents configuration for the VMware VCenter for node pool.
- Version: v1

### `VmwareVsphereTag`

- VmwareVsphereTag describes a vSphere tag to be placed on VMs in the node pool. For more information, see https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.vcenterhost.doc/GUID-E8E854DD-AA97-4E0C-8419-CE84F93C4058.html
- Version: v1

### Shape of `VmwareIpBlock`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "gateway": "string",
  "ips": "array<VmwareHostIp>",
  "netmask": "string"
}
```

### Example `VmwareIpBlock` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "gateway": "",
  "ips": [],
  "netmask": ""
}
```

## Options / Props

### `VmwareIpBlock` fields

| Field | Type | Description |
|---|---|---|
| `gateway` | string | The network gateway used by the VMware user cluster. |
| `ips` | `array<VmwareHostIp>` | The node's network configurations used by the VMware user cluster. |
| `netmask` | string | The netmask used by the VMware user cluster. |

### `VmwareLoadBalancerConfig` fields

| Field | Type | Description |
|---|---|---|
| `f5Config` | VmwareF5BigIpConfig | Configuration for F5 Big IP typed load balancers. |
| `manualLbConfig` | VmwareManualLbConfig | Manually configured load balancers. |
| `metalLbConfig` | VmwareMetalLbConfig | Configuration for MetalLB typed load balancers. |
| `seesawConfig` | VmwareSeesawConfig | Output only. Configuration for Seesaw typed load balancers. |
| `vipConfig` | VmwareVipConfig | The VIPs used by the load balancer. |

### `VmwareManualLbConfig` fields

| Field | Type | Description |
|---|---|---|
| `controlPlaneNodePort` | integer (int32) | NodePort for control plane service. The Kubernetes API server in the admin cluster is implemented as a Service of type NodePort (ex. 30968). |
| `ingressHttpNodePort` | integer (int32) | NodePort for ingress service's http. The ingress service in the admin cluster is implemented as a Service of type NodePort (ex. 32527). |
| `ingressHttpsNodePort` | integer (int32) | NodePort for ingress service's https. The ingress service in the admin cluster is implemented as a Service of type NodePort (ex. 30139). |
| `konnectivityServerNodePort` | integer (int32) | NodePort for konnectivity server service running as a sidecar in each kube-apiserver pod (ex. 30564). |

### `VmwareMetalLbConfig` fields

| Field | Type | Description |
|---|---|---|
| `addressPools` | `array<VmwareAddressPool>` | Required. AddressPools is a list of non-overlapping IP pools used by load balancer typed services. All addresses must be routable to load balancer nodes. IngressVIP must be included in the pools. |

### `VmwareNetworkConfig` fields

| Field | Type | Description |
|---|---|---|
| `controlPlaneV2Config` | VmwareControlPlaneV2Config | Configuration for control plane V2 mode. |
| `dhcpIpConfig` | VmwareDhcpIpConfig | Configuration settings for a DHCP IP configuration. |
| `hostConfig` | VmwareHostConfig | Represents common network settings irrespective of the host's IP address. |
| `podAddressCidrBlocks` | `array<string>` | Required. All pods in the cluster are assigned an RFC1918 IPv4 address from these ranges. Only a single range is supported. This field cannot be changed after creation. |
| `serviceAddressCidrBlocks` | `array<string>` | Required. All services in the cluster are assigned an RFC1918 IPv4 address from these ranges. Only a single range is supported. This field cannot be changed after creation. |
| `staticIpConfig` | VmwareStaticIpConfig | Configuration settings for a static IP configuration. |
| `vcenterNetwork` | string | vcenter_network specifies vCenter network name. Inherited from the admin cluster. |

### `VmwareNodeConfig` fields

| Field | Type | Description |
|---|---|---|
| `bootDiskSizeGb` | string (int64) | VMware disk size to be used during creation. |
| `cpus` | string (int64) | The number of CPUs for each node in the node pool. |
| `enableLoadBalancer` | boolean | Allow node pool traffic to be load balanced. Only works for clusters with MetalLB load balancers. |
| `image` | string | The OS image name in vCenter, only valid when using Windows. |
| `imageType` | string | Required. The OS image to be used for each node in a node pool. Currently `cos`, `cos_cgv2`, `ubuntu`, `ubuntu_cgv2`, `ubuntu_containerd` and `windows` are supported. |
| `labels` | `map<string, string>` | The map of Kubernetes labels (key/value pairs) to be applied to each node. These will added in addition to any default label(s) that Kubernetes may apply to the node. In case of conflict in label keys, the applied set may differ depending on the Kubernetes version -- it's best to assume the behavior is undefined and conflicts should be avoided. For more information, including usage and the valid values, see: https://kubernetes.io/docs/concepts/overview/working-with-objects/labels/ |
| `memoryMb` | string (int64) | The megabytes of memory for each node in the node pool. |
| `replicas` | string (int64) | The number of nodes in the node pool. |
| `taints` | `array<NodeTaint>` | The initial taints assigned to nodes of this node pool. |
| `vsphereConfig` | VmwareVsphereConfig | Specifies the vSphere config for node pool. |

### `VmwareNodePool` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Annotations on the node pool. This field has the same restrictions as Kubernetes annotations. The total size of all keys and values combined is limited to 256k. Key can have 2 segments: prefix (optional) and name (required), separated by a slash (/). Prefix must be a DNS subdomain. Name must be 63 characters or less, begin and end with alphanumerics, with dashes (-), underscores (\_), dots (.), and alphanumerics between. |
| `config` | VmwareNodeConfig | Required. The node configuration of the node pool. |
| `createTime` | string (google-datetime) | Output only. The time at which this node pool was created. |
| `deleteTime` | string (google-datetime) | Output only. The time at which this node pool was deleted. If the resource is not deleted, this must be empty |
| `displayName` | string | The display name for the node pool. |
| `etag` | string | This checksum is computed by the server based on the value of other fields, and may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding. Allows clients to perform consistent read-modify-writes through optimistic concurrency control. |
| `name` | string | Immutable. The resource name of this node pool. |
| `nodePoolAutoscaling` | VmwareNodePoolAutoscalingConfig | Node pool autoscaling config for the node pool. |
| `onPremVersion` | string | Anthos version for the node pool. Defaults to the user cluster version. |
| `reconciling` | boolean | Output only. If set, there are currently changes in flight to the node pool. |
| `state` | string enum | Output only. The current state of the node pool. Values: `STATE_UNSPECIFIED`, `PROVISIONING`, `RUNNING`, `RECONCILING`, `STOPPING`, `ERROR`, `DEGRADED`. |
| `status` | ResourceStatus | Output only. ResourceStatus representing the detailed VMware node pool state. |
| `uid` | string | Output only. The unique identifier of the node pool. |
| `updateTime` | string (google-datetime) | Output only. The time at which this node pool was last updated. |
| `validationCheck` | ValidationCheck | The validation check for the node pool. |

### `VmwareNodePoolAutoscalingConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxReplicas` | integer (int32) | Maximum number of replicas in the NodePool. |
| `minReplicas` | integer (int32) | Minimum number of replicas in the NodePool. |

### `VmwarePlatformConfig` fields

| Field | Type | Description |
|---|---|---|
| `bundles` | `array<VmwareBundleConfig>` | Output only. The list of bundles installed in the admin cluster. |
| `platformVersion` | string | Output only. The platform version e.g. 1.13.2. |
| `requiredPlatformVersion` | string | Input only. The required platform version e.g. 1.13.1. If the current platform version is lower than the target version, the platform version will be updated to the target version. If the target version is not installed in the platform (bundle versions), download the target version bundle. |
| `status` | ResourceStatus | Output only. Resource status for the platform. |

### `VmwareSeesawConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableHa` | boolean | Enable two load balancer VMs to achieve a highly-available Seesaw load balancer. |
| `group` | string | Required. In general the following format should be used for the Seesaw group name: seesaw-for-\[cluster_name\]. |
| `ipBlocks` | `array<VmwareIpBlock>` | Required. The IP Blocks to be used by the Seesaw load balancer |
| `masterIp` | string | Required. MasterIP is the IP announced by the master of Seesaw group. |
| `stackdriverName` | string | Name to be used by Stackdriver. |
| `vms` | `array<string>` | Names of the VMs created for this Seesaw group. |

### `VmwareStaticIpConfig` fields

| Field | Type | Description |
|---|---|---|
| `ipBlocks` | `array<VmwareIpBlock>` | Represents the configuration values for static IP allocation to nodes. |

### `VmwareStorageConfig` fields

| Field | Type | Description |
|---|---|---|
| `vsphereCsiDisabled` | boolean | Whether or not to deploy vSphere CSI components in the VMware user cluster. Enabled by default. |

### `VmwareVCenterConfig` fields

| Field | Type | Description |
|---|---|---|
| `address` | string | Output only. The vCenter IP address. |
| `caCertData` | string | Contains the vCenter CA certificate public key for SSL verification. |
| `cluster` | string | The name of the vCenter cluster for the user cluster. |
| `datacenter` | string | The name of the vCenter datacenter for the user cluster. |
| `datastore` | string | The name of the vCenter datastore for the user cluster. |
| `folder` | string | The name of the vCenter folder for the user cluster. |
| `resourcePool` | string | The name of the vCenter resource pool for the user cluster. |
| `storagePolicyName` | string | The name of the vCenter storage policy for the user cluster. |

### `VmwareVersionInfo` fields

| Field | Type | Description |
|---|---|---|
| `dependencies` | `array<UpgradeDependency>` | The list of upgrade dependencies for this version. |
| `hasDependencies` | boolean | If set, the cluster dependencies (e.g. the admin cluster, other user clusters managed by the same admin cluster) must be upgraded before this version can be installed or upgraded to. |
| `isInstalled` | boolean | If set, the version is installed in the admin cluster. Otherwise, the version bundle must be downloaded and installed before a user cluster can be created at or upgraded to this version. |
| `version` | string | Version number e.g. 1.13.1-gke.1000. |

### `VmwareVipConfig` fields

| Field | Type | Description |
|---|---|---|
| `controlPlaneVip` | string | The VIP which you previously set aside for the Kubernetes API of this cluster. |
| `ingressVip` | string | The VIP which you previously set aside for ingress traffic into this cluster. |

### `VmwareVsphereConfig` fields

| Field | Type | Description |
|---|---|---|
| `datastore` | string | The name of the vCenter datastore. Inherited from the user cluster. |
| `hostGroups` | `array<string>` | Vsphere host groups to apply to all VMs in the node pool |
| `tags` | `array<VmwareVsphereTag>` | Tags to apply to VMs. |

### `VmwareVsphereTag` fields

| Field | Type | Description |
|---|---|---|
| `category` | string | The Vsphere tag category. |
| `tag` | string | The Vsphere tag name. |

## Notes

- Generated from the Discovery document(s) v1 of `gkeonprem` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/gkeonprem.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261029) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/gkeonprem.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Source: https://gkeonprem.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `VmwareSeesawConfig`): the namespace naming convention "-gke-onprem-mgmt or -gke-onprem-mgmt" lost the name before the hyphen in both alternatives (the user cluster name or the `VmwareCluster.local_name`, as the same description says), so the first and second formats are indistinguishable as written. Check `VmwareCluster.local_name` and the product's REST reference before relying on such a format.

## Related

- [README.md](./README.md)
