---
source:
  - https://compute.googleapis.com/$discovery/rest?version=v1
  - https://compute.googleapis.com/$discovery/rest?version=preview
  - https://compute.googleapis.com/$discovery/rest?version=beta
  - https://compute.googleapis.com/$discovery/rest?version=alpha
---

# Compute Engine API message schemas (compute) (part 11/15)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/compute/`.

### `ReservationBlockBlockDetailedHealthInfo`

- Detailed health information for the reservation block.
- Version: preview

### `ReservationBlockBlockStatus`

- \[Output Only\] Status for the reservation block.
- Version: preview

### `ReservationBlockHealthInfo`

- Health information for the reservation block.
- Version: v1 (same fields in preview, beta, alpha)

### `ReservationBlockPhysicalTopology`

- Version: v1 (same fields in preview, beta, alpha)

### `ReservationBlockPhysicalTopologyInstance`

- The instances information for a given Block
- Version: v1 (same fields in preview, beta, alpha)

### `ReservationBlockPhysicalTopologyInstancePhysicalHostTopology`

- The PhysicalHostTopology of the instance within a Block resource.
- Version: v1 (same fields in beta, alpha)

### `ReservationBlockPhysicalTopologyInstancePhysicalHostTopology` (preview)

- The PhysicalHostTopology of the instance within a Block resource.
- Version: preview

### `ReservationBlocksGetResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `ReservationBlocksListResponse`

- A list of reservation blocks under a single reservation.
- Version: v1 (same fields in preview, beta, alpha)

### `ReservationConsumedInstance`

- ReservationConsumedInstance represents a consumed instance.
- Version: alpha

### `ReservationConsumedInstanceStatus`

- Status information for the instance's consumption of the reservation.
- Version: alpha

### `ReservationConsumedInstancesListResponse`

- Response message for listing reservation consumed instances.
- Version: alpha

### `ReservationList`

- Version: v1 (same fields in preview, beta, alpha)

### `ReservationParams`

- Additional reservation params.
- Version: v1 (same fields in preview, beta, alpha)

### `ReservationSlot`

- Represents a reservation slot resource.
- Version: v1 (same fields in preview, beta, alpha)

### `ReservationSlotPhysicalTopology`

- Version: v1 (same fields in preview, beta, alpha)

### `ReservationSlotStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `ReservationSlotsGetResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `ReservationSlotsGetVersionRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `ReservationSlotsListResponse`

- A list of reservation slots within a single reservation.
- Version: v1 (same fields in preview, beta, alpha)

### `ReservationSubBlock`

- Represents a reservation subBlock resource.
- Version: v1 (same fields in beta)

### `ReservationSubBlock` (alpha)

- Represents a reservation subBlock resource.
- Version: alpha

### `ReservationSubBlock` (preview)

- Represents a reservation subBlock resource.
- Version: preview

### `ReservationSubBlockHealthInfo`

- Health information for the reservation subBlock.
- Version: v1 (same fields in preview, beta, alpha)

### `ReservationSubBlockPhysicalTopology`

- Version: v1 (same fields in preview, beta, alpha)

### `ReservationSubBlockSubBlockDetailedHealthInfo`

- Detailed health information for the reservation subBlock.
- Version: preview

### `ReservationSubBlockSubBlockStatus`

- \[Output Only\] Status for the reservation subBlock.
- Version: preview

### `ReservationSubBlocksGetResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `ReservationSubBlocksGetVersionRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `ReservationSubBlocksListResponse`

- A list of reservation subBlocks under a single reservation.
- Version: v1 (same fields in preview, beta, alpha)

### `ReservationSubBlocksReportFaultyRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `ReservationSubBlocksReportFaultyRequestFaultReason`

- The reason for the fault experienced with the subBlock.
- Version: v1 (same fields in beta, alpha)

### `ReservationSubBlocksReportFaultyRequestFaultReason` (preview)

- The reason for the fault experienced with the subBlock.
- Version: preview

### `ReservationsBlocksPerformMaintenanceRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `ReservationsPerformMaintenanceRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `ReservationsResizeRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `ReservationsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `ResourceCommitment`

- Commitment for a particular hardware resource (a commitment is composed of one or more of these).
- Version: v1 (same fields in preview, beta, alpha)

### `ResourceGroupReference`

- Version: v1 (same fields in preview, beta, alpha)

### `ResourceMetadata`

- Standardized resource metadata common to all compute resources.
- Version: v1 (same fields in preview)

### `ResourcePoliciesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `ResourcePolicy`

- Represents a Resource Policy resource. You can use resource policies to schedule actions for some Compute Engine resources. For example, you can use them toschedule persistent disk snapshots.
- Version: v1 (same fields in preview, beta)

### `ResourcePolicy` (alpha)

- Represents a Resource Policy resource. You can use resource policies to schedule actions for some Compute Engine resources. For example, you can use them toschedule persistent disk snapshots.
- Version: alpha

### `ResourcePolicyAggregatedList`

- Contains a list of resourcePolicies.
- Version: v1 (same fields in preview, beta, alpha)

### `ResourcePolicyDailyCycle`

- Time window specified for daily operations.
- Version: v1 (same fields in preview, beta, alpha)

### `ResourcePolicyDiskConsistencyGroupPolicy`

- Resource policy for disk consistency groups.
- Version: v1 (same fields in preview, beta, alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ResourcePolicyGroupPlacementPolicy`

- A GroupPlacementPolicy specifies resource placement configuration. It specifies the failure bucket separation
- Version: v1 (same fields in preview)

### `ResourcePolicyGroupPlacementPolicy` (alpha)

- A GroupPlacementPolicy specifies resource placement configuration. It specifies the failure bucket separation
- Version: alpha

### `ResourcePolicyGroupPlacementPolicy` (beta)

- A GroupPlacementPolicy specifies resource placement configuration. It specifies the failure bucket separation
- Version: beta

### `ResourcePolicyHourlyCycle`

- Time window specified for hourly operations.
- Version: v1 (same fields in preview, beta, alpha)

### `ResourcePolicyInstanceSchedulePolicy`

- An InstanceSchedulePolicy specifies when and how frequent certain operations are performed on the instance.
- Version: v1 (same fields in preview, beta, alpha)

### `ResourcePolicyInstanceSchedulePolicySchedule`

- Schedule for an instance operation.
- Version: v1 (same fields in preview, beta, alpha)

### `ResourcePolicyList`

- Version: v1 (same fields in preview, beta, alpha)

### `ResourcePolicyResourceStatus`

- Contains output only fields. Use this sub-message for all output fields set on ResourcePolicy. The internal structure of this "status" field should mimic the structure of ResourcePolicy proto specification.
- Version: v1 (same fields in preview, beta, alpha)

### `ResourcePolicyResourceStatusInstanceSchedulePolicyStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `ResourcePolicySnapshotSchedulePolicy`

- A snapshot schedule policy specifies when and how frequently snapshots are to be created for the target disk. Also specifies how many and how long these scheduled snapshots should be retained.
- Version: v1 (same fields in preview, beta, alpha)

### `ResourcePolicySnapshotSchedulePolicyRetentionPolicy`

- Policy for retention of scheduled snapshots.
- Version: v1 (same fields in preview, beta)

### `ResourcePolicySnapshotSchedulePolicyRetentionPolicy` (alpha)

- Policy for retention of scheduled snapshots.
- Version: alpha

### `ResourcePolicySnapshotSchedulePolicySchedule`

- A schedule for disks where the schedueled operations are performed.
- Version: v1 (same fields in preview, beta, alpha)

### `ResourcePolicySnapshotSchedulePolicySnapshotProperties`

- Specified snapshot properties for scheduled snapshots created by this policy.
- Version: v1 (same fields in preview)

### `ResourcePolicySnapshotSchedulePolicySnapshotProperties` (beta)

- Specified snapshot properties for scheduled snapshots created by this policy.
- Version: beta (same fields in alpha)

### `ResourcePolicyVmMaintenancePolicy`

- Version: alpha

### `ResourcePolicyVmMaintenancePolicyConcurrencyControl`

- A concurrency control configuration. Defines a group config that, when attached to an instance, recognizes that instance as part of a group of instances where only up the concurrency_limit of instances in that group can undergo simultaneous maintenance. For more information: (internal link)
- Version: alpha

### `ResourcePolicyVmMaintenancePolicyMaintenanceWindow`

- A maintenance window for VMs. When set, we restrict our maintenance operations to this window.
- Version: alpha

### `ResourcePolicyWeeklyCycle`

- Time window specified for weekly operations.
- Version: v1 (same fields in preview, beta, alpha)

### `ResourcePolicyWeeklyCycleDayOfWeek`

- Version: v1 (same fields in preview, beta, alpha)

### `ResourcePolicyWorkloadPolicy`

- Represents the workload policy.
- Version: v1 (same fields in preview, beta, alpha)

### `ResourceStatus`

- Contains output only fields. Use this sub-message for actual values set on Instance attributes as compared to the value requested by the user (intent) in their instance CRUD calls.
- Version: v1 (same fields in preview, beta)

### `ResourceStatus` (alpha)

- Contains output only fields. Use this sub-message for actual values set on Instance attributes as compared to the value requested by the user (intent) in their instance CRUD calls.
- Version: alpha

### `ResourceStatusAcceleratorStatus`

- The status of an individual accelerator resource.
- Version: alpha

### `ResourceStatusAcceleratorStatusPassedScan`

- Version: alpha

### `ResourceStatusAcceleratorStatusRecommendedScan`

- Version: alpha

### `ResourceStatusEffectiveInstanceMetadata`

- Effective values of predefined metadata keys for an instance.
- Version: v1 (same fields in preview, beta, alpha)

### `ResourceStatusLastInstanceTerminationDetails`

- Version: alpha

### `ResourceStatusPhysicalHostTopology`

- Represents the physical host topology of the host on which the VM is running.
- Version: v1 (same fields in preview)

### `ResourceStatusPhysicalHostTopology` (beta)

- Represents the physical host topology of the host on which the VM is running.
- Version: beta (same fields in alpha)

### `ResourceStatusPhysicalHostTopologyAdditionalAttributes`

- Additional location information of the running instance.
- Version: v1 (same fields in preview)

### `ResourceStatusPhysicalHostTopologyAdditionalAttributes` (beta)

- Additional location information of the running instance.
- Version: beta (same fields in alpha)

### `ResourceStatusReservationConsumptionInfo`

- Reservation consumption information that the instance is consuming from.
- Version: v1 (same fields in preview, beta, alpha)

### `ResourceStatusScheduling`

- Version: v1 (same fields in preview)

### `ResourceStatusScheduling` (beta)

- Version: beta (same fields in alpha)

### `ResourceStatusServiceIntegrationStatus`

- Represents the status of integration between instance and another service. See (internal link) for more details.
- Version: alpha

### `ResourceStatusServiceIntegrationStatusBackupDRStatus`

- Message defining compute perspective of the result of integration with Backup and DR. FAILED status indicates that the operation specified did not complete correctly and should be retried with the same value.
- Version: alpha

### `ResourceStatusShutdownDetails`

- Specifies if the instance is in `PENDING_STOP` state or there is a programmed stop scheduled.
- Version: v1 (same fields in preview, beta, alpha)

### `RiskDetails`

- Detailed insights and metrics about a detected reliability risk.
- Version: v1 (same fields in preview, beta, alpha)

### `RiskDetailsGlobalDnsInsight`

- Detailed insights for a global DNS reliability risk.
- Version: v1 (same fields in preview, beta, alpha)

### `RiskRecommendation`

- Recommendation for mitigating a reliability risk, including a reference URL.
- Version: v1 (same fields in preview, beta, alpha)

### `Rollout`

- Rollout resource. A Rollout is a specific instance of a RolloutPlan. It represents a single execution of a strategy to roll out a specific resource. It also provides APIs to interact with the rollout.
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutPlan`

- RolloutPlan resource. A RolloutPlan is the customer-defined strategy to divide a large-scale change into smaller increments, referred to as "waves". Each wave targets a specific portion of the overall affected area and defines criteria that must be met before progressing to the subsequent wave.
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutPlanWave`

- A single wave in a rollout plan.
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutPlanWaveOrchestrationOptions`

- Options to control the pace of orchestration of a wave. These options are required only if the resource being rolled out follows the Orchestrated pattern.
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutPlanWaveOrchestrationOptionsDelay`

- Options to control the delay, if any, between batches of projects.
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutPlanWaveSelector`

- A selector which specifies what resource(s) are included in a given wave.
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutPlanWaveSelectorLocationSelector`

- Roll out to resources by location.
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutPlanWaveSelectorResourceHierarchySelector`

- Roll out to resources by Cloud Resource Manager resource hierarchy nodes such as projects, folders, orgs.
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutPlanWaveValidation`

- The validation to be performed before progressing to the next wave.
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutPlanWaveValidationTimeBasedValidationMetadata`

- Metadata required if type = "time".
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutPlansListResponse`

- Contains a list of RolloutPlan resources.
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutPolicy`

- A rollout policy configuration.
- Version: beta (same fields in alpha)

### `RolloutRolloutEntity`

- Specifications of the resource to roll out.
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutRolloutEntityOrchestratedEntity`

- This message is used if the resource type follows the Orchestrated integration model with ProgressiveRollout.
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutWaveDetails`

- Additional metadata about the status of each wave provided by the server.
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutWaveDetailsOrchestratedWaveDetails`

- Details of the wave for products using the Orchestrated integration model.
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutWaveDetailsOrchestratedWaveDetailsLocationStatus`

- Represents the status of a location in a wave.
- Version: v1 (same fields in preview, beta, alpha)

### `RolloutsListResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `Route`

- Represents a Route resource. A route defines a path from VM instances in the VPC network to a specific destination. This destination can be inside or outside the VPC network. For more information, read theRoutes overview.
- Version: v1 (same fields in preview, beta)

### `Route` (alpha)

- Represents a Route resource. A route defines a path from VM instances in the VPC network to a specific destination. This destination can be inside or outside the VPC network. For more information, read theRoutes overview.
- Version: alpha

### `RouteAsPath`

- Version: v1 (same fields in preview, beta, alpha)

### `RouteList`

- Contains a list of Route resources.
- Version: v1 (same fields in preview, beta, alpha)

### `RouteParams`

- Additional route parameters.
- Version: v1 (same fields in preview, beta, alpha)

### `RoutePolicy`

- Version: v1 (same fields in preview, beta, alpha)

### `RoutePolicyPolicyTerm`

- Version: v1 (same fields in preview, beta, alpha)

### `Router`

- Represents a Cloud Router resource. For more information about Cloud Router, read theCloud Router overview.
- Version: v1 (same fields in preview)

### `Router` (alpha)

- Represents a Cloud Router resource. For more information about Cloud Router, read theCloud Router overview.
- Version: alpha

### `Router` (beta)

- Represents a Cloud Router resource. For more information about Cloud Router, read theCloud Router overview.
- Version: beta

### `RouterAdvertisedIpRange`

- Description-tagged IP ranges for the router to advertise.
- Version: v1 (same fields in preview, beta, alpha)

### `RouterAggregatedList`

- Contains a list of routers.
- Version: v1 (same fields in preview, beta, alpha)

### `RouterBgp`

- Version: v1 (same fields in preview, beta)

### `RouterBgp` (alpha)

- Version: alpha

### `RouterBgpPeer`

- Version: v1 (same fields in preview)

### `RouterBgpPeer` (alpha)

- Version: alpha

### Shape of `ReservationBlockBlockDetailedHealthInfo`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "criticalSubBlockCount": "integer (int32)",
  "degradedSubBlockCount": "integer (int32)",
  "healthySubBlockCount": "integer (int32)",
  "unhealthySubBlockCount": "integer (int32)"
}
```

### Example `ReservationBlockBlockDetailedHealthInfo` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "criticalSubBlockCount": 0,
  "degradedSubBlockCount": 0,
  "healthySubBlockCount": 0,
  "unhealthySubBlockCount": 0
}
```

