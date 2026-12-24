---
source:
  - https://compute.googleapis.com/$discovery/rest?version=v1
  - https://compute.googleapis.com/$discovery/rest?version=preview
  - https://compute.googleapis.com/$discovery/rest?version=beta
  - https://compute.googleapis.com/$discovery/rest?version=alpha
---

# Compute Engine API message schemas (compute) (part 1/15)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/compute/`.

### `AWSV4Signature`

- Contains the configurations necessary to generate a signature for access to private storage buckets that support Signature Version 4 for authentication. The service name for generating the authentication header will always default to 's3'.
- Version: v1 (same fields in preview, beta, alpha)

### `AcceleratorConfig`

- A specification of the type and number of accelerator cards attached to the instance.
- Version: v1 (same fields in preview, beta, alpha)

### `AcceleratorInterconnect`

- Represents an Accelerator Interconnect resource.
- Version: preview

### `AcceleratorInterconnectAcceleratorInterconnectStatus`

- Detailed status information for the interconnect resource.
- Version: preview

### `AcceleratorInterconnectAcceleratorInterconnectStatusAcceleratorInterconnectStateDetails`

- Holds the details of the current accelerator interconnect state.
- Version: preview

### `AcceleratorInterconnectMemberInstance`

- Represents an Accelerator Interconnect Member Instance.
- Version: preview

### `AcceleratorInterconnectMemberInstancesListResponse`

- Response message for AcceleratorInterconnectMemberInstances.List.
- Version: preview

### `AcceleratorInterconnectParams`

- Additional accelerator interconnect creation params.
- Version: preview

### `AcceleratorInterconnectsInsertRequest`

- Insert an Accelerator Interconnect resource.
- Version: preview

### `AcceleratorInterconnectsList`

- Response message for AcceleratorInterconnects.List.
- Version: preview

### `AcceleratorPodController`

- Represents a controller for managing out-of-band access to an accelerator domain (e.g., NVLink Domain).
- Version: alpha

### `AcceleratorPodControllersListResponse`

- Version: alpha

### `AcceleratorTopologiesInfo`

- Info for accelerator topologies within a densely packed reservation.
- Version: v1 (same fields in preview, beta, alpha)

### `AcceleratorTopologiesInfoAcceleratorTopologyInfo`

- Info for a slice of a given topology.
- Version: v1 (same fields in preview, beta, alpha)

### `AcceleratorTopologiesInfoAcceleratorTopologyInfoInfoPerTopologyState`

- Info for each topology state.
- Version: v1 (same fields in preview, beta, alpha)

### `AcceleratorType`

- Represents an Accelerator Type resource. Google Cloud Platform provides graphics processing units (accelerators) that you can add to VM instances to improve or accelerate performance when working with intensive workloads. For more information, readGPUs on Compute Engine.
- Version: v1 (same fields in preview)

### `AcceleratorType` (alpha)

- Represents an Accelerator Type resource. Google Cloud Platform provides graphics processing units (accelerators) that you can add to VM instances to improve or accelerate performance when working with intensive workloads. For more information, readGPUs on Compute Engine.
- Version: alpha

### `AcceleratorType` (beta)

- Represents an Accelerator Type resource. Google Cloud Platform provides graphics processing units (accelerators) that you can add to VM instances to improve or accelerate performance when working with intensive workloads. For more information, readGPUs on Compute Engine.
- Version: beta

### `AcceleratorTypeAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `AcceleratorTypeList`

- Contains a list of accelerator types.
- Version: v1 (same fields in preview, beta, alpha)

### `AcceleratorTypesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `AccessConfig`

- An access configuration attached to an instance's network interface. Only one access config per instance is supported.
- Version: v1 (same fields in preview)

### `AccessConfig` (alpha)

- An access configuration attached to an instance's network interface. Only one access config per instance is supported.
- Version: alpha

### `AccessConfig` (beta)

- An access configuration attached to an instance's network interface. Only one access config per instance is supported.
- Version: beta

### `Address`

