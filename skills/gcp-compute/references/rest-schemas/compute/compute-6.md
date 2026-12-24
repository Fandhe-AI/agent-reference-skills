---
source:
  - https://compute.googleapis.com/$discovery/rest?version=v1
  - https://compute.googleapis.com/$discovery/rest?version=preview
  - https://compute.googleapis.com/$discovery/rest?version=beta
  - https://compute.googleapis.com/$discovery/rest?version=alpha
---

# Compute Engine API message schemas (compute) (part 6/15)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/compute/`.

### `InstanceGroupManagerResizeRequest` (beta)

- InstanceGroupManagerResizeRequest represents a request to create a number of VMs: either immediately or by queuing the request for the specified time. This resize request is nested under InstanceGroupManager and the VMs created by this request are added to the owning InstanceGroupManager.
- Version: beta

### `InstanceGroupManagerResizeRequestStatus`

- Version: v1 (same fields in preview, beta)

### `InstanceGroupManagerResizeRequestStatus` (alpha)

- Version: alpha

### `InstanceGroupManagerResizeRequestStatusLastAttempt`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerResizeRequestsListResponse`

- \[Output Only\] A list of resize requests.
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerResourcePolicies`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerStandbyPolicy`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerStatusAcceleratorTopology`

- Version: v1 (same fields in preview, alpha)

### `InstanceGroupManagerStatusAcceleratorTopology` (beta)

- Version: beta

### `InstanceGroupManagerStatusAcceleratorTopologyAcceleratorTopologyStateDetails`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerStatusAllInstancesConfig`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerStatusBulkInstanceOperation`

- Bulk instance operation is the creation of VMs in a MIG when the targetSizePolicy.mode is set to BULK.
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerStatusBulkInstanceOperationLastProgressCheck`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerStatusInstanceStatusSummary`

- The list of instance statuses and the number of instances in this managed instance group that have the status. For more information about how to interpret each status check the instance lifecycle documentation. Currently only shown for TPU MIGs.
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerStatusStateful`

- Version: v1 (same fields in preview)

### `InstanceGroupManagerStatusStateful` (beta)

- Version: beta (same fields in alpha)

### `InstanceGroupManagerStatusStatefulPerInstanceConfigs`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerStatusVersionTarget`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerTargetSizePolicy`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerUpdatePolicy`

- Version: v1

### `InstanceGroupManagerUpdatePolicy` (beta)

- Version: beta (same fields in alpha)

### `InstanceGroupManagerUpdatePolicy` (preview)

- Version: preview

### `InstanceGroupManagerVersion`

- Version: v1 (same fields in preview, beta)

### `InstanceGroupManagerVersion` (alpha)

- Version: alpha

### `InstanceGroupManagersAbandonInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagersApplyUpdatesRequest`

- InstanceGroupManagers.applyUpdatesToInstances
- Version: v1

### `InstanceGroupManagersApplyUpdatesRequest` (alpha)

- InstanceGroupManagers.applyUpdatesToInstances
- Version: alpha

### `InstanceGroupManagersApplyUpdatesRequest` (preview)

- InstanceGroupManagers.applyUpdatesToInstances
- Version: preview (same fields in beta)

### `InstanceGroupManagersConfigureAcceleratorTopologiesRequest`

- InstanceGroupManagers.ConfigureAcceleratorTopologies
- Version: beta (same fields in alpha)

### `InstanceGroupManagersConfigureAcceleratorTopologiesRequestAcceleratorTopologyConfiguration`

- Configuration for a single accelerator topology.
- Version: beta (same fields in alpha)

### `InstanceGroupManagersCreateInstancesRequest`

- InstanceGroupManagers.createInstances
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagersDeleteInstancesRequest`

- Version: v1 (same fields in preview, beta)

### `InstanceGroupManagersDeleteInstancesRequest` (alpha)

- Version: alpha

### `InstanceGroupManagersDeletePerInstanceConfigsReq`

- InstanceGroupManagers.deletePerInstanceConfigs
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagersGetAvailableAcceleratorTopologiesResponse`

- Version: beta (same fields in alpha)

### `InstanceGroupManagersGetAvailableAcceleratorTopologiesResponseAcceleratorTopologyInfo`

- Version: beta (same fields in alpha)

### `InstanceGroupManagersGetAvailableAcceleratorTopologiesResponseAcceleratorTopologyState`

- Specifies the topology state
- Version: beta (same fields in alpha)

### `InstanceGroupManagersListErrorsResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagersListManagedInstancesResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagersListPerInstanceConfigsResp`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagersPatchPerInstanceConfigsReq`

- InstanceGroupManagers.patchPerInstanceConfigs
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagersRecreateInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagersResizeAdvancedRequest`

- Version: beta

### `InstanceGroupManagersResizeAdvancedRequest` (alpha)

- Version: alpha

### `InstanceGroupManagersResumeInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagersScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagersSetAutoHealingRequest`

- Version: beta (same fields in alpha)

### `InstanceGroupManagersSetInstanceTemplateRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagersSetTargetPoolsRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagersStartInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagersStopInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagersSuspendInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagersUpdatePerInstanceConfigsReq`

- InstanceGroupManagers.updatePerInstanceConfigs
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupsAddInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupsListInstances`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupsListInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupsRemoveInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupsSetNamedPortsRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceList`

- Contains a list of instances.
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceListReferrers`

- Contains a list of instance referrers.
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceManagedByIgmError`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceManagedByIgmErrorInstanceActionDetails`

- Version: v1 (same fields in preview)

### `InstanceManagedByIgmErrorInstanceActionDetails` (alpha)

- Version: alpha

### `InstanceManagedByIgmErrorInstanceActionDetails` (beta)

- Version: beta

### `InstanceManagedByIgmErrorManagedInstanceError`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceManagementInterface`

- Represents Out-of-Band (OOB) Host Management Interface configuration details for direct host control.
- Version: alpha

### `InstanceManagementInterfaceAuthenticationConfig`

- Authentication configuration for the management interface, typically using mTLS.
- Version: alpha

### `InstanceMoveRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceParams`

- Additional instance params.
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceProperties`

- Version: v1

### `InstanceProperties` (alpha)

- Version: alpha

### `InstanceProperties` (beta)

- Version: beta

### `InstanceProperties` (preview)

- Version: preview

### `InstancePropertiesPatch`

- Represents the change that you want to make to the instance properties.
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceReference`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceSettings`

- Represents a Instance Settings resource. You can use instance settings to configure default settings for Compute Engine VM instances. For example, you can use it to configure default machine type of Compute Engine VM instances.
- Version: v1 (same fields in preview, beta)

### `InstanceSettings` (alpha)

- Represents a Instance Settings resource. You can use instance settings to configure default settings for Compute Engine VM instances. For example, you can use it to configure default machine type of Compute Engine VM instances.
- Version: alpha

### `InstanceSettingsMetadata`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceTemplate`

- Represents an Instance Template resource. Google Compute Engine has two Instance Template resources: \* Global \* Regional You can reuse a global instance template in different regions whereas you can use a regional instance template in a specified region only. If you want to reduce cross-region dependency or achieve data residency, use a regional instance template. To create VMs, managed instance groups, and reservations, you can use either global or regional instance templates. For more information, readInstance Templates.
- Version: v1 (same fields in preview, beta)

### `InstanceTemplate` (alpha)

- Represents an Instance Template resource. Google Compute Engine has two Instance Template resources: \* Global \* Regional You can reuse a global instance template in different regions whereas you can use a regional instance template in a specified region only. If you want to reduce cross-region dependency or achieve data residency, use a regional instance template. To create VMs, managed instance groups, and reservations, you can use either global or regional instance templates. For more information, readInstance Templates.
- Version: alpha

### `InstanceTemplateAggregatedList`

- Contains a list of InstanceTemplatesScopedList.
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceTemplateList`

- A list of instance templates.
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceTemplatesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceWithNamedPorts`

- Version: v1 (same fields in preview, beta, alpha)

### `InstancesAddResourcePoliciesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstancesBulkInsertOperationMetadata`

- Version: v1 (same fields in preview, beta, alpha)

### `InstancesGetEffectiveFirewallsResponse`

- Version: v1 (same fields in preview)

### `InstancesGetEffectiveFirewallsResponse` (beta)

- Version: beta (same fields in alpha)

### `InstancesGetEffectiveFirewallsResponseEffectiveFirewallPolicy`

- Version: v1 (same fields in preview, beta, alpha)

### `InstancesGetEffectiveFirewallsResponseOrganizationFirewallPolicy`

- A pruned SecurityPolicy containing ID and any applicable firewall rules.
- Version: beta (same fields in alpha)

### `InstancesRemoveResourcePoliciesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstancesReportHostAsFaultyRequest`

- Version: v1 (same fields in preview, beta)

### `InstancesReportHostAsFaultyRequest` (alpha)

- Version: alpha

### `InstancesReportHostAsFaultyRequestFaultReason`

- Version: v1 (same fields in preview, beta, alpha)

### `InstancesResumeRequest`

- Version: beta (same fields in alpha)

### `InstancesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `InstancesSetLabelsRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstancesSetMachineResourcesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstancesSetMachineTypeRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstancesSetMinCpuPlatformRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstancesSetNameRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstancesSetSecurityPolicyRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstancesSetServiceAccountRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InstancesStartWithEncryptionKeyRequest`

- Version: v1 (same fields in preview, beta)

### `InstancesStartWithEncryptionKeyRequest` (alpha)

- Version: alpha

### `InstancesTroubleshootOperationMetadata`

- \[Output Only\] Operation metadata for instances.troubleshoot.
- Version: preview

### `InstancesTroubleshootRequest`

- Request message for instances.troubleshoot.
- Version: preview

### `InstantSnapshot`

- Represents a InstantSnapshot resource. You can use instant snapshots to create disk rollback points quickly..
- Version: v1 (same fields in preview, beta)

### `InstantSnapshot` (alpha)

- Represents a InstantSnapshot resource. You can use instant snapshots to create disk rollback points quickly..
- Version: alpha

### `InstantSnapshotAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `InstantSnapshotGroup`

- Represents an InstantSnapshotGroup resource. An instant snapshot group is a set of instant snapshots that represents a point in time state of a consistency group.
- Version: v1 (same fields in preview, beta, alpha)

### `InstantSnapshotGroupParameters`

- Version: v1 (same fields in preview, beta, alpha)

### `InstantSnapshotGroupResourceStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `InstantSnapshotGroupSourceInfo`

- Version: v1 (same fields in preview, beta, alpha)

### `InstantSnapshotList`

- Contains a list of InstantSnapshot resources.
- Version: v1 (same fields in preview, beta, alpha)

### `InstantSnapshotParams`

- Additional instant snapshot params.
- Version: v1 (same fields in preview, beta, alpha)

### `InstantSnapshotResourceStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `InstantSnapshotsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `Int64RangeMatch`

- HttpRouteRuleMatch criteria for field values that must stay within the specified integer range.
- Version: v1 (same fields in preview, beta, alpha)

### `Interconnect`

- Represents an Interconnect resource. An Interconnect resource is a dedicated connection between the Google Cloud network and your on-premises network. For more information, read the Dedicated Interconnect Overview.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectApplicationAwareInterconnect`

- Configuration information for application awareness on this Cloud Interconnect.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectApplicationAwareInterconnectBandwidthPercentage`

- Specify bandwidth percentages \[1-100\] for various traffic classes in BandwidthPercentagePolicy. The sum of all percentages must equal 100. All traffic classes must have a percentage value specified.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectApplicationAwareInterconnectBandwidthPercentagePolicy`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectApplicationAwareInterconnectStrictPriorityPolicy`

- Specify configuration for StrictPriorityPolicy.
- Version: v1 (same fields in preview, beta, alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `InterconnectAttachment`

- Represents an Interconnect Attachment (VLAN) resource. You can use Interconnect attachments (VLANS) to connect your Virtual Private Cloud networks to your on-premises networks through an Interconnect. For more information, read Creating VLAN Attachments.
- Version: v1 (same fields in preview, beta)

### Shape of `InstanceGroupManagerResizeRequest` (beta)

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "count": "integer (int32)",
  "creationTimestamp": "string",
  "description": "string",
  "id": "string (uint64)",
  "instances": "array<PerInstanceConfig>",
  "kind": "string",
  "name": "string",
  "region": "string",
  "requestedRunDuration": "Duration",
  "resizeBy": "integer (int32)",
  "selfLink": "string",
  "selfLinkWithId": "string",
  "state": "string enum",
  "status": "InstanceGroupManagerResizeRequestStatus",
  "zone": "string"
}
```

### Example `InstanceGroupManagerResizeRequest` value (beta)

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). Deprecated fields are left out (`count`; see the table and Notes).

```json
{
  "creationTimestamp": "",
  "description": "",
  "id": "0",
  "instances": [],
  "kind": "",
  "name": "",
  "region": "",
  "requestedRunDuration": {},
  "resizeBy": 0,
  "selfLink": "",
  "selfLinkWithId": "",
  "state": "ACCEPTED",
  "status": {},
  "zone": ""
}
```

## Options / Props

### `InstanceGroupManagerResizeRequest` (beta) fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | This field is deprecated, please use resize_by instead. The count of instances to create as part of this resize request. REST JSON field name of the replacement (a separate field with its own type; see its row): `resizeBy` (`resize_by` in the description). |
| `creationTimestamp` | string | Output only. The creation timestamp for this resize request inRFC3339 text format. |
| `description` | string | An optional description of this resource. |
| `id` | string (uint64) | Output only. A unique identifier for this resource type. The server generates this identifier. |
| `instances` | `array<PerInstanceConfig>` | The names of instances to be created by this resize request. The number of names specified determines the number of instances to create. The group's target size will be increased by this number. This field cannot be used together with 'resize_by'. |
| `kind` | string | Output only. The resource type, which is alwayscompute#instanceGroupManagerResizeRequest for resize requests. |
| `name` | string | The name of this resize request. The name must be 1-63 characters long, and comply withRFC1035. |
| `region` | string | Output only. The URL of a region where the resize request is located. Populated only for regional resize requests. |
| `requestedRunDuration` | Duration | Requested run duration for instances that will be created by this request. At the end of the run duration instance will be deleted. |
| `resizeBy` | integer (int32) | The number of instances to be created by this resize request. The group's target size will be increased by this number. This field cannot be used together with 'instances'. |
| `selfLink` | string | Output only. The URL for this resize request. The server defines this URL. |
| `selfLinkWithId` | string | Output only. Server-defined URL for this resource with the resource id. |
| `state` | string enum | Output only. Current state of the request. Values: `ACCEPTED`, `CANCELLED`, `CREATING`, `FAILED`, `PROVISIONING` (deprecated, see Notes), `STATE_UNSPECIFIED`, `SUCCEEDED`. |
| `status` | InstanceGroupManagerResizeRequestStatus (definition for this version: [`InstanceGroupManagerResizeRequestStatus` (v1, preview, beta)](#instancegroupmanagerresizerequeststatus)) | Output only. Status of the request. |
| `zone` | string | Output only. The URL of a zone where the resize request is located. Populated only for zonal resize requests. |

### `InstanceGroupManagerResizeRequestStatus` fields

| Field | Type | Description |
|---|---|---|
| `error` | object | Output only. Fatal errors encountered during the queueing or provisioning phases of the ResizeRequest that caused the transition to the FAILED state. Contrary to the last_attempt errors, this field is final and errors are never removed from here, as the ResizeRequest is not going to retry. |
| `error.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `error.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `error.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `error.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `error.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `error.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `error.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `error.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `error.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |
| `lastAttempt` | InstanceGroupManagerResizeRequestStatusLastAttempt | Output only. Information about the last attempt to fulfill the request. The value is temporary since the ResizeRequest can retry, as long as it's still active and the last attempt value can either be cleared or replaced with a different error. Since ResizeRequest retries infrequently, the value may be stale and no longer show an active problem. The value is cleared when ResizeRequest transitions to the final state (becomes inactive). If the final state is FAILED the error describing it will be stored in the "error" field only. |