## Options / Props

### `ReservationBlockBlockDetailedHealthInfo` fields

| Field | Type | Description |
|---|---|---|
| `criticalSubBlockCount` | integer (int32) | Output only. The number of subBlocks that are critical. Critical subBlocks are completely unhealthy and cannot be used. |
| `degradedSubBlockCount` | integer (int32) | Output only. The number of subBlocks that are degraded. Degraded subBlocks are within SLO and can be used with some performance degradation. |
| `healthySubBlockCount` | integer (int32) | Output only. The number of subBlocks that are healthy. Healthy subBlocks are within SLO and can be used without performance degradation. |
| `unhealthySubBlockCount` | integer (int32) | Output only. The number of subBlocks that are unhealthy. Unhealthy subBlocks cannot be used in full. |

### `ReservationBlockBlockStatus` fields

| Field | Type | Description |
|---|---|---|
| `blockDetailedHealthInfo` | ReservationBlockBlockDetailedHealthInfo | Output only. Detailed health information for the reservation block. |

### `ReservationBlockHealthInfo` fields

| Field | Type | Description |
|---|---|---|
| `degradedSubBlockCount` | integer (int32) | The number of subBlocks that are degraded. |
| `healthStatus` | string enum | The health status of the reservation block. Values: `DEGRADED`, `HEALTHY`, `HEALTH_STATUS_UNSPECIFIED`. |
| `healthySubBlockCount` | integer (int32) | The number of subBlocks that are healthy. |

### `ReservationBlockPhysicalTopology` fields

| Field | Type | Description |
|---|---|---|
| `block` | string | The hash of the capacity block within the cluster. |
| `cluster` | string | The cluster name of the reservation block. |
| `instances` | `array<ReservationBlockPhysicalTopologyInstance>` | Output only. The detailed instances information for a given Block |

### `ReservationBlockPhysicalTopologyInstance` fields