- Represents an IP Address resource. Google Compute Engine has two IP Address resources: \* Global (external and internal) (https://cloud.google.com/compute/docs/reference/rest/v1/globalAddresses) \* Regional (external and internal) (https://cloud.google.com/compute/docs/reference/rest/v1/addresses) For more information, see Reserving a static external IP address.
- Version: v1

### `Address` (alpha)

- Represents an IP Address resource. Google Compute Engine has two IP Address resources: \* Global (external and internal) (https://cloud.google.com/compute/docs/reference/rest/alpha/globalAddresses) \* Regional (external and internal) (https://cloud.google.com/compute/docs/reference/rest/alpha/addresses) For more information, see Reserving a static external IP address.
- Version: alpha

### `Address` (beta)

- Represents an IP Address resource. Google Compute Engine has two IP Address resources: \* Global (external and internal) (https://cloud.google.com/compute/docs/reference/rest/beta/globalAddresses) \* Regional (external and internal) (https://cloud.google.com/compute/docs/reference/rest/beta/addresses) For more information, see Reserving a static external IP address.
- Version: beta

### `Address` (preview)

- Represents an IP Address resource. Google Compute Engine has two IP Address resources: \* Global (external and internal) (https://cloud.google.com/compute/docs/reference/rest/v1/globalAddresses) \* Regional (external and internal) (https://cloud.google.com/compute/docs/reference/rest/v1/addresses) For more information, see Reserving a static external IP address.
- Version: preview

### `AddressAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `AddressList`

- Contains a list of addresses.
- Version: v1 (same fields in preview, beta, alpha)

### `AddressesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `AdvancedMachineFeatures`

- Specifies options for controlling advanced machine features. Options that would traditionally be configured in a BIOS belong here. Features that require operating system support may have corresponding entries in the GuestOsFeatures of anImage (e.g., whether or not the OS in theImage supports nested virtualization being enabled or disabled).
- Version: v1 (same fields in preview, beta)

### `AdvancedMachineFeatures` (alpha)

- Specifies options for controlling advanced machine features. Options that would traditionally be configured in a BIOS belong here. Features that require operating system support may have corresponding entries in the GuestOsFeatures of anImage (e.g., whether or not the OS in theImage supports nested virtualization being enabled or disabled).
- Version: alpha

### `AliasIpRange`

- An alias IP range attached to an instance's network interface.
- Version: v1 (same fields in preview)

### `AliasIpRange` (beta)

- An alias IP range attached to an instance's network interface.
- Version: beta (same fields in alpha)

### `AliasNetworkEndpoint`

- Represents an Alias Network Endpoint resource. To be used for GKE pod-native endpoints in Andromeda.
- Version: preview

### `AliasNetworkEndpointAlias`

- Configuration for an IP alias.
- Version: preview

### `AliasNetworkEndpointHost`

- Information about the host instance.
- Version: preview

### `AliasNetworkEndpointList`

- Response message for AliasNetworkEndpoints.List.
- Version: preview

### `AliasNetworkEndpointStatus`

- Represents the current status of the AliasNetworkEndpoint.
- Version: preview

### `AllocationAggregateReservation`

- This reservation type is specified by total resource amounts (e.g. total count of CPUs) and can account for multiple instance SKUs. In other words, one can create instances of varying shapes against this reservation.
- Version: v1

### `AllocationAggregateReservation` (alpha)

- This reservation type is specified by total resource amounts (e.g. total count of CPUs) and can account for multiple instance SKUs. In other words, one can create instances of varying shapes against this reservation.
- Version: alpha

### `AllocationAggregateReservation` (beta)

- This reservation type is specified by total resource amounts (e.g. total count of CPUs) and can account for multiple instance SKUs. In other words, one can create instances of varying shapes against this reservation.
- Version: beta

### `AllocationAggregateReservation` (preview)

- This reservation type is specified by total resource amounts (e.g. total count of CPUs) and can account for multiple instance SKUs. In other words, one can create instances of varying shapes against this reservation.
- Version: preview

### `AllocationAggregateReservationReservedResourceInfo`

- Version: v1 (same fields in preview, beta, alpha)

### `AllocationAggregateReservationReservedResourceInfoAccelerator`

- Version: v1 (same fields in preview, beta, alpha)

### `AllocationReservationSharingPolicy`

- Version: v1 (same fields in preview, beta, alpha)

### `AllocationResourceStatus`

- \[Output Only\] Contains output only fields.
- Version: v1 (same fields in beta)

### `AllocationResourceStatus` (alpha)

- \[Output Only\] Contains output only fields.
- Version: alpha

### `AllocationResourceStatus` (preview)

- \[Output Only\] Contains output only fields.
- Version: preview

### `AllocationResourceStatusAggregateAllocation`

- Contains Properties set for the aggregate reservation.
- Version: alpha

### `AllocationResourceStatusHealthInfo`

- Health information for the reservation.
- Version: v1 (same fields in preview, beta, alpha)

### `AllocationResourceStatusSpecificSKUAllocation`

- Contains Properties set for the reservation.
- Version: v1 (same fields in preview, beta, alpha)

### `AllocationSpecificSKUAllocationAllocatedInstancePropertiesReservedDisk`

- Version: v1 (same fields in preview, beta)

### `AllocationSpecificSKUAllocationAllocatedInstancePropertiesReservedDisk` (alpha)

- Version: alpha

### `AllocationSpecificSKUAllocationReservedInstanceProperties`

- Properties of the SKU instances being reserved. Next ID: 10
- Version: v1 (same fields in preview)

### `AllocationSpecificSKUAllocationReservedInstanceProperties` (beta)

- Properties of the SKU instances being reserved. Next ID: 10
- Version: beta (same fields in alpha)

### `AllocationSpecificSKUReservation`

- This reservation type allows to pre allocate specific instance configuration.
- Version: v1 (same fields in preview, beta, alpha)

### `AsyncReplicationStatus`

- Version: alpha

### `AttachedDisk`

- An instance-attached disk resource.
- Version: v1 (same fields in preview)

### `AttachedDisk` (alpha)

- An instance-attached disk resource.
- Version: alpha

### `AttachedDisk` (beta)

- An instance-attached disk resource.
- Version: beta

### `AttachedDiskInitializeParams`

- \[Input Only\] Specifies the parameters for a new disk that will be created alongside the new instance. Use initialization parameters to create boot disks or local SSDs attached to the new instance. This field is persisted and returned for instanceTemplate and not returned in the context of instance. This property is mutually exclusive with the source property; you can only define one or the other, but not both.
- Version: v1 (same fields in preview)

### `AttachedDiskInitializeParams` (alpha)

- \[Input Only\] Specifies the parameters for a new disk that will be created alongside the new instance. Use initialization parameters to create boot disks or local SSDs attached to the new instance. This field is persisted and returned for instanceTemplate and not returned in the context of instance. This property is mutually exclusive with the source property; you can only define one or the other, but not both.
- Version: alpha

### `AttachedDiskInitializeParams` (beta)

- \[Input Only\] Specifies the parameters for a new disk that will be created alongside the new instance. Use initialization parameters to create boot disks or local SSDs attached to the new instance. This field is persisted and returned for instanceTemplate and not returned in the context of instance. This property is mutually exclusive with the source property; you can only define one or the other, but not both.
- Version: beta

### `AuditConfig`

- Specifies the audit configuration for a service. The configuration determines which permission types are logged, and what identities, if any, are exempted from logging. An AuditConfig must have one or more AuditLogConfigs. If there are AuditConfigs for both `allServices` and a specific service, the union of the two AuditConfigs is used for that service: the log_types specified in each AuditConfig are enabled, and the exempted_members in each AuditLogConfig are exempted. The `Policy` example of this description is shown below with the REST JSON field names. For sampleservice, this policy enables DATA_READ, DATA_WRITE and ADMIN_READ logging. It also exempts `jose@example.com` from DATA_READ logging, and `aliya@example.com` from DATA_WRITE logging.
- Version: v1 (same fields in preview, beta, alpha)

Adapted (not in the official docs): the `Policy` example of the Discovery `AuditConfig` description, with the proto field names `audit_configs`, `audit_log_configs`, `log_type` and `exempted_members` written as the REST JSON names `auditConfigs`, `auditLogConfigs`, `logType` and `exemptedMembers` (see Notes).

```json
{
  "auditConfigs": [
    {
      "service": "allServices",
      "auditLogConfigs": [
        {
          "logType": "DATA_READ",
          "exemptedMembers": [
            "user:jose@example.com"
          ]
        },
        {
          "logType": "DATA_WRITE"
        },
        {
          "logType": "ADMIN_READ"
        }
      ]
    },
    {
      "service": "sampleservice.googleapis.com",
      "auditLogConfigs": [
        {
          "logType": "DATA_READ"
        },
        {
          "logType": "DATA_WRITE",
          "exemptedMembers": [
            "user:aliya@example.com"
          ]
        }
      ]
    }
  ]
}
```

### `AuditLogConfig`

- Provides the configuration for logging a type of permissions. Example (two `AuditLogConfig` values, the elements of `auditLogConfigs` in an `AuditConfig`, with REST JSON field names; example corrected, see Notes): `{ "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }` and `{ "logType": "DATA_WRITE" }`. This enables 'DATA_READ' and 'DATA_WRITE' logging, while exempting jose@example.com from DATA_READ logging.
- Version: v1 (same fields in preview, beta, alpha)

### `AuthenticationConfig`

- Authentication configuration for the management interface, typically using mTLS.
- Version: alpha

### `AuthenticationPolicy`

- \[Deprecated\] The authentication settings for the backend service. The authentication settings for the backend service.
- Version: alpha

### `AuthorizationConfig`

- \[Deprecated\] Authorization configuration provides service-level and method-level access control for a service. control for a service.
- Version: alpha

### `Autoscaler`

- Represents an Autoscaler resource. Google Compute Engine has two Autoscaler resources: \* Zonal \* Regional Use autoscalers to automatically add or delete instances from a managed instance group according to your defined autoscaling policy. For more information, read Autoscaling Groups of Instances. For zonal managed instance groups resource, use the autoscaler resource. For regional managed instance groups, use theregionAutoscalers resource.
- Version: v1 (same fields in preview, beta)

### `Autoscaler` (alpha)

- Represents an Autoscaler resource. Google Compute Engine has two Autoscaler resources: \* Zonal \* Regional Use autoscalers to automatically add or delete instances from a managed instance group according to your defined autoscaling policy. For more information, read Autoscaling Groups of Instances. For zonal managed instance groups resource, use the autoscaler resource. For regional managed instance groups, use theregionAutoscalers resource.
- Version: alpha

### `AutoscalerAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `AutoscalerList`

- Contains a list of Autoscaler resources.
- Version: v1 (same fields in preview, beta, alpha)

### `AutoscalerStatusDetails`

- Version: v1 (same fields in preview, beta, alpha)

### `AutoscalersScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `AutoscalingPolicy`

- Cloud Autoscaler policy.
- Version: v1 (same fields in preview)

### `AutoscalingPolicy` (beta)

- Cloud Autoscaler policy.
- Version: beta (same fields in alpha)

### `AutoscalingPolicyCpuUtilization`

- CPU utilization policy.
- Version: v1

### `AutoscalingPolicyCpuUtilization` (alpha)

- CPU utilization policy.
- Version: alpha

### `AutoscalingPolicyCpuUtilization` (beta)

- CPU utilization policy.
- Version: beta

### `AutoscalingPolicyCpuUtilization` (preview)

- CPU utilization policy.
- Version: preview

### `AutoscalingPolicyCustomMetricUtilization`

- Custom utilization metric policy.
- Version: v1 (same fields in preview, beta, alpha)

### `AutoscalingPolicyLoadBalancingUtilization`

- Configuration parameters of autoscaling based on load balancing.
- Version: v1 (same fields in preview, beta, alpha)

### `AutoscalingPolicyScaleDownControl`

- Configuration that allows for slower scale in so that even if Autoscaler recommends an abrupt scale in of a MIG, it will be throttled as specified by the parameters below.
- Version: beta (same fields in alpha)

### `AutoscalingPolicyScaleInControl`

- Configuration that allows for slower scale in so that even if Autoscaler recommends an abrupt scale in of a MIG, it will be throttled as specified by the parameters below.
- Version: v1 (same fields in preview, beta, alpha)

### `AutoscalingPolicyScalingSchedule`

- Scaling based on user-defined schedule. The message describes a single scaling schedule. A scaling schedule changes the minimum number of VM instances an autoscaler can recommend, which can trigger scaling out.
- Version: v1 (same fields in preview, beta, alpha)

### `AutoscalingPolicySignalAggregation`

- Defines how scaling signal is aggregated in a group. Operates on the results of the `TimeAggregation`, reducing the per-instance values down to a single aggregate value across the entire instance group.
- Version: alpha

### `AutoscalingPolicyTimeAggregation`

- Defines how scaling signal is aggregated over a time window. Operates on all signal samples produced over the `time_window_sec`, reducing them to exactly one value.
- Version: alpha

### `Backend`

- Message containing information of one individual backend.
- Version: v1 (same fields in preview)

### `Backend` (beta)

- Message containing information of one individual backend.
- Version: beta (same fields in alpha)

### `BackendBackendOrchestrationInfo`

- A message containing information about the resource or system that manages the backend.
- Version: v1 (same fields in preview, beta, alpha)

### `BackendBucket`

- Represents a Cloud Storage Bucket resource. This Cloud Storage bucket resource is referenced by a URL map of a load balancer. For more information, readBackend Buckets.
- Version: v1 (same fields in preview, beta)

### `BackendBucket` (alpha)

- Represents a Cloud Storage Bucket resource. This Cloud Storage bucket resource is referenced by a URL map of a load balancer. For more information, readBackend Buckets.
- Version: alpha

### `BackendBucketAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `BackendBucketCdnPolicy`

- Message containing Cloud CDN configuration for a backend bucket.
- Version: v1 (same fields in preview, beta, alpha)

### `BackendBucketCdnPolicyBypassCacheOnRequestHeader`

- Bypass the cache when the specified request headers are present, e.g. Pragma or Authorization headers. Values are case insensitive. The presence of such a header overrides the cache_mode setting.
- Version: v1 (same fields in preview, beta, alpha)

### `BackendBucketCdnPolicyCacheKeyPolicy`

- Message containing what to include in the cache key for a request for Cloud CDN.
- Version: v1 (same fields in preview, beta, alpha)

### `BackendBucketCdnPolicyNegativeCachingPolicy`

- Specify CDN TTLs for response error codes.
- Version: v1 (same fields in preview, beta, alpha)

### `BackendBucketList`

- Contains a list of BackendBucket resources.
- Version: v1 (same fields in preview, beta, alpha)

### `BackendBucketListUsable`

- Version: v1 (same fields in preview, beta, alpha)

### `BackendBucketParams`

- Additional Backend Bucket parameters.
- Version: v1 (same fields in preview, beta, alpha)

### `BackendBucketUsedBy`

- Version: v1 (same fields in preview, beta, alpha)

### `BackendBucketsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `BackendCustomMetric`

- Custom Metrics are used for CUSTOM_METRICS balancing_mode.
- Version: v1 (same fields in preview, beta, alpha)

### Shape of `AWSV4Signature`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "accessKey": "string",
  "accessKeyId": "string",
  "accessKeyVersion": "string",
  "originRegion": "string"
}
```

### Example `AWSV4Signature` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "accessKey": "",
  "accessKeyId": "",
  "accessKeyVersion": "",
  "originRegion": ""
}
```

## Options / Props

### `AWSV4Signature` fields

| Field | Type | Description |
|---|---|---|
| `accessKey` | string | The access key used for s3 bucket authentication. Required for updating or creating a backend that uses AWS v4 signature authentication, but will not be returned as part of the configuration when queried with a REST API GET request. @InputOnly |
| `accessKeyId` | string | The identifier of an access key used for s3 bucket authentication. |
| `accessKeyVersion` | string | The optional version identifier for the access key. You can use this to keep track of different iterations of your access key. |
| `originRegion` | string | The name of the cloud region of your origin. This is a free-form field with the name of the region your cloud uses to host your origin. For example, "us-east-1" for AWS or "us-ashburn-1" for OCI. |

### `AcceleratorConfig` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorCount` | integer (int32) | The number of the guest accelerator cards exposed to this instance. |
| `acceleratorType` | string | Full or partial URL of the accelerator type resource to attach to this instance. For example:projects/my-project/zones/us-central1-c/acceleratorTypes/nvidia-tesla-p100 If you are creating an instance template, specify only the accelerator name. See GPUs on Compute Engine for a full list of accelerator types. |

### `AcceleratorInterconnect` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopology` | string | The target topology shape (e.g. "4x4x8"). |
| `annotations` | `map<string, string>` | The annotations for the accelerator interconnect. |
| `creationTimestamp` | string | Output only. \[Output Only\] The creation time of this resource inRFC3339 text format. |
| `description` | string | An optional description of this resource. |
| `id` | string (uint64) | Output only. \[Output Only\] A unique identifier for this resource type. |
| `labels` | `map<string, string>` | The labels for the accelerator interconnect. |
| `name` | string | The name of the resource. The name must be 1-63 characters long, and comply withRFC1035. |
| `params` | AcceleratorInterconnectParams | Input only. \[Input Only\] Additional params passed with the creation request, but not persisted as part of resource payload. |
| `reactivationMode` | string enum | The reactivation mode for the accelerator interconnect. Values: `MANUAL`, `REACTIVATION_MODE_UNSPECIFIED`. |
| `selfLink` | string | Output only. \[Output Only\] The fully-qualified URL of this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] The fully-qualified URL of this resource containing its unique identifier. |
| `status` | AcceleratorInterconnectAcceleratorInterconnectStatus | Output only. \[Output Only\] The status of the interconnect. |
| `zone` | string | Output only. \[Output Only\] The URL of azone where the interconnect resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `AcceleratorInterconnectAcceleratorInterconnectStatus` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorType` | string | Output only. \[Output Only\] The accelerator type (e.g., "TPU7X"). |
| `state` | string enum | Output only. \[Output Only\] The current state of the interconnect. Values: `ACTIVATING`, `ACTIVE`, `ACTIVE_DEGRADED`, `DEACTIVATING`, `FAILED`, `STATE_UNSPECIFIED`. |
| `stateDetails` | AcceleratorInterconnectAcceleratorInterconnectStatusAcceleratorInterconnectStateDetails | Output only. \[Output Only\] The result of the latest accelerator topology state check. |

### `AcceleratorInterconnectAcceleratorInterconnectStatusAcceleratorInterconnectStateDetails` fields

| Field | Type | Description |
|---|---|---|
| `error` | object | Output only. Encountered errors. |
| `error.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `error.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `error.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `error.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `error.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `error.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `error.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `error.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `error.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |
| `timestamp` | string (google-datetime) | Output only. Timestamp is shown only if there is an error. |

### `AcceleratorInterconnectMemberInstance` fields

| Field | Type | Description |
|---|---|---|
| `instance` | string | Output only. \[Output Only\] The VM instance resource URL (e.g., https://.../instances/my-vm). |
| `instanceId` | string (uint64) | Output only. \[Output Only\] The unique server-defined ID of the VM instance. |

### `AcceleratorInterconnectMemberInstancesListResponse` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<AcceleratorInterconnectMemberInstance>` | The list of AcceleratorInterconnectMemberInstances. |
| `nextPageToken` | string | Token to retrieve the next page of results. |

### `AcceleratorInterconnectParams` fields

| Field | Type | Description |
|---|---|---|
| `capacityPool` | CapacityPool | The capacity pool to use for the accelerator interconnect. |

### `AcceleratorInterconnectsInsertRequest` fields

| Field | Type | Description |
|---|---|---|
| `resource` | AcceleratorInterconnect | Required. The accelerator interconnect resource to insert. |

### `AcceleratorInterconnectsList` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<AcceleratorInterconnect>` | A list of AcceleratorInterconnect resources. |
| `nextPageToken` | string | This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |

### `AcceleratorPodController` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. |
| `managementInterfaces` | `map<string, ManagementInterface>` | Map of management interfaces. Keys must be valid RFC1035 names and at most 63 characters long. For TYPE_NVLINK_SWITCH_MONITORING interfaces, keys must match the pattern "gnmi-nvswitch-\[0-8\]" (e.g., "gnmi-nvswitch-0" through "gnmi-nvswitch-8"). For TYPE_NVLINK_SWITCH_DEBUG interfaces, keys must match the pattern "gnoi-nvswitch-\[0-8\]" (e.g., "gnoi-nvswitch-0" through "gnoi-nvswitch-8"). |
| `name` | string | Required. The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for the resource with the resource ID. |
| `target` | string | Required. The target accelerator domain this controller manages. This must be a resolvable identifier for the specific NVLink Domain or TPU system (e.g., a Reservation Sub-block URI). Example: "projects/my-project/reservations/my-reservation/subBlocks/subblock-1". |
| `zone` | string | Output only. \[Output Only\] URL of the zone where the accelerator pod controller resides. |

### `AcceleratorPodControllersListResponse` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<AcceleratorPodController>` | — |
| `kind` | string | — |
| `nextPageToken` | string | — |
| `selfLink` | string | — |
| `warning` | object | — |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `AcceleratorTopologiesInfo` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopologyInfos` | `array<AcceleratorTopologiesInfoAcceleratorTopologyInfo>` | Info for each accelerator topology. |

### `AcceleratorTopologiesInfoAcceleratorTopologyInfo` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopology` | string | The accelerator topology. |
| `infoPerTopologyStates` | `array<AcceleratorTopologiesInfoAcceleratorTopologyInfoInfoPerTopologyState>` | Info for each topology state. |

### `AcceleratorTopologiesInfoAcceleratorTopologyInfoInfoPerTopologyState` fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | The number of accelerator topologies in this state. |
| `state` | string enum | The state of the accelerator topology. Values: `AVAILABLE`, `DEGRADED`, `RUNNING`, `TOPOLOGY_STATE_UNSPECIFIED`, `UNHEALTHY` (deprecated, see Notes). |

### `AcceleratorType` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definition for this version: [`DeprecationStatus` (v1, preview)](./compute-3.md#deprecationstatus)) | \[Output Only\] The deprecation status associated with this accelerator type. |
| `description` | string | \[Output Only\] An optional textual description of the resource. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#acceleratorType for accelerator types. |
| `maximumCardsPerInstance` | integer (int32) | \[Output Only\] Maximum number of accelerator cards allowed per instance. |
| `name` | string | \[Output Only\] Name of the resource. |
| `resourceMetadata` | ResourceMetadata | Output only. Contains standard resource metadata for an AcceleratorType resource. It is populated for each instance of the AcceleratorType resource, and includes the api_version the instance was retrieved through, and its canonical resource_type name. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined, fully qualified URL for this resource. |
| `zone` | string | \[Output Only\] The name of the zone where the accelerator type resides, such as us-central1-a. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `AcceleratorType` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definition for this version: [`DeprecationStatus` (beta, alpha)](./compute-3.md#deprecationstatus-beta)) | \[Output Only\] The deprecation status associated with this accelerator type. |
| `description` | string | \[Output Only\] An optional textual description of the resource. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#acceleratorType for accelerator types. |
| `maximumCardsPerInstance` | integer (int32) | \[Output Only\] Maximum number of accelerator cards allowed per instance. |
| `name` | string | \[Output Only\] Name of the resource. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined, fully qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `zone` | string | \[Output Only\] The name of the zone where the accelerator type resides, such as us-central1-a. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `AcceleratorType` (beta) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definition for this version: [`DeprecationStatus` (beta, alpha)](./compute-3.md#deprecationstatus-beta)) | \[Output Only\] The deprecation status associated with this accelerator type. |
| `description` | string | \[Output Only\] An optional textual description of the resource. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#acceleratorType for accelerator types. |
| `maximumCardsPerInstance` | integer (int32) | \[Output Only\] Maximum number of accelerator cards allowed per instance. |
| `name` | string | \[Output Only\] Name of the resource. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined, fully qualified URL for this resource. |
| `zone` | string | \[Output Only\] The name of the zone where the accelerator type resides, such as us-central1-a. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `AcceleratorTypeAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, AcceleratorTypesScopedList>` | A list of AcceleratorTypesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#acceleratorTypeAggregatedList for aggregated lists of accelerator types. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `AcceleratorTypeList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<AcceleratorType>` (definitions by version: [`AcceleratorType` (v1, preview)](#acceleratortype), [`AcceleratorType` (beta)](#acceleratortype-beta), [`AcceleratorType` (alpha)](#acceleratortype-alpha)) | A list of AcceleratorType resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#acceleratorTypeList for lists of accelerator types. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `AcceleratorTypesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTypes` | `array<AcceleratorType>` (definitions by version: [`AcceleratorType` (v1, preview)](#acceleratortype), [`AcceleratorType` (beta)](#acceleratortype-beta), [`AcceleratorType` (alpha)](#acceleratortype-alpha)) | \[Output Only\] A list of accelerator types contained in this scope. |
| `warning` | object | \[Output Only\] An informational warning that appears when the accelerator types list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `AccessConfig` fields

| Field | Type | Description |
|---|---|---|
| `externalIpv6` | string | Applies to ipv6AccessConfigs only. The first IPv6 address of the external IPv6 range associated with this instance, prefix length is stored inexternalIpv6PrefixLength in ipv6AccessConfig. To use a static external IP address, it must be unused and in the same region as the instance's zone. If not specified, Google Cloud will automatically assign an external IPv6 address from the instance's subnetwork. |
| `externalIpv6PrefixLength` | integer (int32) | Applies to ipv6AccessConfigs only. The prefix length of the external IPv6 range. |
| `ipCollection` | string | Reference to the source of external IPv4 addresses, like a PublicDelegatedPrefix (PDP) for BYOIP. The PDP must support enhanced IPv4 allocations. Use one of the following formats to specify a PDP when allocating an external IPv4 address using BYOIP. - Full resource URL, as in `https://www.googleapis.com/compute/v1/projects/{projectId}/regions/{region}/publicDelegatedPrefixes/{pdp-name}` - Partial URL, as in - `projects/{projectId}/regions/{region}/publicDelegatedPrefixes/{pdp-name}` - `regions/{region}/publicDelegatedPrefixes/{pdp-name}` |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#accessConfig for access configs. |
| `name` | string | The name of this access configuration. In accessConfigs (IPv4), the default and recommended name is External NAT, but you can use any arbitrary string, such as My external IP orNetwork Access. In ipv6AccessConfigs, the recommend name is External IPv6. |
| `natIP` | string | Applies to accessConfigs (IPv4) only. Anexternal IP address associated with this instance. Specify an unused static external IP address available to the project or leave this field undefined to use an IP from a shared ephemeral IP address pool. If you specify a static external IP address, it must live in the same region as the zone of the instance. |
| `networkTier` | string enum | This signifies the networking tier used for configuring this access configuration and can only take the following values: PREMIUM,STANDARD. If an AccessConfig is specified without a valid external IP address, an ephemeral IP will be created with this networkTier. If an AccessConfig with a valid external IP address is specified, it must match that of the networkTier associated with the Address resource owning that IP. Values: `FIXED_STANDARD`, `PREMIUM`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `publicPtrDomainName` | string | The DNS domain name for the public PTR record. You can set this field only if the `setPublicPtr` field is enabled inaccessConfig. If this field is unspecified inipv6AccessConfig, a default PTR record will be created for first IP in associated external IPv6 range. |
| `securityPolicy` | string | The resource URL for the security policy associated with this access config. |
| `setPublicPtr` | boolean | Specifies whether a public DNS 'PTR' record should be created to map the external IP address of the instance to a DNS domain name. This field is not used in ipv6AccessConfig. A default PTR record will be created if the VM has external IPv6 range associated. |
| `type` | string enum | The type of configuration. In accessConfigs (IPv4), the default and only option is ONE_TO_ONE_NAT. Inipv6AccessConfigs, the default and only option isDIRECT_IPV6. Values: `DIRECT_IPV6`, `ONE_TO_ONE_NAT`. |

### `AccessConfig` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `externalIpv6` | string | Applies to ipv6AccessConfigs only. The first IPv6 address of the external IPv6 range associated with this instance, prefix length is stored inexternalIpv6PrefixLength in ipv6AccessConfig. To use a static external IP address, it must be unused and in the same region as the instance's zone. If not specified, Google Cloud will automatically assign an external IPv6 address from the instance's subnetwork. |
| `externalIpv6PrefixLength` | integer (int32) | Applies to ipv6AccessConfigs only. The prefix length of the external IPv6 range. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#accessConfig for access configs. |
| `name` | string | The name of this access configuration. In accessConfigs (IPv4), the default and recommended name is External NAT, but you can use any arbitrary string, such as My external IP orNetwork Access. In ipv6AccessConfigs, the recommend name is External IPv6. |
| `natIP` | string | Applies to accessConfigs (IPv4) only. Anexternal IP address associated with this instance. Specify an unused static external IP address available to the project or leave this field undefined to use an IP from a shared ephemeral IP address pool. If you specify a static external IP address, it must live in the same region as the zone of the instance. |
| `networkTier` | string enum | This signifies the networking tier used for configuring this access configuration and can only take the following values: PREMIUM,STANDARD. If an AccessConfig is specified without a valid external IP address, an ephemeral IP will be created with this networkTier. If an AccessConfig with a valid external IP address is specified, it must match that of the networkTier associated with the Address resource owning that IP. Values: `FIXED_STANDARD`, `PREMIUM`, `SELECT`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `publicDnsName` | string | Output only. \[Output Only\] The public DNS domain name for the instance. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `publicPtrDomainName` | string | The DNS domain name for the public PTR record. You can set this field only if the `setPublicPtr` field is enabled inaccessConfig. If this field is unspecified inipv6AccessConfig, a default PTR record will be created for first IP in associated external IPv6 range. |
| `securityPolicy` | string | The resource URL for the security policy associated with this access config. |
| `setPublicDns` | boolean | Specifies whether a public DNS 'A' record should be created for the external IP address of this access configuration. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `setPublicPtr` | boolean | Specifies whether a public DNS 'PTR' record should be created to map the external IP address of the instance to a DNS domain name. This field is not used in ipv6AccessConfig. A default PTR record will be created if the VM has external IPv6 range associated. |
| `type` | string enum | The type of configuration. In accessConfigs (IPv4), the default and only option is ONE_TO_ONE_NAT. Inipv6AccessConfigs, the default and only option isDIRECT_IPV6. Values: `DIRECT_IPV6`, `ONE_TO_ONE_NAT`. |

### `AccessConfig` (beta) fields

| Field | Type | Description |
|---|---|---|
| `externalIpv6` | string | Applies to ipv6AccessConfigs only. The first IPv6 address of the external IPv6 range associated with this instance, prefix length is stored inexternalIpv6PrefixLength in ipv6AccessConfig. To use a static external IP address, it must be unused and in the same region as the instance's zone. If not specified, Google Cloud will automatically assign an external IPv6 address from the instance's subnetwork. |
| `externalIpv6PrefixLength` | integer (int32) | Applies to ipv6AccessConfigs only. The prefix length of the external IPv6 range. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#accessConfig for access configs. |
| `name` | string | The name of this access configuration. In accessConfigs (IPv4), the default and recommended name is External NAT, but you can use any arbitrary string, such as My external IP orNetwork Access. In ipv6AccessConfigs, the recommend name is External IPv6. |
| `natIP` | string | Applies to accessConfigs (IPv4) only. Anexternal IP address associated with this instance. Specify an unused static external IP address available to the project or leave this field undefined to use an IP from a shared ephemeral IP address pool. If you specify a static external IP address, it must live in the same region as the zone of the instance. |
| `networkTier` | string enum | This signifies the networking tier used for configuring this access configuration and can only take the following values: PREMIUM,STANDARD. If an AccessConfig is specified without a valid external IP address, an ephemeral IP will be created with this networkTier. If an AccessConfig with a valid external IP address is specified, it must match that of the networkTier associated with the Address resource owning that IP. Values: `FIXED_STANDARD`, `PREMIUM`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `publicPtrDomainName` | string | The DNS domain name for the public PTR record. You can set this field only if the `setPublicPtr` field is enabled inaccessConfig. If this field is unspecified inipv6AccessConfig, a default PTR record will be created for first IP in associated external IPv6 range. |
| `securityPolicy` | string | The resource URL for the security policy associated with this access config. |
| `setPublicPtr` | boolean | Specifies whether a public DNS 'PTR' record should be created to map the external IP address of the instance to a DNS domain name. This field is not used in ipv6AccessConfig. A default PTR record will be created if the VM has external IPv6 range associated. |
| `type` | string enum | The type of configuration. In accessConfigs (IPv4), the default and only option is ONE_TO_ONE_NAT. Inipv6AccessConfigs, the default and only option isDIRECT_IPV6. Values: `DIRECT_IPV6`, `ONE_TO_ONE_NAT`. |

### `Address` fields

| Field | Type | Description |
|---|---|---|
| `address` | string | The static IP address represented by this resource. |
| `addressType` | string enum | The type of address to reserve, either INTERNAL orEXTERNAL. If unspecified, defaults to EXTERNAL. Values: `EXTERNAL`, `INTERNAL`, `UNSPECIFIED_TYPE`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this field when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `ipCollection` | string | Reference to the source of IP addresses. It supports the following cases: - Case 1: PublicDelegatedPrefix (PDP) for BYOIP external addresses. If an IPv4 PDP is used, the PDP must support enhanced IPv4 allocations. If an IPv6 PDP is used, the PDP must be in EXTERNAL_IPV6_FORWARDING_RULE_CREATION mode. - Case 2: Internal Range for global internal addresses. Use one of the following formats to specify the resource: For a Public Delegated Prefix: - Full resource URL:https://www.googleapis.com/compute/v1/projects/projectId/regions/region/publicDelegatedPrefixes/pdp - Partial URL: - projects/projectId/regions/region/publicDelegatedPrefixes/pdp-name - regions/region/publicDelegatedPrefixes/pdp-name For an Internal Range: - Full URL:https://networkconnectivity.googleapis.com/v1/projects/project/locations/global/internalRanges/internal-range - Partial URL:projects/project/locations/global/internalRanges/internal-range |
| `ipVersion` | string enum | The IP version that will be used by this address. Valid options areIPV4 or IPV6. Values: `IPV4`, `IPV6`, `UNSPECIFIED_VERSION`. |
| `ipv6EndpointType` | string enum | The endpoint type of this address, which should be VM or NETLB. This is used for deciding which type of endpoint this address can be used after the external IPv6 address reservation. Values: `NETLB`, `VM`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#address for addresses. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this Address, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an Address. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`. The first character must be a lowercase letter, and all following characters (except for the last character) must be a dash, lowercase letter, or digit. The last character must be a lowercase letter or digit. |
| `network` | string | The URL of the network in which to reserve the address. This field can only be used with INTERNAL type with theVPC_PEERING purpose. |
| `networkAttachment` | string | Optional. The URL of the network attachment that this address comes from in the following format: `projects/{project}/regions/{region_name}/networkAttachments/{network_attachment_name}`. |
| `networkTier` | string enum | This signifies the networking tier used for configuring this address and can only take the following values: PREMIUM orSTANDARD. Internal IP addresses are always Premium Tier; global external IP addresses are always Premium Tier; regional external IP addresses can be either Standard or Premium Tier. If this field is not specified, it is assumed to be PREMIUM. Values: `FIXED_STANDARD`, `PREMIUM`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `prefixLength` | integer (int32) | The prefix length if the resource represents an IP range. |
| `purpose` | string enum | The purpose of this resource, which can be one of the following values: - GCE_ENDPOINT for addresses that are used by VM instances, alias IP ranges, load balancers, and similar resources. - DNS_RESOLVER for a DNS resolver address in a subnetwork for a Cloud DNS inbound forwarder IP addresses (regional internal IP address in a subnet of a VPC network) - VPC_PEERING for global internal IP addresses used for private services access allocated ranges. - NAT_AUTO for the regional external IP addresses used by Cloud NAT when allocating addresses using automatic NAT IP address allocation. - IPSEC_INTERCONNECT for addresses created from a private IP range that are reserved for a VLAN attachment in an \*HA VPN over Cloud Interconnect\* configuration. These addresses are regional resources. - `SHARED_LOADBALANCER_VIP` for an internal IP address that is assigned to multiple internal forwarding rules. - `PRIVATE_SERVICE_CONNECT` for a private network address that is used to configure Private Service Connect. Only global internal addresses can use this purpose. - `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0` for addresses that can only be assigned to global external Passthrough Network Load Balancer forwarding rules, as an Availability Group 0 address. - `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1` for addresses that can only be assigned to global external Passthrough Network Load Balancer forwarding rules, as an Availability Group 1 address. Values: `DNS_RESOLVER`, `GCE_ENDPOINT`, `IPSEC_INTERCONNECT`, `NAT_AUTO`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1`, `PRIVATE_SERVICE_CONNECT`, `SERVERLESS`, `SHARED_LOADBALANCER_VIP`, `VPC_PEERING`. |
| `region` | string | Output only. \[Output Only\] The URL of the region where a regional address resides. For regional addresses, you must specify the region as a path parameter in the HTTP request URL. \*This field is not applicable to global addresses.\* |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `serviceClassId` | string | Optional. Producer Service's Service class ID for the region of this address. Can only be used with `network_attachment`. It is not possible to use on its own; however, `network_attachment` can be used without `service_class_id`. |
| `status` | string enum | Output only. \[Output Only\] The status of the address, which can be one ofRESERVING, RESERVED, or IN_USE. An address that is RESERVING is currently in the process of being reserved. A RESERVED address is currently reserved and available to use. An IN_USE address is currently being used by another resource and is not available. Values: `IN_USE`, `RESERVED`, `RESERVING`. |
| `subnetwork` | string | The URL of the subnetwork in which to reserve the address. If an IP address is specified, it must be within the subnetwork's IP range. This field can only be used with INTERNAL type with aGCE_ENDPOINT or DNS_RESOLVER purpose. |
| `users` | `array<string>` | \[Output Only\] The URLs of the resources that are using this address. |

### `Address` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `address` | string | The static IP address represented by this resource. |
| `addressType` | string enum | The type of address to reserve, either INTERNAL orEXTERNAL. If unspecified, defaults to EXTERNAL. Values: `DNS_FORWARDING`, `EXTERNAL`, `INTERNAL`, `UNSPECIFIED_TYPE`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this field when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `ipCollection` | string | Reference to the source of IP addresses. It supports the following cases: - Case 1: PublicDelegatedPrefix (PDP) for BYOIP external addresses. If an IPv4 PDP is used, the PDP must support enhanced IPv4 allocations. If an IPv6 PDP is used, the PDP must be in EXTERNAL_IPV6_FORWARDING_RULE_CREATION mode. - Case 2: Internal Range for global internal addresses. Use one of the following formats to specify the resource: For a Public Delegated Prefix: - Full resource URL:https://www.googleapis.com/compute/v1/projects/projectId/regions/region/publicDelegatedPrefixes/pdp - Partial URL: - projects/projectId/regions/region/publicDelegatedPrefixes/pdp-name - regions/region/publicDelegatedPrefixes/pdp-name For an Internal Range: - Full URL:https://networkconnectivity.googleapis.com/v1/projects/project/locations/global/internalRanges/internal-range - Partial URL:projects/project/locations/global/internalRanges/internal-range |
| `ipVersion` | string enum | The IP version that will be used by this address. Valid options areIPV4 or IPV6. Values: `IPV4`, `IPV6`, `UNSPECIFIED_VERSION`. |
| `ipv6EndpointType` | string enum | The endpoint type of this address, which should be VM or NETLB. This is used for deciding which type of endpoint this address can be used after the external IPv6 address reservation. Values: `NETLB`, `VM`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#address for addresses. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this Address, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an Address. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`. The first character must be a lowercase letter, and all following characters (except for the last character) must be a dash, lowercase letter, or digit. The last character must be a lowercase letter or digit. |
| `network` | string | The URL of the network in which to reserve the address. This field can only be used with INTERNAL type with theVPC_PEERING purpose. |
| `networkAttachment` | string | Optional. The URL of the network attachment that this address comes from in the following format: `projects/{project}/regions/{region_name}/networkAttachments/{network_attachment_name}`. |
| `networkTier` | string enum | This signifies the networking tier used for configuring this address and can only take the following values: PREMIUM orSTANDARD. Internal IP addresses are always Premium Tier; global external IP addresses are always Premium Tier; regional external IP addresses can be either Standard or Premium Tier. If this field is not specified, it is assumed to be PREMIUM. Values: `FIXED_STANDARD`, `PREMIUM`, `SELECT`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `prefixLength` | integer (int32) | The prefix length if the resource represents an IP range. |
| `ptrDomainName` | string | The public DNS PTR record to be configured for this external IP. |
| `ptrDomainNameTtl` | integer (int32) | The TTL in seconds for public DNS PTR record. |
| `purpose` | string enum | The purpose of this resource, which can be one of the following values: - GCE_ENDPOINT for addresses that are used by VM instances, alias IP ranges, load balancers, and similar resources. - DNS_RESOLVER for a DNS resolver address in a subnetwork for a Cloud DNS inbound forwarder IP addresses (regional internal IP address in a subnet of a VPC network) - VPC_PEERING for global internal IP addresses used for private services access allocated ranges. - NAT_AUTO for the regional external IP addresses used by Cloud NAT when allocating addresses using automatic NAT IP address allocation. - IPSEC_INTERCONNECT for addresses created from a private IP range that are reserved for a VLAN attachment in an \*HA VPN over Cloud Interconnect\* configuration. These addresses are regional resources. - `SHARED_LOADBALANCER_VIP` for an internal IP address that is assigned to multiple internal forwarding rules. - `PRIVATE_SERVICE_CONNECT` for a private network address that is used to configure Private Service Connect. Only global internal addresses can use this purpose. - `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0` for addresses that can only be assigned to global external Passthrough Network Load Balancer forwarding rules, as an Availability Group 0 address. - `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1` for addresses that can only be assigned to global external Passthrough Network Load Balancer forwarding rules, as an Availability Group 1 address. Values: `APPLICATION_AND_PROXY_LOAD_BALANCERS`, `DNS_RESOLVER`, `GCE_ENDPOINT`, `IPSEC_INTERCONNECT`, `NAT_AUTO`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1`, `PRIVATE_SERVICE_CONNECT`, `SERVERLESS`, `SHARED_LOADBALANCER_VIP`, `SYSTEM_MANAGED`, `VPC_PEERING`. |
| `region` | string | Output only. \[Output Only\] The URL of the region where a regional address resides. For regional addresses, you must specify the region as a path parameter in the HTTP request URL. \*This field is not applicable to global addresses.\* |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `serviceClassId` | string | Optional. Producer Service's Service class ID for the region of this address. Can only be used with `network_attachment`. It is not possible to use on its own; however, `network_attachment` can be used without `service_class_id`. |
| `status` | string enum | Output only. \[Output Only\] The status of the address, which can be one ofRESERVING, RESERVED, or IN_USE. An address that is RESERVING is currently in the process of being reserved. A RESERVED address is currently reserved and available to use. An IN_USE address is currently being used by another resource and is not available. Values: `IN_USE`, `RESERVED`, `RESERVING`. |
| `subnetwork` | string | The URL of the subnetwork in which to reserve the address. If an IP address is specified, it must be within the subnetwork's IP range. This field can only be used with INTERNAL type with aGCE_ENDPOINT or DNS_RESOLVER purpose. |
| `users` | `array<string>` | \[Output Only\] The URLs of the resources that are using this address. |

### `Address` (beta) fields

| Field | Type | Description |
|---|---|---|
| `address` | string | The static IP address represented by this resource. |
| `addressType` | string enum | The type of address to reserve, either INTERNAL orEXTERNAL. If unspecified, defaults to EXTERNAL. Values: `EXTERNAL`, `INTERNAL`, `UNSPECIFIED_TYPE`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this field when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `ipCollection` | string | Reference to the source of IP addresses. It supports the following cases: - Case 1: PublicDelegatedPrefix (PDP) for BYOIP external addresses. If an IPv4 PDP is used, the PDP must support enhanced IPv4 allocations. If an IPv6 PDP is used, the PDP must be in EXTERNAL_IPV6_FORWARDING_RULE_CREATION mode. - Case 2: Internal Range for global internal addresses. Use one of the following formats to specify the resource: For a Public Delegated Prefix: - Full resource URL:https://www.googleapis.com/compute/v1/projects/projectId/regions/region/publicDelegatedPrefixes/pdp - Partial URL: - projects/projectId/regions/region/publicDelegatedPrefixes/pdp-name - regions/region/publicDelegatedPrefixes/pdp-name For an Internal Range: - Full URL:https://networkconnectivity.googleapis.com/v1/projects/project/locations/global/internalRanges/internal-range - Partial URL:projects/project/locations/global/internalRanges/internal-range |
| `ipVersion` | string enum | The IP version that will be used by this address. Valid options areIPV4 or IPV6. Values: `IPV4`, `IPV6`, `UNSPECIFIED_VERSION`. |
| `ipv6EndpointType` | string enum | The endpoint type of this address, which should be VM or NETLB. This is used for deciding which type of endpoint this address can be used after the external IPv6 address reservation. Values: `NETLB`, `VM`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#address for addresses. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this Address, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an Address. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`. The first character must be a lowercase letter, and all following characters (except for the last character) must be a dash, lowercase letter, or digit. The last character must be a lowercase letter or digit. |
| `network` | string | The URL of the network in which to reserve the address. This field can only be used with INTERNAL type with theVPC_PEERING purpose. |
| `networkTier` | string enum | This signifies the networking tier used for configuring this address and can only take the following values: PREMIUM orSTANDARD. Internal IP addresses are always Premium Tier; global external IP addresses are always Premium Tier; regional external IP addresses can be either Standard or Premium Tier. If this field is not specified, it is assumed to be PREMIUM. Values: `FIXED_STANDARD`, `PREMIUM`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `prefixLength` | integer (int32) | The prefix length if the resource represents an IP range. |
| `purpose` | string enum | The purpose of this resource, which can be one of the following values: - GCE_ENDPOINT for addresses that are used by VM instances, alias IP ranges, load balancers, and similar resources. - DNS_RESOLVER for a DNS resolver address in a subnetwork for a Cloud DNS inbound forwarder IP addresses (regional internal IP address in a subnet of a VPC network) - VPC_PEERING for global internal IP addresses used for private services access allocated ranges. - NAT_AUTO for the regional external IP addresses used by Cloud NAT when allocating addresses using automatic NAT IP address allocation. - IPSEC_INTERCONNECT for addresses created from a private IP range that are reserved for a VLAN attachment in an \*HA VPN over Cloud Interconnect\* configuration. These addresses are regional resources. - `SHARED_LOADBALANCER_VIP` for an internal IP address that is assigned to multiple internal forwarding rules. - `PRIVATE_SERVICE_CONNECT` for a private network address that is used to configure Private Service Connect. Only global internal addresses can use this purpose. - `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0` for addresses that can only be assigned to global external Passthrough Network Load Balancer forwarding rules, as an Availability Group 0 address. - `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1` for addresses that can only be assigned to global external Passthrough Network Load Balancer forwarding rules, as an Availability Group 1 address. Values: `DNS_RESOLVER`, `GCE_ENDPOINT`, `IPSEC_INTERCONNECT`, `NAT_AUTO`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1`, `PRIVATE_SERVICE_CONNECT`, `SERVERLESS`, `SHARED_LOADBALANCER_VIP`, `SYSTEM_MANAGED`, `VPC_PEERING`. |
| `region` | string | Output only. \[Output Only\] The URL of the region where a regional address resides. For regional addresses, you must specify the region as a path parameter in the HTTP request URL. \*This field is not applicable to global addresses.\* |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `status` | string enum | Output only. \[Output Only\] The status of the address, which can be one ofRESERVING, RESERVED, or IN_USE. An address that is RESERVING is currently in the process of being reserved. A RESERVED address is currently reserved and available to use. An IN_USE address is currently being used by another resource and is not available. Values: `IN_USE`, `RESERVED`, `RESERVING`. |
| `subnetwork` | string | The URL of the subnetwork in which to reserve the address. If an IP address is specified, it must be within the subnetwork's IP range. This field can only be used with INTERNAL type with aGCE_ENDPOINT or DNS_RESOLVER purpose. |
| `users` | `array<string>` | \[Output Only\] The URLs of the resources that are using this address. |

### `Address` (preview) fields

| Field | Type | Description |
|---|---|---|
| `address` | string | The static IP address represented by this resource. |
| `addressType` | string enum | The type of address to reserve, either INTERNAL orEXTERNAL. If unspecified, defaults to EXTERNAL. Values: `EXTERNAL`, `INTERNAL`, `UNSPECIFIED_TYPE`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this field when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `ipCollection` | string | Reference to the source of IP addresses. It supports the following cases: - Case 1: PublicDelegatedPrefix (PDP) for BYOIP external addresses. If an IPv4 PDP is used, the PDP must support enhanced IPv4 allocations. If an IPv6 PDP is used, the PDP must be in EXTERNAL_IPV6_FORWARDING_RULE_CREATION mode. - Case 2: Internal Range for global internal addresses. Use one of the following formats to specify the resource: For a Public Delegated Prefix: - Full resource URL:https://www.googleapis.com/compute/v1/projects/projectId/regions/region/publicDelegatedPrefixes/pdp - Partial URL: - projects/projectId/regions/region/publicDelegatedPrefixes/pdp-name - regions/region/publicDelegatedPrefixes/pdp-name For an Internal Range: - Full URL:https://networkconnectivity.googleapis.com/v1/projects/project/locations/global/internalRanges/internal-range - Partial URL:projects/project/locations/global/internalRanges/internal-range |
| `ipVersion` | string enum | The IP version that will be used by this address. Valid options areIPV4 or IPV6. Values: `IPV4`, `IPV6`, `UNSPECIFIED_VERSION`. |
| `ipv6EndpointType` | string enum | The endpoint type of this address, which should be VM or NETLB. This is used for deciding which type of endpoint this address can be used after the external IPv6 address reservation. Values: `NETLB`, `VM`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#address for addresses. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this Address, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an Address. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`. The first character must be a lowercase letter, and all following characters (except for the last character) must be a dash, lowercase letter, or digit. The last character must be a lowercase letter or digit. |
| `network` | string | The URL of the network in which to reserve the address. This field can only be used with INTERNAL type with theVPC_PEERING purpose. |
| `networkAttachment` | string | Optional. The URL of the network attachment that this address comes from in the following format: `projects/{project}/regions/{region_name}/networkAttachments/{network_attachment_name}`. |
| `networkTier` | string enum | This signifies the networking tier used for configuring this address and can only take the following values: PREMIUM orSTANDARD. Internal IP addresses are always Premium Tier; global external IP addresses are always Premium Tier; regional external IP addresses can be either Standard or Premium Tier. If this field is not specified, it is assumed to be PREMIUM. Values: `FIXED_STANDARD`, `PREMIUM`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `prefixLength` | integer (int32) | The prefix length if the resource represents an IP range. |
| `purpose` | string enum | The purpose of this resource, which can be one of the following values: - GCE_ENDPOINT for addresses that are used by VM instances, alias IP ranges, load balancers, and similar resources. - DNS_RESOLVER for a DNS resolver address in a subnetwork for a Cloud DNS inbound forwarder IP addresses (regional internal IP address in a subnet of a VPC network) - VPC_PEERING for global internal IP addresses used for private services access allocated ranges. - NAT_AUTO for the regional external IP addresses used by Cloud NAT when allocating addresses using automatic NAT IP address allocation. - IPSEC_INTERCONNECT for addresses created from a private IP range that are reserved for a VLAN attachment in an \*HA VPN over Cloud Interconnect\* configuration. These addresses are regional resources. - `SHARED_LOADBALANCER_VIP` for an internal IP address that is assigned to multiple internal forwarding rules. - `PRIVATE_SERVICE_CONNECT` for a private network address that is used to configure Private Service Connect. Only global internal addresses can use this purpose. - `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0` for addresses that can only be assigned to global external Passthrough Network Load Balancer forwarding rules, as an Availability Group 0 address. - `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1` for addresses that can only be assigned to global external Passthrough Network Load Balancer forwarding rules, as an Availability Group 1 address. Values: `DNS_RESOLVER`, `GCE_ENDPOINT`, `IPSEC_INTERCONNECT`, `NAT_AUTO`, `PRIVATE_SERVICE_CONNECT`, `SERVERLESS`, `SHARED_LOADBALANCER_VIP`, `VPC_PEERING`. |
| `region` | string | Output only. \[Output Only\] The URL of the region where a regional address resides. For regional addresses, you must specify the region as a path parameter in the HTTP request URL. \*This field is not applicable to global addresses.\* |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `serviceClassId` | string | Optional. Producer Service's Service class ID for the region of this address. Can only be used with `network_attachment`. It is not possible to use on its own; however, `network_attachment` can be used without `service_class_id`. |
| `status` | string enum | Output only. \[Output Only\] The status of the address, which can be one ofRESERVING, RESERVED, or IN_USE. An address that is RESERVING is currently in the process of being reserved. A RESERVED address is currently reserved and available to use. An IN_USE address is currently being used by another resource and is not available. Values: `IN_USE`, `RESERVED`, `RESERVING`. |
| `subnetwork` | string | The URL of the subnetwork in which to reserve the address. If an IP address is specified, it must be within the subnetwork's IP range. This field can only be used with INTERNAL type with aGCE_ENDPOINT or DNS_RESOLVER purpose. |
| `users` | `array<string>` | \[Output Only\] The URLs of the resources that are using this address. |

### `AddressAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, AddressesScopedList>` | A list of AddressesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#addressAggregatedList for aggregated lists of addresses. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `AddressList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Address>` (definitions by version: [`Address` (v1)](#address), [`Address` (preview)](#address-preview), [`Address` (beta)](#address-beta), [`Address` (alpha)](#address-alpha)) | A list of Address resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#addressList for lists of addresses. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `AddressesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `addresses` | `array<Address>` (definitions by version: [`Address` (v1)](#address), [`Address` (preview)](#address-preview), [`Address` (beta)](#address-beta), [`Address` (alpha)](#address-alpha)) | \[Output Only\] A list of addresses contained in this scope. |
| `warning` | object | \[Output Only\] Informational warning which replaces the list of addresses when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `AdvancedMachineFeatures` fields

| Field | Type | Description |
|---|---|---|
| `enableNestedVirtualization` | boolean | Whether to enable nested virtualization or not (default is false). |
| `enableUefiNetworking` | boolean | Whether to enable UEFI networking for instance creation. |
| `performanceMonitoringUnit` | string enum | Type of Performance Monitoring Unit requested on instance. Values: `ARCHITECTURAL`, `ENHANCED`, `PERFORMANCE_MONITORING_UNIT_UNSPECIFIED`, `STANDARD`. |
| `threadsPerCore` | integer (int32) | The number of threads per physical core. To disable simultaneous multithreading (SMT) set this to 1. If unset, the maximum number of threads supported per core by the underlying processor is assumed. |
| `turboMode` | string | Turbo frequency mode to use for the instance. Supported modes include: \* ALL_CORE_MAX Using empty string or not setting this field will use the platform-specific default turbo mode. |
| `visibleCoreCount` | integer (int32) | The number of physical cores to expose to an instance. Multiply by the number of threads per core to compute the total number of virtual CPUs to expose to the instance. If unset, the number of cores is inferred from the instance's nominal CPU count and the underlying platform's SMT width. |

### `AdvancedMachineFeatures` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `enableNestedVirtualization` | boolean | Whether to enable nested virtualization or not (default is false). |
| `enableUefiNetworking` | boolean | Whether to enable UEFI networking for instance creation. |
| `enableWatchdogTimer` | boolean | Whether to enable the watchdog timer. |
| `numaNodeCount` | integer (int32) | The number of vNUMA nodes. |
| `performanceMonitoringUnit` | string enum | Type of Performance Monitoring Unit requested on instance. Values: `ARCHITECTURAL`, `ENHANCED`, `PERFORMANCE_MONITORING_UNIT_UNSPECIFIED`, `STANDARD`. |
| `threadsPerCore` | integer (int32) | The number of threads per physical core. To disable simultaneous multithreading (SMT) set this to 1. If unset, the maximum number of threads supported per core by the underlying processor is assumed. |
| `turboMode` | string | Turbo frequency mode to use for the instance. Supported modes include: \* ALL_CORE_MAX Using empty string or not setting this field will use the platform-specific default turbo mode. |
| `visibleCoreCount` | integer (int32) | The number of physical cores to expose to an instance. Multiply by the number of threads per core to compute the total number of virtual CPUs to expose to the instance. If unset, the number of cores is inferred from the instance's nominal CPU count and the underlying platform's SMT width. |

### `AliasIpRange` fields

| Field | Type | Description |
|---|---|---|
| `ipCidrRange` | string | The IP alias ranges to allocate for this interface. This IP CIDR range must belong to the specified subnetwork and cannot contain IP addresses reserved by system or used by other network interfaces. This range may be a single IP address (such as 10.2.3.4), a netmask (such as/24) or a CIDR-formatted string (such as10.1.2.0/24). |
| `subnetworkRangeName` | string | The name of a subnetwork secondary IP range from which to allocate an IP alias range. If not specified, the primary range of the subnetwork is used. |

### `AliasIpRange` (beta) fields

| Field | Type | Description |
|---|---|---|
| `candidateSubnetworkRangeNames` | `array<string>` | Identifies the candidate subnetwork range names for the alias IPs to be allocated from. When it is set, the IP would be allocated from any subnetwork range defined here if the IPs are available. Only one of subnetwork_range_name or candidate_subnetwork_range_names should be set. |
| `effectiveSubnetworkRangeName` | string | Output only. \[Output Only\] The subnetwork range name where the IP is allocated. It will be set to the subnetwork range where the IP is allocated only. |
| `ipCidrRange` | string | The IP alias ranges to allocate for this interface. This IP CIDR range must belong to the specified subnetwork and cannot contain IP addresses reserved by system or used by other network interfaces. This range may be a single IP address (such as 10.2.3.4), a netmask (such as/24) or a CIDR-formatted string (such as10.1.2.0/24). |
| `subnetworkRangeName` | string | The name of a subnetwork secondary IP range from which to allocate an IP alias range. If not specified, the primary range of the subnetwork is used. |

### `AliasNetworkEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `aliases` | `map<string, AliasNetworkEndpointAlias>` | Required. The map of network aliases allocated for the AliasNetworkEndpoint. This map is keyed with user-provided alias names. |
| `annotations` | `map<string, string>` | Optional. The annotations map for the AliasNetworkEndpoint. Keys and values must follow Kubernetes limits. Keys must be a maximum of 253 characters. Keys should be dot-namespaced, following the Kubernetes annotation key format: `([DNS subdomain]/)?[RFC 1123 name]`. Values must be a maximum of 256 characters. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp in RFC3339 text format. |
| `description` | string | Optional. An optional description of this resource. Provide this field when you create the resource. |
| `host` | AliasNetworkEndpointHost | Required. The host that the alias network endpoint is bound to. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `labels` | `map<string, string>` | Optional. The labels map for the AliasNetworkEndpoint. |
| `name` | string | Identifier. Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply with RFC1035. |
| `securityTagInheritance` | string enum | Optional. The security tag inheritance setting for the AliasNetworkEndpoint. Values: `INHERITED`, `NOT_INHERITED`, `SECURITY_TAG_INHERITANCE_UNSPECIFIED`. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `status` | AliasNetworkEndpointStatus | Output only. \[Output Only\] Current status of the alias network endpoint. |
| `subnetwork` | string | Required. The URL of the subnetwork that this alias network endpoint belongs to. |
| `updateTime` | string | Output only. \[Output Only\] Update timestamp in RFC3339 text format. |

### `AliasNetworkEndpointAlias` fields

| Field | Type | Description |
|---|---|---|
| `effectiveIpAddress` | string | Output only. \[Output Only\] The actual IP address allocated by the system. |
| `effectiveSubnetworkRangeName` | string | Output only. \[Output Only\] The actual secondary range used for allocation. |
| `ipAddress` | string | Input only. The IP address of the network endpoint. If specified, the server performs a validation check for uniqueness. If the field is omitted, the system automatically allocates an IP and populates the effective_ip_address field. |
| `ipVersion` | string enum | Required. The IP version of the IP. It is IPv4 or IPv6. Values: `IPV4`, `IPV6`, `IP_VERSION_UNSPECIFIED`. |
| `subnetworkRangeNames` | `array<string>` | Input only. Defines candidate secondary ranges for allocating the alias IPs. If it is empty, the IP would be allocated from the primary range of the subnetwork. This field is INPUT_ONLY and used only during resource creation, hence a repeated field is acceptable as per AIP-2825. It is not mutable. |

### `AliasNetworkEndpointHost` fields

| Field | Type | Description |
|---|---|---|
| `instance` | string | Required. The URL to the instance that this alias network endpoint is bound to. |

### `AliasNetworkEndpointList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | ETag of the resource list. |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<AliasNetworkEndpoint>` | A list of AliasNetworkEndpoint resources. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `AliasNetworkEndpointStatus` fields

| Field | Type | Description |
|---|---|---|
| `network` | string | Output only. \[Output Only\] The URL of the network that this alias network endpoint belongs to. |
| `state` | string enum | Output only. \[Output Only\] The state of the alias network endpoint. Values: `ACTIVE`, `CREATING`, `DELETING`, `FROZEN`, `STATE_UNSPECIFIED`. |

### `AllocationAggregateReservation` fields

| Field | Type | Description |
|---|---|---|
| `inUseResources` | `array<AllocationAggregateReservationReservedResourceInfo>` | Output only. \[Output only\] List of resources currently in use. |
| `reservedResources` | `array<AllocationAggregateReservationReservedResourceInfo>` | List of reserved resources (CPUs, memory, accelerators). |
| `vmFamily` | string enum | The VM family that all instances scheduled against this reservation must belong to. Values: `VM_FAMILY_CLOUD_TPU_DEVICE_CT3`, `VM_FAMILY_CLOUD_TPU_LITE_DEVICE_CT5L`, `VM_FAMILY_CLOUD_TPU_LITE_POD_SLICE_CT5LP`, `VM_FAMILY_CLOUD_TPU_LITE_POD_SLICE_CT6E`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT3P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT4P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT5P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_TPU7X`. |
| `workloadType` | string enum | The workload type of the instances that will target this reservation. Values: `BATCH`, `SERVING`, `UNSPECIFIED`. |

### `AllocationAggregateReservation` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `hostCount` | integer (int32) | Count of reserved hosts of specified VM family. The host has fixed number of accelerators based on the accelerator/vm-family selected. |
| `inUseHostCount` | integer (int32) | Output only. Number of hosts currently in use. If there is one or more Instances running on the host, it is considered in use. |
| `inUseInstanceCount` | integer (int32) | Output only. Number of instances currently in use in this reservation. |
| `inUseResources` | `array<AllocationAggregateReservationReservedResourceInfo>` | Output only. \[Output only\] List of resources currently in use. |
| `reservedResources` | `array<AllocationAggregateReservationReservedResourceInfo>` | List of reserved resources (CPUs, memory, accelerators). |
| `vmFamily` | string enum | The VM family that all instances scheduled against this reservation must belong to. Values: `VM_FAMILY_CLOUD_TPU_DEVICE_CT3`, `VM_FAMILY_CLOUD_TPU_LITE_DEVICE_CT5L`, `VM_FAMILY_CLOUD_TPU_LITE_POD_SLICE_CT5LP`, `VM_FAMILY_CLOUD_TPU_LITE_POD_SLICE_CT6E`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT3P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT4P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT5P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_TPU7`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_TPU7X`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_TPU8I_METAL`. |
| `workloadType` | string enum | The workload type of the instances that will target this reservation. Values: `BATCH`, `SERVING`, `UNSPECIFIED`. |

### `AllocationAggregateReservation` (beta) fields

| Field | Type | Description |
|---|---|---|
| `hostCount` | integer (int32) | Count of reserved hosts of specified VM family. The host has fixed number of accelerators based on the accelerator/vm-family selected. |
| `inUseHostCount` | integer (int32) | Output only. Number of hosts currently in use. If there is one or more Instances running on the host, it is considered in use. |
| `inUseInstanceCount` | integer (int32) | Output only. Number of instances currently in use in this reservation. |
| `inUseResources` | `array<AllocationAggregateReservationReservedResourceInfo>` | Output only. \[Output only\] List of resources currently in use. |
| `reservedResources` | `array<AllocationAggregateReservationReservedResourceInfo>` | List of reserved resources (CPUs, memory, accelerators). |
| `vmFamily` | string enum | The VM family that all instances scheduled against this reservation must belong to. Values: `VM_FAMILY_CLOUD_TPU_DEVICE_CT3`, `VM_FAMILY_CLOUD_TPU_LITE_DEVICE_CT5L`, `VM_FAMILY_CLOUD_TPU_LITE_POD_SLICE_CT5LP`, `VM_FAMILY_CLOUD_TPU_LITE_POD_SLICE_CT6E`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT3P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT4P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT5P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_TPU7X`. |
| `workloadType` | string enum | The workload type of the instances that will target this reservation. Values: `BATCH`, `SERVING`, `UNSPECIFIED`. |

### `AllocationAggregateReservation` (preview) fields

| Field | Type | Description |
|---|---|---|
| `inUseResources` | `array<AllocationAggregateReservationReservedResourceInfo>` | Output only. \[Output only\] List of resources currently in use. |
| `reservedResources` | `array<AllocationAggregateReservationReservedResourceInfo>` | List of reserved resources (CPUs, memory, accelerators). |
| `vmFamily` | string enum | The VM family that all instances scheduled against this reservation must belong to. Values: `VM_FAMILY_CLOUD_TPU_DEVICE_CT3`, `VM_FAMILY_CLOUD_TPU_LITE_DEVICE_CT5L`, `VM_FAMILY_CLOUD_TPU_LITE_POD_SLICE_CT5LP`, `VM_FAMILY_CLOUD_TPU_LITE_POD_SLICE_CT6E`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT3P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT4P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT5P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_TPU7X`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_TPU8T`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_TPU8T_METAL`. |
| `workloadType` | string enum | The workload type of the instances that will target this reservation. Values: `BATCH`, `SERVING`, `UNSPECIFIED`. |

### `AllocationAggregateReservationReservedResourceInfo` fields

| Field | Type | Description |
|---|---|---|
| `accelerator` | AllocationAggregateReservationReservedResourceInfoAccelerator | Properties of accelerator resources in this reservation. |

### `AllocationAggregateReservationReservedResourceInfoAccelerator` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorCount` | integer (int32) | Number of accelerators of specified type. |
| `acceleratorType` | string | Full or partial URL to accelerator type. e.g. "projects/{PROJECT}/zones/{ZONE}/acceleratorTypes/ct4l" |

### `AllocationReservationSharingPolicy` fields

| Field | Type | Description |
|---|---|---|
| `serviceShareType` | string enum | Sharing config for all Google Cloud services. Values: `ALLOW_ALL`, `DISALLOW_ALL`, `SERVICE_SHARE_TYPE_UNSPECIFIED`. |

### `AllocationResourceStatus` fields

| Field | Type | Description |
|---|---|---|
| `healthInfo` | AllocationResourceStatusHealthInfo | \[Output only\] Health information for the reservation. |
| `reservationBlockCount` | integer (int32) | The number of reservation blocks associated with this reservation. |
| `reservationMaintenance` | GroupMaintenanceInfo | Maintenance information for this reservation |
| `specificSkuAllocation` | AllocationResourceStatusSpecificSKUAllocation | Allocation Properties of this reservation. |

### `AllocationResourceStatus` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `aggregateAllocation` | AllocationResourceStatusAggregateAllocation | Properties of this aggregatereservation. |
| `healthInfo` | AllocationResourceStatusHealthInfo | \[Output only\] Health information for the reservation. |
| `reservationBlockCount` | integer (int32) | The number of reservation blocks associated with this reservation. |
| `reservationMaintenance` | GroupMaintenanceInfo | Maintenance information for this reservation |
| `specificSkuAllocation` | AllocationResourceStatusSpecificSKUAllocation | Allocation Properties of this reservation. |

### `AllocationResourceStatus` (preview) fields

| Field | Type | Description |
|---|---|---|
| `healthInfo` | AllocationResourceStatusHealthInfo | \[Output only\] Health information for the reservation. |
| `machineCount` | integer (int32) | The number of machines in the reservation. Only populated for families where machine to host ratio is not 1:1 such as TPU8i. |
| `reservationBlockCount` | integer (int32) | The number of reservation blocks associated with this reservation. |
| `reservationMaintenance` | GroupMaintenanceInfo | Maintenance information for this reservation |
| `specificSkuAllocation` | AllocationResourceStatusSpecificSKUAllocation | Allocation Properties of this reservation. |

### `AllocationResourceStatusAggregateAllocation` fields

| Field | Type | Description |
|---|---|---|
| `utilizations` | `map<string, string (int64)>` | Per service utilization breakdown. The Key is the Google Cloud managed service name. |

### `AllocationResourceStatusHealthInfo` fields

| Field | Type | Description |
|---|---|---|
| `degradedBlockCount` | integer (int32) | The number of reservation blocks that are degraded. |
| `healthStatus` | string enum | The health status of the reservation. Values: `DEGRADED`, `HEALTHY`, `HEALTH_STATUS_UNSPECIFIED`. |
| `healthyBlockCount` | integer (int32) | The number of reservation blocks that are healthy. |

### `AllocationResourceStatusSpecificSKUAllocation` fields

| Field | Type | Description |
|---|---|---|
| `sourceInstanceTemplateId` | string | ID of the instance template used to populate reservation properties. |
| `utilizations` | `map<string, string (int64)>` | Per service utilization breakdown. The Key is the Google Cloud managed service name. |

### `AllocationSpecificSKUAllocationAllocatedInstancePropertiesReservedDisk` fields

| Field | Type | Description |
|---|---|---|
| `diskSizeGb` | string (int64) | Specifies the size of the disk in base-2 GB. |
| `interface` | string enum | Specifies the disk interface to use for attaching this disk, which is either SCSI or NVME. The default isSCSI. For performance characteristics of SCSI over NVMe, seeLocal SSD performance. Values: `NVME`, `SCSI`. |

### `AllocationSpecificSKUAllocationAllocatedInstancePropertiesReservedDisk` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `diskSizeGb` | string (int64) | Specifies the size of the disk in base-2 GB. |
| `interface` | string enum | Specifies the disk interface to use for attaching this disk, which is either SCSI or NVME. The default isSCSI. For performance characteristics of SCSI over NVMe, seeLocal SSD performance. Values: `NVDIMM`, `NVME`, `SCSI`. |

### `AllocationSpecificSKUAllocationReservedInstanceProperties` fields

| Field | Type | Description |
|---|---|---|
| `guestAccelerators` | `array<AcceleratorConfig>` | Specifies accelerator type and count. |
| `localSsds` | `array<AllocationSpecificSKUAllocationAllocatedInstancePropertiesReservedDisk>` (definition for this version: [`AllocationSpecificSKUAllocationAllocatedInstancePropertiesReservedDisk` (v1, preview, beta)](#allocationspecificskuallocationallocatedinstancepropertiesreserveddisk)) | Specifies amount of local ssd to reserve with each instance. The type of disk is local-ssd. |
| `locationHint` | string | An opaque location hint used to place the allocation close to other resources. This field is for use by internal tools that use the public API. |
| `machineType` | string | Specifies type of machine (name only) which has fixed number of vCPUs and fixed amount of memory. This also includes specifying custom machine type following custom-NUMBER_OF_CPUS-AMOUNT_OF_MEMORY pattern. |
| `minCpuPlatform` | string | Minimum cpu platform the reservation. |

### `AllocationSpecificSKUAllocationReservedInstanceProperties` (beta) fields

| Field | Type | Description |
|---|---|---|
| `guestAccelerators` | `array<AcceleratorConfig>` | Specifies accelerator type and count. |
| `localSsds` | `array<AllocationSpecificSKUAllocationAllocatedInstancePropertiesReservedDisk>` (definitions by version: [`AllocationSpecificSKUAllocationAllocatedInstancePropertiesReservedDisk` (v1, preview, beta)](#allocationspecificskuallocationallocatedinstancepropertiesreserveddisk), [`AllocationSpecificSKUAllocationAllocatedInstancePropertiesReservedDisk` (alpha)](#allocationspecificskuallocationallocatedinstancepropertiesreserveddisk-alpha)) | Specifies amount of local ssd to reserve with each instance. The type of disk is local-ssd. |
| `locationHint` | string | An opaque location hint used to place the allocation close to other resources. This field is for use by internal tools that use the public API. |
| `machineType` | string | Specifies type of machine (name only) which has fixed number of vCPUs and fixed amount of memory. This also includes specifying custom machine type following custom-NUMBER_OF_CPUS-AMOUNT_OF_MEMORY pattern. |
| `maintenanceFreezeDurationHours` | integer (int32) | Specifies the number of hours after reservation creation where instances using the reservation won't be scheduled for maintenance. |
| `maintenanceInterval` | string enum | Specifies the frequency of planned maintenance events. The accepted values are: `PERIODIC`. Values: `AS_NEEDED`, `PERIODIC`, `RECURRENT`. |
| `minCpuPlatform` | string | Minimum cpu platform the reservation. |

### `AllocationSpecificSKUReservation` fields

| Field | Type | Description |
|---|---|---|
| `assuredCount` | string (int64) | Output only. \[Output Only\] Indicates how many instances are actually usable currently. |
| `count` | string (int64) | Specifies the number of resources that are allocated. |
| `inUseCount` | string (int64) | Output only. \[Output Only\] Indicates how many instances are in use. |
| `instanceProperties` | AllocationSpecificSKUAllocationReservedInstanceProperties (definitions by version: [`AllocationSpecificSKUAllocationReservedInstanceProperties` (v1, preview)](#allocationspecificskuallocationreservedinstanceproperties), [`AllocationSpecificSKUAllocationReservedInstanceProperties` (beta, alpha)](#allocationspecificskuallocationreservedinstanceproperties-beta)) | The instance properties for the reservation. |
| `sourceInstanceTemplate` | string | Specifies the instance template to create the reservation. If you use this field, you must exclude the instanceProperties field. This field is optional, and it can be a full or partial URL. For example, the following are all valid URLs to an instance template: - https://www.googleapis.com/compute/v1/projects/project/global/instanceTemplates/instanceTemplate - projects/project/global/instanceTemplates/instanceTemplate - global/instanceTemplates/instanceTemplate |

### `AsyncReplicationStatus` fields

| Field | Type | Description |
|---|---|---|
| `diskPairReplicationState` | DiskPairReplicationState | Output only. |
| `lastReplicationDetails` | ReplicationDetails | Output only. |

### `AttachedDisk` fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | Output only. \[Output Only\] The architecture of the attached disk. Valid values are ARM64 or X86_64. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `autoDelete` | boolean | Specifies whether the disk will be auto-deleted when the instance is deleted (but not when the disk is detached from the instance). |
| `boot` | boolean | Indicates that this is a boot disk. The virtual machine will use the first partition of the disk for its root filesystem. |
| `deviceName` | string | Specifies a unique device name of your choice that is reflected into the/dev/disk/by-id/google-\* tree of a Linux operating system running within the instance. This name can be used to reference the device for mounting, resizing, and so on, from within the instance. If not specified, the server chooses a default device name to apply to this disk, in the form persistent-disk-x, where x is a number assigned by Google Compute Engine. This field is only applicable for persistent disks. |
| `diskEncryptionKey` | CustomerEncryptionKey | Encrypts or decrypts a disk using acustomer-supplied encryption key. If you are creating a new disk, this field encrypts the new disk using an encryption key that you provide. If you are attaching an existing disk that is already encrypted, this field decrypts the disk using the customer-supplied encryption key. If you encrypt a disk using a customer-supplied key, you must provide the same key again when you attempt to use this resource at a later time. For example, you must provide the key when you create a snapshot or an image from the disk or when you attach the disk to a virtual machine instance. If you do not provide an encryption key, then the disk will be encrypted using an automatically generated key and you do not need to provide a key to use the disk later. Note: Instance templates do not storecustomer-supplied encryption keys, so you cannot use your own keys to encrypt disks in amanaged instance group. You cannot create VMs that have disks with customer-supplied keys using the bulk insert method. |
| `diskSizeGb` | string (int64) | The size of the disk in GB. |
| `forceAttach` | boolean | \[Input Only\] Whether to force attach the regional disk even if it's currently attached to another instance. If you try to force attach a zonal disk to an instance, you will receive an error. |
| `guestOsFeatures` | `array<GuestOsFeature>` | A list of features to enable on the guest operating system. Applicable only for bootable images. Read Enabling guest operating system features to see a list of available options. |
| `index` | integer (int32) | Output only. \[Output Only\] A zero-based index to this disk, where 0 is reserved for the boot disk. If you have many disks attached to an instance, each disk would have a unique index number. |
| `initializeParams` | AttachedDiskInitializeParams (definition for this version: [`AttachedDiskInitializeParams` (v1, preview)](#attacheddiskinitializeparams)) | \[Input Only\] Specifies the parameters for a new disk that will be created alongside the new instance. Use initialization parameters to create boot disks or local SSDs attached to the new instance. This property is mutually exclusive with the source property; you can only define one or the other, but not both. |
| `interface` | string enum | Specifies the disk interface to use for attaching this disk, which is either SCSI or NVME. For most machine types, the default is SCSI. Local SSDs can use either NVME or SCSI. In certain configurations, persistent disks can use NVMe. For more information, seeAbout persistent disks. Values: `NVME`, `SCSI`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#attachedDisk for attached disks. |
| `licenses` | `array<string>` | Output only. \[Output Only\] Any valid publicly visible licenses. |
| `mode` | string enum | The mode in which to attach this disk, either READ_WRITE orREAD_ONLY. If not specified, the default is to attach the disk in READ_WRITE mode. Values: `READ_ONLY`, `READ_WRITE`. |
| `savedState` | string enum | Output only. For LocalSSD disks on VM Instances in STOPPED or SUSPENDED state, this field is set to PRESERVED if the LocalSSD data has been saved to a persistent location by customer request. (see the discard_local_ssd option on Stop/Suspend). Read-only in the api. Values: `DISK_SAVED_STATE_UNSPECIFIED`, `PRESERVED`. |
| `shieldedInstanceInitialState` | InitialStateConfig | Output only. \[Output Only\] shielded vm initial state stored on disk |
| `source` | string | Specifies a valid partial or full URL to an existing Persistent Disk resource. When creating a new instance boot disk, one ofinitializeParams.sourceImage orinitializeParams.sourceSnapshot or disks.source is required. If desired, you can also attach existing non-root persistent disks using this property. This field is only applicable for persistent disks. Note that for InstanceTemplate, specify the disk name for zonal disk, and the URL for regional disk. |
| `type` | string enum | Specifies the type of the disk, either SCRATCH orPERSISTENT. If not specified, the default isPERSISTENT. Values: `PERSISTENT`, `SCRATCH`. |

### `AttachedDisk` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | Output only. \[Output Only\] The architecture of the attached disk. Valid values are ARM64 or X86_64. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `autoDelete` | boolean | Specifies whether the disk will be auto-deleted when the instance is deleted (but not when the disk is detached from the instance). |
| `boot` | boolean | Indicates that this is a boot disk. The virtual machine will use the first partition of the disk for its root filesystem. |
| `deviceName` | string | Specifies a unique device name of your choice that is reflected into the/dev/disk/by-id/google-\* tree of a Linux operating system running within the instance. This name can be used to reference the device for mounting, resizing, and so on, from within the instance. If not specified, the server chooses a default device name to apply to this disk, in the form persistent-disk-x, where x is a number assigned by Google Compute Engine. This field is only applicable for persistent disks. |
| `diskEncryptionKey` | CustomerEncryptionKey | Encrypts or decrypts a disk using acustomer-supplied encryption key. If you are creating a new disk, this field encrypts the new disk using an encryption key that you provide. If you are attaching an existing disk that is already encrypted, this field decrypts the disk using the customer-supplied encryption key. If you encrypt a disk using a customer-supplied key, you must provide the same key again when you attempt to use this resource at a later time. For example, you must provide the key when you create a snapshot or an image from the disk or when you attach the disk to a virtual machine instance. If you do not provide an encryption key, then the disk will be encrypted using an automatically generated key and you do not need to provide a key to use the disk later. Note: Instance templates do not storecustomer-supplied encryption keys, so you cannot use your own keys to encrypt disks in amanaged instance group. You cannot create VMs that have disks with customer-supplied keys using the bulk insert method. |
| `diskSizeGb` | string (int64) | The size of the disk in GB. |
| `forceAttach` | boolean | \[Input Only\] Whether to force attach the regional disk even if it's currently attached to another instance. If you try to force attach a zonal disk to an instance, you will receive an error. |
| `guestOsFeatures` | `array<GuestOsFeature>` | A list of features to enable on the guest operating system. Applicable only for bootable images. Read Enabling guest operating system features to see a list of available options. |
| `index` | integer (int32) | Output only. \[Output Only\] A zero-based index to this disk, where 0 is reserved for the boot disk. If you have many disks attached to an instance, each disk would have a unique index number. |
| `initializeParams` | AttachedDiskInitializeParams (definition for this version: [`AttachedDiskInitializeParams` (alpha)](#attacheddiskinitializeparams-alpha)) | \[Input Only\] Specifies the parameters for a new disk that will be created alongside the new instance. Use initialization parameters to create boot disks or local SSDs attached to the new instance. This property is mutually exclusive with the source property; you can only define one or the other, but not both. |
| `interface` | string enum | Specifies the disk interface to use for attaching this disk, which is either SCSI or NVME. For most machine types, the default is SCSI. Local SSDs can use either NVME or SCSI. In certain configurations, persistent disks can use NVMe. For more information, seeAbout persistent disks. Values: `NVDIMM`, `NVME`, `SCSI`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#attachedDisk for attached disks. |
| `licenses` | `array<string>` | Output only. \[Output Only\] Any valid publicly visible licenses. |
| `locked` | boolean | Output only. \[Output Only\] Whether to indicate the attached disk is locked. The locked disk is not allowed to be detached from the instance, or to be used as the source of the snapshot creation, and the image creation. The instance with at least one locked attached disk is not allow to be used as source of machine image creation, instant snapshot creation, and not allowed to be deleted with --keep-disk parameter set to true for locked disks. |
| `mode` | string enum | The mode in which to attach this disk, either READ_WRITE orREAD_ONLY. If not specified, the default is to attach the disk in READ_WRITE mode. Values: `READ_ONLY`, `READ_WRITE`. |
| `savedState` | string enum | Output only. For LocalSSD disks on VM Instances in STOPPED or SUSPENDED state, this field is set to PRESERVED if the LocalSSD data has been saved to a persistent location by customer request. (see the discard_local_ssd option on Stop/Suspend). Read-only in the api. Values: `DISK_SAVED_STATE_UNSPECIFIED`, `PRESERVED`. |
| `shieldedInstanceInitialState` | InitialStateConfig | Output only. \[Output Only\] shielded vm initial state stored on disk |
| `source` | string | Specifies a valid partial or full URL to an existing Persistent Disk resource. When creating a new instance boot disk, one ofinitializeParams.sourceImage orinitializeParams.sourceSnapshot or disks.source is required. If desired, you can also attach existing non-root persistent disks using this property. This field is only applicable for persistent disks. Note that for InstanceTemplate, specify the disk name for zonal disk, and the URL for regional disk. |
| `type` | string enum | Specifies the type of the disk, either SCRATCH orPERSISTENT. If not specified, the default isPERSISTENT. Values: `PERSISTENT`, `SCRATCH`. |

### `AttachedDisk` (beta) fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | Output only. \[Output Only\] The architecture of the attached disk. Valid values are ARM64 or X86_64. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `autoDelete` | boolean | Specifies whether the disk will be auto-deleted when the instance is deleted (but not when the disk is detached from the instance). |
| `boot` | boolean | Indicates that this is a boot disk. The virtual machine will use the first partition of the disk for its root filesystem. |
| `deviceName` | string | Specifies a unique device name of your choice that is reflected into the/dev/disk/by-id/google-\* tree of a Linux operating system running within the instance. This name can be used to reference the device for mounting, resizing, and so on, from within the instance. If not specified, the server chooses a default device name to apply to this disk, in the form persistent-disk-x, where x is a number assigned by Google Compute Engine. This field is only applicable for persistent disks. |
| `diskEncryptionKey` | CustomerEncryptionKey | Encrypts or decrypts a disk using acustomer-supplied encryption key. If you are creating a new disk, this field encrypts the new disk using an encryption key that you provide. If you are attaching an existing disk that is already encrypted, this field decrypts the disk using the customer-supplied encryption key. If you encrypt a disk using a customer-supplied key, you must provide the same key again when you attempt to use this resource at a later time. For example, you must provide the key when you create a snapshot or an image from the disk or when you attach the disk to a virtual machine instance. If you do not provide an encryption key, then the disk will be encrypted using an automatically generated key and you do not need to provide a key to use the disk later. Note: Instance templates do not storecustomer-supplied encryption keys, so you cannot use your own keys to encrypt disks in amanaged instance group. You cannot create VMs that have disks with customer-supplied keys using the bulk insert method. |
| `diskSizeGb` | string (int64) | The size of the disk in GB. |
| `forceAttach` | boolean | \[Input Only\] Whether to force attach the regional disk even if it's currently attached to another instance. If you try to force attach a zonal disk to an instance, you will receive an error. |
| `guestOsFeatures` | `array<GuestOsFeature>` | A list of features to enable on the guest operating system. Applicable only for bootable images. Read Enabling guest operating system features to see a list of available options. |
| `index` | integer (int32) | Output only. \[Output Only\] A zero-based index to this disk, where 0 is reserved for the boot disk. If you have many disks attached to an instance, each disk would have a unique index number. |
| `initializeParams` | AttachedDiskInitializeParams (definition for this version: [`AttachedDiskInitializeParams` (beta)](#attacheddiskinitializeparams-beta)) | \[Input Only\] Specifies the parameters for a new disk that will be created alongside the new instance. Use initialization parameters to create boot disks or local SSDs attached to the new instance. This property is mutually exclusive with the source property; you can only define one or the other, but not both. |
| `interface` | string enum | Specifies the disk interface to use for attaching this disk, which is either SCSI or NVME. For most machine types, the default is SCSI. Local SSDs can use either NVME or SCSI. In certain configurations, persistent disks can use NVMe. For more information, seeAbout persistent disks. Values: `NVME`, `SCSI`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#attachedDisk for attached disks. |
| `licenses` | `array<string>` | Output only. \[Output Only\] Any valid publicly visible licenses. |
| `locked` | boolean | Output only. \[Output Only\] Whether to indicate the attached disk is locked. The locked disk is not allowed to be detached from the instance, or to be used as the source of the snapshot creation, and the image creation. The instance with at least one locked attached disk is not allow to be used as source of machine image creation, instant snapshot creation, and not allowed to be deleted with --keep-disk parameter set to true for locked disks. |
| `mode` | string enum | The mode in which to attach this disk, either READ_WRITE orREAD_ONLY. If not specified, the default is to attach the disk in READ_WRITE mode. Values: `READ_ONLY`, `READ_WRITE`. |
| `savedState` | string enum | Output only. For LocalSSD disks on VM Instances in STOPPED or SUSPENDED state, this field is set to PRESERVED if the LocalSSD data has been saved to a persistent location by customer request. (see the discard_local_ssd option on Stop/Suspend). Read-only in the api. Values: `DISK_SAVED_STATE_UNSPECIFIED`, `PRESERVED`. |
| `shieldedInstanceInitialState` | InitialStateConfig | Output only. \[Output Only\] shielded vm initial state stored on disk |
| `source` | string | Specifies a valid partial or full URL to an existing Persistent Disk resource. When creating a new instance boot disk, one ofinitializeParams.sourceImage orinitializeParams.sourceSnapshot or disks.source is required. If desired, you can also attach existing non-root persistent disks using this property. This field is only applicable for persistent disks. Note that for InstanceTemplate, specify the disk name for zonal disk, and the URL for regional disk. |
| `type` | string enum | Specifies the type of the disk, either SCRATCH orPERSISTENT. If not specified, the default isPERSISTENT. Values: `PERSISTENT`, `SCRATCH`. |

### `AttachedDiskInitializeParams` fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | The architecture of the attached disk. Valid values are arm64 or x86_64. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `description` | string | An optional description. Provide this property when creating the disk. |
| `diskName` | string | Specifies the disk name. If not specified, the default is to use the name of the instance. If a disk with the same name already exists in the given region, the existing disk is attached to the new instance and the new disk is not created. |
| `diskSizeGb` | string (int64) | Specifies the size of the disk in base-2 GB. The size must be at least 10 GB. If you specify a sourceImage, which is required for boot disks, the default size is the size of the sourceImage. If you do not specify a sourceImage, the default disk size is 500 GB. |
| `diskType` | string | Specifies the disk type used for the boot disk or an additional data disk. For valid disk type values, see Supported types for Hyperdisk volumes and Persistent Disk type variables. When creating a single instance, you must provide either the full or partial URL of the disk type. For example, the following values are valid: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/diskTypes/diskType - projects/project/zones/zone/diskTypes/diskType - zones/zone/diskTypes/diskType When creating an instance template, instance flexibility policy, or when creating or updating an all-instances configuration, you specify the disk type without a URL, for example, hyperdisk-balanced. If you omit this field for a disk, the default disk type depends on the instance's machine series, as follows. - For first- and second-generation machine series like N1, N2, T2, and M1, the default disk type is Standard Persistent Disk (pd-standard). - For C3, C3D, and M3 the default is Balanced Persistent Disk (pd-balanced). - For other third-generation machine series like A3, H3, Z3, all fourth-generation types like C4, N4, M4, and newer machine series, the default is Hyperdisk Balanced (hyperdisk-balanced). The disk type you specify must be compatible with the instance's machine series. For a list of machine series that support Persistent Disk, see Machine series support for Persistent Disk. For a list of machine series that support Hyperdisk, seeMachine series support for Hyperdisk. |
| `enableConfidentialCompute` | boolean | Whether this disk is using confidential compute mode. |
| `labels` | `map<string, string>` | Labels to apply to this disk. These can be later modified by thedisks.setLabels method. This field is only applicable for persistent disks. |
| `licenses` | `array<string>` | A list of publicly visible licenses. Reserved for Google's use. |
| `onUpdateAction` | string enum | Specifies which action to take on instance update with this disk. Default is to use the existing disk. Values: `RECREATE_DISK`, `RECREATE_DISK_IF_SOURCE_CHANGED`, `USE_EXISTING_DISK`. |
| `provisionedIops` | string (int64) | Indicates how many IOPS to provision for the disk. This sets the number of I/O operations per second that the disk can handle. Values must be between 10,000 and 120,000. For more details, see theExtreme persistent disk documentation. |
| `provisionedThroughput` | string (int64) | Indicates how much throughput to provision for the disk. This sets the number of throughput mb per second that the disk can handle. Values must greater than or equal to 1. |
| `replicaZones` | `array<string>` | Required for each regional disk associated with the instance. Specify the URLs of the zones where the disk should be replicated to. You must provide exactly two replica zones, and one zone must be the same as the instance zone. |
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the disk. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |
| `resourcePolicies` | `array<string>` | Resource policies applied to this disk for automatic snapshot creations. Specified using the full or partial URL. For instance template, specify only the resource policy name. |
| `sourceImage` | string | The source image to create this disk. When creating a new instance boot disk, one of initializeParams.sourceImage orinitializeParams.sourceSnapshot or disks.source is required. To create a disk with one of the public operating system images, specify the image by its family name. For example, specifyfamily/debian-9 to use the latest Debian 9 image: projects/debian-cloud/global/images/family/debian-9 Alternatively, use a specific version of a public operating system image: projects/debian-cloud/global/images/debian-9-stretch-vYYYYMMDD To create a disk with a custom image that you created, specify the image name in the following format: global/images/my-custom-image You can also specify a custom image by its image family, which returns the latest version of the image in that family. Replace the image name with family/family-name: global/images/family/my-image-family If the source image is deleted later, this field will not be set. |
| `sourceImageEncryptionKey` | CustomerEncryptionKey | Thecustomer-supplied encryption key of the source image. Required if the source image is protected by a customer-supplied encryption key. InstanceTemplate and InstancePropertiesPatch do not storecustomer-supplied encryption keys, so you cannot create disks for instances in a managed instance group if the source images are encrypted with your own keys. |
| `sourceSnapshot` | string | The source snapshot to create this disk. When creating a new instance boot disk, one of initializeParams.sourceSnapshot orinitializeParams.sourceImage or disks.source is required. To create a disk with a snapshot that you created, specify the snapshot name in the following format: global/snapshots/my-backup If the source snapshot is deleted later, this field will not be set. Note: You cannot create VMs in bulk using a snapshot as the source. Use an image instead when you create VMs using the bulk insert method. |
| `sourceSnapshotEncryptionKey` | CustomerEncryptionKey | Thecustomer-supplied encryption key of the source snapshot. |
| `storagePool` | string | The storage pool in which the new disk is created. You can provide this as a partial or full URL to the resource. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/storagePools/storagePool - projects/project/zones/zone/storagePools/storagePool - zones/zone/storagePools/storagePool |

### `AttachedDiskInitializeParams` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | The architecture of the attached disk. Valid values are arm64 or x86_64. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `description` | string | An optional description. Provide this property when creating the disk. |
| `diskName` | string | Specifies the disk name. If not specified, the default is to use the name of the instance. If a disk with the same name already exists in the given region, the existing disk is attached to the new instance and the new disk is not created. |
| `diskSizeGb` | string (int64) | Specifies the size of the disk in base-2 GB. The size must be at least 10 GB. If you specify a sourceImage, which is required for boot disks, the default size is the size of the sourceImage. If you do not specify a sourceImage, the default disk size is 500 GB. |
| `diskType` | string | Specifies the disk type used for the boot disk or an additional data disk. For valid disk type values, see Supported types for Hyperdisk volumes and Persistent Disk type variables. When creating a single instance, you must provide either the full or partial URL of the disk type. For example, the following values are valid: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/diskTypes/diskType - projects/project/zones/zone/diskTypes/diskType - zones/zone/diskTypes/diskType When creating an instance template, instance flexibility policy, or when creating or updating an all-instances configuration, you specify the disk type without a URL, for example, hyperdisk-balanced. If you omit this field for a disk, the default disk type depends on the instance's machine series, as follows. - For first- and second-generation machine series like N1, N2, T2, and M1, the default disk type is Standard Persistent Disk (pd-standard). - For C3, C3D, and M3 the default is Balanced Persistent Disk (pd-balanced). - For other third-generation machine series like A3, H3, Z3, all fourth-generation types like C4, N4, M4, and newer machine series, the default is Hyperdisk Balanced (hyperdisk-balanced). The disk type you specify must be compatible with the instance's machine series. For a list of machine series that support Persistent Disk, see Machine series support for Persistent Disk. For a list of machine series that support Hyperdisk, seeMachine series support for Hyperdisk. |
| `enableConfidentialCompute` | boolean | Whether this disk is using confidential compute mode. |
| `guestOsFeatures` | `array<GuestOsFeature>` | A list of features to enable on the guest operating system. Applicable only for bootable images. Read Enabling guest operating system features to see a list of available options. Guest OS features are applied by merginginitializeParams.guestOsFeatures anddisks.guestOsFeatures |
| `interface` | string enum | \[Deprecated\] Specifies the disk interface to use for attaching this disk, which is either SCSI or NVME. The default isSCSI. Values: `NVME`, `SCSI`, `UNSPECIFIED`. |
| `labels` | `map<string, string>` | Labels to apply to this disk. These can be later modified by thedisks.setLabels method. This field is only applicable for persistent disks. |
| `licenseCodes` | `array<string (int64)>` | Integer license codes indicating which licenses are attached to this disk. |
| `licenses` | `array<string>` | A list of publicly visible licenses. Reserved for Google's use. |
| `multiWriter` | boolean | Indicates whether or not the disk can be read/write attached to more than one instance. |
| `onUpdateAction` | string enum | Specifies which action to take on instance update with this disk. Default is to use the existing disk. Values: `RECREATE_DISK`, `RECREATE_DISK_IF_SOURCE_CHANGED`, `USE_EXISTING_DISK`. |
| `provisionedIops` | string (int64) | Indicates how many IOPS to provision for the disk. This sets the number of I/O operations per second that the disk can handle. Values must be between 10,000 and 120,000. For more details, see theExtreme persistent disk documentation. |
| `provisionedThroughput` | string (int64) | Indicates how much throughput to provision for the disk. This sets the number of throughput mb per second that the disk can handle. Values must greater than or equal to 1. |
| `replicaZones` | `array<string>` | Required for each regional disk associated with the instance. Specify the URLs of the zones where the disk should be replicated to. You must provide exactly two replica zones, and one zone must be the same as the instance zone. |
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the disk. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |
| `resourcePolicies` | `array<string>` | Resource policies applied to this disk for automatic snapshot creations. Specified using the full or partial URL. For instance template, specify only the resource policy name. |
| `sourceImage` | string | The source image to create this disk. When creating a new instance boot disk, one of initializeParams.sourceImage orinitializeParams.sourceSnapshot or disks.source is required. To create a disk with one of the public operating system images, specify the image by its family name. For example, specifyfamily/debian-9 to use the latest Debian 9 image: projects/debian-cloud/global/images/family/debian-9 Alternatively, use a specific version of a public operating system image: projects/debian-cloud/global/images/debian-9-stretch-vYYYYMMDD To create a disk with a custom image that you created, specify the image name in the following format: global/images/my-custom-image You can also specify a custom image by its image family, which returns the latest version of the image in that family. Replace the image name with family/family-name: global/images/family/my-image-family If the source image is deleted later, this field will not be set. |
| `sourceImageEncryptionKey` | CustomerEncryptionKey | Thecustomer-supplied encryption key of the source image. Required if the source image is protected by a customer-supplied encryption key. InstanceTemplate and InstancePropertiesPatch do not storecustomer-supplied encryption keys, so you cannot create disks for instances in a managed instance group if the source images are encrypted with your own keys. |
| `sourceInstantSnapshot` | string | The source instant-snapshot to create this disk. When creating a new instance boot disk, one of initializeParams.sourceSnapshot or initializeParams.sourceInstantSnapshotinitializeParams.sourceImage or disks.source is required. To create a disk with a snapshot that you created, specify the snapshot name in the following format: us-central1-a/instantSnapshots/my-backup If the source instant-snapshot is deleted later, this field will not be set. |
| `sourceSnapshot` | string | The source snapshot to create this disk. When creating a new instance boot disk, one of initializeParams.sourceSnapshot orinitializeParams.sourceImage or disks.source is required. To create a disk with a snapshot that you created, specify the snapshot name in the following format: global/snapshots/my-backup If the source snapshot is deleted later, this field will not be set. Note: You cannot create VMs in bulk using a snapshot as the source. Use an image instead when you create VMs using the bulk insert method. |
| `sourceSnapshotEncryptionKey` | CustomerEncryptionKey | Thecustomer-supplied encryption key of the source snapshot. |
| `storagePool` | string | The storage pool in which the new disk is created. You can provide this as a partial or full URL to the resource. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/storagePools/storagePool - projects/project/zones/zone/storagePools/storagePool - zones/zone/storagePools/storagePool |

### `AttachedDiskInitializeParams` (beta) fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | The architecture of the attached disk. Valid values are arm64 or x86_64. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `description` | string | An optional description. Provide this property when creating the disk. |
| `diskName` | string | Specifies the disk name. If not specified, the default is to use the name of the instance. If a disk with the same name already exists in the given region, the existing disk is attached to the new instance and the new disk is not created. |
| `diskSizeGb` | string (int64) | Specifies the size of the disk in base-2 GB. The size must be at least 10 GB. If you specify a sourceImage, which is required for boot disks, the default size is the size of the sourceImage. If you do not specify a sourceImage, the default disk size is 500 GB. |
| `diskType` | string | Specifies the disk type used for the boot disk or an additional data disk. For valid disk type values, see Supported types for Hyperdisk volumes and Persistent Disk type variables. When creating a single instance, you must provide either the full or partial URL of the disk type. For example, the following values are valid: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/diskTypes/diskType - projects/project/zones/zone/diskTypes/diskType - zones/zone/diskTypes/diskType When creating an instance template, instance flexibility policy, or when creating or updating an all-instances configuration, you specify the disk type without a URL, for example, hyperdisk-balanced. If you omit this field for a disk, the default disk type depends on the instance's machine series, as follows. - For first- and second-generation machine series like N1, N2, T2, and M1, the default disk type is Standard Persistent Disk (pd-standard). - For C3, C3D, and M3 the default is Balanced Persistent Disk (pd-balanced). - For other third-generation machine series like A3, H3, Z3, all fourth-generation types like C4, N4, M4, and newer machine series, the default is Hyperdisk Balanced (hyperdisk-balanced). The disk type you specify must be compatible with the instance's machine series. For a list of machine series that support Persistent Disk, see Machine series support for Persistent Disk. For a list of machine series that support Hyperdisk, seeMachine series support for Hyperdisk. |
| `enableConfidentialCompute` | boolean | Whether this disk is using confidential compute mode. |
| `guestOsFeatures` | `array<GuestOsFeature>` | A list of features to enable on the guest operating system. Applicable only for bootable images. Read Enabling guest operating system features to see a list of available options. Guest OS features are applied by merginginitializeParams.guestOsFeatures anddisks.guestOsFeatures |
| `labels` | `map<string, string>` | Labels to apply to this disk. These can be later modified by thedisks.setLabels method. This field is only applicable for persistent disks. |
| `licenses` | `array<string>` | A list of publicly visible licenses. Reserved for Google's use. |
| `multiWriter` | boolean | Indicates whether or not the disk can be read/write attached to more than one instance. |
| `onUpdateAction` | string enum | Specifies which action to take on instance update with this disk. Default is to use the existing disk. Values: `RECREATE_DISK`, `RECREATE_DISK_IF_SOURCE_CHANGED`, `USE_EXISTING_DISK`. |
| `provisionedIops` | string (int64) | Indicates how many IOPS to provision for the disk. This sets the number of I/O operations per second that the disk can handle. Values must be between 10,000 and 120,000. For more details, see theExtreme persistent disk documentation. |
| `provisionedThroughput` | string (int64) | Indicates how much throughput to provision for the disk. This sets the number of throughput mb per second that the disk can handle. Values must greater than or equal to 1. |
| `replicaZones` | `array<string>` | Required for each regional disk associated with the instance. Specify the URLs of the zones where the disk should be replicated to. You must provide exactly two replica zones, and one zone must be the same as the instance zone. |
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the disk. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |
| `resourcePolicies` | `array<string>` | Resource policies applied to this disk for automatic snapshot creations. Specified using the full or partial URL. For instance template, specify only the resource policy name. |
| `sourceImage` | string | The source image to create this disk. When creating a new instance boot disk, one of initializeParams.sourceImage orinitializeParams.sourceSnapshot or disks.source is required. To create a disk with one of the public operating system images, specify the image by its family name. For example, specifyfamily/debian-9 to use the latest Debian 9 image: projects/debian-cloud/global/images/family/debian-9 Alternatively, use a specific version of a public operating system image: projects/debian-cloud/global/images/debian-9-stretch-vYYYYMMDD To create a disk with a custom image that you created, specify the image name in the following format: global/images/my-custom-image You can also specify a custom image by its image family, which returns the latest version of the image in that family. Replace the image name with family/family-name: global/images/family/my-image-family If the source image is deleted later, this field will not be set. |
| `sourceImageEncryptionKey` | CustomerEncryptionKey | Thecustomer-supplied encryption key of the source image. Required if the source image is protected by a customer-supplied encryption key. InstanceTemplate and InstancePropertiesPatch do not storecustomer-supplied encryption keys, so you cannot create disks for instances in a managed instance group if the source images are encrypted with your own keys. |
| `sourceInstantSnapshot` | string | The source instant-snapshot to create this disk. When creating a new instance boot disk, one of initializeParams.sourceSnapshot or initializeParams.sourceInstantSnapshotinitializeParams.sourceImage or disks.source is required. To create a disk with a snapshot that you created, specify the snapshot name in the following format: us-central1-a/instantSnapshots/my-backup If the source instant-snapshot is deleted later, this field will not be set. |
| `sourceSnapshot` | string | The source snapshot to create this disk. When creating a new instance boot disk, one of initializeParams.sourceSnapshot orinitializeParams.sourceImage or disks.source is required. To create a disk with a snapshot that you created, specify the snapshot name in the following format: global/snapshots/my-backup If the source snapshot is deleted later, this field will not be set. Note: You cannot create VMs in bulk using a snapshot as the source. Use an image instead when you create VMs using the bulk insert method. |
| `sourceSnapshotEncryptionKey` | CustomerEncryptionKey | Thecustomer-supplied encryption key of the source snapshot. |
| `storagePool` | string | The storage pool in which the new disk is created. You can provide this as a partial or full URL to the resource. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/storagePools/storagePool - projects/project/zones/zone/storagePools/storagePool - zones/zone/storagePools/storagePool |

### `AuditConfig` fields

| Field | Type | Description |
|---|---|---|
| `auditLogConfigs` | `array<AuditLogConfig>` | The configuration for logging of each type of permission. |
| `service` | string | Specifies a service that will be enabled for audit logging. For example, `storage.googleapis.com`, `cloudsql.googleapis.com`. `allServices` is a special value that covers all services. |

### `AuditLogConfig` fields

| Field | Type | Description |
|---|---|---|
| `exemptedMembers` | `array<string>` | Specifies the identities that do not cause logging for this type of permission. Follows the same format of Binding.members. |
| `logType` | string enum | The log type that this config enables. Values: `ADMIN_READ`, `DATA_READ`, `DATA_WRITE`, `LOG_TYPE_UNSPECIFIED`. |

### `AuthenticationConfig` fields

| Field | Type | Description |
|---|---|---|
| `trustConfig` | string | Required. Resource name of the Cloud Certificate Manager TrustConfig used to validate client certificates for mTLS. Format: projects/{project}/locations/{location}/trustConfigs/{trust_config} |

### `AuthenticationPolicy` fields

| Field | Type | Description |
|---|---|---|
| `origins` | `array<OriginAuthenticationMethod>` | List of authentication methods that can be used for origin authentication. Similar to peers, these will be evaluated in order the first valid one will be used to set origin identity. If none of these methods pass, the request will be rejected with authentication failed error (401). Leave the list empty if origin authentication is not required. |
| `peers` | `array<PeerAuthenticationMethod>` | List of authentication methods that can be used for peer authentication. They will be evaluated in order the first valid one will be used to set peer identity. If none of these methods pass, the request will be rejected with authentication failed error (401). Leave the list empty if peer authentication is not required. |
| `principalBinding` | string enum | Define whether peer or origin identity should be used for principal. Default value is USE_PEER. If peer (or origin) identity is not available, either because peer/origin authentication is not defined, or failed, principal will be left unset. In other words, binding rule does not affect the decision to accept or reject request. This field can be set to one of the following: USE_PEER: Principal will be set to the identity from peer authentication. USE_ORIGIN: Principal will be set to the identity from origin authentication. Values: `INVALID`, `USE_ORIGIN`, `USE_PEER`. |
| `serverTlsContext` | TlsContext | Configures the mechanism to obtain server-side security certificates and identity information. |

### `AuthorizationConfig` fields

| Field | Type | Description |
|---|---|---|
| `policies` | `array<RbacPolicy>` | List of RbacPolicies. |

### `Autoscaler` fields

| Field | Type | Description |
|---|---|---|
| `autoscalingPolicy` | AutoscalingPolicy (definitions by version: [`AutoscalingPolicy` (v1, preview)](#autoscalingpolicy), [`AutoscalingPolicy` (beta, alpha)](#autoscalingpolicy-beta)) | The configuration parameters for the autoscaling algorithm. You can define one or more signals for an autoscaler: cpuUtilization,customMetricUtilizations, andloadBalancingUtilization. If none of these are specified, the default will be to autoscale based oncpuUtilization to 0.6 or 60%. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#autoscaler for autoscalers. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `recommendedSize` | integer (int32) | Output only. \[Output Only\] Target recommended MIG size (number of instances) computed by autoscaler. Autoscaler calculates the recommended MIG size even when the autoscaling policy mode is different from ON. This field is empty when autoscaler is not connected to an existing managed instance group or autoscaler did not generate its prediction. |
| `region` | string | Output only. \[Output Only\] URL of theregion where the instance group resides (for autoscalers living in regional scope). |
| `scalingScheduleStatus` | `map<string, ScalingScheduleStatus>` | Output only. \[Output Only\] Status information of existing scaling schedules. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `status` | string enum | \[Output Only\] The status of the autoscaler configuration. Current set of possible values: - PENDING: Autoscaler backend hasn't read new/updated configuration. - DELETING: Configuration is being deleted. - ACTIVE: Configuration is acknowledged to be effective. Some warnings might be present in the statusDetails field. - ERROR: Configuration has errors. Actionable for users. Details are present in the statusDetails field. New values might be added in the future. Values: `ACTIVE`, `DELETING`, `ERROR`, `PENDING`. |
| `statusDetails` | `array<AutoscalerStatusDetails>` | \[Output Only\] Human-readable details about the current state of the autoscaler. Read the documentation forCommonly returned status messages for examples of status messages you might encounter. |
| `target` | string | URL of the managed instance group that this autoscaler will scale. This field is required when creating an autoscaler. |
| `zone` | string | Output only. \[Output Only\] URL of thezone where the instance group resides (for autoscalers living in zonal scope). |

### `Autoscaler` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `autoscalingPolicy` | AutoscalingPolicy (definition for this version: [`AutoscalingPolicy` (beta, alpha)](#autoscalingpolicy-beta)) | The configuration parameters for the autoscaling algorithm. You can define one or more signals for an autoscaler: cpuUtilization,customMetricUtilizations, andloadBalancingUtilization. If none of these are specified, the default will be to autoscale based oncpuUtilization to 0.6 or 60%. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#autoscaler for autoscalers. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `recommendedSize` | integer (int32) | Output only. \[Output Only\] Target recommended MIG size (number of instances) computed by autoscaler. Autoscaler calculates the recommended MIG size even when the autoscaling policy mode is different from ON. This field is empty when autoscaler is not connected to an existing managed instance group or autoscaler did not generate its prediction. |
| `region` | string | Output only. \[Output Only\] URL of theregion where the instance group resides (for autoscalers living in regional scope). |
| `scalingScheduleStatus` | `map<string, ScalingScheduleStatus>` | Output only. \[Output Only\] Status information of existing scaling schedules. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `status` | string enum | \[Output Only\] The status of the autoscaler configuration. Current set of possible values: - PENDING: Autoscaler backend hasn't read new/updated configuration. - DELETING: Configuration is being deleted. - ACTIVE: Configuration is acknowledged to be effective. Some warnings might be present in the statusDetails field. - ERROR: Configuration has errors. Actionable for users. Details are present in the statusDetails field. New values might be added in the future. Values: `ACTIVE`, `DELETING`, `ERROR`, `PENDING`. |
| `statusDetails` | `array<AutoscalerStatusDetails>` | \[Output Only\] Human-readable details about the current state of the autoscaler. Read the documentation forCommonly returned status messages for examples of status messages you might encounter. |
| `target` | string | URL of the managed instance group that this autoscaler will scale. This field is required when creating an autoscaler. |
| `zone` | string | Output only. \[Output Only\] URL of thezone where the instance group resides (for autoscalers living in zonal scope). |

### `AutoscalerAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, AutoscalersScopedList>` | A list of AutoscalersScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#autoscalerAggregatedList for aggregated lists of autoscalers. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `AutoscalerList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Autoscaler>` (definitions by version: [`Autoscaler` (v1, preview, beta)](#autoscaler), [`Autoscaler` (alpha)](#autoscaler-alpha)) | A list of Autoscaler resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#autoscalerList for lists of autoscalers. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `AutoscalerStatusDetails` fields

| Field | Type | Description |
|---|---|---|
| `message` | string | The status message. |
| `type` | string enum | The type of error, warning, or notice returned. Current set of possible values: - ALL_INSTANCES_UNHEALTHY (WARNING): All instances in the instance group are unhealthy (not in RUNNING state). - BACKEND_SERVICE_DOES_NOT_EXIST (ERROR): There is no backend service attached to the instance group. - CAPPED_AT_MAX_NUM_REPLICAS (WARNING): Autoscaler recommends a size greater than maxNumReplicas. - CUSTOM_METRIC_DATA_POINTS_TOO_SPARSE (WARNING): The custom metric samples are not exported often enough to be a credible base for autoscaling. - CUSTOM_METRIC_INVALID (ERROR): The custom metric that was specified does not exist or does not have the necessary labels. - MIN_EQUALS_MAX (WARNING): The minNumReplicas is equal to maxNumReplicas. This means the autoscaler cannot add or remove instances from the instance group. - MISSING_CUSTOM_METRIC_DATA_POINTS (WARNING): The autoscaler did not receive any data from the custom metric configured for autoscaling. - MISSING_LOAD_BALANCING_DATA_POINTS (WARNING): The autoscaler is configured to scale based on a load balancing signal but the instance group has not received any requests from the load balancer. - MODE_OFF (WARNING): Autoscaling is turned off. The number of instances in the group won't change automatically. The autoscaling configuration is preserved. - MODE_ONLY_UP (WARNING): Autoscaling is in the "Autoscale only out" mode. The autoscaler can add instances but not remove any. - MORE_THAN_ONE_BACKEND_SERVICE (ERROR): The instance group cannot be autoscaled because it has more than one backend service attached to it. - NOT_ENOUGH_QUOTA_AVAILABLE (ERROR): There is insufficient quota for the necessary resources, such as CPU or number of instances. - REGION_RESOURCE_STOCKOUT (ERROR): Shown only for regional autoscalers: there is a resource stockout in the chosen region. - SCALING_TARGET_DOES_NOT_EXIST (ERROR): The target to be scaled does not exist. - UNSUPPORTED_MAX_RATE_LOAD_BALANCING_CONFIGURATION (ERROR): Autoscaling does not work with an HTTP/S load balancer that has been configured for maxRate. - ZONE_RESOURCE_STOCKOUT (ERROR): For zonal autoscalers: there is a resource stockout in the chosen zone. For regional autoscalers: in at least one of the zones you're using there is a resource stockout. New values might be added in the future. Some of the values might not be available in all API versions. Values: `ALL_INSTANCES_UNHEALTHY`, `BACKEND_SERVICE_DOES_NOT_EXIST`, `CAPPED_AT_MAX_NUM_REPLICAS`, `CUSTOM_METRIC_DATA_POINTS_TOO_SPARSE`, `CUSTOM_METRIC_INVALID`, `MIN_EQUALS_MAX`, `MISSING_CUSTOM_METRIC_DATA_POINTS`, `MISSING_LOAD_BALANCING_DATA_POINTS`, `MODE_OFF`, `MODE_ONLY_SCALE_OUT`, `MODE_ONLY_UP`, `MORE_THAN_ONE_BACKEND_SERVICE`, `NOT_ENOUGH_QUOTA_AVAILABLE`, `REGION_RESOURCE_STOCKOUT`, `SCALING_TARGET_DOES_NOT_EXIST`, `SCHEDULED_INSTANCES_GREATER_THAN_AUTOSCALER_MAX`, `SCHEDULED_INSTANCES_LESS_THAN_AUTOSCALER_MIN`, `UNKNOWN`, `UNSUPPORTED_MAX_RATE_LOAD_BALANCING_CONFIGURATION`, `ZONE_RESOURCE_STOCKOUT`. |

### `AutoscalersScopedList` fields

| Field | Type | Description |
|---|---|---|
| `autoscalers` | `array<Autoscaler>` (definitions by version: [`Autoscaler` (v1, preview, beta)](#autoscaler), [`Autoscaler` (alpha)](#autoscaler-alpha)) | \[Output Only\] A list of autoscalers contained in this scope. |
| `warning` | object | \[Output Only\] Informational warning which replaces the list of autoscalers when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `AutoscalingPolicy` fields

| Field | Type | Description |
|---|---|---|
| `coolDownPeriodSec` | integer (int32) | The number of seconds that your application takes to initialize on a VM instance. This is referred to as the initialization period. Specifying an accurate initialization period improves autoscaler decisions. For example, when scaling out, the autoscaler ignores data from VMs that are still initializing because those VMs might not yet represent normal usage of your application. The default initialization period is 60 seconds. Initialization periods might vary because of numerous factors. We recommend that you test how long your application takes to initialize. To do this, create a VM and time your application's startup process. |
| `cpuUtilization` | AutoscalingPolicyCpuUtilization (definitions by version: [`AutoscalingPolicyCpuUtilization` (v1)](#autoscalingpolicycpuutilization), [`AutoscalingPolicyCpuUtilization` (preview)](#autoscalingpolicycpuutilization-preview)) | Defines the CPU utilization policy that allows the autoscaler to scale based on the average CPU utilization of a managed instance group. |
| `customMetricUtilizations` | `array<AutoscalingPolicyCustomMetricUtilization>` | Configuration parameters of autoscaling based on a custom metric. |
| `loadBalancingUtilization` | AutoscalingPolicyLoadBalancingUtilization | Configuration parameters of autoscaling based on load balancer. |
| `maxNumReplicas` | integer (int32) | The maximum number of instances that the autoscaler can scale out to. This is required when creating or updating an autoscaler. The maximum number of replicas must not be lower than minimal number of replicas. |
| `minNumReplicas` | integer (int32) | The minimum number of replicas that the autoscaler can scale in to. This cannot be less than 0. If not provided, autoscaler chooses a default value depending on maximum number of instances allowed. |
| `mode` | string enum | Defines the operating mode for this policy. The following modes are available: - OFF: Disables the autoscaler but maintains its configuration. - ONLY_SCALE_OUT: Restricts the autoscaler to add VM instances only. - ON: Enables all autoscaler activities according to its policy. For more information, see "Turning off or restricting an autoscaler" Values: `OFF`, `ON`, `ONLY_SCALE_OUT`, `ONLY_UP`. |
| `scaleInControl` | AutoscalingPolicyScaleInControl | — |
| `scalingSchedules` | `map<string, AutoscalingPolicyScalingSchedule>` | Scaling schedules defined for an autoscaler. Multiple schedules can be set on an autoscaler, and they can overlap. During overlapping periods the greatest min_required_replicas of all scaling schedules is applied. Up to 128 scaling schedules are allowed. |
| `stabilizationPeriodSec` | integer (int32) | The number of seconds that autoscaler waits for load stabilization before making scale-in decisions. This is referred to as the stabilization period. This might appear as a delay in scaling in but it is an important mechanism for your application to not have fluctuating size due to short term load fluctuations. The default stabilization period is 600 seconds. |

### `AutoscalingPolicy` (beta) fields

| Field | Type | Description |
|---|---|---|
| `coolDownPeriodSec` | integer (int32) | The number of seconds that your application takes to initialize on a VM instance. This is referred to as the initialization period. Specifying an accurate initialization period improves autoscaler decisions. For example, when scaling out, the autoscaler ignores data from VMs that are still initializing because those VMs might not yet represent normal usage of your application. The default initialization period is 60 seconds. Initialization periods might vary because of numerous factors. We recommend that you test how long your application takes to initialize. To do this, create a VM and time your application's startup process. |
| `cpuUtilization` | AutoscalingPolicyCpuUtilization (definitions by version: [`AutoscalingPolicyCpuUtilization` (beta)](#autoscalingpolicycpuutilization-beta), [`AutoscalingPolicyCpuUtilization` (alpha)](#autoscalingpolicycpuutilization-alpha)) | Defines the CPU utilization policy that allows the autoscaler to scale based on the average CPU utilization of a managed instance group. |
| `customMetricUtilizations` | `array<AutoscalingPolicyCustomMetricUtilization>` | Configuration parameters of autoscaling based on a custom metric. |
| `loadBalancingUtilization` | AutoscalingPolicyLoadBalancingUtilization | Configuration parameters of autoscaling based on load balancer. |
| `maxNumReplicas` | integer (int32) | The maximum number of instances that the autoscaler can scale out to. This is required when creating or updating an autoscaler. The maximum number of replicas must not be lower than minimal number of replicas. |
| `minNumReplicas` | integer (int32) | The minimum number of replicas that the autoscaler can scale in to. This cannot be less than 0. If not provided, autoscaler chooses a default value depending on maximum number of instances allowed. |
| `mode` | string enum | Defines the operating mode for this policy. The following modes are available: - OFF: Disables the autoscaler but maintains its configuration. - ONLY_SCALE_OUT: Restricts the autoscaler to add VM instances only. - ON: Enables all autoscaler activities according to its policy. For more information, see "Turning off or restricting an autoscaler" Values: `OFF`, `ON`, `ONLY_SCALE_OUT`, `ONLY_UP`. |
| `scaleDownControl` | AutoscalingPolicyScaleDownControl | — |
| `scaleInControl` | AutoscalingPolicyScaleInControl | — |
| `scalingSchedules` | `map<string, AutoscalingPolicyScalingSchedule>` | Scaling schedules defined for an autoscaler. Multiple schedules can be set on an autoscaler, and they can overlap. During overlapping periods the greatest min_required_replicas of all scaling schedules is applied. Up to 128 scaling schedules are allowed. |
| `stabilizationPeriodSec` | integer (int32) | The number of seconds that autoscaler waits for load stabilization before making scale-in decisions. This is referred to as the stabilization period. This might appear as a delay in scaling in but it is an important mechanism for your application to not have fluctuating size due to short term load fluctuations. The default stabilization period is 600 seconds. |

### `AutoscalingPolicyCpuUtilization` fields

| Field | Type | Description |
|---|---|---|
| `predictiveMethod` | string enum | Indicates whether predictive autoscaling based on CPU metric is enabled. Valid values are: \* NONE (default). No predictive method is used. The autoscaler scales the group to meet current demand based on real-time metrics. \* OPTIMIZE_AVAILABILITY. Predictive autoscaling improves availability by monitoring daily and weekly load patterns and scaling out ahead of anticipated demand. Values: `NONE`, `OPTIMIZE_AVAILABILITY`. |
| `utilizationTarget` | number (double) | The target CPU utilization that the autoscaler maintains. Must be a float value in the range (0, 1\]. If not specified, the default is0.6. If the CPU level is below the target utilization, the autoscaler scales in the number of instances until it reaches the minimum number of instances you specified or until the average CPU of your instances reaches the target utilization. If the average CPU is above the target utilization, the autoscaler scales out until it reaches the maximum number of instances you specified or until the average utilization reaches the target utilization. |

### `AutoscalingPolicyCpuUtilization` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `predictiveMethod` | string enum | Indicates whether predictive autoscaling based on CPU metric is enabled. Valid values are: \* NONE (default). No predictive method is used. The autoscaler scales the group to meet current demand based on real-time metrics. \* OPTIMIZE_AVAILABILITY. Predictive autoscaling improves availability by monitoring daily and weekly load patterns and scaling out ahead of anticipated demand. Values: `NONE`, `OPTIMIZE_AVAILABILITY`, `PREDICTIVE_METHOD_UNSPECIFIED`, `STANDARD`. |
| `signalAggregation` | AutoscalingPolicySignalAggregation | Defines how CPU utilization is aggregated in a group. Operates on the results from the `time_aggregation`, reducing the per-instance values down to a single aggregate value across the entire instance group if samples are available. |
| `timeAggregation` | AutoscalingPolicyTimeAggregation | Defines how CPU utilization is aggregated over time. Operates on all CPU utilization samples produced by each instance over the `time_aggregation.time_window_sec`, reducing them to exactly one value per instance if samples are available. |
| `utilizationMax` | number (double) | The upper bound of the utilization range. Must be a float value in the range ('utilization_min', 1\]. A value of 0.0 is equivalent to leaving the field unset. |
| `utilizationMin` | number (double) | The lower bound of the utilization range. Must be a float value in the range (0, 'utilization_max'\]. A value of 0.0 is equivalent to leaving the field unset. |
| `utilizationRange` | UtilizationRange | Defines a target range for CPU utilization. The values of `min_utilization` and `max_utilization` must be in the range (0.0, 1.0\]. If the average CPU is between `min_utilization` and `max_utilization`, the autoscaler maintains the current size unless another configured metric requires scaling out. If the average CPU is above `max_utilization`, the autoscaler scales out until the average utilization reaches the `utilization_range.utilization_target`. If the average CPU is below `min_utilization`, the autoscaler considers scaling in until the average utilization reaches the `utilization_range.utilization_target`. Scaling in can occur only if all other configured scaling metrics also suggest scaling in. At most one of CpuUtilization.utilization_target or CpuUtilization.utilization_range can be set. |
| `utilizationTarget` | number (double) | The target CPU utilization that the autoscaler maintains. Must be a float value in the range (0, 1\]. If not specified, the default is0.6. If the CPU level is below the target utilization, the autoscaler scales in the number of instances until it reaches the minimum number of instances you specified or until the average CPU of your instances reaches the target utilization. If the average CPU is above the target utilization, the autoscaler scales out until it reaches the maximum number of instances you specified or until the average utilization reaches the target utilization. |

### `AutoscalingPolicyCpuUtilization` (beta) fields

| Field | Type | Description |
|---|---|---|
| `predictiveMethod` | string enum | Indicates whether predictive autoscaling based on CPU metric is enabled. Valid values are: \* NONE (default). No predictive method is used. The autoscaler scales the group to meet current demand based on real-time metrics. \* OPTIMIZE_AVAILABILITY. Predictive autoscaling improves availability by monitoring daily and weekly load patterns and scaling out ahead of anticipated demand. Values: `NONE`, `OPTIMIZE_AVAILABILITY`, `PREDICTIVE_METHOD_UNSPECIFIED`. |
| `utilizationTarget` | number (double) | The target CPU utilization that the autoscaler maintains. Must be a float value in the range (0, 1\]. If not specified, the default is0.6. If the CPU level is below the target utilization, the autoscaler scales in the number of instances until it reaches the minimum number of instances you specified or until the average CPU of your instances reaches the target utilization. If the average CPU is above the target utilization, the autoscaler scales out until it reaches the maximum number of instances you specified or until the average utilization reaches the target utilization. |

### `AutoscalingPolicyCpuUtilization` (preview) fields

| Field | Type | Description |
|---|---|---|
| `predictiveMethod` | string enum | Indicates whether predictive autoscaling based on CPU metric is enabled. Valid values are: \* NONE (default). No predictive method is used. The autoscaler scales the group to meet current demand based on real-time metrics. \* OPTIMIZE_AVAILABILITY. Predictive autoscaling improves availability by monitoring daily and weekly load patterns and scaling out ahead of anticipated demand. Values: `NONE`, `OPTIMIZE_AVAILABILITY`. |
| `utilizationMax` | number (double) | The upper bound of the utilization range. Must be a float value in the range ('utilization_min', 1\]. A value of 0.0 is equivalent to leaving the field unset. |
| `utilizationMin` | number (double) | The lower bound of the utilization range. Must be a float value in the range (0, 'utilization_max'\]. A value of 0.0 is equivalent to leaving the field unset. |
| `utilizationTarget` | number (double) | The target CPU utilization that the autoscaler maintains. Must be a float value in the range (0, 1\]. If not specified, the default is0.6. If the CPU level is below the target utilization, the autoscaler scales in the number of instances until it reaches the minimum number of instances you specified or until the average CPU of your instances reaches the target utilization. If the average CPU is above the target utilization, the autoscaler scales out until it reaches the maximum number of instances you specified or until the average utilization reaches the target utilization. |

### `AutoscalingPolicyCustomMetricUtilization` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | A filter string, compatible with a Stackdriver Monitoringfilter string forTimeSeries.list API call. This filter is used to select a specific TimeSeries for the purpose of autoscaling and to determine whether the metric is exporting per-instance or per-group data. For the filter to be valid for autoscaling purposes, the following rules apply: - You can only use the AND operator for joining selectors. - You can only use direct equality comparison operator (=) without any functions for each selector. - You can specify the metric in both the filter string and in the metric field. However, if specified in both places, the metric must be identical. - The monitored resource type determines what kind of values are expected for the metric. If it is a gce_instance, the autoscaler expects the metric to include a separate TimeSeries for each instance in a group. In such a case, you cannot filter on resource labels. If the resource type is any other value, the autoscaler expects this metric to contain values that apply to the entire autoscaled instance group and resource label filtering can be performed to point autoscaler at the correct TimeSeries to scale upon. This is called a \*per-group metric\* for the purpose of autoscaling. If not specified, the type defaults to gce_instance. Try to provide a filter that is selective enough to pick just one TimeSeries for the autoscaled group or for each of the instances (if you are using gce_instance resource type). If multiple TimeSeries are returned upon the query execution, the autoscaler will sum their respective values to obtain its scaling value. |
| `metric` | string | The identifier (type) of the Stackdriver Monitoring metric. The metric cannot have negative values. The metric must have a value type of INT64 orDOUBLE. |
| `singleInstanceAssignment` | number (double) | If scaling is based on a per-group metric value that represents the total amount of work to be done or resource usage, set this value to an amount assigned for a single instance of the scaled group. Autoscaler keeps the number of instances proportional to the value of this metric. The metric itself does not change value due to group resizing. A good metric to use with the target is for examplepubsub.googleapis.com/subscription/num_undelivered_messages or a custom metric exporting the total number of requests coming to your instances. A bad example would be a metric exporting an average or median latency, since this value can't include a chunk assignable to a single instance, it could be better used with utilization_target instead. |
| `utilizationTarget` | number (double) | The target value of the metric that autoscaler maintains. This must be a positive value. A utilization metric scales number of virtual machines handling requests to increase or decrease proportionally to the metric. For example, a good metric to use as a utilization_target ishttps://www.googleapis.com/compute/v1/instance/network/received_bytes_count. The autoscaler works to keep this value constant for each of the instances. |
| `utilizationTargetType` | string enum | Defines how target utilization value is expressed for a Stackdriver Monitoring metric. Either GAUGE,DELTA_PER_SECOND, or DELTA_PER_MINUTE. Values: `DELTA_PER_MINUTE`, `DELTA_PER_SECOND`, `GAUGE`. |

### `AutoscalingPolicyLoadBalancingUtilization` fields

| Field | Type | Description |
|---|---|---|
| `utilizationTarget` | number (double) | Fraction of backend capacity utilization (set in HTTP(S) load balancing configuration) that the autoscaler maintains. Must be a positive float value. If not defined, the default is 0.8. |

### `AutoscalingPolicyScaleDownControl` fields

| Field | Type | Description |
|---|---|---|
| `maxScaledDownReplicas` | FixedOrPercent | Maximum allowed number (or %) of VMs that can be deducted from the peak recommendation during the window autoscaler looks at when computing recommendations. Possibly all these VMs can be deleted at once so user service needs to be prepared to lose that many VMs in one step. |
| `timeWindowSec` | integer (int32) | How far back autoscaling looks when computing recommendations to include directives regarding slower scale in, as described above. |

### `AutoscalingPolicyScaleInControl` fields

| Field | Type | Description |
|---|---|---|
| `maxScaledInReplicas` | FixedOrPercent | Maximum allowed number (or %) of VMs that can be deducted from the peak recommendation during the window autoscaler looks at when computing recommendations. Possibly all these VMs can be deleted at once so user service needs to be prepared to lose that many VMs in one step. |
| `timeWindowSec` | integer (int32) | How far back autoscaling looks when computing recommendations to include directives regarding slower scale in, as described above. |

### `AutoscalingPolicyScalingSchedule` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | A description of a scaling schedule. |
| `disabled` | boolean | A boolean value that specifies whether a scaling schedule can influence autoscaler recommendations. If set to true, then a scaling schedule has no effect. This field is optional, and its value is false by default. |
| `durationSec` | integer (int32) | The duration of time intervals, in seconds, for which this scaling schedule is to run. The minimum allowed value is 300. This field is required. |
| `minRequiredReplicas` | integer (int32) | The minimum number of VM instances that the autoscaler will recommend in time intervals starting according to schedule. This field is required. |
| `schedule` | string | The start timestamps of time intervals when this scaling schedule is to provide a scaling signal. This field uses the extended cron format (with an optional year field). The expression can describe a single timestamp if the optional year is set, in which case the scaling schedule runs once. The schedule is interpreted with respect to time_zone. This field is required. Note: These timestamps only describe when autoscaler starts providing the scaling signal. The VMs need additional time to become serving. |
| `timeZone` | string | The time zone to use when interpreting the schedule. The value of this field must be a time zone name from the tz database: https://en.wikipedia.org/wiki/Tz_database. This field is assigned a default value of "UTC" if left empty. |

### `AutoscalingPolicySignalAggregation` fields

| Field | Type | Description |
|---|---|---|
| `percentile` | integer (int32) | If statistic is PERCENTILE, percentile must be defined. This value is used only when statistic is PERCENTILE. |
| `statistic` | string enum | Required. The aggregator used to aggregate signal samples across the entire instance group. This field is required. Values: `AGGREGATOR_UNSPECIFIED`, `AVERAGE`, `MAX`, `MIN`, `PERCENTILE`. |

### `AutoscalingPolicyTimeAggregation` fields

| Field | Type | Description |
|---|---|---|
| `percentile` | integer (int32) | If statistic is PERCENTILE, percentile must be defined. This value is used only when statistic is PERCENTILE. |
| `statistic` | string enum | Required. The aggregator used to aggregate signal samples over the `time_window_sec`. This field is required. Values: `AGGREGATOR_UNSPECIFIED`, `AVERAGE`, `LAST_VALUE`, `MAX`, `MIN`, `PERCENTILE`. |
| `timeWindowSec` | integer (int32) | Required. The duration of the time window over which the signal samples are aggregated. This field is required. |

### `Backend` fields

| Field | Type | Description |
|---|---|---|
| `balancingMode` | string enum | Specifies how to determine whether the backend of a load balancer can handle additional traffic or is fully loaded. For usage guidelines, see Connection balancing mode. Backends must use compatible balancing modes. Backends of a backend service may use different balancing modes. For more information, see Supported balancing modes and target capacity settings and Restrictions and guidance for instance groups. Note: Currently, if you use the API to configure incompatible balancing modes, the configuration might be accepted even though it has no impact and is ignored. Specifically, Backend.maxUtilization is ignored when Backend.balancingMode is RATE. In the future, this incompatible combination will be rejected. Values: `CONNECTION`, `CUSTOM_METRICS`, `IN_FLIGHT`, `RATE`, `UTILIZATION`. |
| `capacityScaler` | number (float) | A multiplier applied to the backend's target capacity of its balancing mode. The default value is 1, which means the group serves up to 100% of its configured capacity (depending onbalancingMode). A setting of 0 means the group is completely drained, offering 0% of its available capacity. The valid ranges are 0.0 and \[0.1,1.0\]. You cannot configure a setting larger than 0 and smaller than0.1. You cannot configure a setting of 0 when there is only one backend attached to the backend service. Not available with backends that don't support using abalancingMode. This includes backends such as global internet NEGs, regional serverless NEGs, and PSC NEGs. |
| `customMetrics` | `array<BackendCustomMetric>` | List of custom metrics that are used for CUSTOM_METRICS BalancingMode. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `failover` | boolean | This field designates whether this is a failover backend. More than one failover backend can be configured for a given BackendService. This field can only be used for a regional external Passthrough Network Load Balancer or a regional internal Passthrough Network Load Balancer. |
| `group` | string | The fully-qualified URL of aninstance group or network endpoint group (NEG) resource. To determine what types of backends a load balancer supports, see the Backend services overview (https://cloud.google.com/load-balancing/docs/backend-service#backends). You must use the \*fully-qualified\* URL (starting withhttps://www.googleapis.com/) to specify the instance group or NEG. Partial URLs are not supported. If haPolicy is specified, backends must refer to NEG resources of type GCE_VM_IP. |
| `maxConnections` | integer (int32) | Defines a target maximum number of simultaneous connections. For usage guidelines, seeConnection balancing mode and Utilization balancing mode. Not available if the backend'sbalancingMode is RATE. |
| `maxConnectionsPerEndpoint` | integer (int32) | Defines a target maximum number of simultaneous connections. For usage guidelines, seeConnection balancing mode and Utilization balancing mode. Not available if the backend's balancingMode isRATE. |
| `maxConnectionsPerInstance` | integer (int32) | Defines a target maximum number of simultaneous connections. For usage guidelines, seeConnection balancing mode and Utilization balancing mode. Not available if the backend's balancingMode isRATE. |
| `maxInFlightRequests` | integer (int32) | Defines a maximum number of in-flight requests for the whole NEG or instance group. Not available if backend's balancingMode isRATE or CONNECTION. |
| `maxInFlightRequestsPerEndpoint` | integer (int32) | Defines a maximum number of in-flight requests for a single endpoint. Not available if backend's balancingMode is RATE or CONNECTION. |
| `maxInFlightRequestsPerInstance` | integer (int32) | Defines a maximum number of in-flight requests for a single VM. Not available if backend's balancingMode is RATE or CONNECTION. |
| `maxRate` | integer (int32) | Defines a maximum number of HTTP requests per second (RPS). For usage guidelines, seeRate balancing mode and Utilization balancing mode. Not available if the backend's balancingMode isCONNECTION. |
| `maxRatePerEndpoint` | number (float) | Defines a maximum target for requests per second (RPS). For usage guidelines, seeRate balancing mode and Utilization balancing mode. Not available if the backend's balancingMode isCONNECTION. |
| `maxRatePerInstance` | number (float) | Defines a maximum target for requests per second (RPS). For usage guidelines, seeRate balancing mode and Utilization balancing mode. Not available if the backend's balancingMode isCONNECTION. |
| `maxUtilization` | number (float) | Optional parameter to define a target capacity for theUTILIZATION balancing mode. The valid range is\[0.0, 1.0\]. For usage guidelines, seeUtilization balancing mode. |
| `orchestrationInfo` | BackendBackendOrchestrationInfo | Information about the resource or system that manages the backend. |
| `preference` | string enum | This field indicates whether this backend should be fully utilized before sending traffic to backends with default preference. The possible values are: - PREFERRED: Backends with this preference level will be filled up to their capacity limits first, based on RTT. - DEFAULT: If preferred backends don't have enough capacity, backends in this layer would be used and traffic would be assigned based on the load balancing algorithm you use. This is the default For global external Passthrough Network Load Balancers, the following restrictions apply: - At most one backend can be marked as PREFERRED. - PREFERRED and DEFAULT backends cannot reside in the same Cloud region. Values: `DEFAULT`, `PREFERENCE_UNSPECIFIED`, `PREFERRED`. |
| `trafficDuration` | string enum | — Values: `LONG`, `SHORT`, `TRAFFIC_DURATION_UNSPECIFIED`. |

### `Backend` (beta) fields

| Field | Type | Description |
|---|---|---|
| `balancingMode` | string enum | Specifies how to determine whether the backend of a load balancer can handle additional traffic or is fully loaded. For usage guidelines, see Connection balancing mode. Backends must use compatible balancing modes. Backends of a backend service may use different balancing modes. For more information, see Supported balancing modes and target capacity settings and Restrictions and guidance for instance groups. Note: Currently, if you use the API to configure incompatible balancing modes, the configuration might be accepted even though it has no impact and is ignored. Specifically, Backend.maxUtilization is ignored when Backend.balancingMode is RATE. In the future, this incompatible combination will be rejected. Values: `CONNECTION`, `CUSTOM_METRICS`, `IN_FLIGHT`, `RATE`, `UTILIZATION`. |
| `capacityScaler` | number (float) | A multiplier applied to the backend's target capacity of its balancing mode. The default value is 1, which means the group serves up to 100% of its configured capacity (depending onbalancingMode). A setting of 0 means the group is completely drained, offering 0% of its available capacity. The valid ranges are 0.0 and \[0.1,1.0\]. You cannot configure a setting larger than 0 and smaller than0.1. You cannot configure a setting of 0 when there is only one backend attached to the backend service. Not available with backends that don't support using abalancingMode. This includes backends such as global internet NEGs, regional serverless NEGs, and PSC NEGs. |
| `customMetrics` | `array<BackendCustomMetric>` | List of custom metrics that are used for CUSTOM_METRICS BalancingMode. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `failover` | boolean | This field designates whether this is a failover backend. More than one failover backend can be configured for a given BackendService. This field can only be used for a regional external Passthrough Network Load Balancer or a regional internal Passthrough Network Load Balancer. |
| `group` | string | The fully-qualified URL of aninstance group or network endpoint group (NEG) resource. To determine what types of backends a load balancer supports, see the Backend services overview (https://cloud.google.com/load-balancing/docs/backend-service#backends). You must use the \*fully-qualified\* URL (starting withhttps://www.googleapis.com/) to specify the instance group or NEG. Partial URLs are not supported. If haPolicy is specified, backends must refer to NEG resources of type GCE_VM_IP. |
| `maxConnections` | integer (int32) | Defines a target maximum number of simultaneous connections. For usage guidelines, seeConnection balancing mode and Utilization balancing mode. Not available if the backend'sbalancingMode is RATE. |
| `maxConnectionsPerEndpoint` | integer (int32) | Defines a target maximum number of simultaneous connections. For usage guidelines, seeConnection balancing mode and Utilization balancing mode. Not available if the backend's balancingMode isRATE. |
| `maxConnectionsPerInstance` | integer (int32) | Defines a target maximum number of simultaneous connections. For usage guidelines, seeConnection balancing mode and Utilization balancing mode. Not available if the backend's balancingMode isRATE. |
| `maxInFlightRequests` | integer (int32) | Defines a maximum number of in-flight requests for the whole NEG or instance group. Not available if backend's balancingMode isRATE or CONNECTION. |
| `maxInFlightRequestsPerEndpoint` | integer (int32) | Defines a maximum number of in-flight requests for a single endpoint. Not available if backend's balancingMode is RATE or CONNECTION. |
| `maxInFlightRequestsPerInstance` | integer (int32) | Defines a maximum number of in-flight requests for a single VM. Not available if backend's balancingMode is RATE or CONNECTION. |
| `maxRate` | integer (int32) | Defines a maximum number of HTTP requests per second (RPS). For usage guidelines, seeRate balancing mode and Utilization balancing mode. Not available if the backend's balancingMode isCONNECTION. |
| `maxRatePerEndpoint` | number (float) | Defines a maximum target for requests per second (RPS). For usage guidelines, seeRate balancing mode and Utilization balancing mode. Not available if the backend's balancingMode isCONNECTION. |
| `maxRatePerInstance` | number (float) | Defines a maximum target for requests per second (RPS). For usage guidelines, seeRate balancing mode and Utilization balancing mode. Not available if the backend's balancingMode isCONNECTION. |
| `maxUtilization` | number (float) | Optional parameter to define a target capacity for theUTILIZATION balancing mode. The valid range is\[0.0, 1.0\]. For usage guidelines, seeUtilization balancing mode. |
| `orchestrationInfo` | BackendBackendOrchestrationInfo | Information about the resource or system that manages the backend. |
| `preference` | string enum | This field indicates whether this backend should be fully utilized before sending traffic to backends with default preference. The possible values are: - PREFERRED: Backends with this preference level will be filled up to their capacity limits first, based on RTT. - DEFAULT: If preferred backends don't have enough capacity, backends in this layer would be used and traffic would be assigned based on the load balancing algorithm you use. This is the default For global external Passthrough Network Load Balancers, the following restrictions apply: - At most one backend can be marked as PREFERRED. - PREFERRED and DEFAULT backends cannot reside in the same Cloud region. Values: `DEFAULT`, `PREFERENCE_UNSPECIFIED`, `PREFERRED`. |
| `service` | string | Represents a service backend (e.g., Cloud Run service, PSC Service Attachment). e.g. "run.googleapis.com/projects/123456789/locations/us-central1/services/my-service" for Cloud Run service. "compute.googleapis.com/projects/123456789/regions/us-central1/serviceAttachments/my-service-attachment" for PSC Service Attachment. |
| `trafficDuration` | string enum | — Values: `LONG`, `SHORT`, `TRAFFIC_DURATION_UNSPECIFIED`. |

### `BackendBackendOrchestrationInfo` fields

| Field | Type | Description |
|---|---|---|
| `resourceUri` | string | The URI of the resource or system that manages the backend. |

### `BackendBucket` fields

| Field | Type | Description |
|---|---|---|
| `bucketName` | string | Cloud Storage bucket name. |
| `cdnPolicy` | BackendBucketCdnPolicy | Cloud CDN configuration for this BackendBucket. |
| `compressionMode` | string enum | Compress text responses using Brotli or gzip compression, based on the client's Accept-Encoding header. Values: `AUTOMATIC`, `DISABLED`. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `customResponseHeaders` | `array<string>` | Headers that the Application Load Balancer should add to proxied responses. |
| `description` | string | An optional textual description of the resource; provided by the client when the resource is created. |
| `edgeSecurityPolicy` | string | \[Output Only\] The resource URL for the edge security policy associated with this backend bucket. |
| `enableCdn` | boolean | If true, enable Cloud CDN for this BackendBucket. |
| `id` | string (uint64) | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `kind` | string | Output only. Type of the resource. |
| `loadBalancingScheme` | string enum | The value can only be INTERNAL_MANAGED for cross-region internal layer 7 load balancer. If loadBalancingScheme is not specified, the backend bucket can be used by classic global external load balancers, or global application external load balancers, or both. Values: `EXTERNAL_MANAGED`, `INTERNAL_MANAGED`. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | BackendBucketParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional backend bucket resides. This field is not applicable to global backend buckets. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `usedBy` | `array<BackendBucketUsedBy>` | Output only. \[Output Only\] List of resources referencing that backend bucket. |

### `BackendBucket` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `bucketName` | string | Cloud Storage bucket name. |
| `cdnPolicy` | BackendBucketCdnPolicy | Cloud CDN configuration for this BackendBucket. |
| `compressionMode` | string enum | Compress text responses using Brotli or gzip compression, based on the client's Accept-Encoding header. Values: `AUTOMATIC`, `DISABLED`. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `customResponseHeaders` | `array<string>` | Headers that the Application Load Balancer should add to proxied responses. |
| `description` | string | An optional textual description of the resource; provided by the client when the resource is created. |
| `edgeSecurityPolicy` | string | \[Output Only\] The resource URL for the edge security policy associated with this backend bucket. |
| `enableCdn` | boolean | If true, enable Cloud CDN for this BackendBucket. |
| `id` | string (uint64) | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `kind` | string | Output only. Type of the resource. |
| `loadBalancingScheme` | string enum | The value can only be INTERNAL_MANAGED for cross-region internal layer 7 load balancer. If loadBalancingScheme is not specified, the backend bucket can be used by classic global external load balancers, or global application external load balancers, or both. Values: `EXTERNAL_MANAGED`, `INTERNAL_MANAGED`. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | BackendBucketParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional backend bucket resides. This field is not applicable to global backend buckets. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `usedBy` | `array<BackendBucketUsedBy>` | Output only. \[Output Only\] List of resources referencing that backend bucket. |

### `BackendBucketAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, BackendBucketsScopedList>` | A list of BackendBucketsScopedList resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `BackendBucketCdnPolicy` fields

| Field | Type | Description |
|---|---|---|
| `bypassCacheOnRequestHeaders` | `array<BackendBucketCdnPolicyBypassCacheOnRequestHeader>` | Bypass the cache when the specified request headers are matched - e.g. Pragma or Authorization headers. Up to 5 headers can be specified. The cache is bypassed for all cdnPolicy.cacheMode settings. |
| `cacheKeyPolicy` | BackendBucketCdnPolicyCacheKeyPolicy | The CacheKeyPolicy for this CdnPolicy. |
| `cacheMode` | string enum | Specifies the cache setting for all responses from this backend. The possible values are: USE_ORIGIN_HEADERS Requires the origin to set valid caching headers to cache content. Responses without these headers will not be cached at Google's edge, and will require a full trip to the origin on every request, potentially impacting performance and increasing load on the origin server. FORCE_CACHE_ALL Cache all content, ignoring any "private", "no-store" or "no-cache" directives in Cache-Control response headers. Warning: this may result in Cloud CDN caching private, per-user (user identifiable) content. CACHE_ALL_STATIC Automatically cache static content, including common image formats, media (video and audio), and web assets (JavaScript and CSS). Requests and responses that are marked as uncacheable, as well as dynamic content (including HTML), will not be cached. If no value is provided for cdnPolicy.cacheMode, it defaults to CACHE_ALL_STATIC. Values: `CACHE_ALL_STATIC`, `FORCE_CACHE_ALL`, `INVALID_CACHE_MODE`, `USE_ORIGIN_HEADERS`. |
| `clientTtl` | integer (int32) | Specifies a separate client (e.g. browser client) maximum TTL. This is used to clamp the max-age (or Expires) value sent to the client. With FORCE_CACHE_ALL, the lesser of client_ttl and default_ttl is used for the response max-age directive, along with a "public" directive. For cacheable content in CACHE_ALL_STATIC mode, client_ttl clamps the max-age from the origin (if specified), or else sets the response max-age directive to the lesser of the client_ttl and default_ttl, and also ensures a "public" cache-control directive is present. If a client TTL is not specified, a default value (1 hour) will be used. The maximum allowed value is 31,622,400s (1 year). |
| `defaultTtl` | integer (int32) | Specifies the default TTL for cached content served by this origin for responses that do not have an existing valid TTL (max-age or s-maxage). Setting a TTL of "0" means "always revalidate". The value of defaultTTL cannot be set to a value greater than that of maxTTL, but can be equal. When the cacheMode is set to FORCE_CACHE_ALL, the defaultTTL will overwrite the TTL set in all responses. The maximum allowed value is 31,622,400s (1 year), noting that infrequently accessed objects may be evicted from the cache before the defined TTL. |
| `maxTtl` | integer (int32) | Specifies the maximum allowed TTL for cached content served by this origin. Cache directives that attempt to set a max-age or s-maxage higher than this, or an Expires header more than maxTTL seconds in the future will be capped at the value of maxTTL, as if it were the value of an s-maxage Cache-Control directive. Headers sent to the client will not be modified. Setting a TTL of "0" means "always revalidate". The maximum allowed value is 31,622,400s (1 year), noting that infrequently accessed objects may be evicted from the cache before the defined TTL. |
| `negativeCaching` | boolean | Negative caching allows per-status code TTLs to be set, in order to apply fine-grained caching for common errors or redirects. This can reduce the load on your origin and improve end-user experience by reducing response latency. When the cache mode is set to CACHE_ALL_STATIC or USE_ORIGIN_HEADERS, negative caching applies to responses with the specified response code that lack any Cache-Control, Expires, or Pragma: no-cache directives. When the cache mode is set to FORCE_CACHE_ALL, negative caching applies to all responses with the specified response code, and override any caching headers. By default, Cloud CDN will apply the following default TTLs to these status codes: HTTP 300 (Multiple Choice), 301, 308 (Permanent Redirects): 10m HTTP 404 (Not Found), 410 (Gone), 451 (Unavailable For Legal Reasons): 120s HTTP 405 (Method Not Found), 501 (Not Implemented): 60s. These defaults can be overridden in negative_caching_policy. |
| `negativeCachingPolicy` | `array<BackendBucketCdnPolicyNegativeCachingPolicy>` | Sets a cache TTL for the specified HTTP status code. negative_caching must be enabled to configure negative_caching_policy. Omitting the policy and leaving negative_caching enabled will use Cloud CDN's default cache TTLs. Note that when specifying an explicit negative_caching_policy, you should take care to specify a cache TTL for all response codes that you wish to cache. Cloud CDN will not apply any default negative caching when a policy exists. |
| `requestCoalescing` | boolean | If true then Cloud CDN will combine multiple concurrent cache fill requests into a small number of requests to the origin. |
| `serveWhileStale` | integer (int32) | Serve existing content from the cache (if available) when revalidating content with the origin, or when an error is encountered when refreshing the cache. This setting defines the default "max-stale" duration for any cached responses that do not specify a max-stale directive. Stale responses that exceed the TTL configured here will not be served. The default limit (max-stale) is 86400s (1 day), which will allow stale content to be served up to this limit beyond the max-age (or s-maxage) of a cached response. The maximum allowed value is 604800 (1 week). Set this to zero (0) to disable serve-while-stale. |
| `signedUrlCacheMaxAgeSec` | string (int64) | Maximum number of seconds the response to a signed URL request will be considered fresh. After this time period, the response will be revalidated before being served. Defaults to 1hr (3600s). When serving responses to signed URL requests, Cloud CDN will internally behave as though all responses from this backend had a "Cache-Control: public, max-age=\[TTL\]" header, regardless of any existing Cache-Control header. The actual headers served in responses will not be altered. |
| `signedUrlKeyNames` | `array<string>` | \[Output Only\] Names of the keys for signing request URLs. |

### `BackendBucketCdnPolicyBypassCacheOnRequestHeader` fields

| Field | Type | Description |
|---|---|---|
| `headerName` | string | The header field name to match on when bypassing cache. Values are case-insensitive. |

### `BackendBucketCdnPolicyCacheKeyPolicy` fields

| Field | Type | Description |
|---|---|---|
| `includeHttpHeaders` | `array<string>` | Allows HTTP request headers (by name) to be used in the cache key. |
| `queryStringWhitelist` | `array<string>` | Names of query string parameters to include in cache keys. Default parameters are always included. '&' and '=' will be percent encoded and not treated as delimiters. |

### `BackendBucketCdnPolicyNegativeCachingPolicy` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The HTTP status code to define a TTL against. Only HTTP status codes 300, 301, 302, 307, 308, 404, 405, 410, 421, 451 and 501 can be specified as values, and you cannot specify a status code more than once. |
| `ttl` | integer (int32) | The TTL (in seconds) for which to cache responses with the corresponding status code. The maximum allowed value is 1800s (30 minutes), noting that infrequently accessed objects may be evicted from the cache before the defined TTL. |

### `BackendBucketList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<BackendBucket>` (definitions by version: [`BackendBucket` (v1, preview, beta)](#backendbucket), [`BackendBucket` (alpha)](#backendbucket-alpha)) | A list of BackendBucket resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `BackendBucketListUsable` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<BackendBucket>` (definitions by version: [`BackendBucket` (v1, preview, beta)](./compute-1.md#backendbucket), [`BackendBucket` (alpha)](./compute-1.md#backendbucket-alpha)) | A list of BackendBucket resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#usableBackendBucketList for lists of usable backend buckets. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `BackendBucketParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Tag keys/values directly bound to this resource. Tag keys and values have the same definition as resource manager tags. The field is allowed for INSERT only. The keys/values to set on the resource should be specified in either ID { : } or Namespaced format { : }. For example the following are valid inputs: \* {"tagKeys/333" : "tagValues/444", "tagKeys/123" : "tagValues/456"} \* {"123/environment" : "production", "345/abc" : "xyz"} Note: \* Invalid combinations of ID & namespaced format is not supported. For instance: {"123/environment" : "tagValues/444"} is invalid. |

### `BackendBucketUsedBy` fields

| Field | Type | Description |
|---|---|---|
| `reference` | string | Output only. \[Output Only\] Server-defined URL for UrlMaps referencing that BackendBucket. |

### `BackendBucketsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `backendBuckets` | `array<BackendBucket>` (definitions by version: [`BackendBucket` (v1, preview, beta)](./compute-1.md#backendbucket), [`BackendBucket` (alpha)](./compute-1.md#backendbucket-alpha)) | A list of BackendBuckets contained in this scope. |
| `warning` | object | Informational warning which replaces the list of backend services when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `BackendCustomMetric` fields

| Field | Type | Description |
|---|---|---|
| `dryRun` | boolean | If true, the metric data is collected and reported to Cloud Monitoring, but is not used for load balancing. |
| `maxUtilization` | number (float) | Optional parameter to define a target utilization for the Custom Metrics balancing mode. The valid range is \[0.0, 1.0\]. |
| `name` | string | Name of a custom utilization signal. The name must be 1-64 characters long and match the regular expression `[a-z]([-_.a-z0-9]*[a-z0-9])?` which means that the first character must be a lowercase letter, and all following characters must be a dash, period, underscore, lowercase letter, or digit, except the last character, which cannot be a dash, period, or underscore. For usage guidelines, see Custom Metrics balancing mode. This field can only be used for a global or regional backend service with the loadBalancingScheme set to EXTERNAL_MANAGED,INTERNAL_MANAGED INTERNAL_SELF_MANAGED. |

## Notes

- Generated from the Discovery document(s) v1, preview, beta, alpha of `compute` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/compute.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.v1.json, preview (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.preview.json, beta (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.beta.json, alpha (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Fields of an inline object (a field whose Discovery definition has its own `properties`) are listed as `parent.child` rows below the parent row; `[]` marks the elements of an array, for example `access[].role`.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Adapted from the Discovery document: the `AuditConfig` description embeds an "Example Policy with multiple AuditConfigs" in one line with the proto field names (`audit_configs`, `audit_log_configs`, `log_type`, `exempted_members`); this page shows it as a JSON block of a `Policy` with the REST JSON (camelCase) field names; the values are unchanged.
- Corrected from the Discovery document: the `AuditLogConfig` description gives the example `{ "audit_log_configs": [ { "log_type": "DATA_READ", "exempted_members": [ "user:jose@example.com" ] }, { "log_type": "DATA_WRITE" } ] }`, which is the `auditLogConfigs` array of the parent `AuditConfig` written with proto field names, not an `AuditLogConfig` value; the `AuditLogConfig` example above shows the two array elements as `AuditLogConfig` values with the REST JSON (camelCase) field names `logType` and `exemptedMembers` (a whole `AuditConfig` with the same values in REST JSON: `{ "service": "allServices", "auditLogConfigs": [ { "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }, { "logType": "DATA_WRITE" } ] }`).
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `AccessConfig.publicDnsName` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `AccessConfig.setPublicDns` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `AttachedDiskInitializeParams.interface` (alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "\[Deprecated\] Specifies the disk interface to use for attaching this disk, which is either SCSI or NVME."
- Deprecated: `AuthenticationPolicy` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `AuthorizationConfig` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Source: https://compute.googleapis.com/$discovery/rest?version=v1, https://compute.googleapis.com/$discovery/rest?version=preview, https://compute.googleapis.com/$discovery/rest?version=beta, https://compute.googleapis.com/$discovery/rest?version=alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
