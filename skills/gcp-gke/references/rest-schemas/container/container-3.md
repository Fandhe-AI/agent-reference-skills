---
source:
  - https://container.googleapis.com/$discovery/rest?version=v1
  - https://container.googleapis.com/$discovery/rest?version=v1beta1
---

# Kubernetes Engine API message schemas (container) (part 3/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/container/`.

### `ServerConfig` (v1beta1)

- Kubernetes Engine service configuration.
- Version: v1beta1

### `ServiceExternalIPsConfig`

- Config to block services with externalIPs field.
- Version: v1 (same fields in v1beta1)

### `SetAddonsConfigRequest`

- SetAddonsConfigRequest sets the addons associated with the cluster.
- Version: v1 (same fields in v1beta1)

### `SetLabelsRequest`

- SetLabelsRequest sets the Google Cloud Platform labels on a Google Container Engine cluster, which will in turn set them for Google Compute Engine resources used by that cluster
- Version: v1 (same fields in v1beta1)

### `SetLegacyAbacRequest`

- SetLegacyAbacRequest enables or disables the ABAC authorization mechanism for a cluster.
- Version: v1 (same fields in v1beta1)

### `SetLocationsRequest`

- SetLocationsRequest sets the locations of the cluster.
- Version: v1 (same fields in v1beta1)

### `SetLoggingServiceRequest`

- SetLoggingServiceRequest sets the logging service of a cluster.
- Version: v1 (same fields in v1beta1)

### `SetMaintenancePolicyRequest`

- SetMaintenancePolicyRequest sets the maintenance policy for a cluster.
- Version: v1 (same fields in v1beta1)

### `SetMasterAuthRequest`

- SetMasterAuthRequest updates the admin password of a cluster.
- Version: v1 (same fields in v1beta1)

### `SetMonitoringServiceRequest`

- SetMonitoringServiceRequest sets the monitoring service of a cluster.
- Version: v1 (same fields in v1beta1)

### `SetNetworkPolicyRequest`

- SetNetworkPolicyRequest enables/disables network policy for a cluster.
- Version: v1 (same fields in v1beta1)

### `SetNodePoolAutoscalingRequest`

- SetNodePoolAutoscalingRequest sets the autoscaler settings of a node pool.
- Version: v1 (same fields in v1beta1)

### `SetNodePoolManagementRequest`

- SetNodePoolManagementRequest sets the node management properties of a node pool.
- Version: v1 (same fields in v1beta1)

### `SetNodePoolSizeRequest`

- SetNodePoolSizeRequest sets the size of a node pool.
- Version: v1 (same fields in v1beta1)

### `ShieldedInstanceConfig`

- A set of Shielded Instance options.
- Version: v1 (same fields in v1beta1)

### `ShieldedNodes`

- Configuration of Shielded Nodes feature.
- Version: v1 (same fields in v1beta1)

### `SliceControllerConfig`

- Configuration for the Slice Controller.
- Version: v1 (same fields in v1beta1)

### `SlurmOperatorConfig`

- Configuration for the Slurm Operator.
- Version: v1 (same fields in v1beta1)

### `SoleTenantConfig`

- SoleTenantConfig contains the NodeAffinities to specify what shared sole tenant node groups should back the node pool.
- Version: v1 (same fields in v1beta1)

### `StandardRolloutPolicy`

- Standard rollout policy is the default policy for blue-green.
- Version: v1 (same fields in v1beta1)

### `StartIPRotationRequest`

- StartIPRotationRequest creates a new IP for the cluster and then performs a node upgrade on each node pool to point to the new IP.
- Version: v1 (same fields in v1beta1)

### `StatefulHAConfig`

- Configuration for the Stateful HA add-on.
- Version: v1 (same fields in v1beta1)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta1)

### `StatusCondition`

- StatusCondition describes why a cluster or a node pool has a certain status (e.g., ERROR or DEGRADED).
- Version: v1 (same fields in v1beta1)

### `SwapConfig`

- Configuration for swap memory on a node pool.
- Version: v1 (same fields in v1beta1)

### `SyncRotationConfig`

- SyncRotationConfig is config for secret manager auto rotation.
- Version: v1 (same fields in v1beta1)

### `TaintConfig`

- TaintConfig contains the configuration for the taints of the node pool.
- Version: v1 (same fields in v1beta1)

### `TimeOfDay`

- Represents a time of day. The date and time zone are either not significant or are specified elsewhere. An API may choose to allow leap seconds. Related types are google.type.Date and `google.protobuf.Timestamp`.
- Version: v1 (same fields in v1beta1)

### `TimeWindow`

- Represents an arbitrary window of time.
- Version: v1 (same fields in v1beta1)

### `TopologyManager`