| Field | Type | Description |
|---|---|---|
| `instanceId` | string (uint64) | The InstanceId of the instance |
| `physicalHostTopology` | ReservationBlockPhysicalTopologyInstancePhysicalHostTopology (definitions by version: [`ReservationBlockPhysicalTopologyInstancePhysicalHostTopology` (v1, beta, alpha)](#reservationblockphysicaltopologyinstancephysicalhosttopology), [`ReservationBlockPhysicalTopologyInstancePhysicalHostTopology` (preview)](#reservationblockphysicaltopologyinstancephysicalhosttopology-preview)) | Output only. The PhysicalHostTopology of instances within a Block resource. |
| `projectId` | string (uint64) | Project where the instance lives |

### `ReservationBlockPhysicalTopologyInstancePhysicalHostTopology` fields

| Field | Type | Description |
|---|---|---|
| `host` | string | Host hash for a given instance |
| `subBlock` | string | Sub block hash for a given instance |

### `ReservationBlockPhysicalTopologyInstancePhysicalHostTopology` (preview) fields

| Field | Type | Description |
|---|---|---|
| `host` | string | Host hash for a given instance |
| `machine` | string | Machine hash for a given instance. Only populated for families where machine-to-host ratio is not 1:1 such as TPU8i. |
| `subBlock` | string | Sub block hash for a given instance |

### `ReservationBlocksGetResponse` fields

| Field | Type | Description |
|---|---|---|
| `resource` | ReservationBlock (definitions by version: [`ReservationBlock` (v1, beta)](./compute-10.md#reservationblock), [`ReservationBlock` (preview)](./compute-10.md#reservationblock-preview), [`ReservationBlock` (alpha)](./compute-10.md#reservationblock-alpha)) | — |

### `ReservationBlocksListResponse` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Unique identifier for the resource; defined by the server. |
| `items` | `array<ReservationBlock>` (definitions by version: [`ReservationBlock` (v1, beta)](./compute-10.md#reservationblock), [`ReservationBlock` (preview)](./compute-10.md#reservationblock-preview), [`ReservationBlock` (alpha)](./compute-10.md#reservationblock-alpha)) | A list of reservation block resources. |
| `kind` | string | Type of the resource. Alwayscompute#reservationBlock for a list of reservation blocks. |
| `nextPageToken` | string | This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Server-defined URL for this resource. |
| `warning` | object | Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ReservationConsumedInstance` fields

| Field | Type | Description |
|---|---|---|
| `instance` | string | The full URI of the instance resource. |
| `service` | string | The service to which the instance belongs. Typically "COMPUTE". |
| `status` | ReservationConsumedInstanceStatus | Output only. \[Output Only\] The status of the consumed instance. |

### `ReservationConsumedInstanceStatus` fields

| Field | Type | Description |
|---|---|---|
| `linkageErrors` | object | A list of issues related to this instance's linkage to the reservation. |
| `linkageErrors.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `linkageErrors.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `linkageErrors.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `linkageErrors.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `linkageErrors.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `linkageErrors.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `linkageErrors.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `linkageErrors.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `linkageErrors.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |

### `ReservationConsumedInstancesListResponse` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Uniquely identifies the type of this resource. |
| `items` | `array<ReservationConsumedInstance>` | A list of ReservationConsumedInstance resources. |
| `kind` | string | Identifies the resource as a list of reservation consumed instances. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning which replaces the result in some cases. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ReservationList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `items` | `array<Reservation>` (definitions by version: [`Reservation` (v1, preview)](./compute-10.md#reservation), [`Reservation` (beta)](./compute-10.md#reservation-beta), [`Reservation` (alpha)](./compute-10.md#reservation-alpha)) | \[Output Only\] A list of Allocation resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource.Always compute#reservationsList for listsof reservations |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ReservationParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the reservation. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |

### `ReservationSlot` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] The creation timestamp, formatted asRFC3339 text. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for this resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] The type of resource. Alwayscompute#reservationSlot for reservation slots. |
| `name` | string | Output only. \[Output Only\] The name of the reservation slot. |
| `physicalTopology` | ReservationSlotPhysicalTopology | Output only. \[Output Only\] The physical topology of the reservation slot. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `selfLink` | string | Output only. \[Output Only\] A server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] A server-defined URL for this resource with the resource ID. |
| `shareSettings` | ShareSettings (definitions by version: [`ShareSettings` (v1, preview)](./compute-12.md#sharesettings), [`ShareSettings` (beta, alpha)](./compute-12.md#sharesettings-beta)) | Specify share settings to create a shared slot. Set to empty to inherit the share settings from a parent resource. |
| `state` | string enum | Output only. \[Output Only\] The state of the reservation slot. Values: `ACTIVE`, `CREATING`, `DELETING`, `STATE_UNSPECIFIED`, `UNAVAILABLE`. |
| `status` | ReservationSlotStatus | Output only. \[Output Only\] The status of the reservation slot. |
| `zone` | string | Output only. \[Output Only\] The zone in which the reservation slot resides. |

### `ReservationSlotPhysicalTopology` fields

| Field | Type | Description |
|---|---|---|
| `block` | string | The unique identifier of the capacity block within the cluster. |
| `cluster` | string | The cluster name of the reservation sub-block. |
| `host` | string | The unique identifier of the capacity host within the capacity sub-block. |
| `subBlock` | string | The unique identifier of the capacity sub-block within the capacity block. |

### `ReservationSlotStatus` fields

| Field | Type | Description |
|---|---|---|
| `physicalTopology` | ReservationSlotPhysicalTopology | Output only. \[Output Only\] The physical topology of the reservation sub-block. |
| `rdmaIpAddresses` | `array<string>` | Output only. The RDMA IP address of the physical host. |
| `runningInstances` | `array<string>` | Output only. The URIs of the instances currently running on this slot. |

### `ReservationSlotsGetResponse` fields

| Field | Type | Description |
|---|---|---|
| `resource` | ReservationSlot | — |

### `ReservationSlotsGetVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `sbomSelections` | `array<string enum>` | The SBOM selection to return. Duplicate values in the list will be ignored. Values: `SBOM_SELECTION_CURRENT`, `SBOM_SELECTION_TARGET`, `SBOM_SELECTION_UNSPECIFIED`. |

### `ReservationSlotsListResponse` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The unique identifier for the resource; defined by the server. |
| `items` | `array<ReservationSlot>` | A list of reservation slot resources. |
| `kind` | string | The type of resource. Alwayscompute#reservationSlot for a list of reservation slots. |
| `nextPageToken` | string | This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | The server-defined URL for this resource. |
| `warning` | object | An informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ReservationSubBlock` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopologiesInfo` | AcceleratorTopologiesInfo | Output only. \[Output Only\] Slice info for the reservation subBlock. |
| `count` | integer (int32) | Output only. \[Output Only\] The number of hosts that are allocated in this reservation subBlock. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `healthInfo` | ReservationSubBlockHealthInfo | Output only. \[Output Only\] Health information for the reservation subBlock. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `inUseCount` | integer (int32) | Output only. \[Output Only\] The number of instances that are currently in use on this reservation subBlock. |
| `inUseHostCount` | integer (int32) | Output only. Number of hosts currently in use. If there is one or more Instances running on the host, it is considered in use. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#reservationSubBlock for reservation subBlocks. |
| `name` | string | Output only. \[Output Only\] The name of this reservation subBlock generated by Google Compute Engine. The name must be 1-63 characters long, and comply with RFC1035 @pattern \[a-z\](?:\[-a-z0-9\]{0,61}\[a-z0-9\])? |
| `physicalTopology` | ReservationSubBlockPhysicalTopology | Output only. \[Output Only\] The physical topology of the reservation subBlock. |
| `reservationSubBlockMaintenance` | GroupMaintenanceInfo | Output only. Maintenance information for this reservation subBlock. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `status` | string enum | Output only. \[Output Only\] Status of the reservation subBlock. Values: `CREATING`, `DELETING`, `INVALID`, `READY`. |
| `zone` | string | Output only. \[Output Only\] Zone in which the reservation subBlock resides. |

### `ReservationSubBlock` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopologiesInfo` | AcceleratorTopologiesInfo | Output only. \[Output Only\] Slice info for the reservation subBlock. |
| `count` | integer (int32) | Output only. \[Output Only\] The number of hosts that are allocated in this reservation subBlock. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `healthInfo` | ReservationSubBlockHealthInfo | Output only. \[Output Only\] Health information for the reservation subBlock. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `inUseCount` | integer (int32) | Output only. \[Output Only\] The number of instances that are currently in use on this reservation subBlock. |
| `inUseHostCount` | integer (int32) | Output only. Number of hosts currently in use. If there is one or more Instances running on the host, it is considered in use. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#reservationSubBlock for reservation subBlocks. |
| `name` | string | Output only. \[Output Only\] The name of this reservation subBlock generated by Google Compute Engine. The name must be 1-63 characters long, and comply with RFC1035 @pattern \[a-z\](?:\[-a-z0-9\]{0,61}\[a-z0-9\])? |
| `physicalTopology` | ReservationSubBlockPhysicalTopology | Output only. \[Output Only\] The physical topology of the reservation subBlock. |
| `reservationSubBlockMaintenance` | GroupMaintenanceInfo | Output only. Maintenance information for this reservation subBlock. |
| `retentionPriority` | integer (int32) | Customer specified retention priority for power shedding events. Used to determine priority of the subBlock relative to others during a power shedding event. Higher priorities are retained over lower ones. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `status` | string enum | Output only. \[Output Only\] Status of the reservation subBlock. Values: `CREATING`, `DELETING`, `INVALID`, `READY`, `UPDATING`. |
| `zone` | string | Output only. \[Output Only\] Zone in which the reservation subBlock resides. |

### `ReservationSubBlock` (preview) fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopologiesInfo` | AcceleratorTopologiesInfo | Output only. \[Output Only\] Slice info for the reservation subBlock. |
| `count` | integer (int32) | Output only. \[Output Only\] The number of hosts that are allocated in this reservation subBlock. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `healthInfo` | ReservationSubBlockHealthInfo | Output only. \[Output Only\] Health information for the reservation subBlock. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `inUseCount` | integer (int32) | Output only. \[Output Only\] The number of instances that are currently in use on this reservation subBlock. |
| `inUseHostCount` | integer (int32) | Output only. Number of hosts currently in use. If there is one or more Instances running on the host, it is considered in use. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#reservationSubBlock for reservation subBlocks. |
| `machineCount` | integer (int32) | Output only. \[Output Only\] The number of machines in the reservation subBlock. Only populated for families where machine to host ratio is not 1:1 such as TPU8i. |
| `name` | string | Output only. \[Output Only\] The name of this reservation subBlock generated by Google Compute Engine. The name must be 1-63 characters long, and comply with RFC1035 @pattern \[a-z\](?:\[-a-z0-9\]{0,61}\[a-z0-9\])? |
| `physicalTopology` | ReservationSubBlockPhysicalTopology | Output only. \[Output Only\] The physical topology of the reservation subBlock. |
| `reservationSubBlockMaintenance` | GroupMaintenanceInfo | Output only. Maintenance information for this reservation subBlock. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `status` | string enum | Output only. \[Output Only\] Status of the reservation subBlock. Values: `CREATING`, `DELETING`, `INVALID`, `READY`. |
| `subBlockStatus` | ReservationSubBlockSubBlockStatus | Output only. \[Output Only\] Resource status for the reservation subBlock. |
| `zone` | string | Output only. \[Output Only\] Zone in which the reservation subBlock resides. |

### `ReservationSubBlockHealthInfo` fields

| Field | Type | Description |
|---|---|---|
| `degradedHostCount` | integer (int32) | The number of degraded hosts in the reservation subBlock. |
| `degradedInfraCount` | integer (int32) | The number of degraded infrastructure (e.g NV link domain) in the reservation subblock. |
| `healthStatus` | string enum | The health status of the reservation subBlock. Values: `DEGRADED`, `HEALTHY`, `HEALTH_STATUS_UNSPECIFIED`. |
| `healthyHostCount` | integer (int32) | The number of healthy hosts in the reservation subBlock. |
| `healthyInfraCount` | integer (int32) | The number of healthy infrastructure (e.g NV link domain) in the reservation subblock. |

### `ReservationSubBlockPhysicalTopology` fields

| Field | Type | Description |
|---|---|---|
| `block` | string | The hash of the capacity block within the cluster. |
| `cluster` | string | The cluster name of the reservation subBlock. |
| `subBlock` | string | The hash of the capacity sub-block within the capacity block. |

### `ReservationSubBlockSubBlockDetailedHealthInfo` fields

| Field | Type | Description |
|---|---|---|
| `detailedHealthStatus` | string enum | Output only. The detailed health status of the reservation subBlock. Values: `DETAILED_HEALTH_STATUS_CRITICAL`, `DETAILED_HEALTH_STATUS_DEGRADED`, `DETAILED_HEALTH_STATUS_HEALTHY`, `DETAILED_HEALTH_STATUS_UNHEALTHY`, `DETAILED_HEALTH_STATUS_UNSPECIFIED`. |
| `healthyHostCount` | integer (int32) | Output only. The number of healthy hosts in the reservation subBlock. |
| `unhealthyHostCount` | integer (int32) | Output only. The number of unhealthy hosts in the reservation subBlock. Unhealthy hosts cannot be used in full. |

### `ReservationSubBlockSubBlockStatus` fields

| Field | Type | Description |
|---|---|---|
| `subBlockDetailedHealthInfo` | ReservationSubBlockSubBlockDetailedHealthInfo | Output only. Detailed health information for the reservation subBlock. |

### `ReservationSubBlocksGetResponse` fields

| Field | Type | Description |
|---|---|---|
| `resource` | ReservationSubBlock (definitions by version: [`ReservationSubBlock` (v1, beta)](#reservationsubblock), [`ReservationSubBlock` (preview)](#reservationsubblock-preview), [`ReservationSubBlock` (alpha)](#reservationsubblock-alpha)) | — |

### `ReservationSubBlocksGetVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `sbomSelections` | `array<string enum>` | The SBOM selection to return. Values: `SBOM_SELECTION_CURRENT`, `SBOM_SELECTION_TARGET`, `SBOM_SELECTION_UNSPECIFIED`. |

### `ReservationSubBlocksListResponse` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Unique identifier for the resource; defined by the server. |
| `items` | `array<ReservationSubBlock>` (definitions by version: [`ReservationSubBlock` (v1, beta)](#reservationsubblock), [`ReservationSubBlock` (preview)](#reservationsubblock-preview), [`ReservationSubBlock` (alpha)](#reservationsubblock-alpha)) | A list of reservation subBlock resources. |
| `kind` | string | Type of the resource. Alwayscompute#reservationSubBlock for a list of reservation subBlocks. |
| `nextPageToken` | string | This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Server-defined URL for this resource. |
| `warning` | object | Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ReservationSubBlocksReportFaultyRequest` fields

| Field | Type | Description |
|---|---|---|
| `disruptionSchedule` | string enum | The disruption schedule for the subBlock. Values: `DISRUPTION_SCHEDULE_UNSPECIFIED`, `IMMEDIATE`. |
| `failureComponent` | string enum | The component that experienced the fault. Values: `FAILURE_COMPONENT_UNSPECIFIED`, `MULTIPLE_FAULTY_HOSTS`, `NVLINK_SWITCH`. |
| `faultReasons` | `array<ReservationSubBlocksReportFaultyRequestFaultReason>` (definitions by version: [`ReservationSubBlocksReportFaultyRequestFaultReason` (v1, beta, alpha)](#reservationsubblocksreportfaultyrequestfaultreason), [`ReservationSubBlocksReportFaultyRequestFaultReason` (preview)](#reservationsubblocksreportfaultyrequestfaultreason-preview)) | The reasons for the fault experienced with the subBlock. |

### `ReservationSubBlocksReportFaultyRequestFaultReason` fields

| Field | Type | Description |
|---|---|---|
| `behavior` | string enum | The behavior of the fault experienced with the subBlock. Values: `FAULT_BEHAVIOR_UNSPECIFIED`, `GPU_ERROR`, `NVSWITCH_FAULT_CONTROLLER_ERROR`, `NVSWITCH_FAULT_DEGRADED_BANDWIDTH`, `NVSWITCH_FAULT_SWITCH_ERROR`, `PERFORMANCE`, `SILENT_DATA_CORRUPTION`, `SWITCH_FAILURE`. |
| `description` | string | The description of the fault experienced with the subBlock. |

### `ReservationSubBlocksReportFaultyRequestFaultReason` (preview) fields

| Field | Type | Description |
|---|---|---|
| `behavior` | string enum | The behavior of the fault experienced with the subBlock. Values: `FAULT_BEHAVIOR_UNSPECIFIED`, `GPU_ERROR`, `NVSWITCH_FAULT_CONTROLLER_ERROR`, `NVSWITCH_FAULT_DEGRADED_BANDWIDTH`, `NVSWITCH_FAULT_SWITCH_ERROR`, `PERFORMANCE`, `SILENT_DATA_CORRUPTION`, `SWITCH_FAILURE`. |
| `componentId` | string | The identifier of the specific faulty sub-component (e.g., NVSwitch ID). Optional. If not specified, all switches in the sub-block are targeted for triage. |
| `description` | string | The description of the fault experienced with the subBlock. |

### `ReservationsBlocksPerformMaintenanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `maintenanceScope` | string enum | Specifies if all, running or unused hosts are in scope for this request. Values: `ALL`, `MAINTENANCE_SCOPE_UNSPECIFIED`, `RUNNING_VMS`, `UNUSED_CAPACITY`. |

### `ReservationsPerformMaintenanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `maintenanceScope` | string enum | Specifies if all, running or unused hosts are in scope for this request. Values: `ALL`, `MAINTENANCE_SCOPE_UNSPECIFIED`, `RUNNING_VMS`, `UNUSED_CAPACITY`. |

### `ReservationsResizeRequest` fields

| Field | Type | Description |
|---|---|---|
| `specificSkuCount` | string (int64) | Number of allocated resources can be resized with minimum = 1 and maximum = 1000. |

### `ReservationsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `reservations` | `array<Reservation>` (definitions by version: [`Reservation` (v1, preview)](./compute-10.md#reservation), [`Reservation` (beta)](./compute-10.md#reservation-beta), [`Reservation` (alpha)](./compute-10.md#reservation-alpha)) | A list of reservations contained in this scope. |
| `warning` | object | Informational warning which replaces the list of reservations when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ResourceCommitment` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorType` | string | Name of the accelerator type or GPU resource. Specify this field only when the type of hardware resource is ACCELERATOR. |
| `amount` | string (int64) | The quantity of the hardware resource that you want to commit to purchasing (in a type-dependent unit). - For vCPUs, you must specify an integer value. - For memory, you specify the amount of MB that you want. The value you specify must be a multiple of 256 MB, with up to 6.5 GB of memory per every vCPU. - For GPUs, you must specify an integer value. - For Local SSD disks, you must specify the amount in GB. The size of a single Local SSD disk is 375 GB. |
| `type` | string enum | The type of hardware resource that you want to specify. You can specify any of the following values: - VCPU - MEMORY - LOCAL_SSD - ACCELERATOR Specify as a separate entry in the list for each individual resource type. Values: `ACCELERATOR`, `LOCAL_SSD`, `MEMORY`, `UNSPECIFIED`, `VCPU`. |

### `ResourceGroupReference` fields

| Field | Type | Description |
|---|---|---|
| `group` | string | A URI referencing one of the instance groups or network endpoint groups listed in the backend service. |

### `ResourceMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | The version of the API interface that this resource was retrieved through. For example, `"2025-01-01"` or `"2025-01-01-preview"`. |
| `resourceType` | string | The canonical resource type name in the format of a resource type as defined by AIP-123 (https://google.aip.dev/123). For example, `"compute.googleapis.com/Instance"`. |

### `ResourcePoliciesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `resourcePolicies` | `array<ResourcePolicy>` (definitions by version: [`ResourcePolicy` (v1, preview, beta)](#resourcepolicy), [`ResourcePolicy` (alpha)](#resourcepolicy-alpha)) | A list of resourcePolicies contained in this scope. |
| `warning` | object | Informational warning which replaces the list of resourcePolicies when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ResourcePolicy` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | — |
| `diskConsistencyGroupPolicy` | ResourcePolicyDiskConsistencyGroupPolicy | Resource policy for disk consistency groups. |
| `groupPlacementPolicy` | ResourcePolicyGroupPlacementPolicy (definitions by version: [`ResourcePolicyGroupPlacementPolicy` (v1, preview)](#resourcepolicygroupplacementpolicy), [`ResourcePolicyGroupPlacementPolicy` (beta)](#resourcepolicygroupplacementpolicy-beta)) | Resource policy for instances for placement configuration. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `instanceSchedulePolicy` | ResourcePolicyInstanceSchedulePolicy | Resource policy for scheduling instance operations. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#resource_policies for resource policies. |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `region` | string | Output only. |
| `resourceStatus` | ResourcePolicyResourceStatus | Output only. \[Output Only\] The system status of the resource policy. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `snapshotSchedulePolicy` | ResourcePolicySnapshotSchedulePolicy | Resource policy for persistent disks for creating snapshots. |
| `status` | string enum | Output only. \[Output Only\] The status of resource policy creation. Values: `CREATING`, `DELETING`, `EXPIRED`, `INVALID`, `READY`. |
| `workloadPolicy` | ResourcePolicyWorkloadPolicy | Resource policy for defining instance placement for MIGs. |

### `ResourcePolicy` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | — |
| `diskConsistencyGroupPolicy` | ResourcePolicyDiskConsistencyGroupPolicy | Resource policy for disk consistency groups. |
| `groupPlacementPolicy` | ResourcePolicyGroupPlacementPolicy (definition for this version: [`ResourcePolicyGroupPlacementPolicy` (alpha)](#resourcepolicygroupplacementpolicy-alpha)) | Resource policy for instances for placement configuration. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `instanceSchedulePolicy` | ResourcePolicyInstanceSchedulePolicy | Resource policy for scheduling instance operations. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#resource_policies for resource policies. |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `region` | string | Output only. |
| `resourceStatus` | ResourcePolicyResourceStatus | Output only. \[Output Only\] The system status of the resource policy. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `snapshotSchedulePolicy` | ResourcePolicySnapshotSchedulePolicy | Resource policy for persistent disks for creating snapshots. |
| `status` | string enum | Output only. \[Output Only\] The status of resource policy creation. Values: `CREATING`, `DELETING`, `EXPIRED`, `INVALID`, `READY`. |
| `vmMaintenancePolicy` | ResourcePolicyVmMaintenancePolicy | Resource policy applicable to VMs for infrastructure maintenance. |
| `workloadPolicy` | ResourcePolicyWorkloadPolicy | Resource policy for defining instance placement for MIGs. |

### `ResourcePolicyAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, ResourcePoliciesScopedList>` | A list of ResourcePolicy resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ResourcePolicyDailyCycle` fields

| Field | Type | Description |
|---|---|---|
| `daysInCycle` | integer (int32) | Defines a schedule with units measured in days. The value determines how many days pass between the start of each cycle. |
| `duration` | string | Output only. \[Output only\] A predetermined duration for the window, automatically chosen to be the smallest possible in the given scenario. |
| `startTime` | string | Start time of the window. This must be in UTC format that resolves to one of 00:00, 04:00, 08:00,12:00, 16:00, or 20:00. For example, both 13:00-5 and 08:00 are valid. |

### `ResourcePolicyGroupPlacementPolicy` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopologyMode` | string enum | Specifies the connection mode for the accelerator topology. If not specified, the default is AUTO_CONNECT. Values: `AUTO_CONNECT`, `PROVISION_ONLY`. |
| `availabilityDomainCount` | integer (int32) | The number of availability domains to spread instances across. If two instances are in different availability domain, they are not in the same low latency network. |
| `collocation` | string enum | Specifies network collocation Values: `COLLOCATED`, `UNSPECIFIED_COLLOCATION`. |
| `gpuTopology` | string | Specifies the shape of the GPU slice, in slice based GPU families eg. A4X. |
| `vmCount` | integer (int32) | Number of VMs in this placement group. Google does not recommend that you use this field unless you use a compact policy and you want your policy to work only if it contains this exact number of VMs. |

### `ResourcePolicyGroupPlacementPolicy` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopologyMode` | string enum | Specifies the connection mode for the accelerator topology. If not specified, the default is AUTO_CONNECT. Values: `AUTO_CONNECT`, `PROVISION_ONLY`. |
| `availabilityDomainCount` | integer (int32) | The number of availability domains to spread instances across. If two instances are in different availability domain, they are not in the same low latency network. |
| `collocation` | string enum | Specifies network collocation Values: `CLUSTERED`, `COLLOCATED`, `MAX_SPREAD`, `UNSPECIFIED_COLLOCATION`. |
| `gpuTopology` | string | Specifies the shape of the GPU slice, in slice based GPU families eg. A4X. |
| `maxDistance` | integer (int32) | Specifies the number of max logical switches. |
| `scope` | string enum | Scope specifies the availability domain to which the VMs should be spread. Values: `HOST`, `UNSPECIFIED_SCOPE`. |
| `sliceCount` | integer (int32) | Specifies the number of slices in a multislice workload. |
| `tpuTopology` | string | Specifies the shape of the TPU slice |
| `vmCount` | integer (int32) | Number of VMs in this placement group. Google does not recommend that you use this field unless you use a compact policy and you want your policy to work only if it contains this exact number of VMs. |

### `ResourcePolicyGroupPlacementPolicy` (beta) fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopologyMode` | string enum | Specifies the connection mode for the accelerator topology. If not specified, the default is AUTO_CONNECT. Values: `AUTO_CONNECT`, `PROVISION_ONLY`. |
| `availabilityDomainCount` | integer (int32) | The number of availability domains to spread instances across. If two instances are in different availability domain, they are not in the same low latency network. |
| `collocation` | string enum | Specifies network collocation Values: `COLLOCATED`, `UNSPECIFIED_COLLOCATION`. |
| `gpuTopology` | string | Specifies the shape of the GPU slice, in slice based GPU families eg. A4X. |
| `maxDistance` | integer (int32) | Specifies the number of max logical switches. |
| `sliceCount` | integer (int32) | Specifies the number of slices in a multislice workload. |
| `tpuTopology` | string | Specifies the shape of the TPU slice |
| `vmCount` | integer (int32) | Number of VMs in this placement group. Google does not recommend that you use this field unless you use a compact policy and you want your policy to work only if it contains this exact number of VMs. |

### `ResourcePolicyHourlyCycle` fields

| Field | Type | Description |
|---|---|---|
| `duration` | string | Output only. \[Output only\] Duration of the time window, automatically chosen to be smallest possible in the given scenario. |
| `hoursInCycle` | integer (int32) | Defines a schedule with units measured in hours. The value determines how many hours pass between the start of each cycle. |
| `startTime` | string | Time within the window to start the operations. It must be in format "HH:MM", where HH : \[00-23\] and MM : \[00-00\] GMT. |

### `ResourcePolicyInstanceSchedulePolicy` fields

| Field | Type | Description |
|---|---|---|
| `expirationTime` | string | The expiration time of the schedule. The timestamp is an RFC3339 string. |
| `startTime` | string | The start time of the schedule. The timestamp is an RFC3339 string. |
| `timeZone` | string | Specifies the time zone to be used in interpreting Schedule.schedule. The value of this field must be a time zone name from the tz database: https://wikipedia.org/wiki/Tz_database. |
| `vmStartSchedule` | ResourcePolicyInstanceSchedulePolicySchedule | Specifies the schedule for starting instances. |
| `vmStopSchedule` | ResourcePolicyInstanceSchedulePolicySchedule | Specifies the schedule for stopping instances. |

### `ResourcePolicyInstanceSchedulePolicySchedule` fields

| Field | Type | Description |
|---|---|---|
| `schedule` | string | Specifies the frequency for the operation, using the unix-cron format. |

### `ResourcePolicyList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `items` | `array<ResourcePolicy>` (definitions by version: [`ResourcePolicy` (v1, preview, beta)](#resourcepolicy), [`ResourcePolicy` (alpha)](#resourcepolicy-alpha)) | \[Output Only\] A list of ResourcePolicy resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource.Alwayscompute#resourcePoliciesList for listsof resourcePolicies |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ResourcePolicyResourceStatus` fields

| Field | Type | Description |
|---|---|---|
| `instanceSchedulePolicy` | ResourcePolicyResourceStatusInstanceSchedulePolicyStatus | Output only. \[Output Only\] Specifies a set of output values reffering to the instance_schedule_policy system status. This field should have the same name as corresponding policy field. |

### `ResourcePolicyResourceStatusInstanceSchedulePolicyStatus` fields

| Field | Type | Description |
|---|---|---|
| `lastRunStartTime` | string | Output only. \[Output Only\] The last time the schedule successfully ran. The timestamp is an RFC3339 string. |
| `nextRunStartTime` | string | Output only. \[Output Only\] The next time the schedule is planned to run. The actual time might be slightly different. The timestamp is an RFC3339 string. |

### `ResourcePolicySnapshotSchedulePolicy` fields

| Field | Type | Description |
|---|---|---|
| `retentionPolicy` | ResourcePolicySnapshotSchedulePolicyRetentionPolicy (definitions by version: [`ResourcePolicySnapshotSchedulePolicyRetentionPolicy` (v1, preview, beta)](#resourcepolicysnapshotschedulepolicyretentionpolicy), [`ResourcePolicySnapshotSchedulePolicyRetentionPolicy` (alpha)](#resourcepolicysnapshotschedulepolicyretentionpolicy-alpha)) | Retention policy applied to snapshots created by this resource policy. |
| `schedule` | ResourcePolicySnapshotSchedulePolicySchedule | A Vm Maintenance Policy specifies what kind of infrastructure maintenance we are allowed to perform on this VM and when. Schedule that is applied to disks covered by this policy. |
| `snapshotProperties` | ResourcePolicySnapshotSchedulePolicySnapshotProperties (definitions by version: [`ResourcePolicySnapshotSchedulePolicySnapshotProperties` (v1, preview)](#resourcepolicysnapshotschedulepolicysnapshotproperties), [`ResourcePolicySnapshotSchedulePolicySnapshotProperties` (beta, alpha)](#resourcepolicysnapshotschedulepolicysnapshotproperties-beta)) | Properties with which snapshots are created such as labels, encryption keys. |

### `ResourcePolicySnapshotSchedulePolicyRetentionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `maxRetentionDays` | integer (int32) | Maximum age of the snapshot that is allowed to be kept. |
| `onSourceDiskDelete` | string enum | Specifies the behavior to apply to scheduled snapshots when the source disk is deleted. Values: `APPLY_RETENTION_POLICY`, `KEEP_AUTO_SNAPSHOTS`, `UNSPECIFIED_ON_SOURCE_DISK_DELETE`. |

### `ResourcePolicySnapshotSchedulePolicyRetentionPolicy` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `maxRetentionDays` | integer (int32) | Maximum age of the snapshot that is allowed to be kept. |
| `onPolicySwitch` | string enum | — Deprecated (`deprecated: true` in the Discovery document; see Notes). Values: `DO_NOT_RETROACTIVELY_APPLY`, `RETROACTIVELY_APPLY`, `UNSPECIFIED_ON_POLICY_SWITCH`. |
| `onSourceDiskDelete` | string enum | Specifies the behavior to apply to scheduled snapshots when the source disk is deleted. Values: `APPLY_RETENTION_POLICY`, `KEEP_AUTO_SNAPSHOTS`, `UNSPECIFIED_ON_SOURCE_DISK_DELETE`. |

### `ResourcePolicySnapshotSchedulePolicySchedule` fields

| Field | Type | Description |
|---|---|---|
| `dailySchedule` | ResourcePolicyDailyCycle | — |
| `hourlySchedule` | ResourcePolicyHourlyCycle | — |
| `weeklySchedule` | ResourcePolicyWeeklyCycle | — |

### `ResourcePolicySnapshotSchedulePolicySnapshotProperties` fields

| Field | Type | Description |
|---|---|---|
| `chainName` | string | Chain name that the snapshot is created in. |
| `guestFlush` | boolean | Indication to perform a 'guest aware' snapshot. |
| `labels` | `map<string, string>` | Labels to apply to scheduled snapshots. These can be later modified by the setLabels method. Label values may be empty. |
| `storageLocations` | `array<string>` | Cloud Storage bucket storage location of the auto snapshot (regional or multi-regional). |

### `ResourcePolicySnapshotSchedulePolicySnapshotProperties` (beta) fields

| Field | Type | Description |
|---|---|---|
| `chainName` | string | Chain name that the snapshot is created in. |
| `guestFlush` | boolean | Indication to perform a 'guest aware' snapshot. |
| `labels` | `map<string, string>` | Labels to apply to scheduled snapshots. These can be later modified by the setLabels method. Label values may be empty. |
| `region` | string | Region where the snapshot is scoped to. |
| `storageLocations` | `array<string>` | Cloud Storage bucket storage location of the auto snapshot (regional or multi-regional). |

### `ResourcePolicyVmMaintenancePolicy` fields

| Field | Type | Description |
|---|---|---|
| `concurrencyControlGroup` | ResourcePolicyVmMaintenancePolicyConcurrencyControl | — |
| `maintenanceWindow` | ResourcePolicyVmMaintenancePolicyMaintenanceWindow | Maintenance windows that are applied to VMs covered by this policy. |

### `ResourcePolicyVmMaintenancePolicyConcurrencyControl` fields

| Field | Type | Description |
|---|---|---|
| `concurrencyLimit` | integer (int32) | — |

### `ResourcePolicyVmMaintenancePolicyMaintenanceWindow` fields

| Field | Type | Description |
|---|---|---|
| `dailyMaintenanceWindow` | ResourcePolicyDailyCycle | — |

### `ResourcePolicyWeeklyCycle` fields

| Field | Type | Description |
|---|---|---|
| `dayOfWeeks` | `array<ResourcePolicyWeeklyCycleDayOfWeek>` | Up to 7 intervals/windows, one for each day of the week. |

### `ResourcePolicyWeeklyCycleDayOfWeek` fields

| Field | Type | Description |
|---|---|---|
| `day` | string enum | Defines a schedule that runs on specific days of the week. Specify one or more days. The following options are available: MONDAY, TUESDAY, WEDNESDAY, THURSDAY, FRIDAY, SATURDAY, SUNDAY. Values: `FRIDAY`, `INVALID`, `MONDAY`, `SATURDAY`, `SUNDAY`, `THURSDAY`, `TUESDAY`, `WEDNESDAY`. |
| `duration` | string | Output only. \[Output only\] Duration of the time window, automatically chosen to be smallest possible in the given scenario. |
| `startTime` | string | Time within the window to start the operations. It must be in format "HH:MM", where HH : \[00-23\] and MM : \[00-00\] GMT. |

### `ResourcePolicyWorkloadPolicy` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopology` | string | Specifies the topology required to create a partition for VMs that have interconnected GPUs. |
| `acceleratorTopologyMode` | string enum | Specifies the connection mode for the accelerator topology. If not specified, the default is AUTO_CONNECT. Values: `AUTO_CONNECT`, `PROVISION_ONLY`. |
| `maxTopologyDistance` | string enum | Specifies the maximum distance between instances. Values: `BLOCK`, `CLUSTER`, `SUBBLOCK`. |
| `type` | string enum | Specifies the intent of the instance placement in the MIG. Values: `HIGH_AVAILABILITY`, `HIGH_THROUGHPUT`. |

### `ResourceStatus` fields

| Field | Type | Description |
|---|---|---|
| `effectiveInstanceMetadata` | ResourceStatusEffectiveInstanceMetadata | Output only. \[Output Only\] Effective metadata is a field that consolidates project, zonal instance settings, and instance-level predefined metadata keys to provide the overridden value for those metadata keys at the instance level. |
| `physicalHost` | string | Output only. \[Output Only\] The precise location of your instance within the zone's data center, including the block, sub-block, and host. The field is formatted as follows: blockId/subBlockId/hostId. |
| `physicalHostTopology` | ResourceStatusPhysicalHostTopology (definitions by version: [`ResourceStatusPhysicalHostTopology` (v1, preview)](#resourcestatusphysicalhosttopology), [`ResourceStatusPhysicalHostTopology` (beta, alpha)](#resourcestatusphysicalhosttopology-beta)) | Output only. \[Output Only\] A series of fields containing the global name of the Compute Engine cluster, as well as the ID of the block, sub-block, and host on which the running instance is located. |
| `reservationConsumptionInfo` | ResourceStatusReservationConsumptionInfo | Output only. \[Output Only\] Reservation information that the instance is consuming from. |
| `scheduling` | ResourceStatusScheduling (definitions by version: [`ResourceStatusScheduling` (v1, preview)](#resourcestatusscheduling), [`ResourceStatusScheduling` (beta, alpha)](#resourcestatusscheduling-beta)) | — |
| `shutdownDetails` | ResourceStatusShutdownDetails | Output only. \[Output Only\] Details about the instance stopping state. |
| `upcomingMaintenance` | UpcomingMaintenance (definitions by version: [`UpcomingMaintenance` (v1, preview)](./compute-14.md#upcomingmaintenance), [`UpcomingMaintenance` (beta)](./compute-14.md#upcomingmaintenance-beta)) | Output only. |

### `ResourceStatus` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `acceleratorStatus` | `array<ResourceStatusAcceleratorStatus>` | Output only. \[Output Only\] Accelerators status show results of GPU scans. These scans are specialized diagnostic tests designed to uncover latent manufacturing defects or other issues that could potentially lead to data corruption or impede the customer's ability to efficiently execute GPU workloads. |
| `consumedReservation` | string | Output only. \[Output Only\] The full resource name of the reservation that this instance is consuming from. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `consumedReservationBlock` | string | Output only. \[Output Only\] The full resource name of the reservation block that this instance is consuming from. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `effectiveInstanceMetadata` | ResourceStatusEffectiveInstanceMetadata | Output only. \[Output Only\] Effective metadata is a field that consolidates project, zonal instance settings, and instance-level predefined metadata keys to provide the overridden value for those metadata keys at the instance level. |
| `lastInstanceTerminationDetails` | ResourceStatusLastInstanceTerminationDetails | Output only. \[Output Only\] Contains last termination details why the instance was terminated. |
| `physicalHost` | string | Output only. \[Output Only\] The precise location of your instance within the zone's data center, including the block, sub-block, and host. The field is formatted as follows: blockId/subBlockId/hostId. |
| `physicalHostTopology` | ResourceStatusPhysicalHostTopology (definition for this version: [`ResourceStatusPhysicalHostTopology` (beta, alpha)](#resourcestatusphysicalhosttopology-beta)) | Output only. \[Output Only\] A series of fields containing the global name of the Compute Engine cluster, as well as the ID of the block, sub-block, and host on which the running instance is located. |
| `reservationConsumptionInfo` | ResourceStatusReservationConsumptionInfo | Output only. \[Output Only\] Reservation information that the instance is consuming from. |
| `scheduling` | ResourceStatusScheduling (definition for this version: [`ResourceStatusScheduling` (beta, alpha)](#resourcestatusscheduling-beta)) | — |
| `serviceIntegrationStatuses` | `map<string, ResourceStatusServiceIntegrationStatus>` | \[Output Only\] Represents the status of the service integration specs defined by the user in instance.serviceIntegrationSpecs. |
| `shutdownDetails` | ResourceStatusShutdownDetails | Output only. \[Output Only\] Details about the instance stopping state. |
| `upcomingMaintenance` | UpcomingMaintenance (definition for this version: [`UpcomingMaintenance` (alpha)](./compute-14.md#upcomingmaintenance-alpha)) | Output only. |

### `ResourceStatusAcceleratorStatus` fields

| Field | Type | Description |
|---|---|---|
| `passedScans` | `array<ResourceStatusAcceleratorStatusPassedScan>` | The details of scans that passed for an accelerator. |
| `recommendedScans` | `array<ResourceStatusAcceleratorStatusRecommendedScan>` | The details of recommended scans for an accelerator. |
| `serialNumber` | string | The serial number of the accelerator. |
| `uuid` | string | The UUID of the accelerator. |

### `ResourceStatusAcceleratorStatusPassedScan` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string | The end time of the passed scan inRFC3339 text format. |
| `name` | string | — |
| `startTime` | string | The start time of the passed scan inRFC3339 text format. |
| `version` | string | — |

### `ResourceStatusAcceleratorStatusRecommendedScan` fields

| Field | Type | Description |
|---|---|---|
| `estimatedDuration` | Duration | — |
| `name` | string | — |
| `version` | string | — |

### `ResourceStatusEffectiveInstanceMetadata` fields

| Field | Type | Description |
|---|---|---|
| `blockProjectSshKeysMetadataValue` | boolean | Effective block-project-ssh-keys value at Instance level. |
| `enableGuestAttributesMetadataValue` | boolean | Effective enable-guest-attributes value at Instance level. |
| `enableOsInventoryMetadataValue` | boolean | Effective enable-os-inventory value at Instance level. |
| `enableOsconfigMetadataValue` | boolean | Effective enable-osconfig value at Instance level. |
| `enableOsloginMetadataValue` | boolean | Effective enable-oslogin value at Instance level. |
| `gceContainerDeclarationMetadataValue` | boolean | Effective gce-container-declaration value at Instance level. |
| `serialPortEnableMetadataValue` | boolean | Effective serial-port-enable value at Instance level. |
| `serialPortLoggingEnableMetadataValue` | boolean | Effective serial-port-logging-enable value at Instance level. |
| `vmDnsSettingMetadataValue` | string | Effective VM DNS setting at Instance level. |

### `ResourceStatusLastInstanceTerminationDetails` fields

| Field | Type | Description |
|---|---|---|
| `terminationReason` | string enum | Reason for termination Values: `BAD_BILLING_ACCOUNT`, `CLOUD_ABUSE_DETECTED`, `DISK_ERROR`, `FREE_TRIAL_EXPIRED`, `INSTANCE_UPDATE_REQUIRED_RESTART`, `INTERNAL_ERROR`, `KMS_REJECTION`, `MANAGED_INSTANCE_GROUP`, `OS_TERMINATED`, `PREEMPTED`, `SCHEDULED_STOP`, `SHUTDOWN_DUE_TO_HOST_ERROR`, `SHUTDOWN_DUE_TO_MAINTENANCE`, `SHUTDOWN_DUE_TO_SHEDDING_EVENT`, `USER_TERMINATED`. |

### `ResourceStatusPhysicalHostTopology` fields

| Field | Type | Description |
|---|---|---|
| `additionalAttributes` | ResourceStatusPhysicalHostTopologyAdditionalAttributes (definition for this version: [`ResourceStatusPhysicalHostTopologyAdditionalAttributes` (v1, preview)](#resourcestatusphysicalhosttopologyadditionalattributes)) | Output only. \[Output Only\] Additional location information of the running instance. |
| `block` | string | \[Output Only\] The ID of the block in which the running instance is located. Instances within the same block experience low network latency. |
| `cluster` | string | \[Output Only\] The global name of the Compute Engine cluster where the running instance is located. |
| `host` | string | \[Output Only\] The ID of the host on which the running instance is located. Instances on the same host experience the lowest possible network latency. |
| `subblock` | string | \[Output Only\] The ID of the sub-block in which the running instance is located. Instances in the same sub-block experience lower network latency than instances in the same block. |

### `ResourceStatusPhysicalHostTopology` (beta) fields

| Field | Type | Description |
|---|---|---|
| `additionalAttributes` | ResourceStatusPhysicalHostTopologyAdditionalAttributes (definition for this version: [`ResourceStatusPhysicalHostTopologyAdditionalAttributes` (beta, alpha)](#resourcestatusphysicalhosttopologyadditionalattributes-beta)) | Output only. \[Output Only\] Additional location information of the running instance. |
| `block` | string | \[Output Only\] The ID of the block in which the running instance is located. Instances within the same block experience low network latency. |
| `cluster` | string | \[Output Only\] The global name of the Compute Engine cluster where the running instance is located. |
| `host` | string | \[Output Only\] The ID of the host on which the running instance is located. Instances on the same host experience the lowest possible network latency. |
| `machine` | string | Output only. \[Output Only\] The ID of the machine on which the running instance is located. It is only populated for machines which have multiple hosts. |
| `subblock` | string | \[Output Only\] The ID of the sub-block in which the running instance is located. Instances in the same sub-block experience lower network latency than instances in the same block. |

### `ResourceStatusPhysicalHostTopologyAdditionalAttributes` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopologyIds` | `map<string, string>` | Output only. The IDs of the accelerator topologies the instance belongs to. For example The key will be topologies like "4x4", "2x2x2" and the value will be the location ID of the topologies. |

### `ResourceStatusPhysicalHostTopologyAdditionalAttributes` (beta) fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopologyIds` | `map<string, string>` | Output only. The IDs of the accelerator topologies the instance belongs to. For example The key will be topologies like "4x4", "2x2x2" and the value will be the location ID of the topologies. |
| `networkTopologyIds` | `map<string, string>` | Output only. Key-value store for arbitrary network topology identifiers defined by the underlying infrastructure. The key will be the topology label and the value will be the location ID for the topology. |

### `ResourceStatusReservationConsumptionInfo` fields

| Field | Type | Description |
|---|---|---|
| `consumedReservation` | string | Output only. \[Output Only\] The full resource name of the reservation that this instance is consuming from. |
| `consumedReservationBlock` | string | Output only. \[Output Only\] The full resource name of the reservation block that this instance is consuming from. |
| `consumedReservationSubBlock` | string | Output only. \[Output Only\] The full resource name of the reservation sub-block that this instance is consuming from. |

### `ResourceStatusScheduling` fields

| Field | Type | Description |
|---|---|---|
| `availabilityDomain` | integer (int32) | Specifies the availability domain to place the instance in. The value must be a number between 1 and the number of availability domains specified in the spread placement policy attached to the instance. |
| `gracefulShutdownTimestamp` | string | Output only. Specifies the timestamp, when the instance will start graceful shutdown process, in RFC3339 text format. |
| `protectionTier` | string enum | Output only. Protection tier for the workload which specifies the workload expectations in the event of infrastructure failures at data center (e.g. power and/or cooling failures). Values: `PROTECTION_TIER_CAPACITY_OPTIMIZED`, `PROTECTION_TIER_STANDARD`, `PROTECTION_TIER_UNSPECIFIED`. |
| `terminationTimestamp` | string | Time in future when the instance will be terminated inRFC3339 text format. |

### `ResourceStatusScheduling` (beta) fields

| Field | Type | Description |
|---|---|---|
| `availabilityDomain` | integer (int32) | Specifies the availability domain to place the instance in. The value must be a number between 1 and the number of availability domains specified in the spread placement policy attached to the instance. |
| `gracefulShutdownTimestamp` | string | Output only. Specifies the timestamp, when the instance will start graceful shutdown process, in RFC3339 text format. |
| `terminationTimestamp` | string | Time in future when the instance will be terminated inRFC3339 text format. |

### `ResourceStatusServiceIntegrationStatus` fields

| Field | Type | Description |
|---|---|---|
| `backupDr` | ResourceStatusServiceIntegrationStatusBackupDRStatus | — |

### `ResourceStatusServiceIntegrationStatusBackupDRStatus` fields

| Field | Type | Description |
|---|---|---|
| `integrationDetails` | string | The PlanReference object created by Backup and DR to maintain the actual status of backups. May still be present if removing the backup plan fails. |
| `state` | string enum | Enum representing the registration state of a Backup and DR backup plan for the instance. Values: `ACTIVE`, `CREATING`, `DELETING`, `FAILED`, `STATE_UNSPECIFIED`. |

### `ResourceStatusShutdownDetails` fields

| Field | Type | Description |
|---|---|---|
| `maxDuration` | Duration | The duration for graceful shutdown. Only applicable when `stop_state=PENDING_STOP`. |
| `requestTimestamp` | string | Past timestamp indicating the beginning of current `stopState` in RFC3339 text format. |
| `stopState` | string enum | Current stopping state of the instance. Values: `PENDING_STOP`, `STOPPING`. |
| `targetState` | string enum | Target instance state. Values: `DELETED`, `STOPPED`. |

### `RiskDetails` fields

| Field | Type | Description |
|---|---|---|
| `duration` | string (google-duration) | The duration of the risk since it was detected. |
| `globalDnsInsight` | RiskDetailsGlobalDnsInsight | Insight details for global DNS risk. |
| `lastUpdateTimestamp` | string (google-datetime) | The last time the risk was updated. |
| `severity` | string enum | The severity of the risk. Values: `CRITICAL`, `HIGH`, `LOW`, `MEDIUM`, `SEVERITY_UNSPECIFIED`. |
| `type` | string enum | The type of risk. Values: `GLOBAL_DNS`, `RISK_TYPE_UNSPECIFIED`. |

### `RiskDetailsGlobalDnsInsight` fields

| Field | Type | Description |
|---|---|---|
| `projectDefaultIsGlobalDns` | boolean | Indicates whether the project's default DNS setting is global DNS. |
| `queryObservationWindow` | string (google-duration) | The observation window for the query counts. |
| `riskyQueryCount` | string (int64) | The number of queries that are risky. This is always less than or equal to total_query_count. |
| `totalQueryCount` | string (int64) | The total number of queries in the observation window. |

### `RiskRecommendation` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Mitigation guide for the risk. |
| `referenceUrl` | string | URL referencing a more detailed mitigation guide. |

### `Rollout` fields

| Field | Type | Description |
|---|---|---|
| `cancellationTime` | string | Output only. The timestamp at which the Rollout was cancelled. |
| `completionTime` | string | Output only. The timestamp at which the Rollout was completed. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `currentWaveNumber` | string (int64) | Output only. The number of the currently running wave. Ex. 1 |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `etag` | string | Output only. etag of the Rollout Ex. abc1234 |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#rollout for rollouts. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `pauseTime` | string | Output only. The timestamp at which the Rollout was paused. |
| `resumeTime` | string | Output only. The timestamp at which the Rollout was resumed. |
| `rolloutEntity` | RolloutRolloutEntity | Required. The resource being rolled out. |
| `rolloutPlan` | string | Required. Rollout Plan used to model the Rollout. Ex. compute.googleapis.com/v1/projects/1234/rolloutPlans/rp1 |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `state` | string enum | Output only. The current state of the Rollout. Values: `CANCELLED`, `CANCELLING`, `CANCEL_FAILED`, `COMPLETED`, `COMPLETE_FAILED`, `COMPLETING`, `FAILED`, `PAUSED`, `PAUSE_FAILED`, `PAUSING`, `PROCESSING`, `READY`, `RESUMING`, `ROLLBACK_WAVE_FAILED`, `ROLLING_BACK`, `STATE_UNSPECIFIED`, `UNINITIALIZED`, `WAVE_FAILED`. |
| `waveDetails` | `array<RolloutWaveDetails>` | Output only. Details about each wave of the rollout. |

### `RolloutPlan` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#rolloutPlan for rolloutPlans. |
| `locationScope` | string enum | The location scope of the rollout plan. If not specified, the location scope is considered as ZONAL. Values: `LOCATION_SCOPE_UNSPECIFIED`, `REGIONAL`, `ZONAL`. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `waves` | `array<RolloutPlanWave>` | Required. The waves included in this rollout plan. |

### `RolloutPlanWave` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. The display name of this wave of the rollout plan. |
| `number` | string (int64) | Output only. The wave number. |
| `orchestrationOptions` | RolloutPlanWaveOrchestrationOptions | Optional. The orchestration options for this wave. |
| `selectors` | `array<RolloutPlanWaveSelector>` | Required. The selectors for this wave. There is a logical AND between each selector defined in a wave, so a resource must satisfy the criteria of \*all\* the specified selectors to be in scope for the wave. |
| `validation` | RolloutPlanWaveValidation | Required. The validation to be performed at the end of this wave. |

### `RolloutPlanWaveOrchestrationOptions` fields

| Field | Type | Description |
|---|---|---|
| `delays` | `array<RolloutPlanWaveOrchestrationOptionsDelay>` | Optional. Delays, if any, to be added between batches of projects. We allow multiple Delays to be specified, letting users set separate delays between batches of projects corresponding to different locations and batches of projects corresponding to the same location. |
| `maxConcurrentLocations` | string (int64) | Optional. Maximum number of locations to be orchestrated in parallel. |
| `maxConcurrentResourcesPerLocation` | string (int64) | Optional. Maximum number of resources to be orchestrated per location in parallel. |

### `RolloutPlanWaveOrchestrationOptionsDelay` fields

| Field | Type | Description |
|---|---|---|
| `delimiter` | string enum | Optional. Controls whether the delay should only be added between batches of projects corresponding to different locations, or also between batches of projects corresponding to the same location. Must be set to DELIMITER_UNSPECIFIED if no delay is to be added. Values: `DELIMITER_BATCH`, `DELIMITER_LOCATION`, `DELIMITER_UNSPECIFIED`. |
| `duration` | string (google-duration) | Optional. The duration of the delay, if any, to be added between batches of projects. A zero duration corresponds to no delay. |
| `type` | string enum | Optional. Controls whether the specified duration is to be added at the end of each batch, or if the total processing time for each batch will be padded if needed to meet the specified duration. Must be set to TYPE_UNSPECIFIED if no delay is to be added. Values: `TYPE_MINIMUM`, `TYPE_OFFSET`, `TYPE_UNSPECIFIED`. |

### `RolloutPlanWaveSelector` fields

| Field | Type | Description |
|---|---|---|
| `locationSelector` | RolloutPlanWaveSelectorLocationSelector | Optional. Roll out to resources by Cloud locations. |
| `resourceHierarchySelector` | RolloutPlanWaveSelectorResourceHierarchySelector | Optional. Roll out to resources by Cloud Resource Manager resource hierarchy. |

### `RolloutPlanWaveSelectorLocationSelector` fields

| Field | Type | Description |
|---|---|---|
| `includedLocations` | `array<string>` | Optional. Example: "us-central1-a" |

### `RolloutPlanWaveSelectorResourceHierarchySelector` fields

| Field | Type | Description |
|---|---|---|
| `includedFolders` | `array<string>` | Optional. Format: "folders/{folder_id}" |
| `includedOrganizations` | `array<string>` | Optional. Format: "organizations/{organization_id}" |
| `includedProjects` | `array<string>` | Optional. Format: "projects/{project_id}" |

### `RolloutPlanWaveValidation` fields

| Field | Type | Description |
|---|---|---|
| `timeBasedValidationMetadata` | RolloutPlanWaveValidationTimeBasedValidationMetadata | Optional. Metadata required if type = "time". |
| `type` | string | Required. The type of the validation. If a type of validation is associated with a metadata object, the appropriate metadata field mapping to the validation type must be provided in the validation message. Possible values are in quotes below alongside an explanation: "manual": The system waits for an end-user approval API before progressing to the next wave. "time": The system waits for a user specified duration before progressing to the next wave. TimeBasedValidation must be provided. |

### `RolloutPlanWaveValidationTimeBasedValidationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `waitDuration` | string (google-duration) | Optional. The duration that the system waits in between waves. This wait starts after all changes in the wave are rolled out. |

### `RolloutPlansListResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<RolloutPlan>` | A list of RolloutPlan resources. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RolloutPolicy` fields

| Field | Type | Description |
|---|---|---|
| `defaultRolloutTime` | string | An optional RFC3339 timestamp on or after which the update is considered rolled out to any zone that is not explicitly stated. |
| `locationRolloutPolicies` | `map<string, string>` | Location based rollout policies to apply to the resource. Currently only zone names are supported and must be represented as valid URLs, like: zones/us-central1-a. The value expects an RFC3339 timestamp on or after which the update is considered rolled out to the specified location. |

### `RolloutRolloutEntity` fields

| Field | Type | Description |
|---|---|---|
| `orchestratedEntity` | RolloutRolloutEntityOrchestratedEntity | Optional. Entity details for products using the Orchestrated Integration model. |

### `RolloutRolloutEntityOrchestratedEntity` fields

| Field | Type | Description |
|---|---|---|
| `conflictBehavior` | string | Required. Specifies the behavior of the Rollout if an out of band update is detected in a project during a Rollout. It can be one of the following values: 1) overwrite : Overwrite the local value with the rollout value. 2) no_overwrite : Do not overwrite the local value with the rollout value. |
| `orchestrationAction` | string | Required. Orchestration action during the Rollout. It can be one of the following values: 1) "update": Resources will be updated by the rollout. 2) "delete": Resources will be deleted by the rollout. |
| `orchestrationSource` | string | Required. Fully qualified resource name of the resource which contains the source of truth of the configuration being rolled out across locations/projects. For example, in the case of a global Rollout which is applied across regions, this contains the name of the global resource created by the user which contains a payload for a resource that is orchestrated across regions. This follows the following format: //.googleapis.com/projects//locations/global// e.g. //osconfig.googleapis.com/projects/1/locations/global/policyOrchestrators/po1 |

### `RolloutWaveDetails` fields

| Field | Type | Description |
|---|---|---|
| `orchestratedWaveDetails` | RolloutWaveDetailsOrchestratedWaveDetails | Output only. Additional details of the wave for products using the Orchestrated Integration model. |
| `waveDisplayName` | string | Output only. Wave name. Ex. wave1 |
| `waveNumber` | string (int64) | Output only. System generated number for the wave. |

### `RolloutWaveDetailsOrchestratedWaveDetails` fields

| Field | Type | Description |
|---|---|---|
| `completedResourcesCount` | string (int64) | Output only. Resource completed so far. |
| `estimatedCompletionTime` | string | Output only. Estimated timestamp at which the wave will complete. Extrapolated from current progress. |
| `estimatedTotalResourcesCount` | string (int64) | Output only. Estimated total count of resources. |
| `failedLocations` | `array<string>` | Output only. Locations that failed during orchestration, and ProgressiveRollout stopped retrying. There may be some successful resources rolled out in the wave as the location may have failed later in the Rollout. |
| `failedResourcesCount` | string (int64) | Output only. Resources failed. |
| `locationStatus` | `map<string, RolloutWaveDetailsOrchestratedWaveDetailsLocationStatus>` | Output only. Status of each location in the wave. Map keys (locations) must be specified like "us-east1" or "asia-west1-a". |

### `RolloutWaveDetailsOrchestratedWaveDetailsLocationStatus` fields

| Field | Type | Description |
|---|---|---|
| `state` | string enum | Output only. Location state of the wave. Values: `STATE_FAILED`, `STATE_IN_PROGRESS`, `STATE_PENDING`, `STATE_SKIPPED`, `STATE_SUCCEEDED`, `STATE_UNSPECIFIED`. |

### `RolloutsListResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Rollout>` | A list of Rollout resources. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `Route` fields

| Field | Type | Description |
|---|---|---|
| `asPaths` | `array<RouteAsPath>` | Output only. \[Output Only\] AS path. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this field when you create the resource. |
| `destRange` | string | The destination range of outgoing packets that this route applies to. Both IPv4 and IPv6 are supported. Must specify an IPv4 range (e.g. 192.0.2.0/24) or an IPv6 range in RFC 4291 format (e.g. 2001:db8::/32). IPv6 range will be displayed using RFC 5952 compressed format. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of this resource. Always compute#routes for Route resources. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`. The first character must be a lowercase letter, and all following characters (except for the last character) must be a dash, lowercase letter, or digit. The last character must be a lowercase letter or digit. |
| `network` | string | Fully-qualified URL of the network that this route applies to. |
| `nextHopGateway` | string | The URL to a gateway that should handle matching packets. You can only specify the internet gateway using a full or partial valid URL: projects/project/global/gateways/default-internet-gateway |
| `nextHopHub` | string | Output only. \[Output Only\] The full resource name of the Network Connectivity Center hub that will handle matching packets. |
| `nextHopIlb` | string | The URL to a forwarding rule of typeloadBalancingScheme=INTERNAL that should handle matching packets or the IP address of the forwarding Rule. For example, the following are all valid URLs: - https://www.googleapis.com/compute/v1/projects/project/regions/region/forwardingRules/forwardingRule - regions/region/forwardingRules/forwardingRule If an IP address is provided, must specify an IPv4 address in dot-decimal notation or an IPv6 address in RFC 4291 format. For example, the following are all valid IP addresses: - 10.128.0.56 - 2001:db8::2d9:51:0:0 - 2001:db8:0:0:2d9:51:0:0 IPv6 addresses will be displayed using RFC 5952 compressed format (e.g. 2001:db8::2d9:51:0:0). Should never be an IPv4-mapped IPv6 address. |
| `nextHopInstance` | string | The URL to an instance that should handle matching packets. You can specify this as a full or partial URL. For example: https://www.googleapis.com/compute/v1/projects/project/zones/zone/instances/ |
| `nextHopInterRegionCost` | integer (uint32) | Output only. \[Output only\] Internal fixed region-to-region cost that Google Cloud calculates based on factors such as network performance, distance, and available bandwidth between regions. |
| `nextHopInterconnectAttachment` | string | Output only. \[Output Only\] The URL to an InterconnectAttachment which is the next hop for the route. This field will only be populated for dynamic routes generated by Cloud Router with a linked interconnectAttachment or the static route generated by each L2 Interconnect Attachment. |
| `nextHopIp` | string | The network IP address of an instance that should handle matching packets. Both IPv6 address and IPv4 addresses are supported. Must specify an IPv4 address in dot-decimal notation (e.g. 192.0.2.99) or an IPv6 address in RFC 4291 format (e.g. 2001:db8::2d9:51:0:0 or 2001:db8:0:0:2d9:51:0:0). IPv6 addresses will be displayed using RFC 5952 compressed format (e.g. 2001:db8::2d9:51:0:0). Should never be an IPv4-mapped IPv6 address. |
| `nextHopMed` | integer (uint32) | Output only. \[Output Only\] Multi-Exit Discriminator, a BGP route metric that indicates the desirability of a particular route in a network. |
| `nextHopNetwork` | string | The URL of the local network if it should handle matching packets. |
| `nextHopOrigin` | string enum | Output only. \[Output Only\] Indicates the origin of the route. Can be IGP (Interior Gateway Protocol), EGP (Exterior Gateway Protocol), or INCOMPLETE. Values: `EGP`, `IGP`, `INCOMPLETE`. |
| `nextHopPeering` | string | Output only. \[Output Only\] The network peering name that should handle matching packets, which should conform to RFC1035. |
| `nextHopVpnTunnel` | string | The URL to a VpnTunnel that should handle matching packets. |
| `params` | RouteParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `priority` | integer (uint32) | The priority of this route. Priority is used to break ties in cases where there is more than one matching route of equal prefix length. In cases where multiple routes have equal prefix length, the one with the lowest-numbered priority value wins. The default value is `1000`. The priority value must be from `0` to `65535`, inclusive. |
| `routeStatus` | string enum | \[Output only\] The status of the route. This status applies to dynamic routes learned by Cloud Routers. It is also applicable to routes undergoing migration. Values: `ACTIVE`, `DROPPED`, `INACTIVE`, `PENDING`. |
| `routeType` | string enum | Output only. \[Output Only\] The type of this route, which can be one of the following values: - 'TRANSIT' for a transit route that this router learned from another Cloud Router and will readvertise to one of its BGP peers - 'SUBNET' for a route from a subnet of the VPC - 'BGP' for a route learned from a BGP peer of this router - 'STATIC' for a static route Values: `BGP`, `STATIC`, `SUBNET`, `TRANSIT`. |
| `selfLink` | string | \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `tags` | `array<string>` | A list of instance tags to which this route applies. |
| `warnings` | `array<object>` | Output only. \[Output Only\] If potential misconfigurations are detected for this route, this field will be populated with warning messages. |
| `warnings[].code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warnings[].data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warnings[].data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warnings[].data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warnings[].message` | string | \[Output Only\] A human-readable description of the warning code. |

### `Route` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `allowConflictingSubnetworks` | boolean | Whether this route can conflict with existing subnetworks. Setting this to true allows this route to conflict with subnetworks that have already been configured on the corresponding network. |
| `asPaths` | `array<RouteAsPath>` | Output only. \[Output Only\] AS path. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this field when you create the resource. |
| `destRange` | string | The destination range of outgoing packets that this route applies to. Both IPv4 and IPv6 are supported. Must specify an IPv4 range (e.g. 192.0.2.0/24) or an IPv6 range in RFC 4291 format (e.g. 2001:db8::/32). IPv6 range will be displayed using RFC 5952 compressed format. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `ilbRouteBehaviorOnUnhealthy` | string enum | ILB route behavior when ILB is deemed unhealthy based on user specified threshold on the Backend Service of the internal load balancing. Values: `DO_NOT_WITHDRAW_ROUTE_IF_ILB_UNHEALTHY`, `WITHDRAW_ROUTE_IF_ILB_UNHEALTHY`. |
| `kind` | string | Output only. \[Output Only\] Type of this resource. Always compute#routes for Route resources. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`. The first character must be a lowercase letter, and all following characters (except for the last character) must be a dash, lowercase letter, or digit. The last character must be a lowercase letter or digit. |
| `network` | string | Fully-qualified URL of the network that this route applies to. |
| `nextHopGateway` | string | The URL to a gateway that should handle matching packets. You can only specify the internet gateway using a full or partial valid URL: projects/project/global/gateways/default-internet-gateway |
| `nextHopHub` | string | Output only. \[Output Only\] The full resource name of the Network Connectivity Center hub that will handle matching packets. |
| `nextHopIlb` | string | The URL to a forwarding rule of typeloadBalancingScheme=INTERNAL that should handle matching packets or the IP address of the forwarding Rule. For example, the following are all valid URLs: - https://www.googleapis.com/compute/v1/projects/project/regions/region/forwardingRules/forwardingRule - regions/region/forwardingRules/forwardingRule If an IP address is provided, must specify an IPv4 address in dot-decimal notation or an IPv6 address in RFC 4291 format. For example, the following are all valid IP addresses: - 10.128.0.56 - 2001:db8::2d9:51:0:0 - 2001:db8:0:0:2d9:51:0:0 IPv6 addresses will be displayed using RFC 5952 compressed format (e.g. 2001:db8::2d9:51:0:0). Should never be an IPv4-mapped IPv6 address. |
| `nextHopInstance` | string | The URL to an instance that should handle matching packets. You can specify this as a full or partial URL. For example: https://www.googleapis.com/compute/v1/projects/project/zones/zone/instances/ |
| `nextHopInterRegionCost` | integer (uint32) | Output only. \[Output only\] Internal fixed region-to-region cost that Google Cloud calculates based on factors such as network performance, distance, and available bandwidth between regions. |
| `nextHopInterconnectAttachment` | string | Output only. \[Output Only\] The URL to an InterconnectAttachment which is the next hop for the route. This field will only be populated for dynamic routes generated by Cloud Router with a linked interconnectAttachment or the static route generated by each L2 Interconnect Attachment. |
| `nextHopIp` | string | The network IP address of an instance that should handle matching packets. Both IPv6 address and IPv4 addresses are supported. Must specify an IPv4 address in dot-decimal notation (e.g. 192.0.2.99) or an IPv6 address in RFC 4291 format (e.g. 2001:db8::2d9:51:0:0 or 2001:db8:0:0:2d9:51:0:0). IPv6 addresses will be displayed using RFC 5952 compressed format (e.g. 2001:db8::2d9:51:0:0). Should never be an IPv4-mapped IPv6 address. |
| `nextHopMed` | integer (uint32) | Output only. \[Output Only\] Multi-Exit Discriminator, a BGP route metric that indicates the desirability of a particular route in a network. |
| `nextHopNetwork` | string | The URL of the local network if it should handle matching packets. |
| `nextHopOrigin` | string enum | Output only. \[Output Only\] Indicates the origin of the route. Can be IGP (Interior Gateway Protocol), EGP (Exterior Gateway Protocol), or INCOMPLETE. Values: `EGP`, `IGP`, `INCOMPLETE`. |
| `nextHopPeering` | string | Output only. \[Output Only\] The network peering name that should handle matching packets, which should conform to RFC1035. |
| `nextHopVpnTunnel` | string | The URL to a VpnTunnel that should handle matching packets. |
| `params` | RouteParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `priority` | integer (uint32) | The priority of this route. Priority is used to break ties in cases where there is more than one matching route of equal prefix length. In cases where multiple routes have equal prefix length, the one with the lowest-numbered priority value wins. The default value is `1000`. The priority value must be from `0` to `65535`, inclusive. |
| `routeStatus` | string enum | \[Output only\] The status of the route. This status applies to dynamic routes learned by Cloud Routers. It is also applicable to routes undergoing migration. Values: `ACTIVE`, `DROPPED`, `INACTIVE`, `OVERRIDDEN_BY_HUB`, `OVERRIDDEN_BY_PEERING`, `PENDING`. |
| `routeType` | string enum | Output only. \[Output Only\] The type of this route, which can be one of the following values: - 'TRANSIT' for a transit route that this router learned from another Cloud Router and will readvertise to one of its BGP peers - 'SUBNET' for a route from a subnet of the VPC - 'BGP' for a route learned from a BGP peer of this router - 'STATIC' for a static route Values: `BGP`, `STATIC`, `SUBNET`, `TRANSIT`. |
| `selfLink` | string | \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `tags` | `array<string>` | A list of instance tags to which this route applies. |
| `warnings` | `array<object>` | Output only. \[Output Only\] If potential misconfigurations are detected for this route, this field will be populated with warning messages. |
| `warnings[].code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warnings[].data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warnings[].data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warnings[].data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warnings[].message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RouteAsPath` fields

| Field | Type | Description |
|---|---|---|
| `asLists` | `array<integer (uint32)>` | \[Output Only\] The AS numbers of the AS Path. |
| `pathSegmentType` | string enum | \[Output Only\] The type of the AS Path, which can be one of the following values: - 'AS_SET': unordered set of autonomous systems that the route in has traversed - 'AS_SEQUENCE': ordered set of autonomous systems that the route has traversed - 'AS_CONFED_SEQUENCE': ordered set of Member Autonomous Systems in the local confederation that the route has traversed - 'AS_CONFED_SET': unordered set of Member Autonomous Systems in the local confederation that the route has traversed Values: `AS_CONFED_SEQUENCE`, `AS_CONFED_SET`, `AS_SEQUENCE`, `AS_SET`. |

### `RouteList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Route>` (definitions by version: [`Route` (v1, preview, beta)](#route), [`Route` (alpha)](#route-alpha)) | A list of Route resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RouteParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Tag keys/values directly bound to this resource. Tag keys and values have the same definition as resource manager tags. The field is allowed for INSERT only. The keys/values to set on the resource should be specified in either ID { : } or Namespaced format { : }. For example the following are valid inputs: \* {"tagKeys/333" : "tagValues/444", "tagKeys/123" : "tagValues/456"} \* {"123/environment" : "production", "345/abc" : "xyz"} Note: \* Invalid combinations of ID & namespaced format is not supported. For instance: {"123/environment" : "tagValues/444"} is invalid. |

### `RoutePolicy` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | An optional description of route policy. |
| `fingerprint` | string (byte) | A fingerprint for the Route Policy being applied to this Router, which is essentially a hash of the Route Policy used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update Route Policy. You must always provide an up-to-date fingerprint hash in order to update or change labels. To see the latest fingerprint, make a getRoutePolicy() request to retrieve a Route Policy. |
| `name` | string | Route Policy name, which must be a resource ID segment and unique within all the router's Route Policies. Name should conform to RFC1035. |
| `terms` | `array<RoutePolicyPolicyTerm>` | List of terms (the order in the list is not important, they are evaluated in order of priority). Order of policies is not retained and might change when getting policy later. |
| `type` | string enum | — Values: `ROUTE_POLICY_TYPE_EXPORT`, `ROUTE_POLICY_TYPE_IMPORT`. |

### `RoutePolicyPolicyTerm` fields

| Field | Type | Description |
|---|---|---|
| `actions` | `array<Expr>` | CEL expressions to evaluate to modify a route when this term matches. |
| `match` | Expr | CEL expression evaluated against a route to determine if this term applies. When not set, the term applies to all routes. |
| `priority` | integer (int32) | The evaluation priority for this term, which must be between 0 (inclusive) and 2^31 (exclusive), and unique within the list. |

### `Router` fields

| Field | Type | Description |
|---|---|---|
| `bgp` | RouterBgp (definition for this version: [`RouterBgp` (v1, preview, beta)](#routerbgp)) | BGP information specific to this router. |
| `bgpPeers` | `array<RouterBgpPeer>` (definition for this version: [`RouterBgpPeer` (v1, preview)](#routerbgppeer)) | BGP information that must be configured into the routing stack to establish BGP peering. This information must specify the peer ASN and either the interface name, IP address, or peer IP address. Please refer toRFC4273. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `encryptedInterconnectRouter` | boolean | Indicates if a router is dedicated for use with encrypted VLAN attachments (interconnectAttachments). |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `interfaces` | `array<RouterInterface>` | Router interfaces. To create a BGP peer that uses a router interface, the interface must have one of the following fields specified: - linkedVpnTunnel - linkedInterconnectAttachment - subnetwork You can create a router interface without any of these fields specified. However, you cannot create a BGP peer that uses that interface. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#router for routers. |
| `md5AuthenticationKeys` | `array<RouterMd5AuthenticationKey>` | Keys used for MD5 authentication. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `nats` | `array<RouterNat>` (definition for this version: [`RouterNat` (v1, preview, beta)](./compute-12.md#routernat)) | A list of NAT services created in this router. |
| `nccGateway` | string | URI of the ncc_gateway to which this router associated. |
| `network` | string | URI of the network to which this router belongs. |
| `params` | RouterParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `region` | string | \[Output Only\] URI of the region where the router resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |

### `Router` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `bgp` | RouterBgp (definition for this version: [`RouterBgp` (alpha)](#routerbgp-alpha)) | BGP information specific to this router. |
| `bgpPeers` | `array<RouterBgpPeer>` (definition for this version: [`RouterBgpPeer` (alpha)](#routerbgppeer-alpha)) | BGP information that must be configured into the routing stack to establish BGP peering. This information must specify the peer ASN and either the interface name, IP address, or peer IP address. Please refer toRFC4273. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `encryptedInterconnectRouter` | boolean | Indicates if a router is dedicated for use with encrypted VLAN attachments (interconnectAttachments). |
| `etag` | string | ETag for optimistic concurrency control as described by AIP 154. Used to prevent conflicting updates. If provided, the request will succeed only if the etag matches the current etag of the router; otherwise, the request fails with an ABORTED error. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `interfaces` | `array<RouterInterface>` | Router interfaces. To create a BGP peer that uses a router interface, the interface must have one of the following fields specified: - linkedVpnTunnel - linkedInterconnectAttachment - subnetwork You can create a router interface without any of these fields specified. However, you cannot create a BGP peer that uses that interface. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#router for routers. |
| `md5AuthenticationKeys` | `array<RouterMd5AuthenticationKey>` | Keys used for MD5 authentication. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `nats` | `array<RouterNat>` (definition for this version: [`RouterNat` (alpha)](./compute-12.md#routernat-alpha)) | A list of NAT services created in this router. |
| `nccGateway` | string | URI of the ncc_gateway to which this router associated. |
| `network` | string | URI of the network to which this router belongs. |
| `params` | RouterParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `region` | string | \[Output Only\] URI of the region where the router resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |

### `Router` (beta) fields

| Field | Type | Description |
|---|---|---|
| `bgp` | RouterBgp (definition for this version: [`RouterBgp` (v1, preview, beta)](#routerbgp)) | BGP information specific to this router. |
| `bgpPeers` | `array<RouterBgpPeer>` (definition for this version: [`RouterBgpPeer` (beta)](./compute-12.md#routerbgppeer-beta)) | BGP information that must be configured into the routing stack to establish BGP peering. This information must specify the peer ASN and either the interface name, IP address, or peer IP address. Please refer toRFC4273. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `encryptedInterconnectRouter` | boolean | Indicates if a router is dedicated for use with encrypted VLAN attachments (interconnectAttachments). |
| `etag` | string | ETag for optimistic concurrency control as described by AIP 154. Used to prevent conflicting updates. If provided, the request will succeed only if the etag matches the current etag of the router; otherwise, the request fails with an ABORTED error. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `interfaces` | `array<RouterInterface>` | Router interfaces. To create a BGP peer that uses a router interface, the interface must have one of the following fields specified: - linkedVpnTunnel - linkedInterconnectAttachment - subnetwork You can create a router interface without any of these fields specified. However, you cannot create a BGP peer that uses that interface. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#router for routers. |
| `md5AuthenticationKeys` | `array<RouterMd5AuthenticationKey>` | Keys used for MD5 authentication. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `nats` | `array<RouterNat>` (definition for this version: [`RouterNat` (v1, preview, beta)](./compute-12.md#routernat)) | A list of NAT services created in this router. |
| `nccGateway` | string | URI of the ncc_gateway to which this router associated. |
| `network` | string | URI of the network to which this router belongs. |
| `params` | RouterParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `region` | string | \[Output Only\] URI of the region where the router resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |

### `RouterAdvertisedIpRange` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | User-specified description for the IP range. |
| `range` | string | The IP range to advertise. The value must be a CIDR-formatted string. |

### `RouterAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, RoutersScopedList>` | A list of Router resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RouterBgp` fields

| Field | Type | Description |
|---|---|---|
| `advertiseMode` | string enum | User-specified flag to indicate which mode to use for advertisement. The options are DEFAULT or CUSTOM. Values: `CUSTOM`, `DEFAULT`. |
| `advertisedGroups` | `array<string enum>` | User-specified list of prefix groups to advertise in custom mode. This field can only be populated if advertise_mode is CUSTOM and is advertised to all peers of the router. These groups will be advertised in addition to any specified prefixes. Leave this field blank to advertise no custom groups. Values: `ALL_SUBNETS`. |
| `advertisedIpRanges` | `array<RouterAdvertisedIpRange>` | User-specified list of individual IP ranges to advertise in custom mode. This field can only be populated if advertise_mode is CUSTOM and is advertised to all peers of the router. These IP ranges will be advertised in addition to any specified groups. Leave this field blank to advertise no custom IP ranges. |
| `asn` | integer (uint32) | Local BGP Autonomous System Number (ASN). Must be anRFC6996 private ASN, either 16-bit or 32-bit. The value will be fixed for this router resource. All VPN tunnels that link to this router will have the same local ASN. |
| `identifierRange` | string | Explicitly specifies a range of valid BGP Identifiers for this Router. It is provided as a link-local IPv4 range (from 169.254.0.0/16), of size at least /30, even if the BGP sessions are over IPv6. It must not overlap with any IPv4 BGP session ranges. Other vendors commonly call this "router ID". |
| `keepaliveInterval` | integer (uint32) | The interval in seconds between BGP keepalive messages that are sent to the peer. Hold time is three times the interval at which keepalive messages are sent, and the hold time is the maximum number of seconds allowed to elapse between successive keepalive messages that BGP receives from a peer. BGP will use the smaller of either the local hold time value or the peer's hold time value as the hold time for the BGP connection between the two peers. If set, this value must be between 20 and 60. The default is 20. |

### `RouterBgp` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `advertiseMode` | string enum | User-specified flag to indicate which mode to use for advertisement. The options are DEFAULT or CUSTOM. Values: `CUSTOM`, `DEFAULT`. |
| `advertisedGroups` | `array<string enum>` | User-specified list of prefix groups to advertise in custom mode. This field can only be populated if advertise_mode is CUSTOM and is advertised to all peers of the router. These groups will be advertised in addition to any specified prefixes. Leave this field blank to advertise no custom groups. Values: `ALL_PEER_VPC_SUBNETS`, `ALL_SUBNETS`, `ALL_VPC_SUBNETS`. |
| `advertisedIpRanges` | `array<RouterAdvertisedIpRange>` | User-specified list of individual IP ranges to advertise in custom mode. This field can only be populated if advertise_mode is CUSTOM and is advertised to all peers of the router. These IP ranges will be advertised in addition to any specified groups. Leave this field blank to advertise no custom IP ranges. |
| `asn` | integer (uint32) | Local BGP Autonomous System Number (ASN). Must be anRFC6996 private ASN, either 16-bit or 32-bit. The value will be fixed for this router resource. All VPN tunnels that link to this router will have the same local ASN. |
| `identifierRange` | string | Explicitly specifies a range of valid BGP Identifiers for this Router. It is provided as a link-local IPv4 range (from 169.254.0.0/16), of size at least /30, even if the BGP sessions are over IPv6. It must not overlap with any IPv4 BGP session ranges. Other vendors commonly call this "router ID". |
| `keepaliveInterval` | integer (uint32) | The interval in seconds between BGP keepalive messages that are sent to the peer. Hold time is three times the interval at which keepalive messages are sent, and the hold time is the maximum number of seconds allowed to elapse between successive keepalive messages that BGP receives from a peer. BGP will use the smaller of either the local hold time value or the peer's hold time value as the hold time for the BGP connection between the two peers. If set, this value must be between 20 and 60. The default is 20. |

### `RouterBgpPeer` fields

| Field | Type | Description |
|---|---|---|
| `advertiseMode` | string enum | User-specified flag to indicate which mode to use for advertisement. Values: `CUSTOM`, `DEFAULT`. |
| `advertisedGroups` | `array<string enum>` | User-specified list of prefix groups to advertise in custom mode, which currently supports the following option: - ALL_SUBNETS: Advertises all of the router's own VPC subnets. This excludes any routes learned for subnets that use VPC Network Peering. Note that this field can only be populated if advertise_mode is CUSTOM and overrides the list defined for the router (in the "bgp" message). These groups are advertised in addition to any specified prefixes. Leave this field blank to advertise no custom groups. Values: `ALL_SUBNETS`. |
| `advertisedIpRanges` | `array<RouterAdvertisedIpRange>` | User-specified list of individual IP ranges to advertise in custom mode. This field can only be populated if advertise_mode is CUSTOM and overrides the list defined for the router (in the "bgp" message). These IP ranges are advertised in addition to any specified groups. Leave this field blank to advertise no custom IP ranges. |
| `advertisedRoutePriority` | integer (uint32) | The priority of routes advertised to this BGP peer. Where there is more than one matching route of maximum length, the routes with the lowest priority value win. |
| `bfd` | RouterBgpPeerBfd (definition for this version: [`RouterBgpPeerBfd` (v1, preview, beta)](./compute-12.md#routerbgppeerbfd)) | BFD configuration for the BGP peering. |
| `customLearnedIpRanges` | `array<RouterBgpPeerCustomLearnedIpRange>` | A list of user-defined custom learned route IP address ranges for a BGP session. |
| `customLearnedRoutePriority` | integer (int32) | The user-defined custom learned route priority for a BGP session. This value is applied to all custom learned route ranges for the session. You can choose a value from `0` to `65335`. If you don't provide a value, Google Cloud assigns a priority of `100` to the ranges. |
| `enable` | string enum | The status of the BGP peer connection. If set to FALSE, any active session with the peer is terminated and all associated routing information is removed. If set to TRUE, the peer connection can be established with routing information. The default is TRUE. Values: `FALSE`, `TRUE`. |
| `enableIpv4` | boolean | Enable IPv4 traffic over BGP Peer. It is enabled by default if the peerIpAddress is version 4. |
| `enableIpv6` | boolean | Enable IPv6 traffic over BGP Peer. It is enabled by default if the peerIpAddress is version 6. |
| `exportPolicies` | `array<string>` | List of export policies applied to this peer, in the order they must be evaluated. The name must correspond to an existing policy that has ROUTE_POLICY_TYPE_EXPORT type. |
| `importPolicies` | `array<string>` | List of import policies applied to this peer, in the order they must be evaluated. The name must correspond to an existing policy that has ROUTE_POLICY_TYPE_IMPORT type. |
| `interfaceName` | string | Name of the interface the BGP peer is associated with. |
| `ipAddress` | string | IP address of the interface inside Google Cloud Platform. |
| `ipv4NexthopAddress` | string | IPv4 address of the interface inside Google Cloud Platform. |
| `ipv6NexthopAddress` | string | IPv6 address of the interface inside Google Cloud Platform. |
| `managementType` | string enum | Output only. \[Output Only\] The resource that configures and manages this BGP peer. - MANAGED_BY_USER is the default value and can be managed by you or other users - MANAGED_BY_ATTACHMENT is a BGP peer that is configured and managed by Cloud Interconnect, specifically by an InterconnectAttachment of type PARTNER. Google automatically creates, updates, and deletes this type of BGP peer when the PARTNER InterconnectAttachment is created, updated, or deleted. Values: `MANAGED_BY_ATTACHMENT`, `MANAGED_BY_USER`. |
| `md5AuthenticationKeyName` | string | Present if MD5 authentication is enabled for the peering. Must be the name of one of the entries in the Router.md5_authentication_keys. The field must comply with RFC1035. |
| `name` | string | Name of this BGP peer. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `peerAsn` | integer (uint32) | Peer BGP Autonomous System Number (ASN). Each BGP interface may use a different value. |
| `peerIpAddress` | string | IP address of the BGP interface outside Google Cloud Platform. |
| `peerIpv4NexthopAddress` | string | IPv4 address of the BGP interface outside Google Cloud Platform. |
| `peerIpv6NexthopAddress` | string | IPv6 address of the BGP interface outside Google Cloud Platform. |
| `routerApplianceInstance` | string | URI of the VM instance that is used as third-party router appliances such as Next Gen Firewalls, Virtual Routers, or Router Appliances. The VM instance must be located in zones contained in the same region as this Cloud Router. The VM instance is the peer side of the BGP session. |

### `RouterBgpPeer` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `advertiseMode` | string enum | User-specified flag to indicate which mode to use for advertisement. Values: `CUSTOM`, `DEFAULT`. |
| `advertisedGroups` | `array<string enum>` | User-specified list of prefix groups to advertise in custom mode, which currently supports the following option: - ALL_SUBNETS: Advertises all of the router's own VPC subnets. This excludes any routes learned for subnets that use VPC Network Peering. Note that this field can only be populated if advertise_mode is CUSTOM and overrides the list defined for the router (in the "bgp" message). These groups are advertised in addition to any specified prefixes. Leave this field blank to advertise no custom groups. Values: `ALL_PEER_VPC_SUBNETS`, `ALL_SUBNETS`, `ALL_VPC_SUBNETS`. |
| `advertisedIpRanges` | `array<RouterAdvertisedIpRange>` | User-specified list of individual IP ranges to advertise in custom mode. This field can only be populated if advertise_mode is CUSTOM and overrides the list defined for the router (in the "bgp" message). These IP ranges are advertised in addition to any specified groups. Leave this field blank to advertise no custom IP ranges. |
| `advertisedRoutePriority` | integer (uint32) | The priority of routes advertised to this BGP peer. Where there is more than one matching route of maximum length, the routes with the lowest priority value win. |
| `bfd` | RouterBgpPeerBfd (definition for this version: [`RouterBgpPeerBfd` (alpha)](./compute-12.md#routerbgppeerbfd-alpha)) | BFD configuration for the BGP peering. |
| `customLearnedIpRanges` | `array<RouterBgpPeerCustomLearnedIpRange>` | A list of user-defined custom learned route IP address ranges for a BGP session. |
| `customLearnedRoutePriority` | integer (int32) | The user-defined custom learned route priority for a BGP session. This value is applied to all custom learned route ranges for the session. You can choose a value from `0` to `65335`. If you don't provide a value, Google Cloud assigns a priority of `100` to the ranges. |
| `enable` | string enum | The status of the BGP peer connection. If set to FALSE, any active session with the peer is terminated and all associated routing information is removed. If set to TRUE, the peer connection can be established with routing information. The default is TRUE. Values: `FALSE`, `TRUE`. |
| `enableIpv4` | boolean | Enable IPv4 traffic over BGP Peer. It is enabled by default if the peerIpAddress is version 4. |
| `enableIpv6` | boolean | Enable IPv6 traffic over BGP Peer. It is enabled by default if the peerIpAddress is version 6. |
| `exportPolicies` | `array<string>` | List of export policies applied to this peer, in the order they must be evaluated. The name must correspond to an existing policy that has ROUTE_POLICY_TYPE_EXPORT type. |
| `importPolicies` | `array<string>` | List of import policies applied to this peer, in the order they must be evaluated. The name must correspond to an existing policy that has ROUTE_POLICY_TYPE_IMPORT type. |
| `interfaceName` | string | Name of the interface the BGP peer is associated with. |
| `ipAddress` | string | IP address of the interface inside Google Cloud Platform. |
| `ipv4NexthopAddress` | string | IPv4 address of the interface inside Google Cloud Platform. |
| `ipv6NexthopAddress` | string | IPv6 address of the interface inside Google Cloud Platform. |
| `linkedCustomHardware` | string | The linked custom hardware resource. The URI of the custom hardware link attachment is where you will establish the BGP session from the Cloud Router. This link attachment must reside in the same subnetwork as the associated router interface. |
| `managementType` | string enum | Output only. \[Output Only\] The resource that configures and manages this BGP peer. - MANAGED_BY_USER is the default value and can be managed by you or other users - MANAGED_BY_ATTACHMENT is a BGP peer that is configured and managed by Cloud Interconnect, specifically by an InterconnectAttachment of type PARTNER. Google automatically creates, updates, and deletes this type of BGP peer when the PARTNER InterconnectAttachment is created, updated, or deleted. Values: `MANAGED_BY_ATTACHMENT`, `MANAGED_BY_USER`. |
| `md5AuthenticationKeyName` | string | Present if MD5 authentication is enabled for the peering. Must be the name of one of the entries in the Router.md5_authentication_keys. The field must comply with RFC1035. |
| `name` | string | Name of this BGP peer. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `peerAsn` | integer (uint32) | Peer BGP Autonomous System Number (ASN). Each BGP interface may use a different value. |
| `peerIpAddress` | string | IP address of the BGP interface outside Google Cloud Platform. |
| `peerIpv4NexthopAddress` | string | IPv4 address of the BGP interface outside Google Cloud Platform. |
| `peerIpv6NexthopAddress` | string | IPv6 address of the BGP interface outside Google Cloud Platform. |
| `routerApplianceInstance` | string | URI of the VM instance that is used as third-party router appliances such as Next Gen Firewalls, Virtual Routers, or Router Appliances. The VM instance must be located in zones contained in the same region as this Cloud Router. The VM instance is the peer side of the BGP session. |

## Notes

- Generated from the Discovery document(s) v1, preview, beta, alpha of `compute` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/compute.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.v1.json, preview (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.preview.json, beta (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.beta.json, alpha (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Fields of an inline object (a field whose Discovery definition has its own `properties`) are listed as `parent.child` rows below the parent row; `[]` marks the elements of an array, for example `access[].role`.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `RolloutRolloutEntityOrchestratedEntity.orchestrationSource`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `ReservationSlot.physicalTopology` (v1, preview, beta, alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ResourcePolicySnapshotSchedulePolicyRetentionPolicy.onPolicySwitch` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ResourceStatus.consumedReservation` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ResourceStatus.consumedReservationBlock` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://compute.googleapis.com/$discovery/rest?version=v1, https://compute.googleapis.com/$discovery/rest?version=preview, https://compute.googleapis.com/$discovery/rest?version=beta, https://compute.googleapis.com/$discovery/rest?version=alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