### `InstanceGroupManagerResizeRequestStatus` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `error` | object | Output only. Fatal errors encountered during the queueing or provisioning phases of the ResizeRequest that caused the transition to the FAILED state. Contrary to the last_attempt errors, this field is final and errors are never removed from here, as the ResizeRequest is not going to retry. |
| `error.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `error.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `error.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `error.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `error.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `error.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `error.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `error.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `error.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |
| `lastAttempt` | InstanceGroupManagerResizeRequestStatusLastAttempt | Output only. Information about the last attempt to fulfill the request. The value is temporary since the ResizeRequest can retry, as long as it's still active and the last attempt value can either be cleared or replaced with a different error. Since ResizeRequest retries infrequently, the value may be stale and no longer show an active problem. The value is cleared when ResizeRequest transitions to the final state (becomes inactive). If the final state is FAILED the error describing it will be stored in the "error" field only. |
| `queuingPolicy` | QueuingPolicy | Output only. This field is deprecated, setting queueing policy is no longer supported. Constraints for the time when the instances start provisioning. Always exposed as absolute time. |

### `InstanceGroupManagerResizeRequestStatusLastAttempt` fields

| Field | Type | Description |
|---|---|---|
| `error` | object | Output only. Errors that prevented the ResizeRequest to be fulfilled. |
| `error.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `error.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `error.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `error.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `error.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `error.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `error.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `error.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `error.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |

### `InstanceGroupManagerResizeRequestsListResponse` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Output only. Unique identifier for the resource; defined by the server. |
| `items` | `array<InstanceGroupManagerResizeRequest>` (definitions by version: [`InstanceGroupManagerResizeRequest` (v1, preview)](./compute-5.md#instancegroupmanagerresizerequest), [`InstanceGroupManagerResizeRequest` (beta)](#instancegroupmanagerresizerequest-beta), [`InstanceGroupManagerResizeRequest` (alpha)](./compute-5.md#instancegroupmanagerresizerequest-alpha)) | A list of resize request resources. |
| `kind` | string | Output only. Type of the resource. Alwayscompute#instanceGroupManagerResizeRequestList for a list of resize requests. |
| `nextPageToken` | string | Output only. This token allows you to get the next page of results for list requests. If the number of results is larger than maxResults, use thenextPageToken as a value for the query parameterpageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. Server-defined URL for this resource. |
| `warning` | object | Output only. Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstanceGroupManagerResourcePolicies` fields

| Field | Type | Description |
|---|---|---|
| `workloadPolicy` | string | The URL of the workload policy that is specified for this managed instance group. It can be a full or partial URL. For example, the following are all valid URLs to a workload policy: - https://www.googleapis.com/compute/v1/projects/project/regions/region/resourcePolicies/resourcePolicy - projects/project/regions/region/resourcePolicies/resourcePolicy - regions/region/resourcePolicies/resourcePolicy |

### `InstanceGroupManagerStandbyPolicy` fields

| Field | Type | Description |
|---|---|---|
| `initialDelaySec` | integer (int32) | Specifies the number of seconds that the MIG should wait to suspend or stop a VM after that VM was created. The initial delay gives the initialization script the time to prepare your VM for a quick scale out. The value of initial delay must be between 0 and 3600 seconds. The default value is 0. |
| `mode` | string enum | Defines how a MIG resumes or starts VMs from a standby pool when the group scales out. The default mode is `MANUAL`. Values: `MANUAL`, `SCALE_OUT_POOL`. |

### `InstanceGroupManagerStatus` fields

| Field | Type | Description |
|---|---|---|
| `allInstancesConfig` | InstanceGroupManagerStatusAllInstancesConfig | Output only. Status of all-instances configuration on the group. |
| `appliedAcceleratorTopologies` | `array<InstanceGroupManagerStatusAcceleratorTopology>` (definitions by version: [`InstanceGroupManagerStatusAcceleratorTopology` (v1, preview, alpha)](#instancegroupmanagerstatusacceleratortopology), [`InstanceGroupManagerStatusAcceleratorTopology` (beta)](#instancegroupmanagerstatusacceleratortopology-beta)) | Output only. The accelerator topology applied to this MIG. Currently only one accelerator topology is supported. |
| `autoscaler` | string | Output only. The URL of theAutoscaler that targets this instance group manager. |
| `bulkInstanceOperation` | InstanceGroupManagerStatusBulkInstanceOperation | Output only. The status of bulk instance operation. |
| `currentInstanceStatuses` | InstanceGroupManagerStatusInstanceStatusSummary | Output only. The list of instance statuses and the number of instances in this managed instance group that have the status. Currently only shown for TPU MIGs |
| `isStable` | boolean | Output only. A bit indicating whether the managed instance group is in a stable state. A stable state means that: none of the instances in the managed instance group is currently undergoing any type of change (for example, creation, restart, or deletion); no future changes are scheduled for instances in the managed instance group; and the managed instance group itself is not being modified. |
| `stateful` | InstanceGroupManagerStatusStateful (definitions by version: [`InstanceGroupManagerStatusStateful` (v1, preview)](#instancegroupmanagerstatusstateful), [`InstanceGroupManagerStatusStateful` (beta, alpha)](#instancegroupmanagerstatusstateful-beta)) | Output only. Stateful status of the given Instance Group Manager. |
| `versionTarget` | InstanceGroupManagerStatusVersionTarget | Output only. A status of consistency of Instances' versions with their target version specified by version field on Instance Group Manager. |

### `InstanceGroupManagerStatusAcceleratorTopology` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopology` | string | Output only. Topology in the format of: "16x16", "4x4x4", etc. The value is the same as configured in the WorkloadPolicy. |
| `state` | string enum | Output only. The state of the accelerator topology. Values: `ACTIVATING`, `ACTIVE`, `ACTIVE_DEGRADED`, `DEACTIVATING`, `FAILED`, `INCOMPLETE`, `REACTIVATING`. |
| `stateDetails` | InstanceGroupManagerStatusAcceleratorTopologyAcceleratorTopologyStateDetails | Output only. The result of the latest accelerator topology state check. |

### `InstanceGroupManagerStatusAcceleratorTopology` (beta) fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopology` | string | Output only. Topology in the format of: "16x16", "4x4x4", etc. The value is the same as configured in the WorkloadPolicy. |
| `state` | string enum | Output only. The state of the accelerator topology. Values: `ACTIVATING`, `ACTIVE`, `DEACTIVATING`, `FAILED`, `INCOMPLETE`, `REACTIVATING`. |
| `stateDetails` | InstanceGroupManagerStatusAcceleratorTopologyAcceleratorTopologyStateDetails | Output only. The result of the latest accelerator topology state check. |

### `InstanceGroupManagerStatusAcceleratorTopologyAcceleratorTopologyStateDetails` fields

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
| `timestamp` | string (google-datetime) | Output only. Timestamp is shown only if there is an error. The field has // RFC3339 // text format. |

### `InstanceGroupManagerStatusAllInstancesConfig` fields

| Field | Type | Description |
|---|---|---|
| `currentRevision` | string | Output only. Current all-instances configuration revision. This value is in RFC3339 text format. |
| `effective` | boolean | Output only. A bit indicating whether this configuration has been applied to all managed instances in the group. |

### `InstanceGroupManagerStatusBulkInstanceOperation` fields

| Field | Type | Description |
|---|---|---|
| `inProgress` | boolean | Output only. Informs whether bulk instance operation is in progress. |
| `lastProgressCheck` | InstanceGroupManagerStatusBulkInstanceOperationLastProgressCheck | Output only. Information from the last progress check of bulk instance operation. |

### `InstanceGroupManagerStatusBulkInstanceOperationLastProgressCheck` fields

| Field | Type | Description |
|---|---|---|
| `error` | object | Output only. Errors encountered during bulk instance operation. |
| `error.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `error.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `error.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `error.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `error.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `error.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `error.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `error.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `error.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |
| `timestamp` | string (google-datetime) | Output only. Timestamp of the last progress check of bulk instance operation. Timestamp is in RFC3339 text format. |

### `InstanceGroupManagerStatusInstanceStatusSummary` fields

| Field | Type | Description |
|---|---|---|
| `deprovisioning` | integer (int32) | Output only. The number of instances in the managed instance group that have DEPROVISIONING status. |
| `nonExistent` | integer (int32) | Output only. The number of instances that have not been created yet or have been deleted. Includes only instances that would be shown in the listManagedInstances method and not all instances that have been deleted in the lifetime of the MIG. Does not include FlexStart instances that are waiting for the resources availability, they are considered as 'pending'. |
| `pending` | integer (int32) | Output only. The number of instances in the managed instance group that have PENDING status, that is FlexStart instances that are waiting for resources. Instances that do not exist because of the other reasons are counted as 'non_existent'. |
| `pendingStop` | integer (int32) | Output only. The number of instances in the managed instance group that have PENDING_STOP status. |
| `provisioning` | integer (int32) | Output only. The number of instances in the managed instance group that have PROVISIONING status. |
| `repairing` | integer (int32) | Output only. The number of instances in the managed instance group that have REPAIRING status. |
| `running` | integer (int32) | Output only. The number of instances in the managed instance group that have RUNNING status. |
| `staging` | integer (int32) | Output only. The number of instances in the managed instance group that have STAGING status. |
| `stopped` | integer (int32) | Output only. The number of instances in the managed instance group that have STOPPED status. |
| `stopping` | integer (int32) | Output only. The number of instances in the managed instance group that have STOPPING status. |
| `suspended` | integer (int32) | Output only. The number of instances in the managed instance group that have SUSPENDED status. |
| `suspending` | integer (int32) | Output only. The number of instances in the managed instance group that have SUSPENDING status. |
| `terminated` | integer (int32) | Output only. The number of instances in the managed instance group that have TERMINATED status. |

### `InstanceGroupManagerStatusStateful` fields

| Field | Type | Description |
|---|---|---|
| `hasStatefulConfig` | boolean | Output only. A bit indicating whether the managed instance group has stateful configuration, that is, if you have configured any items in a stateful policy or in per-instance configs. The group might report that it has no stateful configuration even when there is still some preserved state on a managed instance, for example, if you have deleted all PICs but not yet applied those deletions. |
| `perInstanceConfigs` | InstanceGroupManagerStatusStatefulPerInstanceConfigs | Output only. Status of per-instance configurations on the instances. |

### `InstanceGroupManagerStatusStateful` (beta) fields

| Field | Type | Description |
|---|---|---|
| `hasStatefulConfig` | boolean | Output only. A bit indicating whether the managed instance group has stateful configuration, that is, if you have configured any items in a stateful policy or in per-instance configs. The group might report that it has no stateful configuration even when there is still some preserved state on a managed instance, for example, if you have deleted all PICs but not yet applied those deletions. |
| `isStateful` | boolean | Output only. A bit indicating whether the managed instance group has stateful configuration, that is, if you have configured any items in a stateful policy or in per-instance configs. The group might report that it has no stateful configuration even when there is still some preserved state on a managed instance, for example, if you have deleted all PICs but not yet applied those deletions. This field is deprecated in favor of has_stateful_config. REST JSON field name of the replacement (a separate field with its own type; see its row): `hasStatefulConfig` (`has_stateful_config` in the description). |
| `perInstanceConfigs` | InstanceGroupManagerStatusStatefulPerInstanceConfigs | Output only. Status of per-instance configurations on the instances. |

### `InstanceGroupManagerStatusStatefulPerInstanceConfigs` fields

| Field | Type | Description |
|---|---|---|
| `allEffective` | boolean | Output only. A bit indicating if all of the group's per-instance configurations (listed in the output of a listPerInstanceConfigs API call) have status EFFECTIVE or there are no per-instance-configs. |

### `InstanceGroupManagerStatusVersionTarget` fields

| Field | Type | Description |
|---|---|---|
| `isReached` | boolean | Output only. A bit indicating whether version target has been reached in this managed instance group, i.e. all instances are in their target version. Instances' target version are specified byversion field on Instance Group Manager. |

### `InstanceGroupManagerTargetSizePolicy` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | The mode of target size policy based on which the MIG creates its VMs individually or all at once. Values: `BULK`, `INDIVIDUAL`, `UNSPECIFIED_MODE`. |

### `InstanceGroupManagerUpdatePolicy` fields

| Field | Type | Description |
|---|---|---|
| `instanceRedistributionType` | string enum | The instance redistribution policy for regional managed instance groups. Valid values are: - PROACTIVE (default): The group attempts to maintain an even distribution of VM instances across zones in the region. - NONE: For non-autoscaled groups, proactive redistribution is disabled. Values: `NONE`, `PROACTIVE`. |
| `maxSurge` | FixedOrPercent | The maximum number of instances that can be created above the specifiedtargetSize during the update process. This value can be either a fixed number or, if the group has 10 or more instances, a percentage. If you set a percentage, the number of instances is rounded if necessary. The default value for maxSurge is a fixed value equal to the number of zones in which the managed instance group operates. At least one of either maxSurge ormaxUnavailable must be greater than 0. Learn more about maxSurge. |
| `maxUnavailable` | FixedOrPercent | The maximum number of instances that can be unavailable during the update process. An instance is considered available if all of the following conditions are satisfied: - The instance's status is RUNNING. - If there is a health check on the instance group, the instance's health check status must be HEALTHY at least once. If there is no health check on the group, then the instance only needs to have a status of RUNNING to be considered available. This value can be either a fixed number or, if the group has 10 or more instances, a percentage. If you set a percentage, the number of instances is rounded if necessary. The default value formaxUnavailable is a fixed value equal to the number of zones in which the managed instance group operates. At least one of either maxSurge ormaxUnavailable must be greater than 0. Learn more about maxUnavailable. |
| `minimalAction` | string enum | Minimal action to be taken on an instance. Use this option to minimize disruption as much as possible or to apply a more disruptive action than is necessary. - To limit disruption as much as possible, set the minimal action toREFRESH. If your update requires a more disruptive action, Compute Engine performs the necessary action to execute the update. - To apply a more disruptive action than is strictly necessary, set the minimal action to RESTART or REPLACE. For example, Compute Engine does not need to restart a VM to change its metadata. But if your application reads instance metadata only when a VM is restarted, you can set the minimal action to RESTART in order to pick up metadata changes. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`. |
| `mostDisruptiveAllowedAction` | string enum | Most disruptive action that is allowed to be taken on an instance. You can specify either NONE to forbid any actions,REFRESH to avoid restarting the VM and to limit disruption as much as possible. RESTART to allow actions that can be applied without instance replacing or REPLACE to allow all possible actions. If the Updater determines that the minimal update action needed is more disruptive than most disruptive allowed action you specify it will not perform the update at all. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`. |
| `replacementMethod` | string enum | What action should be used to replace instances. See minimal_action.REPLACE Values: `RECREATE`, `SUBSTITUTE`. |
| `type` | string enum | The type of update process. You can specify either PROACTIVE so that the MIG automatically updates VMs to the latest configurations orOPPORTUNISTIC so that you can select the VMs that you want to update. Values: `OPPORTUNISTIC`, `PROACTIVE`. |

### `InstanceGroupManagerUpdatePolicy` (beta) fields

| Field | Type | Description |
|---|---|---|
| `allowedActions` | `array<string enum>` | Actions that are allowed to update instances within MIG. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `instanceRedistributionType` | string enum | The instance redistribution policy for regional managed instance groups. Valid values are: - PROACTIVE (default): The group attempts to maintain an even distribution of VM instances across zones in the region. - NONE: For non-autoscaled groups, proactive redistribution is disabled. Values: `NONE`, `PROACTIVE`. |
| `maxSurge` | FixedOrPercent | The maximum number of instances that can be created above the specifiedtargetSize during the update process. This value can be either a fixed number or, if the group has 10 or more instances, a percentage. If you set a percentage, the number of instances is rounded if necessary. The default value for maxSurge is a fixed value equal to the number of zones in which the managed instance group operates. At least one of either maxSurge ormaxUnavailable must be greater than 0. Learn more about maxSurge. |
| `maxUnavailable` | FixedOrPercent | The maximum number of instances that can be unavailable during the update process. An instance is considered available if all of the following conditions are satisfied: - The instance's status is RUNNING. - If there is a health check on the instance group, the instance's health check status must be HEALTHY at least once. If there is no health check on the group, then the instance only needs to have a status of RUNNING to be considered available. This value can be either a fixed number or, if the group has 10 or more instances, a percentage. If you set a percentage, the number of instances is rounded if necessary. The default value formaxUnavailable is a fixed value equal to the number of zones in which the managed instance group operates. At least one of either maxSurge ormaxUnavailable must be greater than 0. Learn more about maxUnavailable. |
| `minReadySec` | integer (int32) | Minimum number of seconds to wait for after a newly created instance becomes available. This value must be from range \[0, 3600\]. |
| `minimalAction` | string enum | Minimal action to be taken on an instance. Use this option to minimize disruption as much as possible or to apply a more disruptive action than is necessary. - To limit disruption as much as possible, set the minimal action toREFRESH. If your update requires a more disruptive action, Compute Engine performs the necessary action to execute the update. - To apply a more disruptive action than is strictly necessary, set the minimal action to RESTART or REPLACE. For example, Compute Engine does not need to restart a VM to change its metadata. But if your application reads instance metadata only when a VM is restarted, you can set the minimal action to RESTART in order to pick up metadata changes. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `mostDisruptiveAllowedAction` | string enum | Most disruptive action that is allowed to be taken on an instance. You can specify either NONE to forbid any actions,REFRESH to avoid restarting the VM and to limit disruption as much as possible. RESTART to allow actions that can be applied without instance replacing or REPLACE to allow all possible actions. If the Updater determines that the minimal update action needed is more disruptive than most disruptive allowed action you specify it will not perform the update at all. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `replacementMethod` | string enum | What action should be used to replace instances. See minimal_action.REPLACE Values: `RECREATE`, `SUBSTITUTE`. |
| `type` | string enum | The type of update process. You can specify either PROACTIVE so that the MIG automatically updates VMs to the latest configurations orOPPORTUNISTIC so that you can select the VMs that you want to update. Values: `OPPORTUNISTIC`, `PROACTIVE`. |

### `InstanceGroupManagerUpdatePolicy` (preview) fields

| Field | Type | Description |
|---|---|---|
| `allowedActions` | `array<string enum>` | Actions that are allowed to update instances within MIG. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `instanceRedistributionType` | string enum | The instance redistribution policy for regional managed instance groups. Valid values are: - PROACTIVE (default): The group attempts to maintain an even distribution of VM instances across zones in the region. - NONE: For non-autoscaled groups, proactive redistribution is disabled. Values: `NONE`, `PROACTIVE`. |
| `maxSurge` | FixedOrPercent | The maximum number of instances that can be created above the specifiedtargetSize during the update process. This value can be either a fixed number or, if the group has 10 or more instances, a percentage. If you set a percentage, the number of instances is rounded if necessary. The default value for maxSurge is a fixed value equal to the number of zones in which the managed instance group operates. At least one of either maxSurge ormaxUnavailable must be greater than 0. Learn more about maxSurge. |
| `maxUnavailable` | FixedOrPercent | The maximum number of instances that can be unavailable during the update process. An instance is considered available if all of the following conditions are satisfied: - The instance's status is RUNNING. - If there is a health check on the instance group, the instance's health check status must be HEALTHY at least once. If there is no health check on the group, then the instance only needs to have a status of RUNNING to be considered available. This value can be either a fixed number or, if the group has 10 or more instances, a percentage. If you set a percentage, the number of instances is rounded if necessary. The default value formaxUnavailable is a fixed value equal to the number of zones in which the managed instance group operates. At least one of either maxSurge ormaxUnavailable must be greater than 0. Learn more about maxUnavailable. |
| `minimalAction` | string enum | Minimal action to be taken on an instance. Use this option to minimize disruption as much as possible or to apply a more disruptive action than is necessary. - To limit disruption as much as possible, set the minimal action toREFRESH. If your update requires a more disruptive action, Compute Engine performs the necessary action to execute the update. - To apply a more disruptive action than is strictly necessary, set the minimal action to RESTART or REPLACE. For example, Compute Engine does not need to restart a VM to change its metadata. But if your application reads instance metadata only when a VM is restarted, you can set the minimal action to RESTART in order to pick up metadata changes. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `mostDisruptiveAllowedAction` | string enum | Most disruptive action that is allowed to be taken on an instance. You can specify either NONE to forbid any actions,REFRESH to avoid restarting the VM and to limit disruption as much as possible. RESTART to allow actions that can be applied without instance replacing or REPLACE to allow all possible actions. If the Updater determines that the minimal update action needed is more disruptive than most disruptive allowed action you specify it will not perform the update at all. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `replacementMethod` | string enum | What action should be used to replace instances. See minimal_action.REPLACE Values: `RECREATE`, `SUBSTITUTE`. |
| `type` | string enum | The type of update process. You can specify either PROACTIVE so that the MIG automatically updates VMs to the latest configurations orOPPORTUNISTIC so that you can select the VMs that you want to update. Values: `OPPORTUNISTIC`, `PROACTIVE`. |

### `InstanceGroupManagerVersion` fields

| Field | Type | Description |
|---|---|---|
| `instanceTemplate` | string | The URL of the instance template that is specified for this managed instance group. The group uses this template to create new instances in the managed instance group until the `targetSize` for this version is reached. The templates for existing instances in the group do not change unless you run recreateInstances, runapplyUpdatesToInstances, or set the group'supdatePolicy.type to PROACTIVE; in those cases, existing instances are updated until the `targetSize` for this version is reached. |
| `name` | string | Name of the version. Unique among all versions in the scope of this managed instance group. |
| `targetSize` | FixedOrPercent | Specifies the intended number of instances to be created from theinstanceTemplate. The final number of instances created from the template will be equal to: - If expressed as a fixed number, the minimum of either targetSize.fixed or instanceGroupManager.targetSize is used. - if expressed as a percent, the targetSize would be (targetSize.percent/100 \* InstanceGroupManager.targetSize) If there is a remainder, the number is rounded. If unset, this version will update any remaining instances not updated by another version. ReadStarting a canary update for more information. |

### `InstanceGroupManagerVersion` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `instanceTemplate` | string | The URL of the instance template that is specified for this managed instance group. The group uses this template to create new instances in the managed instance group until the `targetSize` for this version is reached. The templates for existing instances in the group do not change unless you run recreateInstances, runapplyUpdatesToInstances, or set the group'supdatePolicy.type to PROACTIVE; in those cases, existing instances are updated until the `targetSize` for this version is reached. |
| `name` | string | Name of the version. Unique among all versions in the scope of this managed instance group. |
| `tag` | string | Tag describing the version. Used to trigger rollout of a target version even if instance_template remains unchanged. Deprecated in favor of 'name'. |
| `targetSize` | FixedOrPercent | Specifies the intended number of instances to be created from theinstanceTemplate. The final number of instances created from the template will be equal to: - If expressed as a fixed number, the minimum of either targetSize.fixed or instanceGroupManager.targetSize is used. - if expressed as a percent, the targetSize would be (targetSize.percent/100 \* InstanceGroupManager.targetSize) If there is a remainder, the number is rounded. If unset, this version will update any remaining instances not updated by another version. ReadStarting a canary update for more information. |

### `InstanceGroupManagersAbandonInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<string>` | The URLs of one or more instances to abandon. This can be a full URL or a partial URL, such as zones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |

### `InstanceGroupManagersApplyUpdatesRequest` fields

| Field | Type | Description |
|---|---|---|
| `allInstances` | boolean | Flag to update all instances instead of specified list of "instances". If the flag is set to true then the instances may not be specified in the request. |
| `instances` | `array<string>` | The list of URLs of one or more instances for which you want to apply updates. Each URL can be a full URL or a partial URL, such aszones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |
| `minimalAction` | string enum | The minimal action that you want to perform on each instance during the update: - REPLACE: At minimum, delete the instance and create it again. - RESTART: Stop the instance and start it again. - REFRESH: Do not stop the instance and limit disruption as much as possible. - NONE: Do not disrupt the instance at all. By default, the minimum action is NONE. If your update requires a more disruptive action than you set with this flag, the necessary action is performed to execute the update. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`. |
| `mostDisruptiveAllowedAction` | string enum | The most disruptive action that you want to perform on each instance during the update: - REPLACE: Delete the instance and create it again. - RESTART: Stop the instance and start it again. - REFRESH: Do not stop the instance and limit disruption as much as possible. - NONE: Do not disrupt the instance at all. By default, the most disruptive allowed action is REPLACE. If your update requires a more disruptive action than you set with this flag, the update request will fail. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`. |

### `InstanceGroupManagersApplyUpdatesRequest` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `allInstances` | boolean | Flag to update all instances instead of specified list of "instances". If the flag is set to true then the instances may not be specified in the request. |
| `allowedActions` | `array<string enum>` | Actions that are allowed to update instances within MIG. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `instances` | `array<string>` | The list of URLs of one or more instances for which you want to apply updates. Each URL can be a full URL or a partial URL, such aszones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |
| `maximalAction` | string enum | The maximal action that should be performed on the instances. By default REPLACE. This field is deprecated, please use most_disruptive_allowed_action. REST JSON field name of the replacement (a separate field with its own type; see its row): `mostDisruptiveAllowedAction` (`most_disruptive_allowed_action` in the description). Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `minimalAction` | string enum | The minimal action that you want to perform on each instance during the update: - REPLACE: At minimum, delete the instance and create it again. - RESTART: Stop the instance and start it again. - REFRESH: Do not stop the instance and limit disruption as much as possible. - NONE: Do not disrupt the instance at all. By default, the minimum action is NONE. If your update requires a more disruptive action than you set with this flag, the necessary action is performed to execute the update. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `mostDisruptiveAllowedAction` | string enum | The most disruptive action that you want to perform on each instance during the update: - REPLACE: Delete the instance and create it again. - RESTART: Stop the instance and start it again. - REFRESH: Do not stop the instance and limit disruption as much as possible. - NONE: Do not disrupt the instance at all. By default, the most disruptive allowed action is REPLACE. If your update requires a more disruptive action than you set with this flag, the update request will fail. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |

### `InstanceGroupManagersApplyUpdatesRequest` (preview) fields

| Field | Type | Description |
|---|---|---|
| `allInstances` | boolean | Flag to update all instances instead of specified list of "instances". If the flag is set to true then the instances may not be specified in the request. |
| `allowedActions` | `array<string enum>` | Actions that are allowed to update instances within MIG. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `instances` | `array<string>` | The list of URLs of one or more instances for which you want to apply updates. Each URL can be a full URL or a partial URL, such aszones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |
| `minimalAction` | string enum | The minimal action that you want to perform on each instance during the update: - REPLACE: At minimum, delete the instance and create it again. - RESTART: Stop the instance and start it again. - REFRESH: Do not stop the instance and limit disruption as much as possible. - NONE: Do not disrupt the instance at all. By default, the minimum action is NONE. If your update requires a more disruptive action than you set with this flag, the necessary action is performed to execute the update. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `mostDisruptiveAllowedAction` | string enum | The most disruptive action that you want to perform on each instance during the update: - REPLACE: Delete the instance and create it again. - RESTART: Stop the instance and start it again. - REFRESH: Do not stop the instance and limit disruption as much as possible. - NONE: Do not disrupt the instance at all. By default, the most disruptive allowed action is REPLACE. If your update requires a more disruptive action than you set with this flag, the update request will fail. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |

### `InstanceGroupManagersConfigureAcceleratorTopologiesRequest` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopologyActions` | `map<string, string enum>` | Map of accelerator topologies that should have their state changed to the specified value. The key is the hashed topology locus id. It can be obtained from the GetAvailableAcceleratorTopologies rpc. |
| `acceleratorTopologyConfigurations` | `map<string, InstanceGroupManagersConfigureAcceleratorTopologiesRequestAcceleratorTopologyConfiguration>` | Map of accelerator topologies that should have their state changed to the specified configuration. The map key is the hashed topology locus id. It can be obtained from the GetAvailableAcceleratorTopologies rpc. |

### `InstanceGroupManagersConfigureAcceleratorTopologiesRequestAcceleratorTopologyConfiguration` fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | — Values: `ACCELERATOR_TOPOLOGY_ACTION_UNSPECIFIED`, `ACTIVATE`, `DEACTIVATE`. |
| `externalId` | string | Identifier of the accelerator topology assigned externally to differentiate who is the owner of the topology. The format needs to conform to RFC1035 and be unique. The uniqueness is guaranteed by the requestor. If it is provided on activating the sub-slice it will have to be provided on deactivating as well. This identifier is cleared on successful deform of a sub-slice. |

### `InstanceGroupManagersCreateInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<PerInstanceConfig>` | \[Required\] List of specifications of per-instance configs. |

### `InstanceGroupManagersDeleteInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<string>` | The URLs of one or more instances to delete. This can be a full URL or a partial URL, such as zones/\[ZONE\]/instances/\[INSTANCE_NAME\]. Queued instances do not have URL and can be deleted only by name. One cannot specify both URLs and names in a single request. |
| `skipInstancesOnValidationError` | boolean | Specifies whether the request should proceed despite the inclusion of instances that are not members of the group or that are already in the process of being deleted or abandoned. If this field is set to `false` and such an instance is specified in the request, the operation fails. The operation always fails if the request contains a malformed instance URL or a reference to an instance that exists in a zone or region other than the group's zone or region. |

### `InstanceGroupManagersDeleteInstancesRequest` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `instanceNames` | `array<string>` | The list of instance names to delete. Queued instances do not have URL and can be deleted only by name. You cannot specify both URLs and names in a single request. |
| `instances` | `array<string>` | The URLs of one or more instances to delete. This can be a full URL or a partial URL, such as zones/\[ZONE\]/instances/\[INSTANCE_NAME\]. Queued instances do not have URL and can be deleted only by name. One cannot specify both URLs and names in a single request. |
| `skipInstancesOnValidationError` | boolean | Specifies whether the request should proceed despite the inclusion of instances that are not members of the group or that are already in the process of being deleted or abandoned. If this field is set to `false` and such an instance is specified in the request, the operation fails. The operation always fails if the request contains a malformed instance URL or a reference to an instance that exists in a zone or region other than the group's zone or region. |

### `InstanceGroupManagersDeletePerInstanceConfigsReq` fields

| Field | Type | Description |
|---|---|---|
| `names` | `array<string>` | The list of instance names for which we want to delete per-instance configs on this managed instance group. |

### `InstanceGroupManagersGetAvailableAcceleratorTopologiesResponse` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopologiesInfo` | `map<string, InstanceGroupManagersGetAvailableAcceleratorTopologiesResponseAcceleratorTopologyInfo>` | The accelerator topology information returned per id of the topology location. |
| `multiMig` | string | URL to MMIG this MIG belongs to. |

### `InstanceGroupManagersGetAvailableAcceleratorTopologiesResponseAcceleratorTopologyInfo` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopology` | string | Topology in the format of: "16x16", "4x4x4", etc. |
| `acceleratorTopologyHealth` | string enum | — Values: `DEGRADED`, `HEALTHY`, `UNHEALTHY`. |
| `acceleratorTopologyState` | InstanceGroupManagersGetAvailableAcceleratorTopologiesResponseAcceleratorTopologyState | — |
| `instancesHealth` | string enum | — Values: `ALL_HEALTHY`, `UNHEALTHY_OR_MISSING`. |
| `parent` | string | Identified by the topology Id in the accelerator_topology_info map. Empty for the top-level topology |

### `InstanceGroupManagersGetAvailableAcceleratorTopologiesResponseAcceleratorTopologyState` fields

| Field | Type | Description |
|---|---|---|
| `currentState` | string enum | — Values: `ACTIVATING`, `ACTIVE`, `ACTIVE_DEGRADED`, `DEACTIVATING`, `FAILED`, `INACTIVE`, `INCOMPLETE`. |
| `error` | object | Reason why the topology state change failed |
| `error.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `error.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `error.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `error.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `error.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `error.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `error.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `error.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `error.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |
| `errorTimestamp` | string (google-datetime) | Timestamp when the last error happened |
| `externalId` | string | Identifier of the accelerator topology assigned externally to differentiate who is the owner of the topology. This is set in ConfigureAcceleratorTopologies. If it is provided on activating the sub-slice it will have to be provided on deactivating as well. This identifier is cleared on successful deform of a sub-slice. |

### `InstanceGroupManagersListErrorsResponse` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<InstanceManagedByIgmError>` | Output only. The list of errors of the managed instance group. |
| `nextPageToken` | string | Output only. This token allows you to get the next page of results for list requests. If the number of results is larger than maxResults , then use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |

### `InstanceGroupManagersListManagedInstancesResponse` fields

| Field | Type | Description |
|---|---|---|
| `managedInstances` | `array<ManagedInstance>` (definitions by version: [`ManagedInstance` (v1, preview)](./compute-8.md#managedinstance), [`ManagedInstance` (beta)](./compute-8.md#managedinstance-beta), [`ManagedInstance` (alpha)](./compute-8.md#managedinstance-alpha)) | Output only. \[Output Only\] The list of instances in the managed instance group. |
| `nextPageToken` | string | Output only. \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |

### `InstanceGroupManagersListPerInstanceConfigsResp` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<PerInstanceConfig>` | Output only. \[Output Only\] The list of PerInstanceConfig. |
| `nextPageToken` | string | Output only. \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `warning` | object | Output only. \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstanceGroupManagersPatchPerInstanceConfigsReq` fields

| Field | Type | Description |
|---|---|---|
| `perInstanceConfigs` | `array<PerInstanceConfig>` | The list of per-instance configurations to insert or patch on this managed instance group. |

### `InstanceGroupManagersRecreateInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<string>` | The URLs of one or more instances to recreate. This can be a full URL or a partial URL, such as zones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |

### `InstanceGroupManagersResizeAdvancedRequest` fields

| Field | Type | Description |
|---|---|---|
| `noCreationRetries` | boolean | If this flag is true, the managed instance group attempts to create all instances initiated by this resize request only once. If there is an error during creation, the managed instance group does not retry create this instance, and we will decrease the targetSize of the request instead. If the flag is false, the group attempts to recreate each instance continuously until it succeeds. This flag matters only in the first attempt of creation of an instance. After an instance is successfully created while this flag is enabled, the instance behaves the same way as all the other instances created with a regular resize request. In particular, if a running instance dies unexpectedly at a later time and needs to be recreated, this mode does not affect the recreation behavior in that scenario. This flag is applicable only to the current resize request. It does not influence other resize requests in any way. You can see which instances is being creating in which mode by calling the get or listManagedInstances API. |
| `targetSize` | integer (int32) | The number of running instances that the managed instance group should maintain at any given time. The group automatically adds or removes instances to maintain the number of instances specified by this parameter. |

### `InstanceGroupManagersResizeAdvancedRequest` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `noCreationRetries` | boolean | If this flag is true, the managed instance group attempts to create all instances initiated by this resize request only once. If there is an error during creation, the managed instance group does not retry create this instance, and we will decrease the targetSize of the request instead. If the flag is false, the group attempts to recreate each instance continuously until it succeeds. This flag matters only in the first attempt of creation of an instance. After an instance is successfully created while this flag is enabled, the instance behaves the same way as all the other instances created with a regular resize request. In particular, if a running instance dies unexpectedly at a later time and needs to be recreated, this mode does not affect the recreation behavior in that scenario. This flag is applicable only to the current resize request. It does not influence other resize requests in any way. You can see which instances is being creating in which mode by calling the get or listManagedInstances API. |
| `scaleInProtection` | boolean | If this flag is enabled within a request to decrease a MIG's target size, then the MIG declines that request. |
| `targetSize` | integer (int32) | The number of running instances that the managed instance group should maintain at any given time. The group automatically adds or removes instances to maintain the number of instances specified by this parameter. |

### `InstanceGroupManagersResumeInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<string>` | The URLs of one or more instances to resume. This can be a full URL or a partial URL, such as zones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |

### `InstanceGroupManagersScopedList` fields

| Field | Type | Description |
|---|---|---|
| `instanceGroupManagers` | `array<InstanceGroupManager>` (definitions by version: [`InstanceGroupManager` (v1, preview)](./compute-5.md#instancegroupmanager), [`InstanceGroupManager` (beta)](./compute-5.md#instancegroupmanager-beta), [`InstanceGroupManager` (alpha)](./compute-5.md#instancegroupmanager-alpha)) | Output only. The list of managed instance groups that are contained in the specified project and zone. |
| `warning` | object | Output only. The warning that replaces the list of managed instance groups when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstanceGroupManagersSetAutoHealingRequest` fields

| Field | Type | Description |
|---|---|---|
| `autoHealingPolicies` | `array<InstanceGroupManagerAutoHealingPolicy>` (definitions by version: [`InstanceGroupManagerAutoHealingPolicy` (v1, preview, beta)](./compute-5.md#instancegroupmanagerautohealingpolicy), [`InstanceGroupManagerAutoHealingPolicy` (alpha)](./compute-5.md#instancegroupmanagerautohealingpolicy-alpha)) | — |

### `InstanceGroupManagersSetInstanceTemplateRequest` fields

| Field | Type | Description |
|---|---|---|
| `instanceTemplate` | string | The URL of the instance template that is specified for this managed instance group. The group uses this template to create all new instances in the managed instance group. The templates for existing instances in the group do not change unless you run recreateInstances, runapplyUpdatesToInstances, or set the group'supdatePolicy.type to PROACTIVE. |

### `InstanceGroupManagersSetTargetPoolsRequest` fields

| Field | Type | Description |
|---|---|---|
| `fingerprint` | string (byte) | The fingerprint of the target pools information. Use this optional property to prevent conflicts when multiple users change the target pools settings concurrently. Obtain the fingerprint with theinstanceGroupManagers.get method. Then, include the fingerprint in your request to ensure that you do not overwrite changes that were applied from another concurrent request. |
| `targetPools` | `array<string>` | The list of target pool URLs that instances in this managed instance group belong to. The managed instance group applies these target pools to all of the instances in the group. Existing instances and new instances in the group all receive these target pool settings. |

### `InstanceGroupManagersStartInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<string>` | The URLs of one or more instances to start. This can be a full URL or a partial URL, such as zones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |

### `InstanceGroupManagersStopInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `forceStop` | boolean | If this flag is set to true, the Instance Group Manager will proceed to stop the instances, skipping initialization on them. |
| `instances` | `array<string>` | The URLs of one or more instances to stop. This can be a full URL or a partial URL, such as zones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |

### `InstanceGroupManagersSuspendInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `forceSuspend` | boolean | If this flag is set to true, the Instance Group Manager will proceed to suspend the instances, skipping initialization on them. |
| `instances` | `array<string>` | The URLs of one or more instances to suspend. This can be a full URL or a partial URL, such as zones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |

### `InstanceGroupManagersUpdatePerInstanceConfigsReq` fields

| Field | Type | Description |
|---|---|---|
| `perInstanceConfigs` | `array<PerInstanceConfig>` | The list of per-instance configurations to insert or patch on this managed instance group. |

### `InstanceGroupsAddInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<InstanceReference>` | The list of instances to add to the instance group. |

### `InstanceGroupsListInstances` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Output only. \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<InstanceWithNamedPorts>` | A list of InstanceWithNamedPorts resources. |
| `kind` | string | Output only. \[Output Only\] The resource type, which is alwayscompute#instanceGroupsListInstances for the list of instances in the specified instance group. |
| `nextPageToken` | string | Output only. \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | Output only. \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstanceGroupsListInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instanceState` | string enum | A filter for the state of the instances in the instance group. Valid options are ALL or RUNNING. If you do not specify this parameter the list includes all instances regardless of their state. Values: `ALL`, `RUNNING`. |

### `InstanceGroupsRemoveInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<InstanceReference>` | The list of instances to remove from the instance group. |

### `InstanceGroupsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `instanceGroups` | `array<InstanceGroup>` (definitions by version: [`InstanceGroup` (v1, preview, beta)](./compute-5.md#instancegroup), [`InstanceGroup` (alpha)](./compute-5.md#instancegroup-alpha)) | Output only. \[Output Only\] The list ofinstance groups that are contained in this scope. |
| `warning` | object | Output only. \[Output Only\] An informational warning that replaces the list of instance groups when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstanceGroupsSetNamedPortsRequest` fields

| Field | Type | Description |
|---|---|---|
| `fingerprint` | string (byte) | The fingerprint of the named ports information for this instance group. Use this optional property to prevent conflicts when multiple users change the named ports settings concurrently. Obtain the fingerprint with theinstanceGroups.get method. Then, include the fingerprint in your request to ensure that you do not overwrite changes that were applied from another concurrent request. A request with an incorrect fingerprint will fail with error412 conditionNotMet. |
| `namedPorts` | `array<NamedPort>` | The list of named ports to set for this instance group. |

### `InstanceList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Instance>` (definitions by version: [`Instance` (v1, preview)](./compute-5.md#instance), [`Instance` (beta)](./compute-5.md#instance-beta), [`Instance` (alpha)](./compute-5.md#instance-alpha)) | A list of Instance resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#instanceList for lists of Instance resources. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstanceListReferrers` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Reference>` | A list of Reference resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#instanceListReferrers for lists of Instance referrers. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstanceManagedByIgmError` fields

| Field | Type | Description |
|---|---|---|
| `error` | InstanceManagedByIgmErrorManagedInstanceError | Output only. Contents of the error. |
| `instanceActionDetails` | InstanceManagedByIgmErrorInstanceActionDetails (definitions by version: [`InstanceManagedByIgmErrorInstanceActionDetails` (v1, preview)](#instancemanagedbyigmerrorinstanceactiondetails), [`InstanceManagedByIgmErrorInstanceActionDetails` (beta)](#instancemanagedbyigmerrorinstanceactiondetails-beta), [`InstanceManagedByIgmErrorInstanceActionDetails` (alpha)](#instancemanagedbyigmerrorinstanceactiondetails-alpha)) | Output only. Details of the instance action that triggered this error. May be null, if the error was not caused by an action on an instance. This field is optional. |
| `timestamp` | string | Output only. The time that this error occurred. This value is in RFC3339 text format. |

### `InstanceManagedByIgmErrorInstanceActionDetails` fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | Output only. Action that managed instance group was executing on the instance when the error occurred. Possible values: Values: `ABANDONING`, `CREATING`, `CREATING_WITHOUT_RETRIES`, `DELETING`, `NONE`, `RECREATING`, `REFRESHING`, `RESTARTING`, `RESUMING`, `STARTING`, `STOPPING`, `SUSPENDING`, `VERIFYING`. |
| `instance` | string | Output only. The URL of the instance. The URL can be set even if the instance has not yet been created. |
| `version` | ManagedInstanceVersion | Output only. Version this instance was created from, or was being created from, but the creation failed. Corresponds to one of the versions that were set on the Instance Group Manager resource at the time this instance was being created. |

### `InstanceManagedByIgmErrorInstanceActionDetails` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | Output only. Action that managed instance group was executing on the instance when the error occurred. Possible values: Values: `ABANDONING`, `ADOPTING`, `CREATING`, `CREATING_ATOMICALLY`, `CREATING_WITHOUT_RETRIES`, `DELETING`, `NONE`, `QUEUING`, `RECREATING`, `REFRESHING`, `RESTARTING`, `RESTARTING_IN_PLACE`, `RESUMING`, `STARTING`, `STOPPING`, `SUSPENDING`, `VERIFYING`. |
| `instance` | string | Output only. The URL of the instance. The URL can be set even if the instance has not yet been created. |
| `version` | ManagedInstanceVersion | Output only. Version this instance was created from, or was being created from, but the creation failed. Corresponds to one of the versions that were set on the Instance Group Manager resource at the time this instance was being created. |

### `InstanceManagedByIgmErrorInstanceActionDetails` (beta) fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | Output only. Action that managed instance group was executing on the instance when the error occurred. Possible values: Values: `ABANDONING`, `ADOPTING`, `CREATING`, `CREATING_WITHOUT_RETRIES`, `DELETING`, `NONE`, `RECREATING`, `REFRESHING`, `RESTARTING`, `RESTARTING_IN_PLACE`, `RESUMING`, `STARTING`, `STOPPING`, `SUSPENDING`, `VERIFYING`. |
| `instance` | string | Output only. The URL of the instance. The URL can be set even if the instance has not yet been created. |
| `version` | ManagedInstanceVersion | Output only. Version this instance was created from, or was being created from, but the creation failed. Corresponds to one of the versions that were set on the Instance Group Manager resource at the time this instance was being created. |

### `InstanceManagedByIgmErrorManagedInstanceError` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | Output only. Error code. |
| `message` | string | Output only. Error message. |

### `InstanceManagementInterface` fields

| Field | Type | Description |
|---|---|---|
| `authenticationConfig` | InstanceManagementInterfaceAuthenticationConfig | The authentication configuration for secure connection. |
| `ipv4Address` | string | The IPv4 internal IP address assigned to this management interface endpoint. This address will be used by the customer to route traffic to the management interface. |
| `ipv6Address` | string | The IPv6 internal IP address assigned to this management interface endpoint. This address will be used by the customer to route traffic to the management interface if IPv6 is supported and configured. |
| `network` | string | The URL of the VPC network to which the management interface endpoint is attached. The customer must ensure that this network is correctly configured for routing to the instance. |
| `state` | string enum | Output only. \[Output Only\] The current state of the management interface endpoint. Values: `ACTIVE`, `INACTIVE`, `PENDING`, `STATE_UNSPECIFIED`. |
| `subnetwork` | string | The URL of the subnetwork from which to assign the IP address for the endpoint. The subnetwork must belong to the specified network and have available IP addresses. |
| `type` | string enum | Required. The type of management service this interface provides. Supported types include HOST_MANAGEMENT for direct host control. Values: `HOST_MANAGEMENT`, `TYPE_UNSPECIFIED`. |

### `InstanceManagementInterfaceAuthenticationConfig` fields

| Field | Type | Description |
|---|---|---|
| `trustConfig` | string | Required. Resource name of the Cloud Certificate Manager TrustConfig used to validate client certificates for mTLS. Format: projects/{project}/locations/{location}/trustConfigs/{trust_config} |

### `InstanceMoveRequest` fields

| Field | Type | Description |
|---|---|---|
| `destinationZone` | string | The URL of the destination zone to move the instance. This can be a full or partial URL. For example, the following are all valid URLs to a zone: - https://www.googleapis.com/compute/v1/projects/project/zones/zone - projects/project/zones/zone - zones/zone |
| `targetInstance` | string | The URL of the target instance to move. This can be a full or partial URL. For example, the following are all valid URLs to an instance: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/instances/instance - projects/project/zones/zone/instances/instance - zones/zone/instances/instance |

### `InstanceParams` fields

| Field | Type | Description |
|---|---|---|
| `requestValidForDuration` | Duration | Relative deadline for waiting for capacity. Relevant only for Instances.Insert API. |
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the instance. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |

### `InstanceProperties` fields

| Field | Type | Description |
|---|---|---|
| `advancedMachineFeatures` | AdvancedMachineFeatures (definition for this version: [`AdvancedMachineFeatures` (v1, preview, beta)](./compute-1.md#advancedmachinefeatures)) | Controls for advanced machine-related behavior features. Note that for MachineImage, this is not supported yet. |
| `canIpForward` | boolean | Enables instances created based on these properties to send packets with source IP addresses other than their own and receive packets with destination IP addresses other than their own. If these instances will be used as an IP gateway or it will be set as the next-hop in a Route resource, specify true. If unsure, leave this set tofalse. See theEnable IP forwarding documentation for more information. |
| `confidentialInstanceConfig` | ConfidentialInstanceConfig (definition for this version: [`ConfidentialInstanceConfig` (v1, preview, alpha)](./compute-2.md#confidentialinstanceconfig)) | Specifies the Confidential Instance options. Note that for MachineImage, this is not supported yet. |
| `description` | string | An optional text description for the instances that are created from these properties. |
| `disks` | `array<AttachedDisk>` (definition for this version: [`AttachedDisk` (v1, preview)](./compute-1.md#attacheddisk)) | An array of disks that are associated with the instances that are created from these properties. |
| `guestAccelerators` | `array<AcceleratorConfig>` | A list of guest accelerator cards' type and count to use for instances created from these properties. |
| `keyRevocationActionType` | string enum | KeyRevocationActionType of the instance. Supported options are "STOP" and "NONE". The default value is "NONE" if it is not specified. Values: `KEY_REVOCATION_ACTION_TYPE_UNSPECIFIED`, `NONE`, `STOP`. |
| `labels` | `map<string, string>` | Labels to apply to instances that are created from these properties. |
| `localSsdEncryptionMode` | string enum | Specifies which method should be used for encrypting the Local SSDs attached to the VM. Values: `EPHEMERAL_KEY_ENCRYPTION`, `LOCAL_SSD_ENCRYPTION_MODE_UNSPECIFIED`, `STANDARD_ENCRYPTION`. |
| `machineType` | string | The machine type to use for instances that are created from these properties. This field only accepts a machine type name, for example `n2-standard-4`. If you use the machine type full or partial URL, for example `projects/my-l7ilb-project/zones/us-central1-a/machineTypes/n2-standard-4`, the request will result in an `INTERNAL_ERROR`. |
| `metadata` | Metadata | The metadata key/value pairs to assign to instances that are created from these properties. These pairs can consist of custom metadata or predefined keys. SeeProject and instance metadata for more information. |
| `minCpuPlatform` | string | Minimum cpu/platform to be used by instances. The instance may be scheduled on the specified or newer cpu/platform. Applicable values are the friendly names of CPU platforms, such asminCpuPlatform: "Intel Haswell" orminCpuPlatform: "Intel Sandy Bridge". For more information, read Specifying a Minimum CPU Platform. |
| `networkInterfaces` | `array<NetworkInterface>` (definition for this version: [`NetworkInterface` (v1, preview)](./compute-8.md#networkinterface)) | An array of network access configurations for this interface. |
| `networkPerformanceConfig` | NetworkPerformanceConfig (definition for this version: [`NetworkPerformanceConfig` (v1, preview, beta)](./compute-8.md#networkperformanceconfig)) | Note that for MachineImage, this is not supported yet. |
| `privateIpv6GoogleAccess` | string enum | The private IPv6 google access type for VMs. If not specified, use INHERIT_FROM_SUBNETWORK as default. Note that for MachineImage, this is not supported yet. Values: `ENABLE_BIDIRECTIONAL_ACCESS_TO_GOOGLE`, `ENABLE_OUTBOUND_VM_ACCESS_TO_GOOGLE`, `INHERIT_FROM_SUBNETWORK`. |
| `reservationAffinity` | ReservationAffinity (definition for this version: [`ReservationAffinity` (v1, preview)](./compute-10.md#reservationaffinity)) | Specifies the reservations that instances can consume from. Note that for MachineImage, this is not supported yet. |
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the instance. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |
| `resourcePolicies` | `array<string>` | Resource policies (names, not URLs) applied to instances created from these properties. Note that for MachineImage, this is not supported yet. |
| `scheduling` | Scheduling (definition for this version: [`Scheduling` (v1, preview)](./compute-12.md#scheduling)) | Specifies the scheduling options for the instances that are created from these properties. |
| `serviceAccounts` | `array<ServiceAccount>` | A list of service accounts with specified scopes. Access tokens for these service accounts are available to the instances that are created from these properties. Use metadata queries to obtain the access tokens for these instances. |
| `shieldedInstanceConfig` | ShieldedInstanceConfig | Note that for MachineImage, this is not supported yet. |
| `tags` | Tags | A list of tags to apply to the instances that are created from these properties. The tags identify valid sources or targets for network firewalls. The setTags method can modify this list of tags. Each tag within the list must comply with RFC1035. |
| `workloadIdentityConfig` | WorkloadIdentityConfig | — |

### `InstanceProperties` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `advancedMachineFeatures` | AdvancedMachineFeatures (definition for this version: [`AdvancedMachineFeatures` (alpha)](./compute-1.md#advancedmachinefeatures-alpha)) | Controls for advanced machine-related behavior features. Note that for MachineImage, this is not supported yet. |
| `canIpForward` | boolean | Enables instances created based on these properties to send packets with source IP addresses other than their own and receive packets with destination IP addresses other than their own. If these instances will be used as an IP gateway or it will be set as the next-hop in a Route resource, specify true. If unsure, leave this set tofalse. See theEnable IP forwarding documentation for more information. |
| `confidentialInstanceConfig` | ConfidentialInstanceConfig (definition for this version: [`ConfidentialInstanceConfig` (v1, preview, alpha)](./compute-2.md#confidentialinstanceconfig)) | Specifies the Confidential Instance options. Note that for MachineImage, this is not supported yet. |
| `description` | string | An optional text description for the instances that are created from these properties. |
| `disks` | `array<AttachedDisk>` (definition for this version: [`AttachedDisk` (alpha)](./compute-1.md#attacheddisk-alpha)) | An array of disks that are associated with the instances that are created from these properties. |
| `displayDevice` | DisplayDevice | Display Device properties to enable support for remote display products like: Teradici, VNC and TeamViewer Note that for MachineImage, this is not supported yet. |
| `guestAccelerators` | `array<AcceleratorConfig>` | A list of guest accelerator cards' type and count to use for instances created from these properties. |
| `identity` | string | — Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `identityCertificate` | boolean | — Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `keyRevocationActionType` | string enum | KeyRevocationActionType of the instance. Supported options are "STOP" and "NONE". The default value is "NONE" if it is not specified. Values: `KEY_REVOCATION_ACTION_TYPE_UNSPECIFIED`, `NONE`, `STOP`. |
| `labels` | `map<string, string>` | Labels to apply to instances that are created from these properties. |
| `localSsdEncryptionMode` | string enum | Specifies which method should be used for encrypting the Local SSDs attached to the VM. Values: `CMEK_ENCRYPTION`, `EPHEMERAL_KEY_ENCRYPTION`, `LOCAL_SSD_ENCRYPTION_MODE_UNSPECIFIED`, `STANDARD_ENCRYPTION`. |
| `machineType` | string | The machine type to use for instances that are created from these properties. This field only accepts a machine type name, for example `n2-standard-4`. If you use the machine type full or partial URL, for example `projects/my-l7ilb-project/zones/us-central1-a/machineTypes/n2-standard-4`, the request will result in an `INTERNAL_ERROR`. |
| `metadata` | Metadata | The metadata key/value pairs to assign to instances that are created from these properties. These pairs can consist of custom metadata or predefined keys. SeeProject and instance metadata for more information. |
| `minCpuPlatform` | string | Minimum cpu/platform to be used by instances. The instance may be scheduled on the specified or newer cpu/platform. Applicable values are the friendly names of CPU platforms, such asminCpuPlatform: "Intel Haswell" orminCpuPlatform: "Intel Sandy Bridge". For more information, read Specifying a Minimum CPU Platform. |
| `networkInterfaces` | `array<NetworkInterface>` (definition for this version: [`NetworkInterface` (alpha)](./compute-8.md#networkinterface-alpha)) | An array of network access configurations for this interface. |
| `networkPerformanceConfig` | NetworkPerformanceConfig (definition for this version: [`NetworkPerformanceConfig` (alpha)](./compute-8.md#networkperformanceconfig-alpha)) | Note that for MachineImage, this is not supported yet. |
| `partnerMetadata` | `map<string, StructuredEntries>` | Partner Metadata assigned to the instance properties. A map from a subdomain (namespace) to entries map. |
| `postKeyRevocationActionType` | string enum | PostKeyRevocationActionType of the instance. Values: `NOOP`, `POST_KEY_REVOCATION_ACTION_TYPE_UNSPECIFIED`, `SHUTDOWN`. |
| `privateIpv6GoogleAccess` | string enum | The private IPv6 google access type for VMs. If not specified, use INHERIT_FROM_SUBNETWORK as default. Note that for MachineImage, this is not supported yet. Values: `ENABLE_BIDIRECTIONAL_ACCESS_TO_GOOGLE`, `ENABLE_OUTBOUND_VM_ACCESS_TO_GOOGLE`, `INHERIT_FROM_SUBNETWORK`. |
| `reservationAffinity` | ReservationAffinity (definition for this version: [`ReservationAffinity` (beta, alpha)](./compute-10.md#reservationaffinity-beta)) | Specifies the reservations that instances can consume from. Note that for MachineImage, this is not supported yet. |
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the instance. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |
| `resourcePolicies` | `array<string>` | Resource policies (names, not URLs) applied to instances created from these properties. Note that for MachineImage, this is not supported yet. |
| `scheduling` | Scheduling (definition for this version: [`Scheduling` (alpha)](./compute-12.md#scheduling-alpha)) | Specifies the scheduling options for the instances that are created from these properties. |
| `secureTags` | `array<string>` | \[Input Only\] Secure tags to apply to this instance. Maximum number of secure tags allowed is 50. Note that for MachineImage, this is not supported yet. |
| `serviceAccounts` | `array<ServiceAccount>` | A list of service accounts with specified scopes. Access tokens for these service accounts are available to the instances that are created from these properties. Use metadata queries to obtain the access tokens for these instances. |
| `serviceIntegrationSpecs` | `map<string, ServiceIntegrationSpec>` | Mapping of user defined keys to ServiceIntegrationSpec. |
| `shieldedInstanceConfig` | ShieldedInstanceConfig | Note that for MachineImage, this is not supported yet. |
| `shieldedVmConfig` | ShieldedVmConfig | Specifies the Shielded VM options for the instances that are created from these properties. |
| `tags` | Tags | A list of tags to apply to the instances that are created from these properties. The tags identify valid sources or targets for network firewalls. The setTags method can modify this list of tags. Each tag within the list must comply with RFC1035. |
| `workloadIdentityConfig` | WorkloadIdentityConfig | — |

### `InstanceProperties` (beta) fields

| Field | Type | Description |
|---|---|---|
| `advancedMachineFeatures` | AdvancedMachineFeatures (definition for this version: [`AdvancedMachineFeatures` (v1, preview, beta)](./compute-1.md#advancedmachinefeatures)) | Controls for advanced machine-related behavior features. Note that for MachineImage, this is not supported yet. |
| `canIpForward` | boolean | Enables instances created based on these properties to send packets with source IP addresses other than their own and receive packets with destination IP addresses other than their own. If these instances will be used as an IP gateway or it will be set as the next-hop in a Route resource, specify true. If unsure, leave this set tofalse. See theEnable IP forwarding documentation for more information. |
| `confidentialInstanceConfig` | ConfidentialInstanceConfig (definition for this version: [`ConfidentialInstanceConfig` (beta)](./compute-2.md#confidentialinstanceconfig-beta)) | Specifies the Confidential Instance options. Note that for MachineImage, this is not supported yet. |
| `description` | string | An optional text description for the instances that are created from these properties. |
| `disks` | `array<AttachedDisk>` (definition for this version: [`AttachedDisk` (beta)](./compute-1.md#attacheddisk-beta)) | An array of disks that are associated with the instances that are created from these properties. |
| `displayDevice` | DisplayDevice | Display Device properties to enable support for remote display products like: Teradici, VNC and TeamViewer Note that for MachineImage, this is not supported yet. |
| `guestAccelerators` | `array<AcceleratorConfig>` | A list of guest accelerator cards' type and count to use for instances created from these properties. |
| `keyRevocationActionType` | string enum | KeyRevocationActionType of the instance. Supported options are "STOP" and "NONE". The default value is "NONE" if it is not specified. Values: `KEY_REVOCATION_ACTION_TYPE_UNSPECIFIED`, `NONE`, `STOP`. |
| `labels` | `map<string, string>` | Labels to apply to instances that are created from these properties. |
| `localSsdEncryptionMode` | string enum | Specifies which method should be used for encrypting the Local SSDs attached to the VM. Values: `CMEK_ENCRYPTION`, `EPHEMERAL_KEY_ENCRYPTION`, `LOCAL_SSD_ENCRYPTION_MODE_UNSPECIFIED`, `STANDARD_ENCRYPTION`. |
| `machineType` | string | The machine type to use for instances that are created from these properties. This field only accepts a machine type name, for example `n2-standard-4`. If you use the machine type full or partial URL, for example `projects/my-l7ilb-project/zones/us-central1-a/machineTypes/n2-standard-4`, the request will result in an `INTERNAL_ERROR`. |
| `metadata` | Metadata | The metadata key/value pairs to assign to instances that are created from these properties. These pairs can consist of custom metadata or predefined keys. SeeProject and instance metadata for more information. |
| `minCpuPlatform` | string | Minimum cpu/platform to be used by instances. The instance may be scheduled on the specified or newer cpu/platform. Applicable values are the friendly names of CPU platforms, such asminCpuPlatform: "Intel Haswell" orminCpuPlatform: "Intel Sandy Bridge". For more information, read Specifying a Minimum CPU Platform. |
| `networkInterfaces` | `array<NetworkInterface>` (definition for this version: [`NetworkInterface` (beta)](./compute-8.md#networkinterface-beta)) | An array of network access configurations for this interface. |
| `networkPerformanceConfig` | NetworkPerformanceConfig (definition for this version: [`NetworkPerformanceConfig` (v1, preview, beta)](./compute-8.md#networkperformanceconfig)) | Note that for MachineImage, this is not supported yet. |
| `partnerMetadata` | `map<string, StructuredEntries>` | Partner Metadata assigned to the instance properties. A map from a subdomain (namespace) to entries map. |
| `postKeyRevocationActionType` | string enum | PostKeyRevocationActionType of the instance. Values: `NOOP`, `POST_KEY_REVOCATION_ACTION_TYPE_UNSPECIFIED`, `SHUTDOWN`. |
| `privateIpv6GoogleAccess` | string enum | The private IPv6 google access type for VMs. If not specified, use INHERIT_FROM_SUBNETWORK as default. Note that for MachineImage, this is not supported yet. Values: `ENABLE_BIDIRECTIONAL_ACCESS_TO_GOOGLE`, `ENABLE_OUTBOUND_VM_ACCESS_TO_GOOGLE`, `INHERIT_FROM_SUBNETWORK`. |
| `reservationAffinity` | ReservationAffinity (definition for this version: [`ReservationAffinity` (beta, alpha)](./compute-10.md#reservationaffinity-beta)) | Specifies the reservations that instances can consume from. Note that for MachineImage, this is not supported yet. |
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the instance. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |
| `resourcePolicies` | `array<string>` | Resource policies (names, not URLs) applied to instances created from these properties. Note that for MachineImage, this is not supported yet. |
| `scheduling` | Scheduling (definition for this version: [`Scheduling` (beta)](./compute-12.md#scheduling-beta)) | Specifies the scheduling options for the instances that are created from these properties. |
| `serviceAccounts` | `array<ServiceAccount>` | A list of service accounts with specified scopes. Access tokens for these service accounts are available to the instances that are created from these properties. Use metadata queries to obtain the access tokens for these instances. |
| `shieldedInstanceConfig` | ShieldedInstanceConfig | Note that for MachineImage, this is not supported yet. |
| `shieldedVmConfig` | ShieldedVmConfig | Specifies the Shielded VM options for the instances that are created from these properties. |
| `tags` | Tags | A list of tags to apply to the instances that are created from these properties. The tags identify valid sources or targets for network firewalls. The setTags method can modify this list of tags. Each tag within the list must comply with RFC1035. |
| `workloadIdentityConfig` | WorkloadIdentityConfig | — |

### `InstanceProperties` (preview) fields

| Field | Type | Description |
|---|---|---|
| `advancedMachineFeatures` | AdvancedMachineFeatures (definition for this version: [`AdvancedMachineFeatures` (v1, preview, beta)](./compute-1.md#advancedmachinefeatures)) | Controls for advanced machine-related behavior features. Note that for MachineImage, this is not supported yet. |
| `canIpForward` | boolean | Enables instances created based on these properties to send packets with source IP addresses other than their own and receive packets with destination IP addresses other than their own. If these instances will be used as an IP gateway or it will be set as the next-hop in a Route resource, specify true. If unsure, leave this set tofalse. See theEnable IP forwarding documentation for more information. |
| `confidentialInstanceConfig` | ConfidentialInstanceConfig (definition for this version: [`ConfidentialInstanceConfig` (v1, preview, alpha)](./compute-2.md#confidentialinstanceconfig)) | Specifies the Confidential Instance options. Note that for MachineImage, this is not supported yet. |
| `deletionProtection` | boolean | Whether the resource should be protected against deletion. |
| `description` | string | An optional text description for the instances that are created from these properties. |
| `disks` | `array<AttachedDisk>` (definition for this version: [`AttachedDisk` (v1, preview)](./compute-1.md#attacheddisk)) | An array of disks that are associated with the instances that are created from these properties. |
| `guestAccelerators` | `array<AcceleratorConfig>` | A list of guest accelerator cards' type and count to use for instances created from these properties. |
| `keyRevocationActionType` | string enum | KeyRevocationActionType of the instance. Supported options are "STOP" and "NONE". The default value is "NONE" if it is not specified. Values: `KEY_REVOCATION_ACTION_TYPE_UNSPECIFIED`, `NONE`, `STOP`. |
| `labels` | `map<string, string>` | Labels to apply to instances that are created from these properties. |
| `localSsdEncryptionMode` | string enum | Specifies which method should be used for encrypting the Local SSDs attached to the VM. Values: `EPHEMERAL_KEY_ENCRYPTION`, `LOCAL_SSD_ENCRYPTION_MODE_UNSPECIFIED`, `STANDARD_ENCRYPTION`. |
| `machineType` | string | The machine type to use for instances that are created from these properties. This field only accepts a machine type name, for example `n2-standard-4`. If you use the machine type full or partial URL, for example `projects/my-l7ilb-project/zones/us-central1-a/machineTypes/n2-standard-4`, the request will result in an `INTERNAL_ERROR`. |
| `metadata` | Metadata | The metadata key/value pairs to assign to instances that are created from these properties. These pairs can consist of custom metadata or predefined keys. SeeProject and instance metadata for more information. |
| `minCpuPlatform` | string | Minimum cpu/platform to be used by instances. The instance may be scheduled on the specified or newer cpu/platform. Applicable values are the friendly names of CPU platforms, such asminCpuPlatform: "Intel Haswell" orminCpuPlatform: "Intel Sandy Bridge". For more information, read Specifying a Minimum CPU Platform. |
| `networkInterfaces` | `array<NetworkInterface>` (definition for this version: [`NetworkInterface` (v1, preview)](./compute-8.md#networkinterface)) | An array of network access configurations for this interface. |
| `networkPerformanceConfig` | NetworkPerformanceConfig (definition for this version: [`NetworkPerformanceConfig` (v1, preview, beta)](./compute-8.md#networkperformanceconfig)) | Note that for MachineImage, this is not supported yet. |
| `privateIpv6GoogleAccess` | string enum | The private IPv6 google access type for VMs. If not specified, use INHERIT_FROM_SUBNETWORK as default. Note that for MachineImage, this is not supported yet. Values: `ENABLE_BIDIRECTIONAL_ACCESS_TO_GOOGLE`, `ENABLE_OUTBOUND_VM_ACCESS_TO_GOOGLE`, `INHERIT_FROM_SUBNETWORK`. |
| `reservationAffinity` | ReservationAffinity (definition for this version: [`ReservationAffinity` (v1, preview)](./compute-10.md#reservationaffinity)) | Specifies the reservations that instances can consume from. Note that for MachineImage, this is not supported yet. |
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the instance. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |
| `resourcePolicies` | `array<string>` | Resource policies (names, not URLs) applied to instances created from these properties. Note that for MachineImage, this is not supported yet. |
| `scheduling` | Scheduling (definition for this version: [`Scheduling` (v1, preview)](./compute-12.md#scheduling)) | Specifies the scheduling options for the instances that are created from these properties. |
| `serviceAccounts` | `array<ServiceAccount>` | A list of service accounts with specified scopes. Access tokens for these service accounts are available to the instances that are created from these properties. Use metadata queries to obtain the access tokens for these instances. |
| `shieldedInstanceConfig` | ShieldedInstanceConfig | Note that for MachineImage, this is not supported yet. |
| `tags` | Tags | A list of tags to apply to the instances that are created from these properties. The tags identify valid sources or targets for network firewalls. The setTags method can modify this list of tags. Each tag within the list must comply with RFC1035. |
| `workloadIdentityConfig` | WorkloadIdentityConfig | — |

### `InstancePropertiesPatch` fields

| Field | Type | Description |
|---|---|---|
| `exposeHostTopology` | boolean | This optional flag exposes the hashed physical host ID. |
| `labels` | `map<string, string>` | The label key-value pairs that you want to patch onto the instance. |
| `metadata` | `map<string, string>` | The metadata key-value pairs that you want to patch onto the instance. For more information, see Project and instance metadata. |

### `InstanceReference` fields

| Field | Type | Description |
|---|---|---|
| `instance` | string | The URL for a specific instance. @required compute.instancegroups.addInstances/removeInstances |

### `InstanceSettings` fields

| Field | Type | Description |
|---|---|---|
| `fingerprint` | string (byte) | Specifies a fingerprint for instance settings, which is essentially a hash of the instance settings resource's contents and used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update the instance settings resource. You must always provide an up-to-date fingerprint hash in order to update or change the resource, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the resource. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#instance_settings for instance settings. |
| `metadata` | InstanceSettingsMetadata | The metadata key/value pairs assigned to all the instances in the corresponding scope. |
| `zone` | string | Output only. \[Output Only\] URL of the zone where the resource resides You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `InstanceSettings` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Email address of the service account. |
| `fingerprint` | string (byte) | Specifies a fingerprint for instance settings, which is essentially a hash of the instance settings resource's contents and used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update the instance settings resource. You must always provide an up-to-date fingerprint hash in order to update or change the resource, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the resource. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#instance_settings for instance settings. |
| `metadata` | InstanceSettingsMetadata | The metadata key/value pairs assigned to all the instances in the corresponding scope. |
| `zone` | string | Output only. \[Output Only\] URL of the zone where the resource resides You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `InstanceSettingsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `items` | `map<string, string>` | A metadata key/value items map. The total size of all keys and values must be less than 512KB. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#metadata for metadata. |

### `InstanceTemplate` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] The creation timestamp for this instance template inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] A unique identifier for this instance template. The server defines this identifier. |
| `kind` | string | Output only. \[Output Only\] The resource type, which is alwayscompute#instanceTemplate for instance templates. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `properties` | InstanceProperties (definitions by version: [`InstanceProperties` (v1)](#instanceproperties), [`InstanceProperties` (preview)](#instanceproperties-preview), [`InstanceProperties` (beta)](#instanceproperties-beta)) | The instance properties for this instance template. |
| `region` | string | Output only. \[Output Only\] URL of the region where the instance template resides. Only applicable for regional resources. |
| `selfLink` | string | Output only. \[Output Only\] The URL for this instance template. The server defines this URL. |
| `sourceInstance` | string | The source instance used to create the template. You can provide this as a partial or full URL to the resource. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/instances/instance - projects/project/zones/zone/instances/instance |
| `sourceInstanceParams` | SourceInstanceParams | The source instance params to use to create this instance template. |

### `InstanceTemplate` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] The creation timestamp for this instance template inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] A unique identifier for this instance template. The server defines this identifier. |
| `kind` | string | Output only. \[Output Only\] The resource type, which is alwayscompute#instanceTemplate for instance templates. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `properties` | InstanceProperties (definition for this version: [`InstanceProperties` (alpha)](#instanceproperties-alpha)) | The instance properties for this instance template. |
| `region` | string | Output only. \[Output Only\] URL of the region where the instance template resides. Only applicable for regional resources. |
| `selfLink` | string | Output only. \[Output Only\] The URL for this instance template. The server defines this URL. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `sourceInstance` | string | The source instance used to create the template. You can provide this as a partial or full URL to the resource. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/instances/instance - projects/project/zones/zone/instances/instance |
| `sourceInstanceParams` | SourceInstanceParams | The source instance params to use to create this instance template. |

### `InstanceTemplateAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, InstanceTemplatesScopedList>` | A list of InstanceTemplatesScopedList resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstanceTemplateList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<InstanceTemplate>` (definitions by version: [`InstanceTemplate` (v1, preview, beta)](#instancetemplate), [`InstanceTemplate` (alpha)](#instancetemplate-alpha)) | A list of InstanceTemplate resources. |
| `kind` | string | Output only. \[Output Only\] The resource type, which is alwayscompute#instanceTemplatesListResponse for instance template lists. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstanceTemplatesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `instanceTemplates` | `array<InstanceTemplate>` (definitions by version: [`InstanceTemplate` (v1, preview, beta)](#instancetemplate), [`InstanceTemplate` (alpha)](#instancetemplate-alpha)) | \[Output Only\] A list of instance templates that are contained within the specified project and zone. |
| `warning` | object | \[Output Only\] An informational warning that replaces the list of instance templates when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstanceWithNamedPorts` fields

| Field | Type | Description |
|---|---|---|
| `instance` | string | Output only. \[Output Only\] The URL of the instance. |
| `namedPorts` | `array<NamedPort>` | Output only. \[Output Only\] The named ports that belong to this instance group. |
| `status` | string enum | Output only. \[Output Only\] The status of the instance. Values: `DEPROVISIONING`, `PENDING`, `PENDING_STOP`, `PROVISIONING`, `REPAIRING`, `RUNNING`, `STAGING`, `STOPPED`, `STOPPING`, `SUSPENDED`, `SUSPENDING`, `TERMINATED`. |

### `InstancesAddResourcePoliciesRequest` fields

| Field | Type | Description |
|---|---|---|
| `resourcePolicies` | `array<string>` | Resource policies to be added to this instance. |

### `InstancesBulkInsertOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `perLocationStatus` | `map<string, BulkInsertOperationStatus>` | Status information per location (location name is key). Example key: zones/us-central1-a |

### `InstancesGetEffectiveFirewallsResponse` fields

| Field | Type | Description |
|---|---|---|
| `firewallPolicys` | `array<InstancesGetEffectiveFirewallsResponseEffectiveFirewallPolicy>` | \[Output Only\] Effective firewalls from firewall policies. |
| `firewalls` | `array<Firewall>` (definition for this version: [`Firewall` (v1, preview)](./compute-3.md#firewall)) | Effective firewalls on the instance. |

### `InstancesGetEffectiveFirewallsResponse` (beta) fields

| Field | Type | Description |
|---|---|---|
| `firewallPolicys` | `array<InstancesGetEffectiveFirewallsResponseEffectiveFirewallPolicy>` | \[Output Only\] Effective firewalls from firewall policies. |
| `firewalls` | `array<Firewall>` (definitions by version: [`Firewall` (beta)](./compute-3.md#firewall-beta), [`Firewall` (alpha)](./compute-3.md#firewall-alpha)) | Effective firewalls on the instance. |
| `organizationFirewalls` | `array<InstancesGetEffectiveFirewallsResponseOrganizationFirewallPolicy>` | Effective firewalls from organization policies. |

### `InstancesGetEffectiveFirewallsResponseEffectiveFirewallPolicy` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Output only. \[Output Only\] Deprecated, please use short name instead. The display name of the firewall policy. |
| `name` | string | Output only. \[Output Only\] The name of the firewall policy. |
| `packetMirroringRules` | `array<FirewallPolicyRule>` | Output only. \[Output Only\] The packet mirroring rules that apply to the instance. |
| `priority` | integer (int32) | Output only. \[Output only\] Priority of firewall policy association. Not applicable for type=HIERARCHY. |
| `rules` | `array<FirewallPolicyRule>` | \[Output Only\] The rules that apply to the instance. Only rules that target the specific VM instance are returned if target service accounts or target secure tags are specified in the rules. |
| `shortName` | string | Output only. \[Output Only\] The short name of the firewall policy. |
| `type` | string enum | Output only. \[Output Only\] The type of the firewall policy. Can be one of HIERARCHY, NETWORK, NETWORK_REGIONAL, SYSTEM_GLOBAL, SYSTEM_REGIONAL. Values: `HIERARCHY`, `NETWORK`, `NETWORK_REGIONAL`, `SYSTEM_GLOBAL`, `SYSTEM_REGIONAL`, `UNSPECIFIED`. |

### `InstancesGetEffectiveFirewallsResponseOrganizationFirewallPolicy` fields

| Field | Type | Description |
|---|---|---|
| `id` | string (uint64) | Output only. The unique identifier for the security policy. This identifier is defined by the server. |
| `rules` | `array<SecurityPolicyRule>` (definitions by version: [`SecurityPolicyRule` (beta)](./compute-12.md#securitypolicyrule-beta), [`SecurityPolicyRule` (alpha)](./compute-12.md#securitypolicyrule-alpha)) | The rules that apply to the network. |

### `InstancesRemoveResourcePoliciesRequest` fields

| Field | Type | Description |
|---|---|---|
| `resourcePolicies` | `array<string>` | Resource policies to be removed from this instance. |

### `InstancesReportHostAsFaultyRequest` fields

| Field | Type | Description |
|---|---|---|
| `disruptionSchedule` | string enum | The disruption schedule for the VM. Required field, only allows IMMEDIATE. Values: `DISRUPTION_SCHEDULE_UNSPECIFIED`, `FUTURE`, `IMMEDIATE`. |
| `faultReasons` | `array<InstancesReportHostAsFaultyRequestFaultReason>` | — |

### `InstancesReportHostAsFaultyRequest` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `actionHint` | string enum | The action hint to report the host as faulty. Values: `ACTION_HINT_UNSPECIFIED`, `DIAGNOSE_AND_REPAIR`, `EXECUTE_ALL_RECOMMENDED_SCANS`. |
| `disruptionSchedule` | string enum | The disruption schedule for the VM. Required field, only allows IMMEDIATE. Values: `DISRUPTION_SCHEDULE_UNSPECIFIED`, `FUTURE`, `IMMEDIATE`. |
| `faultReasons` | `array<InstancesReportHostAsFaultyRequestFaultReason>` | — |

### `InstancesReportHostAsFaultyRequestFaultReason` fields

| Field | Type | Description |
|---|---|---|
| `behavior` | string enum | — Values: `BEHAVIOR_UNSPECIFIED`, `CHIP_ERROR`, `PERFORMANCE`, `SILENT_DATA_CORRUPTION`, `UNRECOVERABLE_GPU_ERROR`. |
| `description` | string | — |

### `InstancesResumeRequest` fields

| Field | Type | Description |
|---|---|---|
| `disks` | `array<CustomerEncryptionKeyProtectedDisk>` | Array of disks associated with this instance that are protected with acustomer-supplied encryption key. In order to resume the instance, the disk url and its corresponding key must be provided. If the disk is not protected with a customer-supplied encryption key it should not be specified. |
| `instanceEncryptionKey` | CustomerEncryptionKey | Decrypts data associated with an instance that is protected with acustomer-supplied encryption key. If the instance you are starting is protected with a customer-supplied encryption key, the correct key must be provided otherwise the instance resume will not succeed. |

### `InstancesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<Instance>` (definitions by version: [`Instance` (v1, preview)](./compute-5.md#instance), [`Instance` (beta)](./compute-5.md#instance-beta), [`Instance` (alpha)](./compute-5.md#instance-alpha)) | \[Output Only\] A list of instances contained in this scope. |
| `warning` | object | \[Output Only\] Informational warning which replaces the list of instances when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstancesSetLabelsRequest` fields

| Field | Type | Description |
|---|---|---|
| `labelFingerprint` | string (byte) | Fingerprint of the previous set of labels for this resource, used to prevent conflicts. Provide the latest fingerprint value when making a request to add or change labels. |
| `labels` | `map<string, string>` | — |

### `InstancesSetMachineResourcesRequest` fields

| Field | Type | Description |
|---|---|---|
| `guestAccelerators` | `array<AcceleratorConfig>` | A list of the type and count of accelerator cards attached to the instance. |

### `InstancesSetMachineTypeRequest` fields

| Field | Type | Description |
|---|---|---|
| `machineType` | string | Full or partial URL of the machine type resource. See Machine Types for a full list of machine types. For example:zones/us-central1-f/machineTypes/n1-standard-1 |

### `InstancesSetMinCpuPlatformRequest` fields

| Field | Type | Description |
|---|---|---|
| `minCpuPlatform` | string | Minimum cpu/platform this instance should be started at. |

### `InstancesSetNameRequest` fields

| Field | Type | Description |
|---|---|---|
| `currentName` | string | The current name of this resource, used to prevent conflicts. Provide the latest name when making a request to change name. |
| `name` | string | The name to be applied to the instance. Needs to be RFC 1035 compliant. |

### `InstancesSetSecurityPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `networkInterfaces` | `array<string>` | The network interfaces that the security policy will be applied to. Network interfaces use the nicN naming format. You can only set a security policy for network interfaces with an access config. |
| `securityPolicy` | string | A full or partial URL to a security policy to add to this instance. If this field is set to an empty string it will remove the associated security policy. |

### `InstancesSetServiceAccountRequest` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Email address of the service account. |
| `scopes` | `array<string>` | The list of scopes to be made available for this service account. |

### `InstancesStartWithEncryptionKeyRequest` fields

| Field | Type | Description |
|---|---|---|
| `disks` | `array<CustomerEncryptionKeyProtectedDisk>` | Array of disks associated with this instance that are protected with acustomer-supplied encryption key. In order to start the instance, the disk url and its corresponding key must be provided. If the disk is not protected with a customer-supplied encryption key it should not be specified. |

### `InstancesStartWithEncryptionKeyRequest` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `disks` | `array<CustomerEncryptionKeyProtectedDisk>` | Array of disks associated with this instance that are protected with acustomer-supplied encryption key. In order to start the instance, the disk url and its corresponding key must be provided. If the disk is not protected with a customer-supplied encryption key it should not be specified. |
| `instanceEncryptionKey` | CustomerEncryptionKey | Decrypts data associated with an instance that is protected with acustomer-supplied encryption key. If the instance you are starting is protected with a customer-supplied encryption key, the correct key must be provided otherwise the instance start will not succeed. |

### `InstancesTroubleshootOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `troubleshootOutput` | string | Output only. \[Output Only\] Serialized output of the troubleshooting diagnostic run. |

### `InstancesTroubleshootRequest` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string | Input only. Timestamp representing the end of the troubleshooting window in RFC3339 text format. If omitted, defaults to 'now'. |
| `startTime` | string | Input only. Timestamp representing the beginning of the troubleshooting window in RFC3339 text format. If omitted, defaults to the last 12 hours. |

### `InstantSnapshot` fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | Output only. \[Output Only\] The architecture of the instant snapshot. Valid values are ARM64 or X86_64. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `diskSizeGb` | string (int64) | Output only. \[Output Only\] Size of the source disk, specified in GB. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#instantSnapshot for InstantSnapshot resources. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this InstantSnapshot, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a InstantSnapshot. |
| `labels` | `map<string, string>` | Labels to apply to this InstantSnapshot. These can be later modified by the setLabels method. Label values may be empty. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | InstantSnapshotParams | Input only. Additional params passed with the request, but not persisted as part of resource payload. |
| `region` | string | Output only. \[Output Only\] URL of the region where the instant snapshot resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `resourceStatus` | InstantSnapshotResourceStatus | Output only. \[Output Only\] Status information for the instant snapshot resource. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `sourceDisk` | string | URL of the source disk used to create this instant snapshot. Note that the source disk must be in the same zone/region as the instant snapshot to be created. This can be a full or valid partial URL. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/disks/disk - https://www.googleapis.com/compute/v1/projects/project/regions/region/disks/disk - projects/project/zones/zone/disks/disk - projects/project/regions/region/disks/disk - zones/zone/disks/disk - regions/region/disks/disk |
| `sourceDiskId` | string | Output only. \[Output Only\] The ID value of the disk used to create this InstantSnapshot. This value may be used to determine whether the InstantSnapshot was taken from the current or a previous instance of a given disk name. |
| `sourceInstantSnapshotGroup` | string | Output only. \[Output Only\] URL of the source instant snapshot this instant snapshot is part of. Note that the source instant snapshot group must be in the same zone/region as the instant snapshot to be created. This can be a full or valid partial URL. |
| `sourceInstantSnapshotGroupId` | string | Output only. \[Output Only\] The ID value of the source instant snapshot group this InstantSnapshot is part of. This value may be used to determine whether the InstantSnapshot was created as part of an InstantSnapshotGroup creation. |
| `status` | string enum | Output only. \[Output Only\] The status of the instantSnapshot. This can beCREATING, DELETING, FAILED, orREADY. Values: `CREATING`, `DELETING`, `FAILED`, `READY`, `UNAVAILABLE`. |
| `zone` | string | Output only. \[Output Only\] URL of the zone where the instant snapshot resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `InstantSnapshot` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | Output only. \[Output Only\] The architecture of the instant snapshot. Valid values are ARM64 or X86_64. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `diskSizeGb` | string (int64) | Output only. \[Output Only\] Size of the source disk, specified in GB. |
| `guestFlush` | boolean | Whether to attempt an application consistent instant snapshot by informing the OS to prepare for the snapshot process. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#instantSnapshot for InstantSnapshot resources. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this InstantSnapshot, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a InstantSnapshot. |
| `labels` | `map<string, string>` | Labels to apply to this InstantSnapshot. These can be later modified by the setLabels method. Label values may be empty. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | InstantSnapshotParams | Input only. Additional params passed with the request, but not persisted as part of resource payload. |
| `region` | string | Output only. \[Output Only\] URL of the region where the instant snapshot resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `resourceStatus` | InstantSnapshotResourceStatus | Output only. \[Output Only\] Status information for the instant snapshot resource. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `sourceDisk` | string | URL of the source disk used to create this instant snapshot. Note that the source disk must be in the same zone/region as the instant snapshot to be created. This can be a full or valid partial URL. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/disks/disk - https://www.googleapis.com/compute/v1/projects/project/regions/region/disks/disk - projects/project/zones/zone/disks/disk - projects/project/regions/region/disks/disk - zones/zone/disks/disk - regions/region/disks/disk |
| `sourceDiskId` | string | Output only. \[Output Only\] The ID value of the disk used to create this InstantSnapshot. This value may be used to determine whether the InstantSnapshot was taken from the current or a previous instance of a given disk name. |
| `sourceInstantSnapshotGroup` | string | Output only. \[Output Only\] URL of the source instant snapshot this instant snapshot is part of. Note that the source instant snapshot group must be in the same zone/region as the instant snapshot to be created. This can be a full or valid partial URL. |
| `sourceInstantSnapshotGroupId` | string | Output only. \[Output Only\] The ID value of the source instant snapshot group this InstantSnapshot is part of. This value may be used to determine whether the InstantSnapshot was created as part of an InstantSnapshotGroup creation. |
| `status` | string enum | Output only. \[Output Only\] The status of the instantSnapshot. This can beCREATING, DELETING, FAILED, orREADY. Values: `CREATING`, `DELETING`, `FAILED`, `READY`, `UNAVAILABLE`. |
| `zone` | string | Output only. \[Output Only\] URL of the zone where the instant snapshot resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `InstantSnapshotAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, InstantSnapshotsScopedList>` | A list of InstantSnapshotsScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#instantSnapshotAggregatedList for aggregated lists of instantSnapshots. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstantSnapshotGroup` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | Optional. An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#instantSnapshotGroup for InstantSnapshotGroup resources. |
| `name` | string | Identifier. Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `region` | string | Output only. \[Output Only\] URL of the region where the instant snapshot group resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `resourceStatus` | InstantSnapshotGroupResourceStatus | Output only. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `sourceConsistencyGroup` | string | — |
| `status` | string enum | Output only. \[Output Only\] Values: `CREATING`, `DELETING`, `FAILED`, `INVALID`, `READY`, `UNKNOWN`. |
| `zone` | string | Output only. \[Output Only\] URL of the zone where the instant snapshot group resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `InstantSnapshotGroupParameters` fields

| Field | Type | Description |
|---|---|---|
| `sourceInstantSnapshotGroup` | string | The source instant snapshot group used to create disks. You can provide this as a partial or full URL to the resource. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/instantSnapshotGroups/instantSnapshotGroup - projects/project/zones/zone/instantSnapshotGroups/instantSnapshotGroup - zones/zone/instantSnapshotGroups/instantSnapshotGroup |

### `InstantSnapshotGroupResourceStatus` fields

| Field | Type | Description |
|---|---|---|
| `consistencyMembershipResolutionTime` | string (google-datetime) | Output only. \[Output Only\] |
| `sourceInfo` | InstantSnapshotGroupSourceInfo | Output only. \[Output Only\] |

### `InstantSnapshotGroupSourceInfo` fields

| Field | Type | Description |
|---|---|---|
| `consistencyGroup` | string | Output only. |
| `consistencyGroupId` | string | Output only. |

### `InstantSnapshotList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<InstantSnapshot>` (definitions by version: [`InstantSnapshot` (v1, preview, beta)](#instantsnapshot), [`InstantSnapshot` (alpha)](#instantsnapshot-alpha)) | A list of InstantSnapshot resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstantSnapshotParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the instant snapshot. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |

### `InstantSnapshotResourceStatus` fields

| Field | Type | Description |
|---|---|---|
| `storageSizeBytes` | string (int64) | \[Output Only\] The storage size of this instant snapshot. |

### `InstantSnapshotsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `instantSnapshots` | `array<InstantSnapshot>` (definitions by version: [`InstantSnapshot` (v1, preview, beta)](./compute-6.md#instantsnapshot), [`InstantSnapshot` (alpha)](./compute-6.md#instantsnapshot-alpha)) | \[Output Only\] A list of instantSnapshots contained in this scope. |
| `warning` | object | \[Output Only\] Informational warning which replaces the list of instantSnapshots when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `Int64RangeMatch` fields

| Field | Type | Description |
|---|---|---|
| `rangeEnd` | string (int64) | The end of the range (exclusive) in signed long integer format. |
| `rangeStart` | string (int64) | The start of the range (inclusive) in signed long integer format. |

### `Interconnect` fields

| Field | Type | Description |
|---|---|---|
| `aaiEnabled` | boolean | Enable or disable the application awareness feature on this Cloud Interconnect. |
| `adminEnabled` | boolean | Administrative status of the interconnect. When this is set to true, the Interconnect is functional and can carry traffic. When set to false, no packets can be carried over the interconnect and no BGP routes are exchanged over it. By default, the status is set to true. |
| `applicationAwareInterconnect` | InterconnectApplicationAwareInterconnect | Configuration information for application awareness on this Cloud Interconnect. |
| `availableFeatures` | `array<string enum>` | \[Output only\] List of features available for this Interconnect connection, which can take one of the following values: - IF_MACSEC: If present, then the Interconnect connection is provisioned on MACsec capable hardware ports. If not present, then the Interconnect connection is provisioned on non-MACsec capable ports. Any attempt to enable MACsec will fail. - IF_CROSS_SITE_NETWORK: If present, then the Interconnect connection is provisioned exclusively for Cross-Site Networking. Any attempt to configure VLAN attachments will fail. If not present, then the Interconnect connection is not provisioned for Cross-Site Networking. Any attempt to use it for Cross-Site Networking will fail. Values: `IF_CROSS_SITE_NETWORK`, `IF_L2_FORWARDING`, `IF_MACSEC`. |
| `circuitInfos` | `array<InterconnectCircuitInfo>` | Output only. \[Output Only\] A list of CircuitInfo objects, that describe the individual circuits in this LAG. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `customerName` | string | Customer name, to put in the Letter of Authorization as the party authorized to request a crossconnect. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `effectiveLocation` | string | Output only. URL of the InterconnectLocation object that represents where this connection is to be provisioned. By default it will be the same as the location field. |
| `expectedOutages` | `array<InterconnectOutageNotification>` | Output only. \[Output Only\] A list of outages expected for this Interconnect. |
| `googleIpAddress` | string | Output only. \[Output Only\] IP address configured on the Google side of the Interconnect link. This can be used only for ping tests. |
| `googleReferenceId` | string | Output only. \[Output Only\] Google reference ID to be used when raising support tickets with Google or otherwise to debug backend connectivity issues. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `interconnectAttachments` | `array<string>` | Output only. \[Output Only\] A list of the URLs of all InterconnectAttachments configured to use this Interconnect. |
| `interconnectGroups` | `array<string>` | Output only. \[Output Only\] URLs of InterconnectGroups that include this Interconnect. Order is arbitrary and items are unique. |
| `interconnectType` | string enum | Type of interconnect, which can take one of the following values: - PARTNER: A partner-managed interconnection shared between customers though a partner. - DEDICATED: A dedicated physical interconnection with the customer. Note that a value IT_PRIVATE has been deprecated in favor of DEDICATED. Values: `DEDICATED`, `IT_PRIVATE`, `PARTNER`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#interconnect for interconnects. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this Interconnect, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an Interconnect. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `linkType` | string enum | Type of link requested, which can take one of the following values: - LINK_TYPE_ETHERNET_10G_LR: A 10G Ethernet with LR optics - LINK_TYPE_ETHERNET_100G_LR: A 100G Ethernet with LR optics. - LINK_TYPE_ETHERNET_400G_LR4: A 400G Ethernet with LR4 optics. Note that this field indicates the speed of each of the links in the bundle, not the speed of the entire bundle. Values: `LINK_TYPE_ETHERNET_100G_LR`, `LINK_TYPE_ETHERNET_10G_LR`, `LINK_TYPE_ETHERNET_400G_LR4`. |
| `location` | string | URL of the InterconnectLocation object that represents where this connection is to be provisioned. |
| `macsec` | InterconnectMacsec (definitions by version: [`InterconnectMacsec` (v1, preview)](./compute-7.md#interconnectmacsec), [`InterconnectMacsec` (beta, alpha)](./compute-7.md#interconnectmacsec-beta)) | Configuration that enables Media Access Control security (MACsec) on the Cloud Interconnect connection between Google and your on-premises router. |
| `macsecEnabled` | boolean | Enable or disable MACsec on this Interconnect connection. MACsec enablement fails if the MACsec object is not specified. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `nocContactEmail` | string | Email address to contact the customer NOC for operations and maintenance notifications regarding this Interconnect. If specified, this will be used for notifications in addition to all other forms described, such as Cloud Monitoring logs alerting and Cloud Notifications. This field is required for users who sign up for Cloud Interconnect using workforce identity federation. |
| `operationalStatus` | string enum | Output only. \[Output Only\] The current status of this Interconnect's functionality, which can take one of the following values: - OS_ACTIVE: A valid Interconnect, which is turned up and is ready to use. Attachments may be provisioned on this Interconnect. - OS_UNPROVISIONED: An Interconnect that has not completed turnup. No attachments may be provisioned on this Interconnect. - OS_UNDER_MAINTENANCE: An Interconnect that is undergoing internal maintenance. No attachments may be provisioned or updated on this Interconnect. Values: `OS_ACTIVE`, `OS_UNPROVISIONED`. |
| `params` | InterconnectParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `peerIpAddress` | string | Output only. \[Output Only\] IP address configured on the customer side of the Interconnect link. The customer should configure this IP address during turnup when prompted by Google NOC. This can be used only for ping tests. |
| `provisionedLinkCount` | integer (int32) | Output only. \[Output Only\] Number of links actually provisioned in this interconnect. |
| `remoteLocation` | string | Indicates that this is a Cross-Cloud Interconnect. This field specifies the location outside of Google's network that the interconnect is connected to. |
| `requestedFeatures` | `array<string enum>` | Optional. This parameter can be provided only with Interconnect INSERT. It isn't valid for Interconnect PATCH. List of features requested for this Interconnect connection, which can take one of the following values: - IF_MACSEC: If specified, then the connection is created on MACsec capable hardware ports. If not specified, non-MACsec capable ports will also be considered. - IF_CROSS_SITE_NETWORK: If specified, then the connection is created exclusively for Cross-Site Networking. The connection can not be used for Cross-Site Networking unless this feature is specified. Values: `IF_CROSS_SITE_NETWORK`, `IF_L2_FORWARDING`, `IF_MACSEC`. |
| `requestedLinkCount` | integer (int32) | Target number of physical links in the link bundle, as requested by the customer. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. Server-defined URL for this resource with the resource id. |
| `state` | string enum | Output only. \[Output Only\] The current state of Interconnect functionality, which can take one of the following values: - ACTIVE: The Interconnect is valid, turned up and ready to use. Attachments may be provisioned on this Interconnect. - UNPROVISIONED: The Interconnect has not completed turnup. No attachments may be provisioned on this Interconnect. - UNDER_MAINTENANCE: The Interconnect is undergoing internal maintenance. No attachments may be provisioned or updated on this Interconnect. Values: `ACTIVE`, `UNPROVISIONED`. |
| `subzone` | string enum | To be deprecated. Values: `SUBZONE_A`, `SUBZONE_B`. |
| `wireGroups` | `array<string>` | Output only. \[Output Only\] A list of the URLs of all CrossSiteNetwork WireGroups configured to use this Interconnect. The Interconnect cannot be deleted if this list is non-empty. |

### `InterconnectApplicationAwareInterconnect` fields

| Field | Type | Description |
|---|---|---|
| `bandwidthPercentagePolicy` | InterconnectApplicationAwareInterconnectBandwidthPercentagePolicy | — |
| `profileDescription` | string | Description for the application awareness profile on this Cloud Interconnect. |
| `shapeAveragePercentages` | `array<InterconnectApplicationAwareInterconnectBandwidthPercentage>` | Optional field to specify a list of shape average percentages to be applied in conjunction with StrictPriorityPolicy or BandwidthPercentagePolicy. |
| `strictPriorityPolicy` | InterconnectApplicationAwareInterconnectStrictPriorityPolicy | — |

### `InterconnectApplicationAwareInterconnectBandwidthPercentage` fields

| Field | Type | Description |
|---|---|---|
| `percentage` | integer (uint32) | Bandwidth percentage for a specific traffic class. |
| `trafficClass` | string enum | TrafficClass whose bandwidth percentage is being specified. Values: `TC1`, `TC2`, `TC3`, `TC4`, `TC5`, `TC6`. |

### `InterconnectApplicationAwareInterconnectBandwidthPercentagePolicy` fields

| Field | Type | Description |
|---|---|---|
| `bandwidthPercentages` | `array<InterconnectApplicationAwareInterconnectBandwidthPercentage>` | Specify bandwidth percentages for various traffic classes for queuing type Bandwidth Percent. |

### `InterconnectAttachment` fields

| Field | Type | Description |
|---|---|---|
| `adminEnabled` | boolean | Determines whether this Attachment will carry packets. Not present for PARTNER_PROVIDER. |
| `attachmentGroup` | string | Output only. \[Output Only\] URL of the AttachmentGroup that includes this Attachment. |
| `bandwidth` | string enum | Provisioned bandwidth capacity for the interconnect attachment. For attachments of type DEDICATED, the user can set the bandwidth. For attachments of type PARTNER, the Google Partner that is operating the interconnect must set the bandwidth. Output only for PARTNER type, mutable for PARTNER_PROVIDER and DEDICATED, and can take one of the following values: - BPS_50M: 50 Mbit/s - BPS_100M: 100 Mbit/s - BPS_200M: 200 Mbit/s - BPS_300M: 300 Mbit/s - BPS_400M: 400 Mbit/s - BPS_500M: 500 Mbit/s - BPS_1G: 1 Gbit/s - BPS_2G: 2 Gbit/s - BPS_5G: 5 Gbit/s - BPS_10G: 10 Gbit/s - BPS_20G: 20 Gbit/s - BPS_50G: 50 Gbit/s - BPS_100G: 100 Gbit/s - BPS_400G: 400 Gbit/s Values: `BPS_100G`, `BPS_100M`, `BPS_10G`, `BPS_1G`, `BPS_200M`, `BPS_20G`, `BPS_2G`, `BPS_300M`, `BPS_400G`, `BPS_400M`, `BPS_500M`, `BPS_50G`, `BPS_50M`, `BPS_5G`. |
| `candidateCloudRouterIpAddress` | string | Single IPv4 address + prefix length to be configured on the cloud router interface for this interconnect attachment. - Both candidate_cloud_router_ip_address and candidate_customer_router_ip_address fields must be set or both must be unset. - Prefix length of both candidate_cloud_router_ip_address and candidate_customer_router_ip_address must be the same. - Max prefix length is 31. |
| `candidateCloudRouterIpv6Address` | string | Single IPv6 address + prefix length to be configured on the cloud router interface for this interconnect attachment. - Both candidate_cloud_router_ipv6_address and candidate_customer_router_ipv6_address fields must be set or both must be unset. - Prefix length of both candidate_cloud_router_ipv6_address and candidate_customer_router_ipv6_address must be the same. - Max prefix length is 126. |
| `candidateCustomerRouterIpAddress` | string | Single IPv4 address + prefix length to be configured on the customer router interface for this interconnect attachment. |
| `candidateCustomerRouterIpv6Address` | string | Single IPv6 address + prefix length to be configured on the customer router interface for this interconnect attachment. |
| `candidateIpv6Subnets` | `array<string>` | This field is not available. |
| `candidateSubnets` | `array<string>` | Input only. Up to 16 candidate prefixes that can be used to restrict the allocation of cloudRouterIpAddress and customerRouterIpAddress for this attachment. All prefixes must be within link-local address space (169.254.0.0/16) and must be /29 or shorter (/28, /27, etc). Google will attempt to select an unused /29 from the supplied candidate prefix(es). The request will fail if all possible /29s are in use on Google's edge. If not supplied, Google will randomly select an unused /29 from all of link-local space. |
| `cloudRouterIpAddress` | string | Output only. \[Output Only\] IPv4 address + prefix length to be configured on Cloud Router Interface for this interconnect attachment. |
| `cloudRouterIpv6Address` | string | Output only. \[Output Only\] IPv6 address + prefix length to be configured on Cloud Router Interface for this interconnect attachment. |
| `cloudRouterIpv6InterfaceId` | string | This field is not available. |
| `configurationConstraints` | InterconnectAttachmentConfigurationConstraints | Output only. \[Output Only\] Constraints for this attachment, if any. The attachment does not work if these constraints are not met. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `customerRouterIpAddress` | string | Output only. \[Output Only\] IPv4 address + prefix length to be configured on the customer router subinterface for this interconnect attachment. |
| `customerRouterIpv6Address` | string | Output only. \[Output Only\] IPv6 address + prefix length to be configured on the customer router subinterface for this interconnect attachment. |
| `customerRouterIpv6InterfaceId` | string | This field is not available. |
| `dataplaneVersion` | integer (int32) | Output only. \[Output Only\] Dataplane version for this InterconnectAttachment. This field is only present for Dataplane version 2 and higher. Absence of this field in the API output indicates that the Dataplane is version 1. |
| `description` | string | An optional description of this resource. |
| `edgeAvailabilityDomain` | string enum | Input only. Desired availability domain for the attachment. Only available for type PARTNER, at creation time, and can take one of the following values: - AVAILABILITY_DOMAIN_ANY - AVAILABILITY_DOMAIN_1 - AVAILABILITY_DOMAIN_2 For improved reliability, customers should configure a pair of attachments, one per availability domain. The selected availability domain will be provided to the Partner via the pairing key, so that the provisioned circuit will lie in the specified domain. If not specified, the value will default to AVAILABILITY_DOMAIN_ANY. Values: `AVAILABILITY_DOMAIN_1`, `AVAILABILITY_DOMAIN_2`, `AVAILABILITY_DOMAIN_ANY`. |
| `encryption` | string enum | Indicates the user-supplied encryption option of this VLAN attachment (interconnectAttachment). Can only be specified at attachment creation for PARTNER or DEDICATED attachments. Possible values are: - NONE - This is the default value, which means that the VLAN attachment carries unencrypted traffic. VMs are able to send traffic to, or receive traffic from, such a VLAN attachment. - IPSEC - The VLAN attachment carries only encrypted traffic that is encrypted by an IPsec device, such as an HA VPN gateway or third-party IPsec VPN. VMs cannot directly send traffic to, or receive traffic from, such a VLAN attachment. To use \*HA VPN over Cloud Interconnect\*, the VLAN attachment must be created with this option. Values: `IPSEC`, `NONE`. |
| `googleReferenceId` | string | Output only. \[Output Only\] Google reference ID, to be used when raising support tickets with Google or otherwise to debug backend connectivity issues. \[Deprecated\] This field is not used. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `interconnect` | string | URL of the underlying Interconnect object that this attachment's traffic will traverse through. |
| `ipsecInternalAddresses` | `array<string>` | A list of URLs of addresses that have been reserved for the VLAN attachment. Used only for the VLAN attachment that has the encryption option as IPSEC. The addresses must be regional internal IP address ranges. When creating an HA VPN gateway over the VLAN attachment, if the attachment is configured to use a regional internal IP address, then the VPN gateway's IP address is allocated from the IP address range specified here. For example, if the HA VPN gateway's interface 0 is paired to this VLAN attachment, then a regional internal IP address for the VPN gateway interface 0 will be allocated from the IP address specified for this VLAN attachment. If this field is not specified when creating the VLAN attachment, then later on when creating an HA VPN gateway on this VLAN attachment, the HA VPN gateway's IP address is allocated from the regional external IP address pool. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#interconnectAttachment for interconnect attachments. |
| `l2Forwarding` | InterconnectAttachmentL2Forwarding | L2 Interconnect Attachment related config. This field is required if the type is L2_DEDICATED. The configuration specifies how VLAN tags (like dot1q, qinq, or dot1ad) within L2 packets are mapped to the destination appliances IP addresses. The packet is then encapsulated with the appliance IP address and sent to the edge appliance. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this InterconnectAttachment, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an InterconnectAttachment. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `mtu` | integer (int32) | Maximum Transmission Unit (MTU), in bytes, of packets passing through this interconnect attachment. Valid values are 1440, 1460, 1500, and 8896. If not specified, the value will default to 1440. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `operationalStatus` | string enum | Output only. \[Output Only\] The current status of whether or not this interconnect attachment is functional, which can take one of the following values: - OS_ACTIVE: The attachment has been turned up and is ready to use. - OS_UNPROVISIONED: The attachment is not ready to use yet, because turnup is not complete. Values: `OS_ACTIVE`, `OS_UNPROVISIONED`. |
| `pairingKey` | string | \[Output only for type PARTNER. Input only for PARTNER_PROVIDER. Not present for DEDICATED\]. The opaque identifier of a PARTNER attachment used to initiate provisioning with a selected partner. Of the form "XXXXX/region/domain" |
| `params` | InterconnectAttachmentParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `partnerAsn` | string (int64) | Optional BGP ASN for the router supplied by a Layer 3 Partner if they configured BGP on behalf of the customer. Output only for PARTNER type, input only for PARTNER_PROVIDER, not available for DEDICATED. |
| `partnerMetadata` | InterconnectAttachmentPartnerMetadata | Informational metadata about Partner attachments from Partners to display to customers. Output only for PARTNER type, mutable for PARTNER_PROVIDER, not available for DEDICATED. |
| `privateInterconnectInfo` | InterconnectAttachmentPrivateInfo | Output only. \[Output Only\] Information specific to an InterconnectAttachment. This property is populated if the interconnect that this is attached to is of type DEDICATED. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional interconnect attachment resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `remoteService` | string | Output only. \[Output Only\] If the attachment is on a Cross-Cloud Interconnect connection, this field contains the interconnect's remote location service provider. Example values: "Amazon Web Services" "Microsoft Azure". The field is set only for attachments on Cross-Cloud Interconnect connections. Its value is copied from the InterconnectRemoteLocation remoteService field. |
| `router` | string | URL of the Cloud Router to be used for dynamic routing. This router must be in the same region as this InterconnectAttachment. The InterconnectAttachment will automatically connect the Interconnect to the network & region within which the Cloud Router is configured. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `stackType` | string enum | The stack type for this interconnect attachment to identify whether the IPv6 feature is enabled or not. If not specified, IPV4_ONLY will be used. This field can be both set at interconnect attachments creation and update interconnect attachment operations. Values: `IPV4_IPV6`, `IPV4_ONLY`. |
| `state` | string enum | Output only. \[Output Only\] The current state of this attachment's functionality. Enum values ACTIVE and UNPROVISIONED are shared by DEDICATED/PRIVATE, PARTNER, and PARTNER_PROVIDER interconnect attachments, while enum values PENDING_PARTNER, PARTNER_REQUEST_RECEIVED, and PENDING_CUSTOMER are used for only PARTNER and PARTNER_PROVIDER interconnect attachments. This state can take one of the following values: - ACTIVE: The attachment has been turned up and is ready to use. - UNPROVISIONED: The attachment is not ready to use yet, because turnup is not complete. - PENDING_PARTNER: A newly-created PARTNER attachment that has not yet been configured on the Partner side. - PARTNER_REQUEST_RECEIVED: A PARTNER attachment is in the process of provisioning after a PARTNER_PROVIDER attachment was created that references it. - PENDING_CUSTOMER: A PARTNER or PARTNER_PROVIDER attachment that is waiting for a customer to activate it. - DEFUNCT: The attachment was deleted externally and is no longer functional. This could be because the associated Interconnect was removed, or because the other side of a Partner attachment was deleted. Values: `ACTIVE`, `DEFUNCT`, `PARTNER_REQUEST_RECEIVED`, `PENDING_CUSTOMER`, `PENDING_PARTNER`, `STATE_UNSPECIFIED`, `UNPROVISIONED`. |
| `subnetLength` | integer (int32) | Input only. Length of the IPv4 subnet mask. Allowed values: - 29 (default) - 30 The default value is 29, except for Cross-Cloud Interconnect connections that use an InterconnectRemoteLocation with a constraints.subnetLengthRange.min equal to 30. For example, connections that use an Azure remote location fall into this category. In these cases, the default value is 30, and requesting 29 returns an error. Where both 29 and 30 are allowed, 29 is preferred, because it gives Google Cloud Support more debugging visibility. |
| `type` | string enum | The type of interconnect attachment this is, which can take one of the following values: - DEDICATED: an attachment to a Dedicated Interconnect. - PARTNER: an attachment to a Partner Interconnect, created by the customer. - PARTNER_PROVIDER: an attachment to a Partner Interconnect, created by the partner. - L2_DEDICATED: a L2 attachment to a Dedicated Interconnect. Values: `DEDICATED`, `L2_DEDICATED`, `PARTNER`, `PARTNER_PROVIDER`. |
| `vlanTag8021q` | integer (int32) | The IEEE 802.1Q VLAN tag for this attachment, in the range 2-4093. Only specified at creation time. |

## Notes

- Generated from the Discovery document(s) v1, preview, beta, alpha of `compute` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/compute.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.v1.json, preview (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.preview.json, beta (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.beta.json, alpha (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Fields of an inline object (a field whose Discovery definition has its own `properties`) are listed as `parent.child` rows below the parent row; `[]` marks the elements of an array, for example `access[].role`.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `InstanceGroupManagerResizeRequest.count` (beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field is deprecated, please use resize_by instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `resizeBy` (`resize_by` in the description).
- Deprecated: `InstanceGroupManagerResizeRequestStatus.queuingPolicy` (alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field is deprecated, setting queueing policy is no longer supported."
- Deprecated: `InstanceGroupManagerStatusStateful.isStateful` (beta, alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field is deprecated in favor of has_stateful_config." REST JSON field name of the replacement (a separate field with its own type; see its row): `hasStatefulConfig` (`has_stateful_config` in the description).
- Deprecated: `InstanceGroupManagersApplyUpdatesRequest.maximalAction` (alpha) (its Discovery description). Replacement or status stated in the description: "By default REPLACE." "This field is deprecated, please use most_disruptive_allowed_action." REST JSON field name of the replacement (a separate field with its own type; see its row): `mostDisruptiveAllowedAction` (`most_disruptive_allowed_action` in the description).
- Deprecated: `InstanceProperties.identity` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `InstanceProperties.identityCertificate` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `InstancesGetEffectiveFirewallsResponseEffectiveFirewallPolicy.displayName` (v1, preview, beta, alpha) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "\[Output Only\] Deprecated, please use short name instead."
- Deprecated: `InterconnectAttachment.googleReferenceId` (v1, preview, beta) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Source: https://compute.googleapis.com/$discovery/rest?version=v1, https://compute.googleapis.com/$discovery/rest?version=preview, https://compute.googleapis.com/$discovery/rest?version=beta, https://compute.googleapis.com/$discovery/rest?version=alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