- TopologyManager defines the configuration options for the `kubelet` Topology Manager component (https://kubernetes.io/docs/tasks/administer-cluster/topology-manager/). For more information about the supported machine types and versions for the Topology Manager in GKE, see Customizing node system configuration (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/node-system-config#kubelet-resource-managers).
- Version: v1 (same fields in v1beta1)

### `TpuConfig`

- Configuration for Cloud TPU. This message is deprecated due to the deprecation of 2VM TPU. The end of life date for 2VM TPU is 2025-04-25.
- Version: v1beta1

### `UpdateClusterRequest`

- UpdateClusterRequest updates the settings of a cluster.
- Version: v1 (same fields in v1beta1)

### `UpdateInfo`

- UpdateInfo contains resource (instance groups, etc), status and other intermediate information relevant to a node pool upgrade.
- Version: v1 (same fields in v1beta1)

### `UpdateMasterRequest`

- UpdateMasterRequest updates the master of the cluster.
- Version: v1 (same fields in v1beta1)

### `UpdateNodePoolRequest`

- UpdateNodePoolRequests update a node pool's image and/or version.
- Version: v1

### `UpdateNodePoolRequest` (v1beta1)

- SetNodePoolVersionRequest updates the version of a node pool.
- Version: v1beta1

### `UpgradeAvailableEvent`

- UpgradeAvailableEvent is a notification sent to customers when a new available version is released.
- Version: v1

### `UpgradeAvailableEvent` (v1beta1)

- UpgradeAvailableEvent is a notification sent to customers when a new available version is released.
- Version: v1beta1

### `UpgradeDetails`

- UpgradeDetails contains detailed information of each individual upgrade operation.
- Version: v1 (same fields in v1beta1)

### `UpgradeEvent`

- UpgradeEvent is a notification sent to customers by the cluster server when a resource is upgrading.
- Version: v1 (same fields in v1beta1)

### `UpgradeInfoEvent`

- UpgradeInfoEvent is a notification sent to customers about the upgrade information of a resource.
- Version: v1 (same fields in v1beta1)

### `UpgradeSettings`

- These upgrade settings control the level of parallelism and the level of disruption caused by an upgrade. maxUnavailable controls the number of nodes that can be simultaneously unavailable. maxSurge controls the number of additional nodes that can be added to the node pool temporarily for the time of the upgrade to increase the number of available nodes. (maxUnavailable + maxSurge) determines the level of parallelism (how many nodes are being upgraded at the same time). Note: upgrades inevitably introduce some disruption since workloads need to be moved from old nodes to new, upgraded ones. Even if maxUnavailable=0, this holds true. (Disruption stays within the limits of PodDisruptionBudget, if it is configured.) Consider a hypothetical node pool with 5 nodes having maxSurge=2, maxUnavailable=1. This means the upgrade process upgrades 3 nodes simultaneously. It creates 2 additional (upgraded) nodes, then it brings down 3 old (not yet upgraded) nodes at the same time. This ensures that there are always at least 4 nodes available. These upgrade settings configure the upgrade strategy for the node pool. Use strategy to switch between the strategies applied to the node pool. If the strategy is ROLLING, use max_surge and max_unavailable to control the level of parallelism and the level of disruption caused by upgrade. 1. maxSurge controls the number of additional nodes that can be added to the node pool temporarily for the time of the upgrade to increase the number of available nodes. 2. maxUnavailable controls the number of nodes that can be simultaneously unavailable. 3. (maxUnavailable + maxSurge) determines the level of parallelism (how many nodes are being upgraded at the same time). If the strategy is BLUE_GREEN, use blue_green_settings to configure the blue-green upgrade related settings. 1. standard_rollout_policy is the default policy. The policy is used to control the way blue pool gets drained. The draining is executed in the batch mode. The batch size could be specified as either percentage of the node pool size or the number of nodes. batch_soak_duration is the soak time after each batch gets drained. 2. node_pool_soak_duration is the soak time after all blue nodes are drained. After this period, the blue pool nodes will be deleted.
- Version: v1 (same fields in v1beta1)

### `UsableSubnetwork`

- UsableSubnetwork resource returns the subnetwork name, its associated network and the primary CIDR range.
- Version: v1 (same fields in v1beta1)

### `UsableSubnetworkSecondaryRange`

- Secondary IP range of a usable subnetwork.
- Version: v1 (same fields in v1beta1)

### `UserManagedKeysConfig`

- UserManagedKeysConfig holds the resource address to Keys which are used for signing certs and token that are used for communication within cluster.
- Version: v1 (same fields in v1beta1)

### `VerticalPodAutoscaling`

- VerticalPodAutoscaling contains global, per-cluster information required by Vertical Pod Autoscaler to automatically adjust the resources of pods controlled by it.
- Version: v1 (same fields in v1beta1)

### `VirtualNIC`

- Configuration of gVNIC feature.
- Version: v1 (same fields in v1beta1)

### `WindowsNodeConfig`

- Parameters that can be configured on Windows nodes. Windows Node Config that define the parameters that will be used to configure the Windows node pool settings.
- Version: v1 (same fields in v1beta1)

### `WindowsVersion`

- Windows server version.
- Version: v1beta1

### `WindowsVersions`

- Windows server versions.
- Version: v1beta1

### `WizSensorConfig`

- Configuration for the Wiz Sensor add-on.
- Version: v1 (same fields in v1beta1)

### `WorkloadALTSConfig`

- Configuration for direct-path (via ALTS) with workload identity. This feature is not officially supported for external customers in Kubernetes Engine when using Workload Identity.
- Version: v1beta1

### `WorkloadCertificates`

- Configuration for issuance of mTLS keys and certificates to Kubernetes pods.
- Version: v1beta1

### `WorkloadConfig`

- WorkloadConfig defines the flags to enable or disable the workload configurations for the cluster.
- Version: v1beta1

### `WorkloadIdentityConfig`

- Configuration for the use of Kubernetes Service Accounts in IAM policies.
- Version: v1

### `WorkloadIdentityConfig` (v1beta1)

- Configuration for the use of Kubernetes Service Accounts in IAM policies.
- Version: v1beta1

### `WorkloadMetadataConfig`

- WorkloadMetadataConfig defines the metadata configuration to expose to workloads on the node pool.
- Version: v1

### `WorkloadMetadataConfig` (v1beta1)

- WorkloadMetadataConfig defines the metadata configuration to expose to workloads on the node pool.
- Version: v1beta1

### `WorkloadPolicyConfig`

- WorkloadPolicyConfig is the configuration related to GCW workload policy
- Version: v1 (same fields in v1beta1)

### `WritableCgroups`

- Defines writable cgroups configuration.
- Version: v1 (same fields in v1beta1)

### Shape of `ServerConfig` (v1beta1)

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "channels": "array<ReleaseChannelConfig>",
  "defaultClusterVersion": "string",
  "defaultImageType": "string",
  "validImageTypes": "array<string>",
  "validMasterVersions": "array<string>",
  "validNodeVersions": "array<string>",
  "windowsVersionMaps": "map<string, WindowsVersions>"
}
```

### Example `ServerConfig` value (v1beta1)

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "channels": [],
  "defaultClusterVersion": "",
  "defaultImageType": "",
  "validImageTypes": [],
  "validMasterVersions": [],
  "validNodeVersions": [],
  "windowsVersionMaps": {}
}
```

## Options / Props

### `ServerConfig` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `channels` | `array<ReleaseChannelConfig>` (definition for this version: [`ReleaseChannelConfig` (v1beta1)](./container-2.md#releasechannelconfig-v1beta1)) | List of release channel configurations. |
| `defaultClusterVersion` | string | Version of Kubernetes the service deploys by default. |
| `defaultImageType` | string | Default image type. |
| `validImageTypes` | `array<string>` | List of valid image types. |
| `validMasterVersions` | `array<string>` | List of valid master versions, in descending order. |
| `validNodeVersions` | `array<string>` | List of valid node upgrade target versions, in descending order. |
| `windowsVersionMaps` | `map<string, WindowsVersions>` | Maps of Kubernetes version and supported Windows server versions. |

### `ServiceExternalIPsConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Whether Services with ExternalIPs field are allowed or not. |

### `SetAddonsConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `addonsConfig` | AddonsConfig (definitions by version: [`AddonsConfig` (v1)](./container-1.md#addonsconfig), [`AddonsConfig` (v1beta1)](./container-1.md#addonsconfig-v1beta1)) | Required. The desired configurations for the various addons available to run in the cluster. |
| `clusterId` | string | Deprecated. The name of the cluster to upgrade. This field has been deprecated and replaced by the name field. |
| `name` | string | The name (project, location, cluster) of the cluster to set addons. Specified in the format `projects/*/locations/*/clusters/*`. |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `SetLabelsRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Deprecated. The name of the cluster. This field has been deprecated and replaced by the name field. |
| `labelFingerprint` | string | Required. The fingerprint of the previous set of labels for this resource, used to detect conflicts. The fingerprint is initially generated by Kubernetes Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash when updating or changing labels. Make a `get()` request to the resource to get the latest fingerprint. |
| `name` | string | The name (project, location, cluster name) of the cluster to set labels. Specified in the format `projects/*/locations/*/clusters/*`. |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `resourceLabels` | `map<string, string>` | Required. The labels to set for that cluster. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `SetLegacyAbacRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Deprecated. The name of the cluster to update. This field has been deprecated and replaced by the name field. |
| `enabled` | boolean | Required. Whether ABAC authorization will be enabled in the cluster. |
| `name` | string | The name (project, location, cluster name) of the cluster to set legacy abac. Specified in the format `projects/*/locations/*/clusters/*`. |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `SetLocationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Deprecated. The name of the cluster to upgrade. This field has been deprecated and replaced by the name field. |
| `locations` | `array<string>` | Required. The desired list of Google Compute Engine zones (https://cloud.google.com/compute/docs/zones#available) in which the cluster's nodes should be located. Changing the locations a cluster is in will result in nodes being either created or removed from the cluster, depending on whether locations are being added or removed. This list must always include the cluster's primary zone. |
| `name` | string | The name (project, location, cluster) of the cluster to set locations. Specified in the format `projects/*/locations/*/clusters/*`. |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `SetLoggingServiceRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Deprecated. The name of the cluster to upgrade. This field has been deprecated and replaced by the name field. |
| `loggingService` | string | Required. The logging service the cluster should use to write logs. Currently available options: \* `logging.googleapis.com/kubernetes` - The Cloud Logging service with a Kubernetes-native resource model \* `logging.googleapis.com` - The legacy Cloud Logging service (no longer available as of GKE 1.15). \* `none` - no logs will be exported from the cluster. If left as an empty string,`logging.googleapis.com/kubernetes` will be used for GKE 1.14+ or `logging.googleapis.com` for earlier versions. |
| `name` | string | The name (project, location, cluster) of the cluster to set logging. Specified in the format `projects/*/locations/*/clusters/*`. |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `SetMaintenancePolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Required. The name of the cluster to update. |
| `maintenancePolicy` | MaintenancePolicy | Required. The maintenance policy to be set for the cluster. An empty field clears the existing maintenance policy. |
| `name` | string | The name (project, location, cluster name) of the cluster to set maintenance policy. Specified in the format `projects/*/locations/*/clusters/*`. |
| `projectId` | string | Required. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). |
| `zone` | string | Required. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. |

### `SetMasterAuthRequest` fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | Required. The exact form of action to be taken on the master auth. Values: `UNKNOWN`, `SET_PASSWORD`, `GENERATE_PASSWORD`, `SET_USERNAME`. |
| `clusterId` | string | Deprecated. The name of the cluster to upgrade. This field has been deprecated and replaced by the name field. |
| `name` | string | The name (project, location, cluster) of the cluster to set auth. Specified in the format `projects/*/locations/*/clusters/*`. |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `update` | MasterAuth | Required. A description of the update. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `SetMonitoringServiceRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Deprecated. The name of the cluster to upgrade. This field has been deprecated and replaced by the name field. |
| `monitoringService` | string | Required. The monitoring service the cluster should use to write metrics. Currently available options: \* `monitoring.googleapis.com/kubernetes` - The Cloud Monitoring service with a Kubernetes-native resource model \* `monitoring.googleapis.com` - The legacy Cloud Monitoring service (no longer available as of GKE 1.15). \* `none` - No metrics will be exported from the cluster. If left as an empty string,`monitoring.googleapis.com/kubernetes` will be used for GKE 1.14+ or `monitoring.googleapis.com` for earlier versions. |
| `name` | string | The name (project, location, cluster) of the cluster to set monitoring. Specified in the format `projects/*/locations/*/clusters/*`. |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `SetNetworkPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Deprecated. The name of the cluster. This field has been deprecated and replaced by the name field. |
| `name` | string | The name (project, location, cluster name) of the cluster to set networking policy. Specified in the format `projects/*/locations/*/clusters/*`. |
| `networkPolicy` | NetworkPolicy | Required. Configuration options for the NetworkPolicy feature. |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `SetNodePoolAutoscalingRequest` fields

| Field | Type | Description |
|---|---|---|
| `autoscaling` | NodePoolAutoscaling | Required. Autoscaling configuration for the node pool. |
| `clusterId` | string | Deprecated. The name of the cluster to upgrade. This field has been deprecated and replaced by the name field. |
| `name` | string | The name (project, location, cluster, node pool) of the node pool to set autoscaler settings. Specified in the format `projects/*/locations/*/clusters/*/nodePools/*`. |
| `nodePoolId` | string | Deprecated. The name of the node pool to upgrade. This field has been deprecated and replaced by the name field. |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `SetNodePoolManagementRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Deprecated. The name of the cluster to update. This field has been deprecated and replaced by the name field. |
| `management` | NodeManagement | Required. NodeManagement configuration for the node pool. |
| `name` | string | The name (project, location, cluster, node pool id) of the node pool to set management properties. Specified in the format `projects/*/locations/*/clusters/*/nodePools/*`. |
| `nodePoolId` | string | Deprecated. The name of the node pool to update. This field has been deprecated and replaced by the name field. |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `SetNodePoolSizeRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Deprecated. The name of the cluster to update. This field has been deprecated and replaced by the name field. |
| `name` | string | The name (project, location, cluster, node pool id) of the node pool to set size. Specified in the format `projects/*/locations/*/clusters/*/nodePools/*`. |
| `nodeCount` | integer (int32) | Required. The desired node count for the pool. |
| `nodePoolId` | string | Deprecated. The name of the node pool to update. This field has been deprecated and replaced by the name field. |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `ShieldedInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableIntegrityMonitoring` | boolean | Defines whether the instance has integrity monitoring enabled. Enables monitoring and attestation of the boot integrity of the instance. The attestation is performed against the integrity policy baseline. This baseline is initially derived from the implicitly trusted boot image when the instance is created. |
| `enableSecureBoot` | boolean | Defines whether the instance has Secure Boot enabled. Secure Boot helps ensure that the system only runs authentic software by verifying the digital signature of all boot components, and halting the boot process if signature verification fails. |

### `ShieldedNodes` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Whether Shielded Nodes features are enabled on all nodes in this cluster. |

### `SliceControllerConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Optional. Indicates whether Slice Controller is enabled in the cluster. |

### `SlurmOperatorConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | When enabled, it runs a Slurm Operator that manages the set of compute pods for Slurm Cluster. |

### `SoleTenantConfig` fields

| Field | Type | Description |
|---|---|---|
| `minNodeCpus` | integer (int32) | Optional. The minimum number of virtual CPUs this instance will consume when running on a sole-tenant node. This field can only be set if the node pool is created in a shared sole-tenant node group. |
| `nodeAffinities` | `array<NodeAffinity>` | NodeAffinities used to match to a shared sole tenant node group. |

### `StandardRolloutPolicy` fields

| Field | Type | Description |
|---|---|---|
| `batchNodeCount` | integer (int32) | Number of blue nodes to drain in a batch. |
| `batchPercentage` | number (float) | Percentage of the blue pool nodes to drain in a batch. The range of this field should be (0.0, 1.0\]. |
| `batchSoakDuration` | string (google-duration) | Soak time after each batch gets drained. Default to zero. |

### `StartIPRotationRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Deprecated. The name of the cluster. This field has been deprecated and replaced by the name field. |
| `name` | string | The name (project, location, cluster name) of the cluster to start IP rotation. Specified in the format `projects/*/locations/*/clusters/*`. |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `rotateCredentials` | boolean | Whether to rotate credentials during IP rotation. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `StatefulHAConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Whether the Stateful HA add-on is enabled for this cluster. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `StatusCondition` fields

| Field | Type | Description |
|---|---|---|
| `canonicalCode` | string enum | Canonical code of the condition. Values: `OK`, `CANCELLED`, `UNKNOWN`, `INVALID_ARGUMENT`, `DEADLINE_EXCEEDED`, `NOT_FOUND`, `ALREADY_EXISTS`, `PERMISSION_DENIED`, `UNAUTHENTICATED`, `RESOURCE_EXHAUSTED`, `FAILED_PRECONDITION`, `ABORTED`, `OUT_OF_RANGE`, `UNIMPLEMENTED`, `INTERNAL`, `UNAVAILABLE`, `DATA_LOSS`. |
| `code` | string enum | Machine-friendly representation of the condition Deprecated. Use canonical_code instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `canonicalCode` (`canonical_code` in the description). Values: `UNKNOWN`, `GCE_STOCKOUT`, `GKE_SERVICE_ACCOUNT_DELETED`, `GCE_QUOTA_EXCEEDED`, `SET_BY_OPERATOR`, `CLOUD_KMS_KEY_ERROR`, `CA_EXPIRING`, `NODE_SERVICE_ACCOUNT_MISSING_PERMISSIONS`, `CLOUD_KMS_KEY_DESTROYED`. |
| `message` | string | Human-friendly representation of the condition |

### `SwapConfig` fields

| Field | Type | Description |
|---|---|---|
| `bootDiskProfile` | BootDiskProfile | Swap on the node's boot disk. |
| `dedicatedLocalSsdProfile` | DedicatedLocalSsdProfile | Provisions a new, separate local NVMe SSD exclusively for swap. |
| `enabled` | boolean | Optional. Enables or disables swap for the node pool. |
| `encryptionConfig` | EncryptionConfig | Optional. If omitted, swap space is encrypted by default. |
| `ephemeralLocalSsdProfile` | EphemeralLocalSsdProfile | Swap on the local SSD shared with pod ephemeral storage. |

### `SyncRotationConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Whether the rotation is enabled. |
| `rotationInterval` | string (google-duration) | The interval between two consecutive rotations. Default rotation interval is 2 minutes. |

### `TaintConfig` fields

| Field | Type | Description |
|---|---|---|
| `architectureTaintBehavior` | string enum | Optional. Controls architecture tainting behavior. Values: `ARCHITECTURE_TAINT_BEHAVIOR_UNSPECIFIED`, `NONE`, `ARM`. `ARCHITECTURE_TAINT_BEHAVIOR_UNSPECIFIED` defaults to `ARM`. |

### `TimeOfDay` fields

| Field | Type | Description |
|---|---|---|
| `hours` | integer (int32) | Hours of a day in 24 hour format. Must be greater than or equal to 0 and typically must be less than or equal to 23. An API may choose to allow the value "24:00:00" for scenarios like business closing time. |
| `minutes` | integer (int32) | Minutes of an hour. Must be greater than or equal to 0 and less than or equal to 59. |
| `nanos` | integer (int32) | Fractions of seconds, in nanoseconds. Must be greater than or equal to 0 and less than or equal to 999,999,999. |
| `seconds` | integer (int32) | Seconds of a minute. Must be greater than or equal to 0 and typically must be less than or equal to 59. An API may allow the value 60 if it allows leap-seconds. |

### `TimeWindow` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | The time that the window ends. The end time should take place after the start time. |
| `maintenanceExclusionOptions` | MaintenanceExclusionOptions | MaintenanceExclusionOptions provides maintenance exclusion related options. |
| `startTime` | string (google-datetime) | The time that the window first starts. |

### `TopologyManager` fields

| Field | Type | Description |
|---|---|---|
| `policy` | string | Configures the strategy for resource alignment. Allowed values are: \* none: the default policy, and does not perform any topology alignment. \* restricted: the topology manager stores the preferred NUMA node affinity for the container, and will reject the pod if the affinity if not preferred. \* best-effort: the topology manager stores the preferred NUMA node affinity for the container. If the affinity is not preferred, the topology manager will admit the pod to the node anyway. \* single-numa-node: the topology manager determines if the single NUMA node affinity is possible. If it is, Topology Manager will store this and the Hint Providers can then use this information when making the resource allocation decision. If, however, this is not possible then the Topology Manager will reject the pod from the node. This will result in a pod in a Terminated state with a pod admission failure. The default policy value is 'none' if unspecified. Details about each strategy can be found here (https://kubernetes.io/docs/tasks/administer-cluster/topology-manager/#topology-manager-policies). |
| `scope` | string | The Topology Manager aligns resources in following scopes: \* container \* pod The default scope is 'container' if unspecified. See https://kubernetes.io/docs/tasks/administer-cluster/topology-manager/#topology-manager-scopes |

### `TpuConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Whether Cloud TPU integration is enabled or not. |
| `ipv4CidrBlock` | string | IPv4 CIDR block reserved for Cloud TPU in the VPC. |
| `useServiceNetworking` | boolean | Whether to use service networking for Cloud TPU or not. |

### `UpdateClusterRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Deprecated. The name of the cluster to upgrade. This field has been deprecated and replaced by the name field. |
| `name` | string | The name (project, location, cluster) of the cluster to update. Specified in the format `projects/*/locations/*/clusters/*`. |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `update` | ClusterUpdate (definitions by version: [`ClusterUpdate` (v1)](./container-1.md#clusterupdate), [`ClusterUpdate` (v1beta1)](./container-1.md#clusterupdate-v1beta1)) | Required. A description of the update. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `UpdateInfo` fields

| Field | Type | Description |
|---|---|---|
| `blueGreenInfo` | BlueGreenInfo (definitions by version: [`BlueGreenInfo` (v1)](./container-1.md#bluegreeninfo), [`BlueGreenInfo` (v1beta1)](./container-1.md#bluegreeninfo-v1beta1)) | Information of a blue-green upgrade. |

### `UpdateMasterRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Deprecated. The name of the cluster to upgrade. This field has been deprecated and replaced by the name field. |
| `masterVersion` | string | Required. The Kubernetes version to change the master to. Users may specify either explicit versions offered by Kubernetes Engine or version aliases, which have the following behavior: - "latest": picks the highest valid Kubernetes version - "1.X": picks the highest valid patch+gke.N patch in the 1.X version - "1.X.Y": picks the highest valid gke.N patch in the 1.X.Y version - "1.X.Y-gke.N": picks an explicit Kubernetes version - "-": picks the default Kubernetes version |
| `name` | string | The name (project, location, cluster) of the cluster to update. Specified in the format `projects/*/locations/*/clusters/*`. |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `UpdateNodePoolRequest` fields

| Field | Type | Description |
|---|---|---|
| `accelerators` | `array<AcceleratorConfig>` (definition for this version: [`AcceleratorConfig` (v1)](./container-1.md#acceleratorconfig)) | A list of hardware accelerators to be attached to each node. See https://cloud.google.com/compute/docs/gpus for more information about support for GPUs. |
| `bootDisk` | BootDisk | The desired boot disk config for nodes in the node pool. Initiates an upgrade operation that migrates the nodes in the node pool to the specified boot disk config. |
| `clusterId` | string | Deprecated. The name of the cluster to upgrade. This field has been deprecated and replaced by the name field. |
| `confidentialNodes` | ConfidentialNodes | Confidential nodes config. All the nodes in the node pool will be Confidential VM once enabled. |
| `consolidationDelay` | string (google-duration) | Consolidation delay defines duration after which the Cluster Autoscaler can scale down underutilized nodes. If not set, nodes are scaled down by default behavior, i.e. according to the chosen autoscaling profile. |
| `containerdConfig` | ContainerdConfig | The desired containerd config for nodes in the node pool. Initiates an upgrade operation that recreates the nodes with the new config. |
| `diskSizeGb` | string (int64) | Optional. The desired disk size for nodes in the node pool specified in GB. The smallest allowed disk size is 10GB. Initiates an upgrade operation that migrates the nodes in the node pool to the specified disk size. |
| `diskType` | string | Optional. The desired disk type (e.g. 'pd-standard', 'pd-ssd' or 'pd-balanced') for nodes in the node pool. Initiates an upgrade operation that migrates the nodes in the node pool to the specified disk type. |
| `etag` | string | The current etag of the node pool. If an etag is provided and does not match the current etag of the node pool, update will be blocked and an ABORTED error will be returned. |
| `fastSocket` | FastSocket | Enable or disable NCCL fast socket for the node pool. |
| `flexStart` | boolean | Flex Start flag for enabling Flex Start VM. |
| `gcfsConfig` | GcfsConfig | GCFS config. |
| `gvnic` | VirtualNIC | Enable or disable gvnic on the node pool. |
| `image` | string | The desired name of the image name to use for this node. This is used to create clusters using a custom image. |
| `imageProject` | string | The project containing the desired image to use for this node pool. This is used to create clusters using a custom image. |
| `imageType` | string | Required. The desired image type for the node pool. Please see https://cloud.google.com/kubernetes-engine/docs/concepts/node-images for available image types. |
| `kubeletConfig` | NodeKubeletConfig | Node kubelet configs. |
| `labels` | NodeLabels | The desired node labels to be applied to all nodes in the node pool. If this field is not present, the labels will not be changed. Otherwise, the existing node labels will be \*replaced\* with the provided labels. |
| `linuxNodeConfig` | LinuxNodeConfig | Parameters that can be configured on Linux nodes. |
| `locations` | `array<string>` | The desired list of Google Compute Engine zones (https://cloud.google.com/compute/docs/zones#available) in which the node pool's nodes should be located. Changing the locations for a node pool will result in nodes being either created or removed from the node pool, depending on whether locations are being added or removed. Warning: It is recommended to update node pool locations in a standalone API call. Do not combine a location update with changes to other fields (such as `tags`, `labels`, `taints`, etc.) in the same request. Otherwise, the API performs a structural modification where changes to other fields will only apply to newly created nodes and will not be applied to existing nodes in the node pool. To ensure all nodes are updated consistently, use a separate API call for location changes. |
| `loggingConfig` | NodePoolLoggingConfig | Logging configuration. |
| `machineType` | string | Optional. The desired Google Compute Engine machine type (https://cloud.google.com/compute/docs/machine-types) for nodes in the node pool. Initiates an upgrade operation that migrates the nodes in the node pool to the specified machine type. |
| `maintenancePolicy` | NodePoolMaintenancePolicy | Optional. Specifies the maintenance policy for the node pool, including maintenance exclusion options. |
| `maxRunDuration` | string (google-duration) | The maximum duration for the nodes to exist. If unspecified, the nodes can exist indefinitely. |
| `name` | string | The name (project, location, cluster, node pool) of the node pool to update. Specified in the format `projects/*/locations/*/clusters/*/nodePools/*`. |
| `nodeConfigUpdateMode` | string enum | Optional. Option to specify the rollout strategy to apply node pool configuration updates. If unspecified, standard rolling update strategy with VM recreation is used as the default behavior. Values: `NODE_CONFIG_UPDATE_MODE_UNSPECIFIED`, `LIVE_UPDATE_WITHOUT_DRAIN`. |
| `nodeDrainConfig` | NodeDrainConfig | The desired node drain configuration for nodes in the node pool. |
| `nodeNetworkConfig` | NodeNetworkConfig | Node network config. |
| `nodePoolId` | string | Deprecated. The name of the node pool to upgrade. This field has been deprecated and replaced by the name field. |
| `nodeVersion` | string | Required. The Kubernetes version to change the nodes to (typically an upgrade). Users may specify either explicit versions offered by Kubernetes Engine or version aliases, which have the following behavior: - "latest": picks the highest valid Kubernetes version - "1.X": picks the highest valid patch+gke.N patch in the 1.X version - "1.X.Y": picks the highest valid gke.N patch in the 1.X.Y version - "1.X.Y-gke.N": picks an explicit Kubernetes version - "-": picks the Kubernetes master version |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `queuedProvisioning` | QueuedProvisioning | Specifies the configuration of queued provisioning. |
| `resourceLabels` | ResourceLabels | The resource labels for the node pool to use to annotate any related Google Compute Engine resources. |
| `resourceManagerTags` | ResourceManagerTags | Desired resource manager tag keys and values to be attached to the nodes for managing Compute Engine firewalls using Network Firewall Policies. Existing tags will be replaced with new values. |
| `storagePools` | `array<string>` | List of Storage Pools where boot disks are provisioned. Existing Storage Pools will be replaced with storage-pools. |
| `tags` | NetworkTags | The desired network tags to be applied to all nodes in the node pool. If this field is not present, the tags will not be changed. Otherwise, the existing network tags will be \*replaced\* with the provided tags. |
| `taintConfig` | TaintConfig | The taint configuration for the node pool. |
| `taints` | NodeTaints | The desired node taints to be applied to all nodes in the node pool. If this field is not present, the taints will not be changed. Otherwise, the existing node taints will be \*replaced\* with the provided taints. |
| `upgradeSettings` | UpgradeSettings | Upgrade settings control disruption and speed of the upgrade. |
| `windowsNodeConfig` | WindowsNodeConfig | Parameters that can be configured on Windows nodes. |
| `workloadMetadataConfig` | WorkloadMetadataConfig (definition for this version: [`WorkloadMetadataConfig` (v1)](#workloadmetadataconfig)) | The desired workload metadata config for the node pool. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `UpdateNodePoolRequest` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `accelerators` | `array<AcceleratorConfig>` (definition for this version: [`AcceleratorConfig` (v1beta1)](./container-1.md#acceleratorconfig-v1beta1)) | A list of hardware accelerators to be attached to each node. See https://cloud.google.com/compute/docs/gpus for more information about support for GPUs. |
| `bootDisk` | BootDisk | The desired boot disk config for nodes in the node pool. Initiates an upgrade operation that migrates the nodes in the node pool to the specified boot disk config. |
| `clusterId` | string | Deprecated. The name of the cluster to upgrade. This field has been deprecated and replaced by the name field. |
| `confidentialNodes` | ConfidentialNodes | Confidential nodes config. All the nodes in the node pool will be Confidential VM once enabled. |
| `consolidationDelay` | string (google-duration) | Consolidation delay defines duration after which the Cluster Autoscaler can scale down underutilized nodes. If not set, nodes are scaled down by default behavior, i.e. according to the chosen autoscaling profile. |
| `containerdConfig` | ContainerdConfig | The desired containerd config for nodes in the node pool. Initiates an upgrade operation that recreates the nodes with the new config. |
| `diskSizeGb` | string (int64) | Optional. The desired disk size for nodes in the node pool. Initiates an upgrade operation that migrates the nodes in the node pool to the specified disk size. |
| `diskType` | string | Optional. The desired disk type for nodes in the node pool. Initiates an upgrade operation that migrates the nodes in the node pool to the specified disk type. |
| `etag` | string | The current etag of the node pool. If an etag is provided and does not match the current etag of the node pool, update will be blocked and an ABORTED error will be returned. |
| `fastSocket` | FastSocket | Enable or disable NCCL fast socket for the node pool. |
| `flexStart` | boolean | Flex Start flag for enabling Flex Start VM. |
| `gcfsConfig` | GcfsConfig | GCFS config. |
| `gvnic` | VirtualNIC | Enable or disable gvnic on the node pool. |
| `image` | string | The desired name of the image name to use for this node. This is used to create clusters using a custom image. |
| `imageProject` | string | The project containing the desired image to use for this node pool. This is used to create clusters using a custom image. |
| `imageType` | string | Required. The desired image type for the node pool. Please see https://cloud.google.com/kubernetes-engine/docs/concepts/node-images for available image types. |
| `kubeletConfig` | NodeKubeletConfig | Node kubelet configs. |
| `labels` | NodeLabels | The desired node labels to be applied to all nodes in the node pool. If this field is not present, the labels will not be changed. Otherwise, the existing node labels will be \*replaced\* with the provided labels. |
| `linuxNodeConfig` | LinuxNodeConfig | Parameters that can be configured on Linux nodes. |
| `locations` | `array<string>` | The desired list of Google Compute Engine zones (https://cloud.google.com/compute/docs/zones#available) in which the node pool's nodes should be located. Changing the locations for a node pool will result in nodes being either created or removed from the node pool, depending on whether locations are being added or removed. Warning: It is recommended to update node pool locations in a standalone API call. Do not combine a location update with changes to other fields (such as `tags`, `labels`, `taints`, etc.) in the same request. Otherwise, the API performs a structural modification where changes to other fields will only apply to newly created nodes and will not be applied to existing nodes in the node pool. To ensure all nodes are updated consistently, use a separate API call for location changes. |
| `loggingConfig` | NodePoolLoggingConfig | Logging configuration. |
| `machineType` | string | Optional. The desired machine type for nodes in the node pool. Initiates an upgrade operation that migrates the nodes in the node pool to the specified machine type. |
| `maintenancePolicy` | NodePoolMaintenancePolicy | Optional. Specifies the maintenance policy for the node pool, including maintenance exclusion options. |
| `maxRunDuration` | string (google-duration) | The maximum duration for the nodes to exist. If unspecified, the nodes can exist indefinitely. |
| `name` | string | The name (project, location, cluster, node pool) of the node pool to update. Specified in the format `projects/*/locations/*/clusters/*/nodePools/*`. |
| `nodeConfigUpdateMode` | string enum | Optional. Option to specify the rollout strategy to apply node pool configuration updates. If unspecified, standard rolling update strategy with VM recreation is used as the default behavior. Values: `NODE_CONFIG_UPDATE_MODE_UNSPECIFIED`, `LIVE_UPDATE_WITHOUT_DRAIN`. |
| `nodeDrainConfig` | NodeDrainConfig | The desired node drain configuration for nodes in the node pool. |
| `nodeNetworkConfig` | NodeNetworkConfig | Node network config. |
| `nodePoolId` | string | Deprecated. The name of the node pool to upgrade. This field has been deprecated and replaced by the name field. |
| `nodeVersion` | string | Required. The Kubernetes version to change the nodes to (typically an upgrade). Users may specify either explicit versions offered by Kubernetes Engine or version aliases, which have the following behavior: - "latest": picks the highest valid Kubernetes version - "1.X": picks the highest valid patch+gke.N patch in the 1.X version - "1.X.Y": picks the highest valid gke.N patch in the 1.X.Y version - "1.X.Y-gke.N": picks an explicit Kubernetes version - "-": picks the Kubernetes master version |
| `nodes` | `array<string>` | Optional. The nodes to upgrade. The field can only be used together with the node_version field. |
| `projectId` | string | Deprecated. The Google Developers Console project ID or project number (https://cloud.google.com/resource-manager/docs/creating-managing-projects). This field has been deprecated and replaced by the name field. |
| `queuedProvisioning` | QueuedProvisioning | Specifies the configuration of queued provisioning. |
| `resourceLabels` | ResourceLabels | The resource labels for the node pool to use to annotate any related Google Compute Engine resources. |
| `resourceManagerTags` | ResourceManagerTags | Desired resource manager tag keys and values to be attached to the nodes for managing Compute Engine firewalls using Network Firewall Policies. Existing tags will be replaced with new values. |
| `storagePools` | `array<string>` | List of Storage Pools where boot disks are provisioned. Existing Storage Pools will be replaced with storage-pools. |
| `tags` | NetworkTags | The desired network tags to be applied to all nodes in the node pool. If this field is not present, the tags will not be changed. Otherwise, the existing network tags will be \*replaced\* with the provided tags. |
| `taintConfig` | TaintConfig | The taint configuration for the node pool. |
| `taints` | NodeTaints | The desired node taints to be applied to all nodes in the node pool. If this field is not present, the taints will not be changed. Otherwise, the existing node taints will be \*replaced\* with the provided taints. |
| `upgradeSettings` | UpgradeSettings | Upgrade settings control disruption and speed of the upgrade. |
| `windowsNodeConfig` | WindowsNodeConfig | Parameters that can be configured on Windows nodes. |
| `workloadMetadataConfig` | WorkloadMetadataConfig (definition for this version: [`WorkloadMetadataConfig` (v1beta1)](#workloadmetadataconfig-v1beta1)) | The desired workload metadata config for the node pool. |
| `zone` | string | Deprecated. The name of the Google Compute Engine zone (https://cloud.google.com/compute/docs/zones#available) in which the cluster resides. This field has been deprecated and replaced by the name field. |

### `UpgradeAvailableEvent` fields

| Field | Type | Description |
|---|---|---|
| `releaseChannel` | ReleaseChannel | The release channel of the version. If empty, it means a non-channel release. |
| `resource` | string | Optional relative path to the resource. For example, the relative path of the node pool. |
| `resourceType` | string enum | The resource type of the release version. Values: `UPGRADE_RESOURCE_TYPE_UNSPECIFIED`, `MASTER`, `NODE_POOL`. |
| `version` | string | The release version available for upgrade. |

### `UpgradeAvailableEvent` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `releaseChannel` | ReleaseChannel | The release channel of the version. If empty, it means a non-channel release. |
| `resource` | string | Optional relative path to the resource. For example, the relative path of the node pool. |
| `resourceType` | string enum | The resource type of the release version. Values: `UPGRADE_RESOURCE_TYPE_UNSPECIFIED`, `MASTER`, `NODE_POOL`. |
| `version` | string | The release version available for upgrade. |
| `windowsVersions` | WindowsVersions | Windows node versions info. |

### `UpgradeDetails` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | The end timestamp of the upgrade. |
| `initialEmulatedVersion` | string | Output only. The emulated version before the upgrade. |
| `initialVersion` | string | The version before the upgrade. |
| `startTime` | string (google-datetime) | The start timestamp of the upgrade. |
| `startType` | string enum | The start type of the upgrade. Values: `START_TYPE_UNSPECIFIED`, `AUTOMATIC`, `MANUAL`. |
| `state` | string enum | Output only. The state of the upgrade. Values: `UNKNOWN`, `FAILED`, `SUCCEEDED`, `CANCELED`, `RUNNING`. |
| `targetEmulatedVersion` | string | Output only. The emulated version after the upgrade. |
| `targetVersion` | string | The version after the upgrade. |

### `UpgradeEvent` fields

| Field | Type | Description |
|---|---|---|
| `currentEmulatedVersion` | string | Output only. The current emulated version before the upgrade. |
| `currentVersion` | string | The current version before the upgrade. |
| `operation` | string | The operation associated with this upgrade. |
| `operationStartTime` | string (google-datetime) | The time when the operation was started. |
| `resource` | string | Optional relative path to the resource. For example in node pool upgrades, the relative path of the node pool. |
| `resourceType` | string enum | The resource type that is upgrading. Values: `UPGRADE_RESOURCE_TYPE_UNSPECIFIED`, `MASTER`, `NODE_POOL`. |
| `targetEmulatedVersion` | string | Output only. The target emulated version for the upgrade. |
| `targetVersion` | string | The target version for the upgrade. |

### `UpgradeInfoEvent` fields

| Field | Type | Description |
|---|---|---|
| `currentEmulatedVersion` | string | Output only. The current emulated version before the upgrade. |
| `currentVersion` | string | The current version before the upgrade. |
| `description` | string | A brief description of the event. |
| `disruptionEvent` | DisruptionEvent | The information about the disruption event. This field is only populated when event_type is DISRUPTION_EVENT. |
| `endTime` | string (google-datetime) | The time when the operation ended. |
| `eventType` | string enum | The type of the event. Values: `EVENT_TYPE_UNSPECIFIED`, `END_OF_SUPPORT`, `COS_MILESTONE_VERSION_UPDATE`, `UPGRADE_LIFECYCLE`, `DISRUPTION_EVENT`. |
| `extendedSupportEndTime` | string (google-datetime) | The end of extended support timestamp. |
| `operation` | string | The operation associated with this upgrade. |
| `resource` | string | Optional relative path to the resource. For example in node pool upgrades, the relative path of the node pool. |
| `resourceType` | string enum | The resource type associated with the upgrade. Values: `UPGRADE_RESOURCE_TYPE_UNSPECIFIED`, `MASTER`, `NODE_POOL`. |
| `standardSupportEndTime` | string (google-datetime) | The end of standard support timestamp. |
| `startTime` | string (google-datetime) | The time when the operation was started. |
| `state` | string enum | Output only. The state of the upgrade. Values: `STATE_UNSPECIFIED`, `SCHEDULED`, `STARTED`, `SUCCEEDED`, `FAILED`, `CANCELED`. |
| `targetEmulatedVersion` | string | Output only. The target emulated version for the upgrade. |
| `targetVersion` | string | The target version for the upgrade. |

### `UpgradeSettings` fields

| Field | Type | Description |
|---|---|---|
| `blueGreenSettings` | BlueGreenSettings | Settings for blue-green upgrade strategy. |
| `maxSurge` | integer (int32) | The maximum number of nodes that can be created beyond the current size of the node pool during the upgrade process. |
| `maxUnavailable` | integer (int32) | The maximum number of nodes that can be simultaneously unavailable during the upgrade process. A node is considered available if its status is Ready. |
| `strategy` | string enum | Update strategy of the node pool. Values: `NODE_POOL_UPDATE_STRATEGY_UNSPECIFIED`, `BLUE_GREEN`, `SURGE`, `SHORT_LIVED`. |

### `UsableSubnetwork` fields

| Field | Type | Description |
|---|---|---|
| `ipCidrRange` | string | The range of internal addresses that are owned by this subnetwork. |
| `network` | string | Network Name. Example: projects/my-project/global/networks/my-network |
| `secondaryIpRanges` | `array<UsableSubnetworkSecondaryRange>` | Secondary IP ranges. |
| `statusMessage` | string | A human readable status message representing the reasons for cases where the caller cannot use the secondary ranges under the subnet. For example if the secondary_ip_ranges is empty due to a permission issue, an insufficient permission message will be given by status_message. |
| `subnetwork` | string | Subnetwork Name. Example: projects/my-project/regions/us-central1/subnetworks/my-subnet |

### `UsableSubnetworkSecondaryRange` fields

| Field | Type | Description |
|---|---|---|
| `ipCidrRange` | string | The range of IP addresses belonging to this subnetwork secondary range. |
| `rangeName` | string | The name associated with this subnetwork secondary range, used when adding an alias IP range to a VM instance. |
| `status` | string enum | This field is to determine the status of the secondary range programmably. Values: `UNKNOWN`, `UNUSED`, `IN_USE_SERVICE`, `IN_USE_SHAREABLE_POD`, `IN_USE_MANAGED_POD`. |

### `UserManagedKeysConfig` fields

| Field | Type | Description |
|---|---|---|
| `aggregationCa` | string | The Certificate Authority Service caPool to use for the aggregation CA in this cluster. |
| `clusterCa` | string | The Certificate Authority Service caPool to use for the cluster CA in this cluster. |
| `controlPlaneDiskEncryptionKey` | string | The Cloud KMS cryptoKey to use for Confidential Hyperdisk on the control plane nodes. |
| `controlPlaneDiskEncryptionKeyVersions` | `array<string>` | Output only. All of the versions of the Cloud KMS cryptoKey that are used by Confidential Hyperdisks on the control plane nodes. |
| `etcdApiCa` | string | Resource path of the Certificate Authority Service caPool to use for the etcd API CA in this cluster. |
| `etcdPeerCa` | string | Resource path of the Certificate Authority Service caPool to use for the etcd peer CA in this cluster. |
| `gkeopsEtcdBackupEncryptionKey` | string | Resource path of the Cloud KMS cryptoKey to use for encryption of internal etcd backups. |
| `serviceAccountSigningKeys` | `array<string>` | The Cloud KMS cryptoKeyVersions to use for signing service account JWTs issued by this cluster. Format: `projects/{project}/locations/{location}/keyRings/{keyring}/cryptoKeys/{cryptoKey}/cryptoKeyVersions/{cryptoKeyVersion}` |
| `serviceAccountVerificationKeys` | `array<string>` | The Cloud KMS cryptoKeyVersions to use for verifying service account JWTs issued by this cluster. Format: `projects/{project}/locations/{location}/keyRings/{keyring}/cryptoKeys/{cryptoKey}/cryptoKeyVersions/{cryptoKeyVersion}` |

### `VerticalPodAutoscaling` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Enables vertical pod autoscaling. |

### `VirtualNIC` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Whether gVNIC features are enabled in the node pool. |

### `WindowsNodeConfig` fields

| Field | Type | Description |
|---|---|---|
| `osVersion` | string enum | OSVersion specifies the Windows node config to be used on the node. Values: `OS_VERSION_UNSPECIFIED`, `OS_VERSION_LTSC2019`, `OS_VERSION_LTSC2022`. |

### `WindowsVersion` fields

| Field | Type | Description |
|---|---|---|
| `imageType` | string | Windows server image type |
| `osVersion` | string | Windows server build number |
| `supportEndDate` | Date | Mainstream support end date |

### `WindowsVersions` fields

| Field | Type | Description |
|---|---|---|
| `windowsVersions` | `array<WindowsVersion>` | List of Windows server versions. |

### `WizSensorConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiKeySecretUri` | string | Optional. The GCP Secret Manager URI for the Wiz API key secret. Format: "projects/{project_id}/secrets/{secret_name}/versions/{version}" or Format: "projects/{project_id}/locations/{location_id}/secrets/{secret_name}/versions/{version}" |
| `enabled` | boolean | Optional. Whether the Wiz Sensor add-on is enabled for this cluster. |
| `proxySecretUri` | string | Optional. The GCP Secret Manager URI for the Wiz proxy configuration. Format: "projects/{project_id}/secrets/{secret_name}/versions/{version}" or Format: "projects/{project_id}/locations/{location_id}/secrets/{secret_name}/versions/{version}" |
| `registrySecretUri` | string | Optional. The GCP Secret Manager URI for the Wiz registry secret. Format: "projects/{project_id}/secrets/{secret_name}/versions/{version}" or Format: "projects/{project_id}/locations/{location_id}/secrets/{secret_name}/versions/{version}" |

### `WorkloadALTSConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableAlts` | boolean | enable_alts controls whether the alts handshaker should be enabled or not for direct-path. Requires Workload Identity (workload_pool must be non-empty). |

### `WorkloadCertificates` fields

| Field | Type | Description |
|---|---|---|
| `enableCertificates` | boolean | enable_certificates controls issuance of workload mTLS certificates. If set, the GKE Workload Identity Certificates controller and node agent will be deployed in the cluster, which can then be configured by creating a WorkloadCertificateConfig Custom Resource. Requires Workload Identity (workload_pool must be non-empty). |

### `WorkloadConfig` fields

| Field | Type | Description |
|---|---|---|
| `auditMode` | string enum | Sets which mode of auditing should be used for the cluster's workloads. Values: `MODE_UNSPECIFIED`, `DISABLED`, `BASIC`, `BASELINE` (deprecated, see Notes), `RESTRICTED` (deprecated, see Notes). |

### `WorkloadIdentityConfig` fields

| Field | Type | Description |
|---|---|---|
| `workloadPool` | string | The workload pool to attach all Kubernetes service accounts to. |

### `WorkloadIdentityConfig` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `identityNamespace` | string | IAM Identity Namespace to attach all Kubernetes Service Accounts to. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `identityProvider` | string | identity provider is the third party identity provider. |
| `workloadPool` | string | The workload pool to attach all Kubernetes service accounts to. |

### `WorkloadMetadataConfig` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Mode is the configuration for how to expose metadata to workloads running on the node pool. Values: `MODE_UNSPECIFIED`, `GCE_METADATA`, `GKE_METADATA`. |

### `WorkloadMetadataConfig` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Mode is the configuration for how to expose metadata to workloads running on the node pool. Values: `MODE_UNSPECIFIED`, `GCE_METADATA`, `GKE_METADATA`. |
| `nodeMetadata` | string enum | NodeMetadata is the configuration for how to expose metadata to the workloads running on the node. Deprecated (`deprecated: true` in the Discovery document; see Notes). Values: `UNSPECIFIED`, `SECURE`, `EXPOSE`, `GKE_METADATA_SERVER`. |

### `WorkloadPolicyConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowNetAdmin` | boolean | If true, workloads can use NET_ADMIN capability. |
| `autopilotCompatibilityAuditingEnabled` | boolean | If true, enables the GCW Auditor that audits workloads on standard clusters. |

### `WritableCgroups` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Optional. Whether writable cgroups is enabled. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `container` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/container.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261027) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/container.v1.json, v1beta1 (revision 20261027) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/container.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Deprecated: `SetAddonsConfigRequest.clusterId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetAddonsConfigRequest.projectId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetAddonsConfigRequest.zone` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetLabelsRequest.clusterId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetLabelsRequest.projectId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetLabelsRequest.zone` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetLegacyAbacRequest.clusterId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetLegacyAbacRequest.projectId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetLegacyAbacRequest.zone` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetLocationsRequest.clusterId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetLocationsRequest.projectId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetLocationsRequest.zone` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetLoggingServiceRequest.clusterId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetLoggingServiceRequest.projectId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetLoggingServiceRequest.zone` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetMasterAuthRequest.clusterId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetMasterAuthRequest.projectId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetMasterAuthRequest.zone` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetMonitoringServiceRequest.clusterId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetMonitoringServiceRequest.projectId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetMonitoringServiceRequest.zone` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetNetworkPolicyRequest.clusterId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetNetworkPolicyRequest.projectId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetNetworkPolicyRequest.zone` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetNodePoolAutoscalingRequest.clusterId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetNodePoolAutoscalingRequest.nodePoolId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetNodePoolAutoscalingRequest.projectId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetNodePoolAutoscalingRequest.zone` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetNodePoolManagementRequest.clusterId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetNodePoolManagementRequest.nodePoolId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetNodePoolManagementRequest.projectId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetNodePoolManagementRequest.zone` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetNodePoolSizeRequest.clusterId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetNodePoolSizeRequest.nodePoolId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetNodePoolSizeRequest.projectId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `SetNodePoolSizeRequest.zone` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `StartIPRotationRequest.clusterId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `StartIPRotationRequest.projectId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `StartIPRotationRequest.zone` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `StatusCondition.code` (v1, v1beta1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use canonical_code instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `canonicalCode` (`canonical_code` in the description).
- Deprecated: `TpuConfig` (v1beta1) (the schema; its Discovery description). Replacement or status stated in the description: "The end of life date for 2VM TPU is 2025-04-25."
- Deprecated: `UpdateClusterRequest.clusterId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `UpdateClusterRequest.projectId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `UpdateClusterRequest.zone` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `UpdateMasterRequest.clusterId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `UpdateMasterRequest.projectId` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `UpdateMasterRequest.zone` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `UpdateNodePoolRequest.clusterId` (v1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `UpdateNodePoolRequest.nodePoolId` (v1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `UpdateNodePoolRequest.projectId` (v1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `UpdateNodePoolRequest.zone` (v1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `UpdateNodePoolRequest.clusterId` (v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `UpdateNodePoolRequest.nodePoolId` (v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `UpdateNodePoolRequest.projectId` (v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `UpdateNodePoolRequest.zone` (v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field has been deprecated and replaced by the name field."
- Deprecated: `WorkloadIdentityConfig.identityNamespace` (v1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `WorkloadMetadataConfig.nodeMetadata` (v1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://container.googleapis.com/$discovery/rest?version=v1, https://container.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
