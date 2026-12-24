---
source:
  - https://compute.googleapis.com/$discovery/rest?version=v1
  - https://compute.googleapis.com/$discovery/rest?version=preview
  - https://compute.googleapis.com/$discovery/rest?version=beta
  - https://compute.googleapis.com/$discovery/rest?version=alpha
---

# Compute Engine API message schemas (compute) (part 5/15)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/compute/`.

### `HealthChecksScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `HealthSource`

- Represents a health source. A health source resource specifies the source resources and the health aggregation policy applied to the source resources to determine the aggregated health status.
- Version: v1 (same fields in preview, beta, alpha)

### `HealthSourceAggregatedList`

- Contains a list of HealthSourcesScopedList.
- Version: v1 (same fields in preview, beta, alpha)

### `HealthSourceHealth`

- Response message for RegionHealthSources.GetHealth
- Version: v1 (same fields in preview, beta, alpha)

### `HealthSourceList`

- Version: v1 (same fields in preview, beta, alpha)

### `HealthSourcesGetHealthResponseSourceInfo`

- Version: v1 (same fields in preview, beta, alpha)

### `HealthSourcesGetHealthResponseSourceInfoBackendInfo`

- Version: v1 (same fields in preview, beta, alpha)

### `HealthSourcesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `HealthStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `HealthStatusForNetworkEndpoint`

- Version: v1 (same fields in preview, beta, alpha)

### `Help`

- Provides links to documentation or for performing an out of band action. For example, if a quota check failed with an error indicating the calling project hasn't enabled the accessed service, this can contain a URL pointing directly to the right place in the developer console to flip the bit.
- Version: v1 (same fields in preview, beta, alpha)

### `HelpLink`

- Describes a URL link.
- Version: v1 (same fields in preview, beta, alpha)

### `Host`

- Represents a host resource.
- Version: v1 (same fields in preview, beta, alpha)

### `HostPhysicalTopology`

- Version: v1 (same fields in preview, beta, alpha)

### `HostRule`

- UrlMaps A host-matching rule for a URL. If matched, will use the namedPathMatcher to select the BackendService.
- Version: v1 (same fields in preview, beta, alpha)

### `HostStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `HostsGetVersionRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `HostsListResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `HttpFaultAbort`

- Specification for how requests are aborted as part of fault injection.
- Version: v1 (same fields in preview, beta, alpha)

### `HttpFaultDelay`

- Specifies the delay introduced by the load balancer before forwarding the request to the backend service as part of fault injection.
- Version: v1 (same fields in preview, beta, alpha)

### `HttpFaultInjection`

- The specification for fault injection introduced into traffic to test the resiliency of clients to backend service failure. As part of fault injection, when clients send requests to a backend service, delays can be introduced by the load balancer on a percentage of requests before sending those request to the backend service. Similarly requests from clients can be aborted by the load balancer for a percentage of requests.
- Version: v1 (same fields in preview, beta, alpha)

### `HttpFilterConfig`

- HttpFilterConfiguration supplies additional contextual settings for networkservices.HttpFilter resources enabled by Traffic Director.
- Version: beta (same fields in alpha)

### `HttpHeaderAction`

- The request and response header transformations that take effect before the request is passed along to the selected backendService.
- Version: v1 (same fields in preview, beta, alpha)

### `HttpHeaderMatch`

- matchRule criteria for request header matches.
- Version: v1 (same fields in preview, beta, alpha)

### `HttpHeaderOption`

- Specification determining how headers are added to requests or responses.
- Version: v1 (same fields in preview, beta, alpha)

### `HttpHealthCheck`

- Represents a legacy HTTP Health Check resource. Legacy HTTP health checks are now only required by target pool-based network load balancers. For all other load balancers, including backend service-based network load balancers, and for managed instance group auto-healing, you must use modern (non-legacy) health checks. For more information, seeHealth checks overview.
- Version: v1 (same fields in preview, beta)

### `HttpHealthCheck` (alpha)

- Represents a legacy HTTP Health Check resource. Legacy HTTP health checks are now only required by target pool-based network load balancers. For all other load balancers, including backend service-based network load balancers, and for managed instance group auto-healing, you must use modern (non-legacy) health checks. For more information, seeHealth checks overview.
- Version: alpha

### `HttpHealthCheckList`

- Contains a list of HttpHealthCheck resources.
- Version: v1 (same fields in preview, beta, alpha)

### `HttpQueryParameterMatch`

- HttpRouteRuleMatch criteria for a request's query parameter.
- Version: v1 (same fields in preview, beta, alpha)

### `HttpRedirectAction`

- Specifies settings for an HTTP redirect.
- Version: v1 (same fields in preview, beta, alpha)

### `HttpRetryPolicy`

- The retry policy associates with HttpRouteRule
- Version: v1 (same fields in preview, beta, alpha)

### `HttpRouteAction`

- Version: v1 (same fields in beta, alpha)

### `HttpRouteAction` (preview)

- Version: preview

### `HttpRouteRule`

- The HttpRouteRule setting specifies how to match an HTTP request and the corresponding routing action that load balancing proxies perform.
- Version: v1 (same fields in preview)

### `HttpRouteRule` (beta)

- The HttpRouteRule setting specifies how to match an HTTP request and the corresponding routing action that load balancing proxies perform.
- Version: beta (same fields in alpha)

### `HttpRouteRuleMatch`

- HttpRouteRuleMatch specifies a set of criteria for matching requests to an HttpRouteRule. All specified criteria must be satisfied for a match to occur.
- Version: v1 (same fields in preview, beta, alpha)

### `HttpsHealthCheck`

- Represents a legacy HTTPS Health Check resource. Legacy HTTPS health checks have been deprecated. If you are using a target pool-based network load balancer, you must use a legacy HTTP (not HTTPS) health check. For all other load balancers, including backend service-based network load balancers, and for managed instance group auto-healing, you must use modern (non-legacy) health checks. For more information, seeHealth checks overview.
- Version: v1 (same fields in preview, beta)

### `HttpsHealthCheck` (alpha)

- Represents a legacy HTTPS Health Check resource. Legacy HTTPS health checks have been deprecated. If you are using a target pool-based network load balancer, you must use a legacy HTTP (not HTTPS) health check. For all other load balancers, including backend service-based network load balancers, and for managed instance group auto-healing, you must use modern (non-legacy) health checks. For more information, seeHealth checks overview.
- Version: alpha

### `HttpsHealthCheckList`

- Contains a list of HttpsHealthCheck resources.
- Version: v1 (same fields in preview, beta, alpha)

### `Image`

- Represents an Image resource. You can use images to create boot disks for your VM instances. For more information, read Images.
- Version: v1 (same fields in preview)

### `Image` (alpha)

- Represents an Image resource. You can use images to create boot disks for your VM instances. For more information, read Images.
- Version: alpha

### `Image` (beta)

- Represents an Image resource. You can use images to create boot disks for your VM instances. For more information, read Images.
- Version: beta

### `ImageFamilyView`

- Version: v1 (same fields in preview, beta, alpha)

### `ImageList`

- Contains a list of images.
- Version: v1 (same fields in preview, beta, alpha)

### `ImageOptimizationPolicy`

- The configuration for Cloud CDN's image optimization feature. This feature dynamically processes and delivers images from the network edge. Image Optimization is only available for Global External Application Load Balancers. Either Cloud CDN must be enabled on the backend service or backend bucket serving the route, or cache policy must be configured on the same route.
- Version: v1 (same fields in beta, alpha)

### `ImageParams`

- Additional image params.
- Version: v1 (same fields in preview, beta, alpha)

### `ImageView`

- Represents a read-only view of a global Image resource.
- Version: v1 (same fields in preview, beta, alpha)

### `ImageViewsListResponse`

- Response message for ImageViewsService.List
- Version: v1 (same fields in preview, beta, alpha)

### `InitialStateConfig`

- Initial State for shielded instance, these are public keys which are safe to store in public
- Version: v1 (same fields in preview, beta, alpha)

### `Instance`

- Represents an Instance resource. An instance is a virtual machine that is hosted on Google Cloud Platform. For more information, readVirtual Machine Instances.
- Version: v1 (same fields in preview)

### `Instance` (alpha)

- Represents an Instance resource. An instance is a virtual machine that is hosted on Google Cloud Platform. For more information, readVirtual Machine Instances.
- Version: alpha

### `Instance` (beta)

- Represents an Instance resource. An instance is a virtual machine that is hosted on Google Cloud Platform. For more information, readVirtual Machine Instances.
- Version: beta

### `InstanceAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceConsumptionData`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceConsumptionInfo`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceFlexibilityPolicy`

- A flexible specification of machine types for instances to create.
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceFlexibilityPolicyInstanceSelection`

- Specification of machine type to use. Every position inside this message is an alternative. The count specified in the shape flexibility must not exceed the number of entries in per_instance_properties or the capacity of the name_pattern, if used.
- Version: v1 (same fields in beta, alpha)

### `InstanceFlexibilityPolicyInstanceSelection` (preview)

- Specification of machine type to use. Every position inside this message is an alternative. The count specified in the shape flexibility must not exceed the number of entries in per_instance_properties or the capacity of the name_pattern, if used.
- Version: preview

### `InstanceGroup`

- Represents an Instance Group resource. Instance Groups can be used to configure a target forload balancing. Instance groups can either be managed or unmanaged. To create managed instance groups, use the instanceGroupManager orregionInstanceGroupManager resource instead. Use zonal unmanaged instance groups if you need to applyload balancing to groups of heterogeneous instances or if you need to manage the instances yourself. You cannot create regional unmanaged instance groups. For more information, readInstance groups.
- Version: v1 (same fields in preview, beta)

### `InstanceGroup` (alpha)

- Represents an Instance Group resource. Instance Groups can be used to configure a target forload balancing. Instance groups can either be managed or unmanaged. To create managed instance groups, use the instanceGroupManager orregionInstanceGroupManager resource instead. Use zonal unmanaged instance groups if you need to applyload balancing to groups of heterogeneous instances or if you need to manage the instances yourself. You cannot create regional unmanaged instance groups. For more information, readInstance groups.
- Version: alpha

### `InstanceGroupAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupList`

- A list of InstanceGroup resources.
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManager`

- Represents a Managed Instance Group resource. An instance group is a collection of VM instances that you can manage as a single entity. For more information, readInstance groups. For zonal Managed Instance Group, use the instanceGroupManagers resource. For regional Managed Instance Group, use theregionInstanceGroupManagers resource.
- Version: v1 (same fields in preview)

### `InstanceGroupManager` (alpha)

- Represents a Managed Instance Group resource. An instance group is a collection of VM instances that you can manage as a single entity. For more information, readInstance groups. For zonal Managed Instance Group, use the instanceGroupManagers resource. For regional Managed Instance Group, use theregionInstanceGroupManagers resource.
- Version: alpha

### `InstanceGroupManager` (beta)

- Represents a Managed Instance Group resource. An instance group is a collection of VM instances that you can manage as a single entity. For more information, readInstance groups. For zonal Managed Instance Group, use the instanceGroupManagers resource. For regional Managed Instance Group, use theregionInstanceGroupManagers resource.
- Version: beta

### `InstanceGroupManagerActionsSummary`

- Version: v1 (same fields in preview)

### `InstanceGroupManagerActionsSummary` (alpha)

- Version: alpha

### `InstanceGroupManagerActionsSummary` (beta)

- Version: beta

### `InstanceGroupManagerAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerAllInstancesConfig`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerAutoHealingPolicy`

- Version: v1 (same fields in preview, beta)

### `InstanceGroupManagerAutoHealingPolicy` (alpha)

- Version: alpha

### `InstanceGroupManagerAutoHealingPolicyAutoHealingTriggers`

- Version: alpha

### `InstanceGroupManagerInstanceFlexibilityPolicy`

- Version: v1 (same fields in preview)

### `InstanceGroupManagerInstanceFlexibilityPolicy` (alpha)

- Version: alpha

### `InstanceGroupManagerInstanceFlexibilityPolicy` (beta)

- Version: beta

### `InstanceGroupManagerInstanceFlexibilityPolicyConstraints`

- Constraints applied to instance flexibility spreading and selection.
- Version: beta (same fields in alpha)

### `InstanceGroupManagerInstanceFlexibilityPolicyInstanceSelection`

- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerInstanceFlexibilityPolicyProvisioningModelMix`

- Version: beta (same fields in alpha)

### `InstanceGroupManagerInstanceLifecyclePolicy`

- Version: v1 (same fields in preview)

### `InstanceGroupManagerInstanceLifecyclePolicy` (alpha)

- Version: alpha

### `InstanceGroupManagerInstanceLifecyclePolicy` (beta)

- Version: beta

### `InstanceGroupManagerInstanceLifecyclePolicyMetadataBasedReadinessSignal`

- Version: alpha

### `InstanceGroupManagerInstanceLifecyclePolicyOnRepair`

- Configuration for VM repairs in the MIG.
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerList`

- \[Output Only\] A list of managed instance groups.
- Version: v1 (same fields in preview, beta, alpha)

### `InstanceGroupManagerParams`

- Input only additional params for instance group manager creation.
- Version: beta (same fields in alpha)

### `InstanceGroupManagerResizeRequest`

- InstanceGroupManagerResizeRequest represents a request to create a number of VMs: either immediately or by queuing the request for the specified time. This resize request is nested under InstanceGroupManager and the VMs created by this request are added to the owning InstanceGroupManager.
- Version: v1 (same fields in preview)

### `InstanceGroupManagerResizeRequest` (alpha)

- InstanceGroupManagerResizeRequest represents a request to create a number of VMs: either immediately or by queuing the request for the specified time. This resize request is nested under InstanceGroupManager and the VMs created by this request are added to the owning InstanceGroupManager.
- Version: alpha

### Shape of `HealthChecksScopedList`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "healthChecks": "array<HealthCheck>",
  "warning": "object"
}
```

### Example `HealthChecksScopedList` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "healthChecks": [],
  "warning": {}
}
```

## Options / Props

### `HealthChecksScopedList` fields

| Field | Type | Description |
|---|---|---|
| `healthChecks` | `array<HealthCheck>` (definitions by version: [`HealthCheck` (v1, preview, beta)](./compute-4.md#healthcheck), [`HealthCheck` (alpha)](./compute-4.md#healthcheck-alpha)) | A list of HealthChecks contained in this scope. |
| `warning` | object | Informational warning which replaces the list of backend services when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `HealthSource` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a HealthSource. An up-to-date fingerprint must be provided in order to patch the HealthSource; Otherwise, the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the HealthSource. |
| `healthAggregationPolicy` | string | URL to the HealthAggregationPolicy resource. Must be set. Must be regional and in the same region as the HealthSource. Can be mutated. |
| `id` | string (uint64) | Output only. \[Output Only\] A unique identifier for this resource type. The server generates this identifier. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#healthSource for health sources. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `region` | string | Output only. \[Output Only\] URL of the region where the health source resides. This field applies only to the regional resource. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL with id for the resource. |
| `sourceType` | string enum | Specifies the type of the HealthSource. The only allowed value is BACKEND_SERVICE. Must be specified when theHealthSource is created, and cannot be mutated. Values: `BACKEND_SERVICE`. |
| `sources` | `array<string>` | URLs to the source resources. Must be size 1. Must be aBackendService if the sourceType is BACKEND_SERVICE. TheBackendService must have load balancing schemeINTERNAL or INTERNAL_MANAGED and must be regional and in the same region as the HealthSource (cross-region deployment for INTERNAL_MANAGED is not supported). TheBackendService may use only IGs, MIGs, or NEGs of typeGCE_VM_IP or GCE_VM_IP_PORT. TheBackendService may not use haPolicy. Can be mutated. |

### `HealthSourceAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, HealthSourcesScopedList>` | A list of HealthSourcesScopedList resources. |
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

### `HealthSourceHealth` fields

| Field | Type | Description |
|---|---|---|
| `healthState` | string enum | Health state of the HealthSource. Values: `HEALTHY`, `UNHEALTHY`, `UNKNOWN`. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#healthSourceHealth for the health of health sources. |
| `sources` | `array<HealthSourcesGetHealthResponseSourceInfo>` | Health state details of the sources. |

### `HealthSourceList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<HealthSource>` | A list of HealthSource resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#healthSource for health sources. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `HealthSourcesGetHealthResponseSourceInfo` fields

| Field | Type | Description |
|---|---|---|
| `backends` | `array<HealthSourcesGetHealthResponseSourceInfoBackendInfo>` | Represents an instance group or network endpoint group behind the source backend service. Only used if the sourceType of the regionHealthSource is BACKEND_SERVICE. |
| `forwardingRule` | string | Fully qualified URL of the forwarding rule associated with the source resource if it is a L4ILB backend service. |
| `source` | string | Fully qualified URL of the associated source resource. This is always a backend service URL. |

### `HealthSourcesGetHealthResponseSourceInfoBackendInfo` fields

| Field | Type | Description |
|---|---|---|
| `endpointCount` | integer (int32) | Total number of endpoints when determining the health of the regionHealthSource. |
| `group` | string | Fully qualified URL of an instance group or network endpoint group behind the source backend service. |
| `healthyEndpointCount` | integer (int32) | Number of endpoints considered healthy when determining health of the regionHealthSource. |

### `HealthSourcesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `healthSources` | `array<HealthSource>` | A list of HealthSources contained in this scope. |
| `warning` | object | Informational warning which replaces the list of health sources when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `HealthStatus` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Metadata defined as annotations for network endpoint. |
| `forwardingRule` | string | URL of the forwarding rule associated with the health status of the instance. |
| `forwardingRuleIp` | string | A forwarding rule IP address assigned to this instance. |
| `healthState` | string enum | Health state of the IPv4 address of the instance. Values: `HEALTHY`, `UNHEALTHY`. |
| `instance` | string | URL of the instance resource. |
| `ipAddress` | string | For target pool based Network Load Balancing, it indicates the forwarding rule's IP address assigned to this instance. For other types of load balancing, the field indicates VM internal ip. |
| `ipv6Address` | string | — |
| `ipv6HealthState` | string enum | Health state of the IPv6 address of the instance. Values: `HEALTHY`, `UNHEALTHY`. |
| `port` | integer (int32) | The named port of the instance group, not necessarily the port that is health-checked. |
| `weight` | string | — |
| `weightError` | string enum | — Values: `INVALID_WEIGHT`, `MISSING_WEIGHT`, `UNAVAILABLE_WEIGHT`, `WEIGHT_NONE`. |

### `HealthStatusForNetworkEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `backendService` | BackendServiceReference | URL of the backend service associated with the health state of the network endpoint. |
| `forwardingRule` | ForwardingRuleReference | URL of the forwarding rule associated with the health state of the network endpoint. |
| `healthCheck` | HealthCheckReference | URL of the health check associated with the health state of the network endpoint. |
| `healthCheckService` | HealthCheckServiceReference | URL of the health check service associated with the health state of the network endpoint. |
| `healthState` | string enum | Health state of the network endpoint determined based on the health checks configured. Values: `DRAINING`, `HEALTHY`, `UNHEALTHY`, `UNKNOWN`. |
| `ipv6HealthState` | string enum | Health state of the ipv6 network endpoint determined based on the health checks configured. Values: `DRAINING`, `HEALTHY`, `UNHEALTHY`, `UNKNOWN`. |

### `Help` fields

| Field | Type | Description |
|---|---|---|
| `links` | `array<HelpLink>` | URL(s) pointing to additional information on handling the current error. |

### `HelpLink` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Describes what the link offers. |
| `url` | string | The URL of the link. |

### `Host` fields

| Field | Type | Description |
|---|---|---|
| `aliasLinks` | `array<string>` | Output only. All aliases for this resource. e.g. projects/123/zones/us-centra1-a/reservation/r1/reservationBlock/b1/hosts/h1 |
| `creationTimestamp` | string | Output only. The creation timestamp, formatted asRFC3339 text. |
| `description` | string | An optional description of this resource. |
| `id` | string (uint64) | Output only. The unique identifier for this resource. This identifier is defined by the server. |
| `kind` | string | Output only. The type of resource. Alwayscompute#host for hosts. |
| `name` | string | Output only. The name of the host. |
| `selfLink` | string | Output only. The self link of the host. |
| `selfLinkWithId` | string | Output only. The self link with id of the host. |
| `state` | string enum | Output only. The state of the host. Values: `ACTIVE`, `CREATING`, `DELETING`, `STATE_UNSPECIFIED`, `UNAVAILABLE`. |
| `status` | HostStatus | Output only. The status of the host |
| `zone` | string | Output only. The zone in which the host resides. |

### `HostPhysicalTopology` fields

| Field | Type | Description |
|---|---|---|
| `block` | string | The unique identifier of the capacity block within the cluster. |
| `cluster` | string | The cluster name of the reservation sub-block. |
| `host` | string | The unique identifier of the capacity host within the capacity sub-block. |
| `subBlock` | string | The unique identifier of the capacity sub-block within the capacity block. |

### `HostRule` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `hosts` | `array<string>` | The list of host patterns to match. They must be valid hostnames with optional port numbers in the format host:port.\* matches any string of (\[a-z0-9-.\]\*). In that case, \* must be the first character, and if followed by anything, the immediate following character must be either - or .. \* based matching is not supported when the URL map is bound to a target gRPC proxy that has the validateForProxyless field set to true. |
| `pathMatcher` | string | The name of the PathMatcher to use to match the path portion of the URL if the hostRule matches the URL's host portion. |

### `HostStatus` fields

| Field | Type | Description |
|---|---|---|
| `physicalTopology` | HostPhysicalTopology | Output only. The physical topology of the reservation sub-block, if present |
| `runningInstances` | `array<string>` | Output only. The URIs of the instances currently running on this host. |

### `HostsGetVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `sbomSelections` | `array<string enum>` | The SBOM selection to return. Duplicate values in the list will be ignored. Values: `SBOM_SELECTION_CURRENT`, `SBOM_SELECTION_TARGET`, `SBOM_SELECTION_UNSPECIFIED`. |

### `HostsListResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | The unique identifier for the resource; defined by the server. |
| `items` | `array<Host>` | A list of host resources. |
| `kind` | string | The type of resource. Always compute#host for a list of hosts. |
| `nextPageToken` | string | This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | The server-defined URL for this resource. |
| `unreachables` | `array<string>` | Unreachable resources. |
| `warning` | object | An informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `HttpFaultAbort` fields

| Field | Type | Description |
|---|---|---|
| `httpStatus` | integer (uint32) | The HTTP status code used to abort the request. The value must be from 200 to 599 inclusive. For gRPC protocol, the gRPC status code is mapped to HTTP status code according to this mapping table. HTTP status 200 is mapped to gRPC status UNKNOWN. Injecting an OK status is currently not supported by Traffic Director. |
| `percentage` | number (double) | The percentage of traffic for connections, operations, or requests that is aborted as part of fault injection. The value must be from 0.0 to 100.0 inclusive. |

### `HttpFaultDelay` fields

| Field | Type | Description |
|---|---|---|
| `fixedDelay` | Duration | Specifies the value of the fixed delay interval. |
| `percentage` | number (double) | The percentage of traffic for connections, operations, or requests for which a delay is introduced as part of fault injection. The value must be from 0.0 to 100.0 inclusive. |

### `HttpFaultInjection` fields

| Field | Type | Description |
|---|---|---|
| `abort` | HttpFaultAbort | The specification for how client requests are aborted as part of fault injection. |
| `delay` | HttpFaultDelay | The specification for how client requests are delayed as part of fault injection, before being sent to a backend service. |

### `HttpFilterConfig` fields

| Field | Type | Description |
|---|---|---|
| `config` | string | The configuration needed to enable thenetworkservices.HttpFilter resource. The configuration must be YAML formatted and only contain fields defined in the protobuf identified in configTypeUrl |
| `configTypeUrl` | string | The fully qualified versioned proto3 type url of the protobuf that the filter expects for its contextual settings, for example:type.googleapis.com/google.protobuf.Struct |
| `filterName` | string | Name of the networkservices.HttpFilter resource this configuration belongs to. This name must be known to the xDS client. Example: envoy.wasm |

### `HttpHeaderAction` fields

| Field | Type | Description |
|---|---|---|
| `requestHeadersToAdd` | `array<HttpHeaderOption>` | Headers to add to a matching request before forwarding the request to thebackendService. |
| `requestHeadersToRemove` | `array<string>` | A list of header names for headers that need to be removed from the request before forwarding the request to the backendService. |
| `responseHeadersToAdd` | `array<HttpHeaderOption>` | Headers to add the response before sending the response back to the client. |
| `responseHeadersToRemove` | `array<string>` | A list of header names for headers that need to be removed from the response before sending the response back to the client. |

### `HttpHeaderMatch` fields

| Field | Type | Description |
|---|---|---|
| `exactMatch` | string | The value should exactly match contents of exactMatch. Only one of exactMatch, prefixMatch,suffixMatch, regexMatch,presentMatch or rangeMatch must be set. |
| `headerName` | string | The name of the HTTP header to match. For matching against the HTTP request's authority, use a headerMatch with the header name ":authority". For matching a request's method, use the headerName ":method". When the URL map is bound to a target gRPC proxy that has the validateForProxyless field set to true, only non-binary user-specified custom metadata and the `content-type` header are supported. The following transport-level headers cannot be used in header matching rules: `:authority`, `:method`, `:path`, `:scheme`, `user-agent`, `accept-encoding`, `content-encoding`, `grpc-accept-encoding`, `grpc-encoding`, `grpc-previous-rpc-attempts`, `grpc-tags-bin`, `grpc-timeout` and `grpc-trace-bin`. |
| `invertMatch` | boolean | If set to false, the headerMatch is considered a match if the preceding match criteria are met. If set to true, the headerMatch is considered a match if the preceding match criteria are NOT met. The default setting is false. |
| `prefixMatch` | string | The value of the header must start with the contents ofprefixMatch. Only one of exactMatch, prefixMatch,suffixMatch, regexMatch,presentMatch or rangeMatch must be set. |
| `presentMatch` | boolean | A header with the contents of headerName must exist. The match takes place whether or not the request's header has a value. Only one of exactMatch, prefixMatch,suffixMatch, regexMatch,presentMatch or rangeMatch must be set. |
| `rangeMatch` | Int64RangeMatch | The header value must be an integer and its value must be in the range specified in rangeMatch. If the header does not contain an integer, number or is empty, the match fails. For example for a range \[-5, 0\] - -3 will match. - 0 will not match. - 0.25 will not match. - -3someString will not match. Only one of exactMatch, prefixMatch,suffixMatch, regexMatch,presentMatch or rangeMatch must be set. rangeMatch is not supported for load balancers that have loadBalancingScheme set to EXTERNAL. |
| `regexMatch` | string | The value of the header must match the regular expression specified inregexMatch. For more information about regular expression syntax, see Syntax. For matching against a port specified in the HTTP request, use a headerMatch with headerName set to PORT and a regular expression that satisfies the RFC2616 Host header's port specifier. Only one of exactMatch, prefixMatch,suffixMatch, regexMatch,presentMatch or rangeMatch must be set. Regular expressions can only be used when the loadBalancingScheme is set to INTERNAL_SELF_MANAGED, EXTERNAL_MANAGED (regional scope) or INTERNAL_MANAGED. |
| `suffixMatch` | string | The value of the header must end with the contents ofsuffixMatch. Only one of exactMatch, prefixMatch,suffixMatch, regexMatch,presentMatch or rangeMatch must be set. |

### `HttpHeaderOption` fields

| Field | Type | Description |
|---|---|---|
| `headerName` | string | The name of the header. |
| `headerValue` | string | The value of the header to add. |
| `replace` | boolean | If false, headerValue is appended to any values that already exist for the header. If true, headerValue is set for the header, discarding any values that were set for that header. The default value is true, unless a variable is present in headerValue, in which case the default value is false. . |

### `HttpHealthCheck` fields

| Field | Type | Description |
|---|---|---|
| `checkIntervalSec` | integer (int32) | How often (in seconds) to send a health check. The default value is5 seconds. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `healthyThreshold` | integer (int32) | A so-far unhealthy instance will be marked healthy after this many consecutive successes. The default value is 2. |
| `host` | string | The value of the host header in the HTTP health check request. If left empty (default value), the public IP on behalf of which this health check is performed will be used. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#httpHealthCheck for HTTP health checks. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `port` | integer (int32) | The TCP port number for the HTTP health check request. The default value is80. |
| `requestPath` | string | The request path of the HTTP health check request. The default value is/. This field does not support query parameters. Must comply withRFC3986. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `timeoutSec` | integer (int32) | How long (in seconds) to wait before claiming failure. The default value is5 seconds. It is invalid for timeoutSec to have greater value than checkIntervalSec. |
| `unhealthyThreshold` | integer (int32) | A so-far healthy instance will be marked unhealthy after this many consecutive failures. The default value is 2. |

### `HttpHealthCheck` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `checkIntervalSec` | integer (int32) | How often (in seconds) to send a health check. The default value is5 seconds. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `healthyThreshold` | integer (int32) | A so-far unhealthy instance will be marked healthy after this many consecutive successes. The default value is 2. |
| `host` | string | The value of the host header in the HTTP health check request. If left empty (default value), the public IP on behalf of which this health check is performed will be used. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#httpHealthCheck for HTTP health checks. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `port` | integer (int32) | The TCP port number for the HTTP health check request. The default value is80. |
| `requestPath` | string | The request path of the HTTP health check request. The default value is/. This field does not support query parameters. Must comply withRFC3986. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `timeoutSec` | integer (int32) | How long (in seconds) to wait before claiming failure. The default value is5 seconds. It is invalid for timeoutSec to have greater value than checkIntervalSec. |
| `unhealthyThreshold` | integer (int32) | A so-far healthy instance will be marked unhealthy after this many consecutive failures. The default value is 2. |

### `HttpHealthCheckList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<HttpHealthCheck>` (definitions by version: [`HttpHealthCheck` (v1, preview, beta)](#httphealthcheck), [`HttpHealthCheck` (alpha)](#httphealthcheck-alpha)) | A list of HttpHealthCheck resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `HttpQueryParameterMatch` fields

| Field | Type | Description |
|---|---|---|
| `exactMatch` | string | The queryParameterMatch matches if the value of the parameter exactly matches the contents of exactMatch. Only one of presentMatch, exactMatch, orregexMatch must be set. |
| `name` | string | The name of the query parameter to match. The query parameter must exist in the request, in the absence of which the request match fails. |
| `presentMatch` | boolean | Specifies that the queryParameterMatch matches if the request contains the query parameter, irrespective of whether the parameter has a value or not. Only one of presentMatch, exactMatch, orregexMatch must be set. |
| `regexMatch` | string | The queryParameterMatch matches if the value of the parameter matches the regular expression specified byregexMatch. For more information about regular expression syntax, see Syntax. Only one of presentMatch, exactMatch, orregexMatch must be set. Regular expressions can only be used when the loadBalancingScheme is set to INTERNAL_SELF_MANAGED, EXTERNAL_MANAGED (regional scope) or INTERNAL_MANAGED. |

### `HttpRedirectAction` fields

| Field | Type | Description |
|---|---|---|
| `hostRedirect` | string | The host that is used in the redirect response instead of the one that was supplied in the request. The value must be from 1 to 255 characters. |
| `httpsRedirect` | boolean | If set to true, the URL scheme in the redirected request is set to HTTPS. If set to false, the URL scheme of the redirected request remains the same as that of the request. This must only be set for URL maps used inTargetHttpProxys. Setting this true forTargetHttpsProxy is not permitted. The default is set to false. |
| `pathRedirect` | string | The path that is used in the redirect response instead of the one that was supplied in the request. pathRedirect cannot be supplied together withprefixRedirect. Supply one alone or neither. If neither is supplied, the path of the original request is used for the redirect. The value must be from 1 to 1024 characters. |
| `prefixRedirect` | string | The prefix that replaces the prefixMatch specified in the HttpRouteRuleMatch, retaining the remaining portion of the URL before redirecting the request. prefixRedirect cannot be supplied together withpathRedirect. Supply one alone or neither. If neither is supplied, the path of the original request is used for the redirect. The value must be from 1 to 1024 characters. |
| `redirectResponseCode` | string enum | The HTTP Status code to use for this RedirectAction. Supported values are: - MOVED_PERMANENTLY_DEFAULT, which is the default value and corresponds to 301. - FOUND, which corresponds to 302. - SEE_OTHER which corresponds to 303. - TEMPORARY_REDIRECT, which corresponds to 307. In this case, the request method is retained. - PERMANENT_REDIRECT, which corresponds to 308. In this case, the request method is retained. Values: `FOUND`, `MOVED_PERMANENTLY_DEFAULT`, `PERMANENT_REDIRECT`, `SEE_OTHER`, `TEMPORARY_REDIRECT`. |
| `stripQuery` | boolean | If set to true, any accompanying query portion of the original URL is removed before redirecting the request. If set to false, the query portion of the original URL is retained. The default is set to false. |

### `HttpRetryPolicy` fields

| Field | Type | Description |
|---|---|---|
| `numRetries` | integer (uint32) | Specifies the allowed number retries. This number must be > 0. If not specified, defaults to 1. |
| `perTryTimeout` | Duration | Specifies a non-zero timeout per retry attempt. If not specified, will use the timeout set in theHttpRouteAction field. If timeout in the HttpRouteAction field is not set, this field uses the largest timeout among all backend services associated with the route. Not supported when the URL map is bound to a target gRPC proxy that has the validateForProxyless field set to true. |
| `retryConditions` | `array<string>` | Specifies one or more conditions when this retry policy applies. Valid values are: - 5xx: retry is attempted if the instance or endpoint responds with any 5xx response code, or if the instance or endpoint does not respond at all. For example, disconnects, reset, read timeout, connection failure, and refused streams. - gateway-error: Similar to 5xx, but only applies to response codes 502, 503 or504. - connect-failure: a retry is attempted on failures connecting to the instance or endpoint. For example, connection timeouts. - retriable-4xx: a retry is attempted if the instance or endpoint responds with a 4xx response code. The only error that you can retry is error code 409. - refused-stream: a retry is attempted if the instance or endpoint resets the stream with a REFUSED_STREAM error code. This reset type indicates that it is safe to retry. - cancelled: a retry is attempted if the gRPC status code in the response header is set to cancelled. - deadline-exceeded: a retry is attempted if the gRPC status code in the response header is set todeadline-exceeded. - internal: a retry is attempted if the gRPC status code in the response header is set tointernal. - resource-exhausted: a retry is attempted if the gRPC status code in the response header is set toresource-exhausted. - unavailable: a retry is attempted if the gRPC status code in the response header is set tounavailable. Only the following codes are supported when the URL map is bound to target gRPC proxy that has validateForProxyless field set to true. - cancelled - deadline-exceeded - internal - resource-exhausted - unavailable |

### `HttpRouteAction` fields

| Field | Type | Description |
|---|---|---|
| `cachePolicy` | CachePolicy (definitions by version: [`CachePolicy` (v1, preview)](./compute-2.md#cachepolicy), [`CachePolicy` (beta, alpha)](./compute-2.md#cachepolicy-beta)) | Specifies the cache policy configuration for matched traffic. Available only for Global `EXTERNAL_MANAGED` load balancer schemes. At least one property must be specified. This policy cannot be specified if any target backend has Identity-Aware Proxy enabled. |
| `corsPolicy` | CorsPolicy | The specification for allowing client-side cross-origin requests. For more information about the W3C recommendation for cross-origin resource sharing (CORS), see Fetch API Living Standard. Not supported when the URL map is bound to a target gRPC proxy. |
| `dynamicCompressionPolicy` | DynamicCompressionPolicy | Dynamic compression policy for this URL Map's route. Available only for Global EXTERNAL_MANAGED load balancer schemes. |
| `faultInjectionPolicy` | HttpFaultInjection | The specification for fault injection introduced into traffic to test the resiliency of clients to backend service failure. As part of fault injection, when clients send requests to a backend service, delays can be introduced by a load balancer on a percentage of requests before sending those requests to the backend service. Similarly requests from clients can be aborted by the load balancer for a percentage of requests.timeout and retry_policy is ignored by clients that are configured with a fault_injection_policy if: 1. The traffic is generated by fault injection AND 2. The fault injection is not a delay fault injection. Fault injection is not supported with the classic Application Load Balancer . To see which load balancers support fault injection, see Load balancing: Routing and traffic management features. |
| `imageOptimizationPolicy` | ImageOptimizationPolicy | Image optimization policy for this URL Map's route. Available only for Global EXTERNAL_MANAGED load balancer schemes. Either Cloud CDN must be enabled on the backend service or backend bucket serving the route, or cache policy must be configured on the same route. |
| `maxStreamDuration` | Duration | Specifies the maximum duration (timeout) for streams on the selected route. Unlike the timeout field where the timeout duration starts from the time the request has been fully processed (known as\*end-of-stream\*), the duration in this field is computed from the beginning of the stream until the response has been processed, including all retries. A stream that does not complete in this duration is closed. If not specified, this field uses the maximummaxStreamDuration value among all backend services associated with the route. This field is only allowed if the Url map is used with backend services with loadBalancingScheme set toINTERNAL_SELF_MANAGED. |
| `requestMirrorPolicy` | RequestMirrorPolicy | Specifies the policy on how requests intended for the route's backends are shadowed to a separate mirrored backend service. The load balancer does not wait for responses from the shadow service. Before sending traffic to the shadow service, the host / authority header is suffixed with-shadow. Not supported when the URL map is bound to a target gRPC proxy that has the validateForProxyless field set to true. |
| `retryPolicy` | HttpRetryPolicy | Specifies the retry policy associated with this route. |
| `timeout` | Duration | Specifies the timeout for the selected route. Timeout is computed from the time the request has been fully processed (known as \*end-of-stream\*) up until the response has been processed. Timeout includes all retries. If not specified, this field uses the largest timeout among all backend services associated with the route. Not supported when the URL map is bound to a target gRPC proxy that has validateForProxyless field set to true. |
| `urlRewrite` | UrlRewrite | The spec to modify the URL of the request, before forwarding the request to the matched service. urlRewrite is the only action supported in UrlMaps for classic Application Load Balancers. Not supported when the URL map is bound to a target gRPC proxy that has the validateForProxyless field set to true. |
| `weightedBackendServices` | `array<WeightedBackendService>` | A list of weighted backend services to send traffic to when a route match occurs. The weights determine the fraction of traffic that flows to their corresponding backend service. If all traffic needs to go to a single backend service, there must be oneweightedBackendService with weight set to a non-zero number. After a backend service is identified and before forwarding the request to the backend service, advanced routing actions such as URL rewrites and header transformations are applied depending on additional settings specified in this HttpRouteAction. |

### `HttpRouteAction` (preview) fields

| Field | Type | Description |
|---|---|---|
| `cachePolicy` | CachePolicy (definition for this version: [`CachePolicy` (v1, preview)](./compute-2.md#cachepolicy)) | Specifies the cache policy configuration for matched traffic. Available only for Global `EXTERNAL_MANAGED` load balancer schemes. At least one property must be specified. This policy cannot be specified if any target backend has Identity-Aware Proxy enabled. |
| `corsPolicy` | CorsPolicy | The specification for allowing client-side cross-origin requests. For more information about the W3C recommendation for cross-origin resource sharing (CORS), see Fetch API Living Standard. Not supported when the URL map is bound to a target gRPC proxy. |
| `faultInjectionPolicy` | HttpFaultInjection | The specification for fault injection introduced into traffic to test the resiliency of clients to backend service failure. As part of fault injection, when clients send requests to a backend service, delays can be introduced by a load balancer on a percentage of requests before sending those requests to the backend service. Similarly requests from clients can be aborted by the load balancer for a percentage of requests.timeout and retry_policy is ignored by clients that are configured with a fault_injection_policy if: 1. The traffic is generated by fault injection AND 2. The fault injection is not a delay fault injection. Fault injection is not supported with the classic Application Load Balancer . To see which load balancers support fault injection, see Load balancing: Routing and traffic management features. |
| `maxStreamDuration` | Duration | Specifies the maximum duration (timeout) for streams on the selected route. Unlike the timeout field where the timeout duration starts from the time the request has been fully processed (known as\*end-of-stream\*), the duration in this field is computed from the beginning of the stream until the response has been processed, including all retries. A stream that does not complete in this duration is closed. If not specified, this field uses the maximummaxStreamDuration value among all backend services associated with the route. This field is only allowed if the Url map is used with backend services with loadBalancingScheme set toINTERNAL_SELF_MANAGED. |
| `requestMirrorPolicy` | RequestMirrorPolicy | Specifies the policy on how requests intended for the route's backends are shadowed to a separate mirrored backend service. The load balancer does not wait for responses from the shadow service. Before sending traffic to the shadow service, the host / authority header is suffixed with-shadow. Not supported when the URL map is bound to a target gRPC proxy that has the validateForProxyless field set to true. |
| `retryPolicy` | HttpRetryPolicy | Specifies the retry policy associated with this route. |
| `timeout` | Duration | Specifies the timeout for the selected route. Timeout is computed from the time the request has been fully processed (known as \*end-of-stream\*) up until the response has been processed. Timeout includes all retries. If not specified, this field uses the largest timeout among all backend services associated with the route. Not supported when the URL map is bound to a target gRPC proxy that has validateForProxyless field set to true. |
| `urlRewrite` | UrlRewrite | The spec to modify the URL of the request, before forwarding the request to the matched service. urlRewrite is the only action supported in UrlMaps for classic Application Load Balancers. Not supported when the URL map is bound to a target gRPC proxy that has the validateForProxyless field set to true. |
| `weightedBackendServices` | `array<WeightedBackendService>` | A list of weighted backend services to send traffic to when a route match occurs. The weights determine the fraction of traffic that flows to their corresponding backend service. If all traffic needs to go to a single backend service, there must be oneweightedBackendService with weight set to a non-zero number. After a backend service is identified and before forwarding the request to the backend service, advanced routing actions such as URL rewrites and header transformations are applied depending on additional settings specified in this HttpRouteAction. |

### `HttpRouteRule` fields

| Field | Type | Description |
|---|---|---|
| `customErrorResponsePolicy` | CustomErrorResponsePolicy | customErrorResponsePolicy specifies how the Load Balancer returns error responses when BackendServiceorBackendBucket responds with an error. If a policy for an error code is not configured for the RouteRule, a policy for the error code configured inpathMatcher.defaultCustomErrorResponsePolicy is applied. If one is not specified inpathMatcher.defaultCustomErrorResponsePolicy, the policy configured in UrlMap.defaultCustomErrorResponsePolicy takes effect. For example, consider a UrlMap with the following configuration: - UrlMap.defaultCustomErrorResponsePolicy are configured with policies for 5xx and 4xx errors - A RouteRule for /coming_soon/ is configured for the error code 404. If the request is for www.myotherdomain.com and a404 is encountered, the policy underUrlMap.defaultCustomErrorResponsePolicy takes effect. If a404 response is encountered for the requestwww.example.com/current_events/, the pathMatcher's policy takes effect. If however, the request forwww.example.com/coming_soon/ encounters a 404, the policy in RouteRule.customErrorResponsePolicy takes effect. If any of the requests in this example encounter a 500 error code, the policy atUrlMap.defaultCustomErrorResponsePolicy takes effect. When used in conjunction withrouteRules.routeAction.retryPolicy, retries take precedence. Only once all retries are exhausted, thecustomErrorResponsePolicy is applied. While attempting a retry, if load balancer is successful in reaching the service, the customErrorResponsePolicy is ignored and the response from the service is returned to the client. customErrorResponsePolicy is supported only for global external Application Load Balancers. |
| `description` | string | The short description conveying the intent of this routeRule. The description can have a maximum length of 1024 characters. |
| `headerAction` | HttpHeaderAction | Specifies changes to request and response headers that need to take effect for the selected backendService. The headerAction value specified here is applied before the matching pathMatchers\[\].headerAction and afterpathMatchers\[\].routeRules\[\].routeAction.weightedBackendService.backendServiceWeightAction\[\].headerAction HeaderAction is not supported for load balancers that have their loadBalancingScheme set to EXTERNAL. Not supported when the URL map is bound to a target gRPC proxy that has validateForProxyless field set to true. |
| `matchRules` | `array<HttpRouteRuleMatch>` | The list of criteria for matching attributes of a request to thisrouteRule. This list has OR semantics: the request matches this routeRule when any of thematchRules are satisfied. However predicates within a given matchRule have AND semantics. All predicates within a matchRule must match for the request to match the rule. |
| `priority` | integer (int32) | For routeRules within a given pathMatcher, priority determines the order in which a load balancer interpretsrouteRules. RouteRules are evaluated in order of priority, from the lowest to highest number. The priority of a rule decreases as its number increases (1, 2, 3, N+1). The first rule that matches the request is applied. You cannot configure two or more routeRules with the same priority. Priority for each rule must be set to a number from 0 to 2147483647 inclusive. Priority numbers can have gaps, which enable you to add or remove rules in the future without affecting the rest of the rules. For example, 1, 2, 3, 4, 5, 9, 12, 16 is a valid series of priority numbers to which you could add rules numbered from 6 to 8, 10 to 11, and 13 to 15 in the future without any impact on existing rules. |
| `routeAction` | HttpRouteAction (definitions by version: [`HttpRouteAction` (v1, beta, alpha)](#httprouteaction), [`HttpRouteAction` (preview)](#httprouteaction-preview)) | In response to a matching matchRule, the load balancer performs advanced routing actions, such as URL rewrites and header transformations, before forwarding the request to the selected backend. Only one of urlRedirect, service orrouteAction.weightedBackendService can be set. URL maps for classic Application Load Balancers only support the urlRewrite action within a route rule'srouteAction. |
| `service` | string | The full or partial URL of the backend service resource to which traffic is directed if this rule is matched. If routeAction is also specified, advanced routing actions, such as URL rewrites, take effect before sending the request to the backend. Only one of urlRedirect, service orrouteAction.weightedBackendService can be set. |
| `urlRedirect` | HttpRedirectAction | When this rule is matched, the request is redirected to a URL specified by urlRedirect. Only one of urlRedirect, service orrouteAction.weightedBackendService can be set. Not supported when the URL map is bound to a target gRPC proxy. |

### `HttpRouteRule` (beta) fields

| Field | Type | Description |
|---|---|---|
| `customErrorResponsePolicy` | CustomErrorResponsePolicy | customErrorResponsePolicy specifies how the Load Balancer returns error responses when BackendServiceorBackendBucket responds with an error. If a policy for an error code is not configured for the RouteRule, a policy for the error code configured inpathMatcher.defaultCustomErrorResponsePolicy is applied. If one is not specified inpathMatcher.defaultCustomErrorResponsePolicy, the policy configured in UrlMap.defaultCustomErrorResponsePolicy takes effect. For example, consider a UrlMap with the following configuration: - UrlMap.defaultCustomErrorResponsePolicy are configured with policies for 5xx and 4xx errors - A RouteRule for /coming_soon/ is configured for the error code 404. If the request is for www.myotherdomain.com and a404 is encountered, the policy underUrlMap.defaultCustomErrorResponsePolicy takes effect. If a404 response is encountered for the requestwww.example.com/current_events/, the pathMatcher's policy takes effect. If however, the request forwww.example.com/coming_soon/ encounters a 404, the policy in RouteRule.customErrorResponsePolicy takes effect. If any of the requests in this example encounter a 500 error code, the policy atUrlMap.defaultCustomErrorResponsePolicy takes effect. When used in conjunction withrouteRules.routeAction.retryPolicy, retries take precedence. Only once all retries are exhausted, thecustomErrorResponsePolicy is applied. While attempting a retry, if load balancer is successful in reaching the service, the customErrorResponsePolicy is ignored and the response from the service is returned to the client. customErrorResponsePolicy is supported only for global external Application Load Balancers. |
| `description` | string | The short description conveying the intent of this routeRule. The description can have a maximum length of 1024 characters. |
| `headerAction` | HttpHeaderAction | Specifies changes to request and response headers that need to take effect for the selected backendService. The headerAction value specified here is applied before the matching pathMatchers\[\].headerAction and afterpathMatchers\[\].routeRules\[\].routeAction.weightedBackendService.backendServiceWeightAction\[\].headerAction HeaderAction is not supported for load balancers that have their loadBalancingScheme set to EXTERNAL. Not supported when the URL map is bound to a target gRPC proxy that has validateForProxyless field set to true. |
| `httpFilterConfigs` | `array<HttpFilterConfig>` | Outbound route specific configuration fornetworkservices.HttpFilter resources enabled by Traffic Director. httpFilterConfigs only applies for load balancers with loadBalancingScheme set toINTERNAL_SELF_MANAGED. See ForwardingRule for more details. Not supported when the URL map is bound to a target gRPC proxy that has validateForProxyless field set to true. |
| `httpFilterMetadata` | `array<HttpFilterConfig>` | Outbound route specific metadata supplied tonetworkservices.HttpFilter resources enabled by Traffic Director. httpFilterMetadata only applies for load balancers with loadBalancingScheme set toINTERNAL_SELF_MANAGED. See ForwardingRule for more details. The only configTypeUrl supported istype.googleapis.com/google.protobuf.Struct Not supported when the URL map is bound to a target gRPC proxy that has validateForProxyless field set to true. |
| `matchRules` | `array<HttpRouteRuleMatch>` | The list of criteria for matching attributes of a request to thisrouteRule. This list has OR semantics: the request matches this routeRule when any of thematchRules are satisfied. However predicates within a given matchRule have AND semantics. All predicates within a matchRule must match for the request to match the rule. |
| `priority` | integer (int32) | For routeRules within a given pathMatcher, priority determines the order in which a load balancer interpretsrouteRules. RouteRules are evaluated in order of priority, from the lowest to highest number. The priority of a rule decreases as its number increases (1, 2, 3, N+1). The first rule that matches the request is applied. You cannot configure two or more routeRules with the same priority. Priority for each rule must be set to a number from 0 to 2147483647 inclusive. Priority numbers can have gaps, which enable you to add or remove rules in the future without affecting the rest of the rules. For example, 1, 2, 3, 4, 5, 9, 12, 16 is a valid series of priority numbers to which you could add rules numbered from 6 to 8, 10 to 11, and 13 to 15 in the future without any impact on existing rules. |
| `routeAction` | HttpRouteAction (definition for this version: [`HttpRouteAction` (v1, beta, alpha)](#httprouteaction)) | In response to a matching matchRule, the load balancer performs advanced routing actions, such as URL rewrites and header transformations, before forwarding the request to the selected backend. Only one of urlRedirect, service orrouteAction.weightedBackendService can be set. URL maps for classic Application Load Balancers only support the urlRewrite action within a route rule'srouteAction. |
| `service` | string | The full or partial URL of the backend service resource to which traffic is directed if this rule is matched. If routeAction is also specified, advanced routing actions, such as URL rewrites, take effect before sending the request to the backend. Only one of urlRedirect, service orrouteAction.weightedBackendService can be set. |
| `urlRedirect` | HttpRedirectAction | When this rule is matched, the request is redirected to a URL specified by urlRedirect. Only one of urlRedirect, service orrouteAction.weightedBackendService can be set. Not supported when the URL map is bound to a target gRPC proxy. |

### `HttpRouteRuleMatch` fields

| Field | Type | Description |
|---|---|---|
| `fullPathMatch` | string | For satisfying the matchRule condition, the path of the request must exactly match the value specified infullPathMatch after removing any query parameters and anchor that may be part of the original URL. fullPathMatch must be from 1 to 1024 characters. Only one of prefixMatch, fullPathMatch,regexMatch or path_template_match must be specified. |
| `headerMatches` | `array<HttpHeaderMatch>` | Specifies a list of header match criteria, all of which must match corresponding headers in the request. |
| `ignoreCase` | boolean | Specifies that prefixMatch and fullPathMatch matches are case sensitive. The default value is false. ignoreCase must not be used with regexMatch. Not supported when the URL map is bound to a target gRPC proxy. |
| `metadataFilters` | `array<MetadataFilter>` | Opaque filter criteria used by the load balancer to restrict routing configuration to a limited set of xDS compliant clients. In their xDS requests to the load balancer, xDS clients present node metadata. When there is a match, the relevant routing configuration is made available to those proxies. For each metadataFilter in this list, if itsfilterMatchCriteria is set to MATCH_ANY, at least one of thefilterLabels must match the corresponding label provided in the metadata. If its filterMatchCriteria is set to MATCH_ALL, then all of its filterLabels must match with corresponding labels provided in the metadata. If multiple metadata filters are specified, all of them need to be satisfied in order to be considered a match. metadataFilters specified here is applied after those specified in ForwardingRule that refers to theUrlMap this HttpRouteRuleMatch belongs to. metadataFilters only applies to load balancers that haveloadBalancingScheme set toINTERNAL_SELF_MANAGED. Not supported when the URL map is bound to a target gRPC proxy that has validateForProxyless field set to true. |
| `pathTemplateMatch` | string | If specified, this field defines a path template pattern that must match the :path header after the query string is removed. A path template pattern can include variables and wildcards. Variables are enclosed in curly braces, for example{variable_name}. Wildcards include \* that matches a single path segment, and \*\* that matches zero or more path segments. The pattern must follow these rules: - The value must be between 1 and 1024 characters. - The pattern must start with a leading slash ("/"). - No more than 5 operators (variables or wildcards) may appear in the pattern. Precisely one ofprefixMatch, fullPathMatch,regexMatch, or pathTemplateMatch must be set. |
| `prefixMatch` | string | For satisfying the matchRule condition, the request's path must begin with the specified prefixMatch.prefixMatch must begin with a /. The value must be from 1 to 1024 characters. The \* character inside a prefix match is treated as a literal character, not as a wildcard. Only one of prefixMatch, fullPathMatch,regexMatch or path_template_match can be used within a matchRule. |
| `queryParameterMatches` | `array<HttpQueryParameterMatch>` | Specifies a list of query parameter match criteria, all of which must match corresponding query parameters in the request. Not supported when the URL map is bound to a target gRPC proxy. |
| `regexMatch` | string | For satisfying the matchRule condition, the path of the request must satisfy the regular expression specified inregexMatch after removing any query parameters and anchor supplied with the original URL. For more information about regular expression syntax, see Syntax. Only one of prefixMatch, fullPathMatch,regexMatch or path_template_match must be specified. Regular expressions can only be used when the loadBalancingScheme is set to INTERNAL_SELF_MANAGED, EXTERNAL_MANAGED (regional scope) or INTERNAL_MANAGED. |

### `HttpsHealthCheck` fields

| Field | Type | Description |
|---|---|---|
| `checkIntervalSec` | integer (int32) | How often (in seconds) to send a health check. The default value is 5 seconds. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `healthyThreshold` | integer (int32) | A so-far unhealthy instance will be marked healthy after this many consecutive successes. The default value is 2. |
| `host` | string | The value of the host header in the HTTPS health check request. If left empty (default value), the public IP on behalf of which this health check is performed will be used. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. Type of the resource. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `port` | integer (int32) | The TCP port number for the HTTPS health check request. The default value is 443. |
| `requestPath` | string | The request path of the HTTPS health check request. The default value is "/". Must comply withRFC3986. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `timeoutSec` | integer (int32) | How long (in seconds) to wait before claiming failure. The default value is 5 seconds. It is invalid for timeoutSec to have a greater value than checkIntervalSec. |
| `unhealthyThreshold` | integer (int32) | A so-far healthy instance will be marked unhealthy after this many consecutive failures. The default value is 2. |

### `HttpsHealthCheck` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `checkIntervalSec` | integer (int32) | How often (in seconds) to send a health check. The default value is 5 seconds. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `healthyThreshold` | integer (int32) | A so-far unhealthy instance will be marked healthy after this many consecutive successes. The default value is 2. |
| `host` | string | The value of the host header in the HTTPS health check request. If left empty (default value), the public IP on behalf of which this health check is performed will be used. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. Type of the resource. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `port` | integer (int32) | The TCP port number for the HTTPS health check request. The default value is 443. |
| `requestPath` | string | The request path of the HTTPS health check request. The default value is "/". Must comply withRFC3986. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `timeoutSec` | integer (int32) | How long (in seconds) to wait before claiming failure. The default value is 5 seconds. It is invalid for timeoutSec to have a greater value than checkIntervalSec. |
| `unhealthyThreshold` | integer (int32) | A so-far healthy instance will be marked unhealthy after this many consecutive failures. The default value is 2. |

### `HttpsHealthCheckList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<HttpsHealthCheck>` (definitions by version: [`HttpsHealthCheck` (v1, preview, beta)](#httpshealthcheck), [`HttpsHealthCheck` (alpha)](#httpshealthcheck-alpha)) | A list of HttpsHealthCheck resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `Image` fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | The architecture of the image. Valid values are ARM64 or X86_64. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `archiveSizeBytes` | string (int64) | Size of the image tar.gz archive stored in Google Cloud Storage (in bytes). |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definition for this version: [`DeprecationStatus` (v1, preview)](./compute-3.md#deprecationstatus)) | Output only. The deprecation status associated with this image. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `diskSizeGb` | string (int64) | Size of the image when restored onto a persistent disk (in GB). |
| `enableConfidentialCompute` | boolean | Output only. Whether this image is created from a confidential compute mode disk. \[Output Only\]: This field is not set by user, but from source disk. |
| `family` | string | The name of the image family to which this image belongs. The image family name can be from a publicly managed image family provided by Compute Engine, or from a custom image family you create. For example,centos-stream-9 is a publicly available image family. For more information, see Image family best practices. When creating disks, you can specify an image family instead of a specific image name. The image family always returns its latest image that is not deprecated. The name of the image family must comply with RFC1035. |
| `guestOsFeatures` | `array<GuestOsFeature>` | A list of features to enable on the guest operating system. Applicable only for bootable images. To see a list of available options, see theguestOSfeatures\[\].type parameter. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `imageEncryptionKey` | CustomerEncryptionKey | Encrypts the image using acustomer-supplied encryption key. After you encrypt an image with a customer-supplied key, you must provide the same key if you use the image later (e.g. to create a disk from the image). Customer-supplied encryption keys do not protect access to metadata of the disk. If you do not provide an encryption key when creating the image, then the disk will be encrypted using an automatically generated key and you do not need to provide a key to use the image later. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#image for images. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this image, which is essentially a hash of the labels used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an image. |
| `labels` | `map<string, string>` | Labels to apply to this image. These can be later modified by the setLabels method. |
| `licenseCodes` | `array<string (int64)>` | Integer license codes indicating which licenses are attached to this image. |
| `licenses` | `array<string>` | Any applicable license URI. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | ImageParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `rawDisk` | object | The parameters of the raw disk image. |
| `rawDisk.containerType` | string enum | The format used to encode and transmit the block device, which should beTAR. This is just a container and transmission format and not a runtime format. Provided by the client when the disk image is created. Values: `TAR`. |
| `rawDisk.sha1Checksum` | string | \[Deprecated\] This field is deprecated. An optional SHA1 checksum of the disk image before unpackaging provided by the client when the disk image is created. |
| `rawDisk.source` | string | The full Google Cloud Storage URL or Artifact Registry path where the raw disk image archive is stored. The following are valid formats: - https://storage.googleapis.com/bucket_name/image_archive_name - https://storage.googleapis.com/bucket_name/folder_name/image_archive_name - projects/project/locations/location/repositories/repo/packages/package/versions/version_id - projects/project/locations/location/repositories/repo/packages/package/versions/version_id@dirsum_sha256:hex_value In order to create an image, you must provide the full or partial URL of one of the following: - The rawDisk.source URL - The sourceDisk URL - The sourceImage URL - The sourceSnapshot URL |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `shieldedInstanceInitialState` | InitialStateConfig | Set the secure boot keys of shielded instance. |
| `sourceDisk` | string | URL of the source disk used to create this image. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/disks/disk - projects/project/zones/zone/disks/disk - zones/zone/disks/disk In order to create an image, you must provide the full or partial URL of one of the following: - The rawDisk.source URL - The sourceDisk URL - The sourceImage URL - The sourceSnapshot URL |
| `sourceDiskEncryptionKey` | CustomerEncryptionKey | Thecustomer-supplied encryption key of the source disk. Required if the source disk is protected by a customer-supplied encryption key. |
| `sourceDiskId` | string | Output only. \[Output Only\] The ID value of the disk used to create this image. This value may be used to determine whether the image was taken from the current or a previous instance of a given disk name. |
| `sourceImage` | string | URL of the source image used to create this image. The following are valid formats for the URL: - https://www.googleapis.com/compute/v1/projects/project_id/global/ images/image_name - projects/project_id/global/images/image_name In order to create an image, you must provide the full or partial URL of one of the following: - The rawDisk.source URL - The sourceDisk URL - The sourceImage URL - The sourceSnapshot URL |
| `sourceImageEncryptionKey` | CustomerEncryptionKey | The customer-supplied encryption key of the source image. Required if the source image is protected by a customer-supplied encryption key. |
| `sourceImageId` | string | Output only. \[Output Only\] The ID value of the image used to create this image. This value may be used to determine whether the image was taken from the current or a previous instance of a given image name. |
| `sourceSnapshot` | string | URL of the source snapshot used to create this image. The following are valid formats for the URL: - https://www.googleapis.com/compute/v1/projects/project_id/global/ snapshots/snapshot_name - projects/project_id/global/snapshots/snapshot_name In order to create an image, you must provide the full or partial URL of one of the following: - The rawDisk.source URL - The sourceDisk URL - The sourceImage URL - The sourceSnapshot URL |
| `sourceSnapshotEncryptionKey` | CustomerEncryptionKey | The customer-supplied encryption key of the source snapshot. Required if the source snapshot is protected by a customer-supplied encryption key. |
| `sourceSnapshotId` | string | Output only. \[Output Only\] The ID value of the snapshot used to create this image. This value may be used to determine whether the snapshot was taken from the current or a previous instance of a given snapshot name. |
| `sourceType` | string enum | The type of the image used to create this disk. The default and only valid value is RAW. Values: `RAW`. |
| `status` | string enum | Output only. \[Output Only\] The status of the image. An image can be used to create other resources, such as instances, only after the image has been successfully created and the status is set to READY. Possible values are FAILED, PENDING, orREADY. Values: `DELETING`, `FAILED`, `PENDING`, `READY`. |
| `storageLocations` | `array<string>` | Cloud Storage bucket storage location of the image (regional or multi-regional). |

### `Image` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | The architecture of the image. Valid values are ARM64 or X86_64. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `archiveSizeBytes` | string (int64) | Size of the image tar.gz archive stored in Google Cloud Storage (in bytes). |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definition for this version: [`DeprecationStatus` (beta, alpha)](./compute-3.md#deprecationstatus-beta)) | Output only. The deprecation status associated with this image. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `diskSizeGb` | string (int64) | Size of the image when restored onto a persistent disk (in GB). |
| `enableConfidentialCompute` | boolean | Output only. Whether this image is created from a confidential compute mode disk. \[Output Only\]: This field is not set by user, but from source disk. |
| `family` | string | The name of the image family to which this image belongs. The image family name can be from a publicly managed image family provided by Compute Engine, or from a custom image family you create. For example,centos-stream-9 is a publicly available image family. For more information, see Image family best practices. When creating disks, you can specify an image family instead of a specific image name. The image family always returns its latest image that is not deprecated. The name of the image family must comply with RFC1035. |
| `guestOsFeatures` | `array<GuestOsFeature>` | A list of features to enable on the guest operating system. Applicable only for bootable images. To see a list of available options, see theguestOSfeatures\[\].type parameter. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `imageEncryptionKey` | CustomerEncryptionKey | Encrypts the image using acustomer-supplied encryption key. After you encrypt an image with a customer-supplied key, you must provide the same key if you use the image later (e.g. to create a disk from the image). Customer-supplied encryption keys do not protect access to metadata of the disk. If you do not provide an encryption key when creating the image, then the disk will be encrypted using an automatically generated key and you do not need to provide a key to use the image later. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#image for images. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this image, which is essentially a hash of the labels used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an image. |
| `labels` | `map<string, string>` | Labels to apply to this image. These can be later modified by the setLabels method. |
| `licenseCodes` | `array<string (int64)>` | Integer license codes indicating which licenses are attached to this image. |
| `licenses` | `array<string>` | Any applicable license URI. |
| `locked` | boolean | A flag for marketplace VM disk created from the image, which is designed for marketplace VM disk to prevent the proprietary data on the disk from being accessed unwantedly. The flag will be inherited by the disk created from the image. The disk with locked flag set to true will be prohibited from performing the operations below: - R/W or R/O disk attach - Disk detach, if disk is created via create-on-create - Create images - Create snapshots - Create disk clone (create disk from the current disk) The image with the locked field set to true will be prohibited from performing the operations below: - Create images from the current image - Update the locked field for the current image The instance with at least one disk with locked flag set to true will be prohibited from performing the operations below: - Secondary disk attach - Create instant snapshot - Create machine images - Create instance template - Delete the instance with --keep-disk parameter set to true |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | ImageParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `rawDisk` | object | The parameters of the raw disk image. |
| `rawDisk.containerType` | string enum | The format used to encode and transmit the block device, which should beTAR. This is just a container and transmission format and not a runtime format. Provided by the client when the disk image is created. Values: `TAR`. |
| `rawDisk.sha1Checksum` | string | \[Deprecated\] This field is deprecated. An optional SHA1 checksum of the disk image before unpackaging provided by the client when the disk image is created. |
| `rawDisk.source` | string | The full Google Cloud Storage URL or Artifact Registry path where the raw disk image archive is stored. The following are valid formats: - https://storage.googleapis.com/bucket_name/image_archive_name - https://storage.googleapis.com/bucket_name/folder_name/image_archive_name - projects/project/locations/location/repositories/repo/packages/package/versions/version_id - projects/project/locations/location/repositories/repo/packages/package/versions/version_id@dirsum_sha256:hex_value In order to create an image, you must provide the full or partial URL of one of the following: - The rawDisk.source URL - The sourceDisk URL - The sourceImage URL - The sourceSnapshot URL |
| `rolloutOverride` | RolloutPolicy | A rollout policy to apply to this image. When specified, the rollout policy overrides per-zone references to the image via the associated image family. The rollout policy restricts the zones where this image is accessible when using a zonal image family reference. When the rollout policy does not include the user specified zone, or if the zone is rolled out, this image is accessible. The rollout policy for this image is read-only, except for allowlisted users. This field might not be configured. To view the latest non-deprecated image in a specific zone, use theimageFamilyViews.get method. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `shieldedInstanceInitialState` | InitialStateConfig | Set the secure boot keys of shielded instance. |
| `sourceDisk` | string | URL of the source disk used to create this image. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/disks/disk - projects/project/zones/zone/disks/disk - zones/zone/disks/disk In order to create an image, you must provide the full or partial URL of one of the following: - The rawDisk.source URL - The sourceDisk URL - The sourceImage URL - The sourceSnapshot URL |
| `sourceDiskEncryptionKey` | CustomerEncryptionKey | Thecustomer-supplied encryption key of the source disk. Required if the source disk is protected by a customer-supplied encryption key. |
| `sourceDiskId` | string | Output only. \[Output Only\] The ID value of the disk used to create this image. This value may be used to determine whether the image was taken from the current or a previous instance of a given disk name. |
| `sourceImage` | string | URL of the source image used to create this image. The following are valid formats for the URL: - https://www.googleapis.com/compute/v1/projects/project_id/global/ images/image_name - projects/project_id/global/images/image_name In order to create an image, you must provide the full or partial URL of one of the following: - The rawDisk.source URL - The sourceDisk URL - The sourceImage URL - The sourceSnapshot URL |
| `sourceImageEncryptionKey` | CustomerEncryptionKey | The customer-supplied encryption key of the source image. Required if the source image is protected by a customer-supplied encryption key. |
| `sourceImageId` | string | Output only. \[Output Only\] The ID value of the image used to create this image. This value may be used to determine whether the image was taken from the current or a previous instance of a given image name. |
| `sourceSnapshot` | string | URL of the source snapshot used to create this image. The following are valid formats for the URL: - https://www.googleapis.com/compute/v1/projects/project_id/global/ snapshots/snapshot_name - projects/project_id/global/snapshots/snapshot_name In order to create an image, you must provide the full or partial URL of one of the following: - The rawDisk.source URL - The sourceDisk URL - The sourceImage URL - The sourceSnapshot URL |
| `sourceSnapshotEncryptionKey` | CustomerEncryptionKey | The customer-supplied encryption key of the source snapshot. Required if the source snapshot is protected by a customer-supplied encryption key. |
| `sourceSnapshotId` | string | Output only. \[Output Only\] The ID value of the snapshot used to create this image. This value may be used to determine whether the snapshot was taken from the current or a previous instance of a given snapshot name. |
| `sourceType` | string enum | The type of the image used to create this disk. The default and only valid value is RAW. Values: `RAW`. |
| `status` | string enum | Output only. \[Output Only\] The status of the image. An image can be used to create other resources, such as instances, only after the image has been successfully created and the status is set to READY. Possible values are FAILED, PENDING, orREADY. Values: `DELETING`, `FAILED`, `PENDING`, `READY`. |
| `storageLocations` | `array<string>` | Cloud Storage bucket storage location of the image (regional or multi-regional). |

### `Image` (beta) fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | The architecture of the image. Valid values are ARM64 or X86_64. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `archiveSizeBytes` | string (int64) | Size of the image tar.gz archive stored in Google Cloud Storage (in bytes). |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definition for this version: [`DeprecationStatus` (beta, alpha)](./compute-3.md#deprecationstatus-beta)) | Output only. The deprecation status associated with this image. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `diskSizeGb` | string (int64) | Size of the image when restored onto a persistent disk (in GB). |
| `enableConfidentialCompute` | boolean | Output only. Whether this image is created from a confidential compute mode disk. \[Output Only\]: This field is not set by user, but from source disk. |
| `family` | string | The name of the image family to which this image belongs. The image family name can be from a publicly managed image family provided by Compute Engine, or from a custom image family you create. For example,centos-stream-9 is a publicly available image family. For more information, see Image family best practices. When creating disks, you can specify an image family instead of a specific image name. The image family always returns its latest image that is not deprecated. The name of the image family must comply with RFC1035. |
| `guestOsFeatures` | `array<GuestOsFeature>` | A list of features to enable on the guest operating system. Applicable only for bootable images. To see a list of available options, see theguestOSfeatures\[\].type parameter. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `imageEncryptionKey` | CustomerEncryptionKey | Encrypts the image using acustomer-supplied encryption key. After you encrypt an image with a customer-supplied key, you must provide the same key if you use the image later (e.g. to create a disk from the image). Customer-supplied encryption keys do not protect access to metadata of the disk. If you do not provide an encryption key when creating the image, then the disk will be encrypted using an automatically generated key and you do not need to provide a key to use the image later. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#image for images. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this image, which is essentially a hash of the labels used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an image. |
| `labels` | `map<string, string>` | Labels to apply to this image. These can be later modified by the setLabels method. |
| `licenseCodes` | `array<string (int64)>` | Integer license codes indicating which licenses are attached to this image. |
| `licenses` | `array<string>` | Any applicable license URI. |
| `locked` | boolean | A flag for marketplace VM disk created from the image, which is designed for marketplace VM disk to prevent the proprietary data on the disk from being accessed unwantedly. The flag will be inherited by the disk created from the image. The disk with locked flag set to true will be prohibited from performing the operations below: - R/W or R/O disk attach - Disk detach, if disk is created via create-on-create - Create images - Create snapshots - Create disk clone (create disk from the current disk) The image with the locked field set to true will be prohibited from performing the operations below: - Create images from the current image - Update the locked field for the current image The instance with at least one disk with locked flag set to true will be prohibited from performing the operations below: - Secondary disk attach - Create instant snapshot - Create machine images - Create instance template - Delete the instance with --keep-disk parameter set to true |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | ImageParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `rawDisk` | object | The parameters of the raw disk image. |
| `rawDisk.containerType` | string enum | The format used to encode and transmit the block device, which should beTAR. This is just a container and transmission format and not a runtime format. Provided by the client when the disk image is created. Values: `TAR`. |
| `rawDisk.sha1Checksum` | string | \[Deprecated\] This field is deprecated. An optional SHA1 checksum of the disk image before unpackaging provided by the client when the disk image is created. |
| `rawDisk.source` | string | The full Google Cloud Storage URL or Artifact Registry path where the raw disk image archive is stored. The following are valid formats: - https://storage.googleapis.com/bucket_name/image_archive_name - https://storage.googleapis.com/bucket_name/folder_name/image_archive_name - projects/project/locations/location/repositories/repo/packages/package/versions/version_id - projects/project/locations/location/repositories/repo/packages/package/versions/version_id@dirsum_sha256:hex_value In order to create an image, you must provide the full or partial URL of one of the following: - The rawDisk.source URL - The sourceDisk URL - The sourceImage URL - The sourceSnapshot URL |
| `rolloutOverride` | RolloutPolicy | A rollout policy to apply to this image. When specified, the rollout policy overrides per-zone references to the image via the associated image family. The rollout policy restricts the zones where this image is accessible when using a zonal image family reference. When the rollout policy does not include the user specified zone, or if the zone is rolled out, this image is accessible. The rollout policy for this image is read-only, except for allowlisted users. This field might not be configured. To view the latest non-deprecated image in a specific zone, use theimageFamilyViews.get method. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `shieldedInstanceInitialState` | InitialStateConfig | Set the secure boot keys of shielded instance. |
| `sourceDisk` | string | URL of the source disk used to create this image. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/disks/disk - projects/project/zones/zone/disks/disk - zones/zone/disks/disk In order to create an image, you must provide the full or partial URL of one of the following: - The rawDisk.source URL - The sourceDisk URL - The sourceImage URL - The sourceSnapshot URL |
| `sourceDiskEncryptionKey` | CustomerEncryptionKey | Thecustomer-supplied encryption key of the source disk. Required if the source disk is protected by a customer-supplied encryption key. |
| `sourceDiskId` | string | Output only. \[Output Only\] The ID value of the disk used to create this image. This value may be used to determine whether the image was taken from the current or a previous instance of a given disk name. |
| `sourceImage` | string | URL of the source image used to create this image. The following are valid formats for the URL: - https://www.googleapis.com/compute/v1/projects/project_id/global/ images/image_name - projects/project_id/global/images/image_name In order to create an image, you must provide the full or partial URL of one of the following: - The rawDisk.source URL - The sourceDisk URL - The sourceImage URL - The sourceSnapshot URL |
| `sourceImageEncryptionKey` | CustomerEncryptionKey | The customer-supplied encryption key of the source image. Required if the source image is protected by a customer-supplied encryption key. |
| `sourceImageId` | string | Output only. \[Output Only\] The ID value of the image used to create this image. This value may be used to determine whether the image was taken from the current or a previous instance of a given image name. |
| `sourceSnapshot` | string | URL of the source snapshot used to create this image. The following are valid formats for the URL: - https://www.googleapis.com/compute/v1/projects/project_id/global/ snapshots/snapshot_name - projects/project_id/global/snapshots/snapshot_name In order to create an image, you must provide the full or partial URL of one of the following: - The rawDisk.source URL - The sourceDisk URL - The sourceImage URL - The sourceSnapshot URL |
| `sourceSnapshotEncryptionKey` | CustomerEncryptionKey | The customer-supplied encryption key of the source snapshot. Required if the source snapshot is protected by a customer-supplied encryption key. |
| `sourceSnapshotId` | string | Output only. \[Output Only\] The ID value of the snapshot used to create this image. This value may be used to determine whether the snapshot was taken from the current or a previous instance of a given snapshot name. |
| `sourceType` | string enum | The type of the image used to create this disk. The default and only valid value is RAW. Values: `RAW`. |
| `status` | string enum | Output only. \[Output Only\] The status of the image. An image can be used to create other resources, such as instances, only after the image has been successfully created and the status is set to READY. Possible values are FAILED, PENDING, orREADY. Values: `DELETING`, `FAILED`, `PENDING`, `READY`. |
| `storageLocations` | `array<string>` | Cloud Storage bucket storage location of the image (regional or multi-regional). |

### `ImageFamilyView` fields

| Field | Type | Description |
|---|---|---|
| `image` | Image (definitions by version: [`Image` (v1, preview)](#image), [`Image` (beta)](#image-beta), [`Image` (alpha)](#image-alpha)) | The latest image that is part of the specified image family in the requested location, and that is not deprecated. |

### `ImageList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Image>` (definitions by version: [`Image` (v1, preview)](#image), [`Image` (beta)](#image-beta), [`Image` (alpha)](#image-alpha)) | A list of Image resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ImageOptimizationPolicy` fields

| Field | Type | Description |
|---|---|---|
| `queryParameterInterpretation` | string enum | Specifies whether to interpret query parameters for image optimization. Values: `DISABLED`, `ENABLED`, `QUERY_PARAMETER_INTERPRETATION_UNSPECIFIED`. |

### `ImageParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the image. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |

### `ImageView` fields

| Field | Type | Description |
|---|---|---|
| `image` | Image (definitions by version: [`Image` (v1, preview)](#image), [`Image` (beta)](#image-beta), [`Image` (alpha)](#image-alpha)) | The Image resource. |

### `ImageViewsListResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | Etag of the resource. |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<ImageView>` | A list of Image resources. |
| `kind` | string | Output only. |
| `nextPageToken` | string | — |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InitialStateConfig` fields

| Field | Type | Description |
|---|---|---|
| `dbs` | `array<FileContentBuffer>` | The Key Database (db). |
| `dbxs` | `array<FileContentBuffer>` | The forbidden key database (dbx). |
| `keks` | `array<FileContentBuffer>` | The Key Exchange Key (KEK). |
| `pk` | FileContentBuffer | The Platform Key (PK). |

### `Instance` fields

| Field | Type | Description |
|---|---|---|
| `advancedMachineFeatures` | AdvancedMachineFeatures (definition for this version: [`AdvancedMachineFeatures` (v1, preview, beta)](./compute-1.md#advancedmachinefeatures)) | Controls for advanced machine-related behavior features. |
| `canIpForward` | boolean | Allows this instance to send and receive packets with non-matching destination or source IPs. This is required if you plan to use this instance to forward routes. For more information, seeEnabling IP Forwarding. |
| `confidentialInstanceConfig` | ConfidentialInstanceConfig (definition for this version: [`ConfidentialInstanceConfig` (v1, preview, alpha)](./compute-2.md#confidentialinstanceconfig)) | — |
| `cpuPlatform` | string | Output only. \[Output Only\] The CPU platform used by this instance. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deletionProtection` | boolean | Whether the resource should be protected against deletion. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `disks` | `array<AttachedDisk>` (definition for this version: [`AttachedDisk` (v1, preview)](./compute-1.md#attacheddisk)) | Array of disks associated with this instance. Persistent disks must be created before you can assign them. |
| `displayDevice` | DisplayDevice | Enables display device for the instance. |
| `fingerprint` | string (byte) | Specifies a fingerprint for this resource, which is essentially a hash of the instance's contents and used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update the instance. You must always provide an up-to-date fingerprint hash in order to update the instance. To see the latest fingerprint, make get() request to the instance. |
| `guestAccelerators` | `array<AcceleratorConfig>` | A list of the type and count of accelerator cards attached to the instance. |
| `hostname` | string | Specifies the hostname of the instance. The specified hostname must be RFC1035 compliant. If hostname is not specified, the default hostname is \[INSTANCE_NAME\].c.\[PROJECT_ID\].internal when using the global DNS, and \[INSTANCE_NAME\].\[ZONE\].c.\[PROJECT_ID\].internal when using zonal DNS. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `instanceEncryptionKey` | CustomerEncryptionKey | Encrypts suspended data for an instance with acustomer-managed encryption key. If you are creating a new instance, this field will encrypt the local SSD and in-memory contents of the instance during the suspend operation. If you do not provide an encryption key when creating the instance, then the local SSD and in-memory contents will be encrypted using an automatically generated key during the suspend operation. |
| `keyRevocationActionType` | string enum | KeyRevocationActionType of the instance. Supported options are "STOP" and "NONE". The default value is "NONE" if it is not specified. Values: `KEY_REVOCATION_ACTION_TYPE_UNSPECIFIED`, `NONE`, `STOP`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#instance for instances. |
| `labelFingerprint` | string (byte) | A fingerprint for this request, which is essentially a hash of the label's contents and used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels. To see the latest fingerprint, make get() request to the instance. |
| `labels` | `map<string, string>` | Labels to apply to this instance. These can be later modified by the setLabels method. |
| `lastStartTimestamp` | string | Output only. \[Output Only\] Last start timestamp inRFC3339 text format. |
| `lastStopTimestamp` | string | Output only. \[Output Only\] Last stop timestamp inRFC3339 text format. |
| `lastSuspendedTimestamp` | string | Output only. \[Output Only\] Last suspended timestamp inRFC3339 text format. |
| `localSsdEncryptionMode` | string enum | Specifies which method should be used for encrypting the Local SSDs attached to the VM. Values: `EPHEMERAL_KEY_ENCRYPTION`, `LOCAL_SSD_ENCRYPTION_MODE_UNSPECIFIED`, `STANDARD_ENCRYPTION`. |
| `machineType` | string | Full or partial URL of the machine type resource to use for this instance, in the format:zones/zone/machineTypes/machine-type. This is provided by the client when the instance is created. For example, the following is a valid partial url to a predefined machine type: zones/us-central1-f/machineTypes/n1-standard-1 To create acustom machine type, provide a URL to a machine type in the following format, where CPUS is 1 or an even number up to 32 (2, 4, 6, ... 24, etc), and MEMORY is the total memory for this instance. Memory must be a multiple of 256 MB and must be supplied in MB (e.g. 5 GB of memory is 5120 MB): zones/zone/machineTypes/custom-CPUS-MEMORY For example: zones/us-central1-f/machineTypes/custom-4-5120 For a full list of restrictions, read theSpecifications for custom machine types. |
| `metadata` | Metadata | The metadata key/value pairs assigned to this instance. This includes metadata keys that were explicitly defined for the instance. |
| `minCpuPlatform` | string | Specifies aminimum CPU platform for the VM instance. Applicable values are the friendly names of CPU platforms, such as minCpuPlatform: "Intel Haswell" or minCpuPlatform: "Intel Sandy Bridge". |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `networkInterfaces` | `array<NetworkInterface>` (definition for this version: [`NetworkInterface` (v1, preview)](./compute-8.md#networkinterface)) | An array of network configurations for this instance. These specify how interfaces are configured to interact with other network services, such as connecting to the internet. Multiple interfaces are supported per instance. |
| `networkPerformanceConfig` | NetworkPerformanceConfig (definition for this version: [`NetworkPerformanceConfig` (v1, preview, beta)](./compute-8.md#networkperformanceconfig)) | — |
| `params` | InstanceParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `privateIpv6GoogleAccess` | string enum | The private IPv6 google access type for the VM. If not specified, use INHERIT_FROM_SUBNETWORK as default. Values: `ENABLE_BIDIRECTIONAL_ACCESS_TO_GOOGLE`, `ENABLE_OUTBOUND_VM_ACCESS_TO_GOOGLE`, `INHERIT_FROM_SUBNETWORK`. |
| `reservationAffinity` | ReservationAffinity (definition for this version: [`ReservationAffinity` (v1, preview)](./compute-10.md#reservationaffinity)) | Specifies the reservations that this instance can consume from. |
| `resourcePolicies` | `array<string>` | Resource policies applied to this instance. |
| `resourceStatus` | ResourceStatus (definition for this version: [`ResourceStatus` (v1, preview, beta)](./compute-11.md#resourcestatus)) | Output only. \[Output Only\] Specifies values set for instance attributes as compared to the values requested by user in the corresponding input only field. |
| `satisfiesPzi` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `scheduling` | Scheduling (definition for this version: [`Scheduling` (v1, preview)](./compute-12.md#scheduling)) | Sets the scheduling options for this instance. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `serviceAccounts` | `array<ServiceAccount>` | A list of service accounts, with their specified scopes, authorized for this instance. Only one service account per VM instance is supported. Service accounts generate access tokens that can be accessed through the metadata server and used to authenticate applications on the instance. SeeService Accounts for more information. |
| `shieldedInstanceConfig` | ShieldedInstanceConfig | — |
| `shieldedInstanceIntegrityPolicy` | ShieldedInstanceIntegrityPolicy | — |
| `sourceMachineImage` | string | Source machine image |
| `sourceMachineImageEncryptionKey` | CustomerEncryptionKey | Source machine image encryption key when creating an instance from a machine image. |
| `startRestricted` | boolean | Output only. \[Output Only\] Whether a VM has been restricted for start because Compute Engine has detected suspicious activity. |
| `status` | string enum | Output only. \[Output Only\] The status of the instance. One of the following values: PROVISIONING, STAGING,RUNNING, STOPPING, SUSPENDING,SUSPENDED, REPAIRING, andTERMINATED. For more information about the status of the instance, see Instance life cycle. Values: `DEPROVISIONING`, `PENDING`, `PENDING_STOP`, `PROVISIONING`, `REPAIRING`, `RUNNING`, `STAGING`, `STOPPED`, `STOPPING`, `SUSPENDED`, `SUSPENDING`, `TERMINATED`. |
| `statusMessage` | string | Output only. \[Output Only\] An optional, human-readable explanation of the status. |
| `tags` | Tags | Tags to apply to this instance. Tags are used to identify valid sources or targets for network firewalls and are specified by the client during instance creation. The tags can be later modified by the setTags method. Each tag within the list must comply withRFC1035. Multiple tags can be specified via the 'tags.items' field. |
| `workloadIdentityConfig` | WorkloadIdentityConfig | — |
| `zone` | string | Output only. \[Output Only\] URL of the zone where the instance resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `Instance` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `advancedMachineFeatures` | AdvancedMachineFeatures (definition for this version: [`AdvancedMachineFeatures` (alpha)](./compute-1.md#advancedmachinefeatures-alpha)) | Controls for advanced machine-related behavior features. |
| `canIpForward` | boolean | Allows this instance to send and receive packets with non-matching destination or source IPs. This is required if you plan to use this instance to forward routes. For more information, seeEnabling IP Forwarding. |
| `confidentialInstanceConfig` | ConfidentialInstanceConfig (definition for this version: [`ConfidentialInstanceConfig` (v1, preview, alpha)](./compute-2.md#confidentialinstanceconfig)) | — |
| `cpuPlatform` | string | Output only. \[Output Only\] The CPU platform used by this instance. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deletionProtection` | boolean | Whether the resource should be protected against deletion. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `disks` | `array<AttachedDisk>` (definition for this version: [`AttachedDisk` (alpha)](./compute-1.md#attacheddisk-alpha)) | Array of disks associated with this instance. Persistent disks must be created before you can assign them. |
| `displayDevice` | DisplayDevice | Enables display device for the instance. |
| `eraseWindowsVssSignature` | boolean | Specifies whether the disks restored from source snapshots or source machine image should erase Windows specific VSS signature. |
| `fingerprint` | string (byte) | Specifies a fingerprint for this resource, which is essentially a hash of the instance's contents and used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update the instance. You must always provide an up-to-date fingerprint hash in order to update the instance. To see the latest fingerprint, make get() request to the instance. |
| `guestAccelerators` | `array<AcceleratorConfig>` | A list of the type and count of accelerator cards attached to the instance. |
| `hostname` | string | Specifies the hostname of the instance. The specified hostname must be RFC1035 compliant. If hostname is not specified, the default hostname is \[INSTANCE_NAME\].c.\[PROJECT_ID\].internal when using the global DNS, and \[INSTANCE_NAME\].\[ZONE\].c.\[PROJECT_ID\].internal when using zonal DNS. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `identity` | string | — Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `identityCertificate` | boolean | — Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `instanceEncryptionKey` | CustomerEncryptionKey | Encrypts suspended data for an instance with acustomer-managed encryption key. If you are creating a new instance, this field will encrypt the local SSD and in-memory contents of the instance during the suspend operation. If you do not provide an encryption key when creating the instance, then the local SSD and in-memory contents will be encrypted using an automatically generated key during the suspend operation. |
| `keyRevocationActionType` | string enum | KeyRevocationActionType of the instance. Supported options are "STOP" and "NONE". The default value is "NONE" if it is not specified. Values: `KEY_REVOCATION_ACTION_TYPE_UNSPECIFIED`, `NONE`, `STOP`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#instance for instances. |
| `labelFingerprint` | string (byte) | A fingerprint for this request, which is essentially a hash of the label's contents and used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels. To see the latest fingerprint, make get() request to the instance. |
| `labels` | `map<string, string>` | Labels to apply to this instance. These can be later modified by the setLabels method. |
| `lastStartTimestamp` | string | Output only. \[Output Only\] Last start timestamp inRFC3339 text format. |
| `lastStopTimestamp` | string | Output only. \[Output Only\] Last stop timestamp inRFC3339 text format. |
| `lastSuspendedTimestamp` | string | Output only. \[Output Only\] Last suspended timestamp inRFC3339 text format. |
| `localSsdEncryptionMode` | string enum | Specifies which method should be used for encrypting the Local SSDs attached to the VM. Values: `CMEK_ENCRYPTION`, `EPHEMERAL_KEY_ENCRYPTION`, `LOCAL_SSD_ENCRYPTION_MODE_UNSPECIFIED`, `STANDARD_ENCRYPTION`. |
| `machineType` | string | Full or partial URL of the machine type resource to use for this instance, in the format:zones/zone/machineTypes/machine-type. This is provided by the client when the instance is created. For example, the following is a valid partial url to a predefined machine type: zones/us-central1-f/machineTypes/n1-standard-1 To create acustom machine type, provide a URL to a machine type in the following format, where CPUS is 1 or an even number up to 32 (2, 4, 6, ... 24, etc), and MEMORY is the total memory for this instance. Memory must be a multiple of 256 MB and must be supplied in MB (e.g. 5 GB of memory is 5120 MB): zones/zone/machineTypes/custom-CPUS-MEMORY For example: zones/us-central1-f/machineTypes/custom-4-5120 For a full list of restrictions, read theSpecifications for custom machine types. |
| `managementInterfaces` | `map<string, InstanceManagementInterface>` | Map of management interfaces. Keys must be valid RFC1035 names and at most 63 characters long. |
| `metadata` | Metadata | The metadata key/value pairs assigned to this instance. This includes metadata keys that were explicitly defined for the instance. |
| `minCpuPlatform` | string | Specifies aminimum CPU platform for the VM instance. Applicable values are the friendly names of CPU platforms, such as minCpuPlatform: "Intel Haswell" or minCpuPlatform: "Intel Sandy Bridge". |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `networkInterfaces` | `array<NetworkInterface>` (definition for this version: [`NetworkInterface` (alpha)](./compute-8.md#networkinterface-alpha)) | An array of network configurations for this instance. These specify how interfaces are configured to interact with other network services, such as connecting to the internet. Multiple interfaces are supported per instance. |
| `networkPerformanceConfig` | NetworkPerformanceConfig (definition for this version: [`NetworkPerformanceConfig` (alpha)](./compute-8.md#networkperformanceconfig-alpha)) | — |
| `params` | InstanceParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `partnerMetadata` | `map<string, StructuredEntries>` | Partner Metadata assigned to the instance. A map from a subdomain (namespace) to entries map. |
| `postKeyRevocationActionType` | string enum | PostKeyRevocationActionType of the instance. Values: `NOOP`, `POST_KEY_REVOCATION_ACTION_TYPE_UNSPECIFIED`, `SHUTDOWN`. |
| `preservedStateSizeGb` | string (int64) | Output only. Total amount of preserved state for SUSPENDED instances. Read-only in the api. |
| `privateIpv6GoogleAccess` | string enum | The private IPv6 google access type for the VM. If not specified, use INHERIT_FROM_SUBNETWORK as default. Values: `ENABLE_BIDIRECTIONAL_ACCESS_TO_GOOGLE`, `ENABLE_OUTBOUND_VM_ACCESS_TO_GOOGLE`, `INHERIT_FROM_SUBNETWORK`. |
| `reservationAffinity` | ReservationAffinity (definition for this version: [`ReservationAffinity` (beta, alpha)](./compute-10.md#reservationaffinity-beta)) | Specifies the reservations that this instance can consume from. |
| `resourcePolicies` | `array<string>` | Resource policies applied to this instance. |
| `resourceStatus` | ResourceStatus (definition for this version: [`ResourceStatus` (alpha)](./compute-11.md#resourcestatus-alpha)) | Output only. \[Output Only\] Specifies values set for instance attributes as compared to the values requested by user in the corresponding input only field. |
| `satisfiesPzi` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `scheduling` | Scheduling (definition for this version: [`Scheduling` (alpha)](./compute-12.md#scheduling-alpha)) | Sets the scheduling options for this instance. |
| `secureTags` | `array<string>` | \[Input Only\] Secure tags to apply to this instance. These can be later modified by the update method. Maximum number of secure tags allowed is 50. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `serviceAccounts` | `array<ServiceAccount>` | A list of service accounts, with their specified scopes, authorized for this instance. Only one service account per VM instance is supported. Service accounts generate access tokens that can be accessed through the metadata server and used to authenticate applications on the instance. SeeService Accounts for more information. |
| `serviceIntegrationSpecs` | `map<string, ServiceIntegrationSpec>` | Mapping of user-defined keys to specifications for service integrations. Currently only a single key-value pair is supported. |
| `shieldedInstanceConfig` | ShieldedInstanceConfig | — |
| `shieldedInstanceIntegrityPolicy` | ShieldedInstanceIntegrityPolicy | — |
| `shieldedVmConfig` | ShieldedVmConfig | Output only. Deprecating, please use shielded_instance_config. |
| `shieldedVmIntegrityPolicy` | ShieldedVmIntegrityPolicy | Output only. Deprecating, please use shielded_instance_integrity_policy. |
| `sourceMachineImage` | string | Source machine image |
| `sourceMachineImageEncryptionKey` | CustomerEncryptionKey | Source machine image encryption key when creating an instance from a machine image. |
| `startRestricted` | boolean | Output only. \[Output Only\] Whether a VM has been restricted for start because Compute Engine has detected suspicious activity. |
| `status` | string enum | Output only. \[Output Only\] The status of the instance. One of the following values: PROVISIONING, STAGING,RUNNING, STOPPING, SUSPENDING,SUSPENDED, REPAIRING, andTERMINATED. For more information about the status of the instance, see Instance life cycle. Values: `DEPROVISIONING`, `PENDING`, `PENDING_STOP`, `PROVISIONING`, `REPAIRING`, `RUNNING`, `STAGING`, `STOPPED`, `STOPPING`, `SUSPENDED`, `SUSPENDING`, `TERMINATED`. |
| `statusMessage` | string | Output only. \[Output Only\] An optional, human-readable explanation of the status. |
| `tags` | Tags | Tags to apply to this instance. Tags are used to identify valid sources or targets for network firewalls and are specified by the client during instance creation. The tags can be later modified by the setTags method. Each tag within the list must comply withRFC1035. Multiple tags can be specified via the 'tags.items' field. |
| `upcomingMaintenance` | UpcomingMaintenance (definition for this version: [`UpcomingMaintenance` (alpha)](./compute-14.md#upcomingmaintenance-alpha)) | Output only. \[Output Only\] DEPRECATED: Please useresource_status.upcoming_maintenance instead. Specifies upcoming maintenance for the instance. |
| `workloadIdentityConfig` | WorkloadIdentityConfig | — |
| `zone` | string | Output only. \[Output Only\] URL of the zone where the instance resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `Instance` (beta) fields

| Field | Type | Description |
|---|---|---|
| `advancedMachineFeatures` | AdvancedMachineFeatures (definition for this version: [`AdvancedMachineFeatures` (v1, preview, beta)](./compute-1.md#advancedmachinefeatures)) | Controls for advanced machine-related behavior features. |
| `canIpForward` | boolean | Allows this instance to send and receive packets with non-matching destination or source IPs. This is required if you plan to use this instance to forward routes. For more information, seeEnabling IP Forwarding. |
| `confidentialInstanceConfig` | ConfidentialInstanceConfig (definition for this version: [`ConfidentialInstanceConfig` (beta)](./compute-2.md#confidentialinstanceconfig-beta)) | — |
| `cpuPlatform` | string | Output only. \[Output Only\] The CPU platform used by this instance. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deletionProtection` | boolean | Whether the resource should be protected against deletion. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `disks` | `array<AttachedDisk>` (definition for this version: [`AttachedDisk` (beta)](./compute-1.md#attacheddisk-beta)) | Array of disks associated with this instance. Persistent disks must be created before you can assign them. |
| `displayDevice` | DisplayDevice | Enables display device for the instance. |
| `eraseWindowsVssSignature` | boolean | Specifies whether the disks restored from source snapshots or source machine image should erase Windows specific VSS signature. |
| `fingerprint` | string (byte) | Specifies a fingerprint for this resource, which is essentially a hash of the instance's contents and used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update the instance. You must always provide an up-to-date fingerprint hash in order to update the instance. To see the latest fingerprint, make get() request to the instance. |
| `guestAccelerators` | `array<AcceleratorConfig>` | A list of the type and count of accelerator cards attached to the instance. |
| `hostname` | string | Specifies the hostname of the instance. The specified hostname must be RFC1035 compliant. If hostname is not specified, the default hostname is \[INSTANCE_NAME\].c.\[PROJECT_ID\].internal when using the global DNS, and \[INSTANCE_NAME\].\[ZONE\].c.\[PROJECT_ID\].internal when using zonal DNS. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `instanceEncryptionKey` | CustomerEncryptionKey | Encrypts suspended data for an instance with acustomer-managed encryption key. If you are creating a new instance, this field will encrypt the local SSD and in-memory contents of the instance during the suspend operation. If you do not provide an encryption key when creating the instance, then the local SSD and in-memory contents will be encrypted using an automatically generated key during the suspend operation. |
| `keyRevocationActionType` | string enum | KeyRevocationActionType of the instance. Supported options are "STOP" and "NONE". The default value is "NONE" if it is not specified. Values: `KEY_REVOCATION_ACTION_TYPE_UNSPECIFIED`, `NONE`, `STOP`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#instance for instances. |
| `labelFingerprint` | string (byte) | A fingerprint for this request, which is essentially a hash of the label's contents and used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels. To see the latest fingerprint, make get() request to the instance. |
| `labels` | `map<string, string>` | Labels to apply to this instance. These can be later modified by the setLabels method. |
| `lastStartTimestamp` | string | Output only. \[Output Only\] Last start timestamp inRFC3339 text format. |
| `lastStopTimestamp` | string | Output only. \[Output Only\] Last stop timestamp inRFC3339 text format. |
| `lastSuspendedTimestamp` | string | Output only. \[Output Only\] Last suspended timestamp inRFC3339 text format. |
| `localSsdEncryptionMode` | string enum | Specifies which method should be used for encrypting the Local SSDs attached to the VM. Values: `CMEK_ENCRYPTION`, `EPHEMERAL_KEY_ENCRYPTION`, `LOCAL_SSD_ENCRYPTION_MODE_UNSPECIFIED`, `STANDARD_ENCRYPTION`. |
| `machineType` | string | Full or partial URL of the machine type resource to use for this instance, in the format:zones/zone/machineTypes/machine-type. This is provided by the client when the instance is created. For example, the following is a valid partial url to a predefined machine type: zones/us-central1-f/machineTypes/n1-standard-1 To create acustom machine type, provide a URL to a machine type in the following format, where CPUS is 1 or an even number up to 32 (2, 4, 6, ... 24, etc), and MEMORY is the total memory for this instance. Memory must be a multiple of 256 MB and must be supplied in MB (e.g. 5 GB of memory is 5120 MB): zones/zone/machineTypes/custom-CPUS-MEMORY For example: zones/us-central1-f/machineTypes/custom-4-5120 For a full list of restrictions, read theSpecifications for custom machine types. |
| `metadata` | Metadata | The metadata key/value pairs assigned to this instance. This includes metadata keys that were explicitly defined for the instance. |
| `minCpuPlatform` | string | Specifies aminimum CPU platform for the VM instance. Applicable values are the friendly names of CPU platforms, such as minCpuPlatform: "Intel Haswell" or minCpuPlatform: "Intel Sandy Bridge". |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `networkInterfaces` | `array<NetworkInterface>` (definition for this version: [`NetworkInterface` (beta)](./compute-8.md#networkinterface-beta)) | An array of network configurations for this instance. These specify how interfaces are configured to interact with other network services, such as connecting to the internet. Multiple interfaces are supported per instance. |
| `networkPerformanceConfig` | NetworkPerformanceConfig (definition for this version: [`NetworkPerformanceConfig` (v1, preview, beta)](./compute-8.md#networkperformanceconfig)) | — |
| `params` | InstanceParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `partnerMetadata` | `map<string, StructuredEntries>` | Partner Metadata assigned to the instance. A map from a subdomain (namespace) to entries map. |
| `postKeyRevocationActionType` | string enum | PostKeyRevocationActionType of the instance. Values: `NOOP`, `POST_KEY_REVOCATION_ACTION_TYPE_UNSPECIFIED`, `SHUTDOWN`. |
| `privateIpv6GoogleAccess` | string enum | The private IPv6 google access type for the VM. If not specified, use INHERIT_FROM_SUBNETWORK as default. Values: `ENABLE_BIDIRECTIONAL_ACCESS_TO_GOOGLE`, `ENABLE_OUTBOUND_VM_ACCESS_TO_GOOGLE`, `INHERIT_FROM_SUBNETWORK`. |
| `reservationAffinity` | ReservationAffinity (definition for this version: [`ReservationAffinity` (beta, alpha)](./compute-10.md#reservationaffinity-beta)) | Specifies the reservations that this instance can consume from. |
| `resourcePolicies` | `array<string>` | Resource policies applied to this instance. |
| `resourceStatus` | ResourceStatus (definition for this version: [`ResourceStatus` (v1, preview, beta)](./compute-11.md#resourcestatus)) | Output only. \[Output Only\] Specifies values set for instance attributes as compared to the values requested by user in the corresponding input only field. |
| `satisfiesPzi` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `scheduling` | Scheduling (definition for this version: [`Scheduling` (beta)](./compute-12.md#scheduling-beta)) | Sets the scheduling options for this instance. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `serviceAccounts` | `array<ServiceAccount>` | A list of service accounts, with their specified scopes, authorized for this instance. Only one service account per VM instance is supported. Service accounts generate access tokens that can be accessed through the metadata server and used to authenticate applications on the instance. SeeService Accounts for more information. |
| `shieldedInstanceConfig` | ShieldedInstanceConfig | — |
| `shieldedInstanceIntegrityPolicy` | ShieldedInstanceIntegrityPolicy | — |
| `shieldedVmConfig` | ShieldedVmConfig | Output only. Deprecating, please use shielded_instance_config. |
| `shieldedVmIntegrityPolicy` | ShieldedVmIntegrityPolicy | Output only. Deprecating, please use shielded_instance_integrity_policy. |
| `sourceMachineImage` | string | Source machine image |
| `sourceMachineImageEncryptionKey` | CustomerEncryptionKey | Source machine image encryption key when creating an instance from a machine image. |
| `startRestricted` | boolean | Output only. \[Output Only\] Whether a VM has been restricted for start because Compute Engine has detected suspicious activity. |
| `status` | string enum | Output only. \[Output Only\] The status of the instance. One of the following values: PROVISIONING, STAGING,RUNNING, STOPPING, SUSPENDING,SUSPENDED, REPAIRING, andTERMINATED. For more information about the status of the instance, see Instance life cycle. Values: `DEPROVISIONING`, `PENDING`, `PENDING_STOP`, `PROVISIONING`, `REPAIRING`, `RUNNING`, `STAGING`, `STOPPED`, `STOPPING`, `SUSPENDED`, `SUSPENDING`, `TERMINATED`. |
| `statusMessage` | string | Output only. \[Output Only\] An optional, human-readable explanation of the status. |
| `tags` | Tags | Tags to apply to this instance. Tags are used to identify valid sources or targets for network firewalls and are specified by the client during instance creation. The tags can be later modified by the setTags method. Each tag within the list must comply withRFC1035. Multiple tags can be specified via the 'tags.items' field. |
| `workloadIdentityConfig` | WorkloadIdentityConfig | — |
| `zone` | string | Output only. \[Output Only\] URL of the zone where the instance resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `InstanceAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, InstancesScopedList>` | An object that contains a list of instances scoped by zone. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#instanceAggregatedList for aggregated lists of Instance resources. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstanceConsumptionData` fields

| Field | Type | Description |
|---|---|---|
| `consumptionInfo` | InstanceConsumptionInfo | Output only. Resources consumed by the instance. |
| `instance` | string | Output only. Server-defined URL for the instance. |

### `InstanceConsumptionInfo` fields

| Field | Type | Description |
|---|---|---|
| `guestCpus` | integer (int32) | Output only. The number of virtual CPUs that are available to the instance. |
| `localSsdGb` | integer (int32) | Output only. The amount of local SSD storage available to the instance, defined in GiB. |
| `memoryMb` | integer (int32) | Output only. The amount of physical memory available to the instance, defined in MiB. |
| `minNodeCpus` | integer (int32) | Output only. The minimal guaranteed number of virtual CPUs that are reserved. |

### `InstanceFlexibilityPolicy` fields

| Field | Type | Description |
|---|---|---|
| `instanceSelections` | `map<string, InstanceFlexibilityPolicyInstanceSelection>` (definitions by version: [`InstanceFlexibilityPolicyInstanceSelection` (v1, beta, alpha)](#instanceflexibilitypolicyinstanceselection), [`InstanceFlexibilityPolicyInstanceSelection` (preview)](#instanceflexibilitypolicyinstanceselection-preview)) | Specifies named instance selections that define properties for instances created in bulk. Key is an arbitrary, unique RFC1035 string that identifies the instance selection. |

### `InstanceFlexibilityPolicyInstanceSelection` fields

| Field | Type | Description |
|---|---|---|
| `disks` | `array<AttachedDisk>` (definitions by version: [`AttachedDisk` (v1, preview)](./compute-1.md#attacheddisk), [`AttachedDisk` (beta)](./compute-1.md#attacheddisk-beta), [`AttachedDisk` (alpha)](./compute-1.md#attacheddisk-alpha)) | Disks to be attached to the instances created from in this selection. They override the disks specified in the instance properties. |
| `machineTypes` | `array<string>` | Alternative machine types to use for instances that are created from these properties. This field only accepts a machine type names, for example `n2-standard-4` and not URLs or partial URLs. |
| `minCpuPlatform` | string | Name of the minimum CPU platform to be used by this instance selection. e.g. 'Intel Ice Lake'. |
| `rank` | string (int64) | Rank when prioritizing the shape flexibilities. The instance selections with rank are considered first, in the ascending order of the rank. If not set, defaults to 0. |

### `InstanceFlexibilityPolicyInstanceSelection` (preview) fields

| Field | Type | Description |
|---|---|---|
| `disks` | `array<AttachedDisk>` (definition for this version: [`AttachedDisk` (v1, preview)](./compute-1.md#attacheddisk)) | Disks to be attached to the instances created from in this selection. They override the disks specified in the instance properties. |
| `machineTypes` | `array<string>` | Alternative machine types to use for instances that are created from these properties. This field only accepts a machine type names, for example `n2-standard-4` and not URLs or partial URLs. |
| `metadataOverrides` | `array<object>` | Metadata key/value pairs assigned to instances created from this selection. Key/value pairs specified here override keys specified in the instance properties on a key-by-key basis. |
| `metadataOverrides[].key` | string | Key for the metadata entry. Keys must conform to the following regexp: \[a-zA-Z0-9-\_\]+, and be less than 128 bytes in length. This is reflected as part of a URL in the metadata server. Additionally, to avoid ambiguity, keys must not conflict with any other metadata keys for the project. |
| `metadataOverrides[].value` | string | Value for the metadata entry. These are free-form strings, and only have meaning as interpreted by the image running in the instance. The only restriction placed on values is that their size must be less than or equal to 262144 bytes (256 KiB). |
| `minCpuPlatform` | string | Name of the minimum CPU platform to be used by this instance selection. e.g. 'Intel Ice Lake'. |
| `rank` | string (int64) | Rank when prioritizing the shape flexibilities. The instance selections with rank are considered first, in the ascending order of the rank. If not set, defaults to 0. |

### `InstanceGroup` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] The creation timestamp for this instance group inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Output only. \[Output Only\] The fingerprint of the named ports. The system uses this fingerprint to detect conflicts when multiple users change the named ports concurrently. |
| `id` | string (uint64) | Output only. \[Output Only\] A unique identifier for this instance group, generated by the server. |
| `kind` | string | Output only. \[Output Only\] The resource type, which is alwayscompute#instanceGroup for instance groups. |
| `name` | string | The name of the instance group. The name must be 1-63 characters long, and comply withRFC1035. |
| `namedPorts` | `array<NamedPort>` | Optional. Assigns a name to a port number. For example:{name: "http", port: 80} This allows the system to reference ports by the assigned name instead of a port number. Named ports can also contain multiple ports. For example:\[{name: "app1", port: 8080}, {name: "app1", port: 8081}, {name: "app2", port: 8082}\] Named ports apply to all instances in this instance group. |
| `network` | string | \[Output Only\] The URL of the network to which all instances in the instance group belong. If your instance has multiple network interfaces, then the network and subnetwork fields only refer to the network and subnet used by your primary interface (nic0). |
| `region` | string | Output only. \[Output Only\] The URL of theregion where the instance group is located (for regional resources). |
| `selfLink` | string | Output only. \[Output Only\] The URL for this instance group. The server generates this URL. |
| `size` | integer (int32) | Output only. \[Output Only\] The total number of instances in the instance group. |
| `subnetwork` | string | Output only. \[Output Only\] The URL of the subnetwork to which all instances in the instance group belong. If your instance has multiple network interfaces, then the network and subnetwork fields only refer to the network and subnet used by your primary interface (nic0). |
| `zone` | string | Output only. \[Output Only\] The URL of thezone where the instance group is located (for zonal resources). |

### `InstanceGroup` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] The creation timestamp for this instance group inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Output only. \[Output Only\] The fingerprint of the named ports. The system uses this fingerprint to detect conflicts when multiple users change the named ports concurrently. |
| `id` | string (uint64) | Output only. \[Output Only\] A unique identifier for this instance group, generated by the server. |
| `kind` | string | Output only. \[Output Only\] The resource type, which is alwayscompute#instanceGroup for instance groups. |
| `name` | string | The name of the instance group. The name must be 1-63 characters long, and comply withRFC1035. |
| `namedPorts` | `array<NamedPort>` | Optional. Assigns a name to a port number. For example:{name: "http", port: 80} This allows the system to reference ports by the assigned name instead of a port number. Named ports can also contain multiple ports. For example:\[{name: "app1", port: 8080}, {name: "app1", port: 8081}, {name: "app2", port: 8082}\] Named ports apply to all instances in this instance group. |
| `network` | string | \[Output Only\] The URL of the network to which all instances in the instance group belong. If your instance has multiple network interfaces, then the network and subnetwork fields only refer to the network and subnet used by your primary interface (nic0). |
| `region` | string | Output only. \[Output Only\] The URL of theregion where the instance group is located (for regional resources). |
| `selfLink` | string | Output only. \[Output Only\] The URL for this instance group. The server generates this URL. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `size` | integer (int32) | Output only. \[Output Only\] The total number of instances in the instance group. |
| `subnetwork` | string | Output only. \[Output Only\] The URL of the subnetwork to which all instances in the instance group belong. If your instance has multiple network interfaces, then the network and subnetwork fields only refer to the network and subnet used by your primary interface (nic0). |
| `zone` | string | Output only. \[Output Only\] The URL of thezone where the instance group is located (for zonal resources). |

### `InstanceGroupAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Output only. \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, InstanceGroupsScopedList>` | A list of InstanceGroupsScopedList resources. |
| `kind` | string | Output only. \[Output Only\] The resource type, which is alwayscompute#instanceGroupAggregatedList for aggregated lists of instance groups. |
| `nextPageToken` | string | Output only. \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | Output only. \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstanceGroupList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Output only. \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<InstanceGroup>` (definitions by version: [`InstanceGroup` (v1, preview, beta)](#instancegroup), [`InstanceGroup` (alpha)](#instancegroup-alpha)) | A list of InstanceGroup resources. |
| `kind` | string | Output only. \[Output Only\] The resource type, which is alwayscompute#instanceGroupList for instance group lists. |
| `nextPageToken` | string | Output only. \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | Output only. \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstanceGroupManager` fields

| Field | Type | Description |
|---|---|---|
| `allInstancesConfig` | InstanceGroupManagerAllInstancesConfig | Specifies configuration that overrides the instance template configuration for the group. |
| `autoHealingPolicies` | `array<InstanceGroupManagerAutoHealingPolicy>` (definition for this version: [`InstanceGroupManagerAutoHealingPolicy` (v1, preview, beta)](#instancegroupmanagerautohealingpolicy)) | The autohealing policy for this managed instance group. You can specify only one value. |
| `baseInstanceName` | string | The base instance name is a prefix that you want to attach to the names of all VMs in a MIG. The maximum character length is 58 and the name must comply with RFC1035 format. When a VM is created in the group, the MIG appends a hyphen and a random four-character string to the base instance name. If you want the MIG to assign sequential numbers instead of a random string, then end the base instance name with a hyphen followed by one or more hash symbols. The hash symbols indicate the number of digits. For example, a base instance name of "vm-###" results in "vm-001" as a VM name. @pattern \[a-z\]((\[-a-z0-9\]{0,57})\|(\[-a-z0-9\]{0,51}-#{1,10}(\\\\\[\[0-9\]{1,10}\\\\\])?)) |
| `creationTimestamp` | string | Output only. The creation timestamp for this managed instance group inRFC3339 text format. |
| `currentActions` | InstanceGroupManagerActionsSummary (definition for this version: [`InstanceGroupManagerActionsSummary` (v1, preview)](#instancegroupmanageractionssummary)) | Output only. The list of instance actions and the number of instances in this managed instance group that are scheduled for each of those actions. |
| `description` | string | An optional description of this resource. |
| `distributionPolicy` | DistributionPolicy | Policy specifying the intended distribution of managed instances across zones in a regional managed instance group. |
| `fingerprint` | string (byte) | Fingerprint of this resource. This field may be used in optimistic locking. It will be ignored when inserting an InstanceGroupManager. An up-to-date fingerprint must be provided in order to update the InstanceGroupManager, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an InstanceGroupManager. |
| `id` | string (uint64) | Output only. A unique identifier for this resource type. The server generates this identifier. |
| `instanceFlexibilityPolicy` | InstanceGroupManagerInstanceFlexibilityPolicy (definition for this version: [`InstanceGroupManagerInstanceFlexibilityPolicy` (v1, preview)](#instancegroupmanagerinstanceflexibilitypolicy)) | Instance flexibility allowing MIG to create VMs from multiple types of machines. Instance flexibility configuration on MIG overrides instance template configuration. |
| `instanceGroup` | string | Output only. The URL of the Instance Group resource. |
| `instanceLifecyclePolicy` | InstanceGroupManagerInstanceLifecyclePolicy (definition for this version: [`InstanceGroupManagerInstanceLifecyclePolicy` (v1, preview)](#instancegroupmanagerinstancelifecyclepolicy)) | The repair policy for this managed instance group. |
| `instanceTemplate` | string | The URL of the instance template that is specified for this managed instance group. The group uses this template to create all new instances in the managed instance group. The templates for existing instances in the group do not change unless you run recreateInstances, runapplyUpdatesToInstances, or set the group'supdatePolicy.type to PROACTIVE. |
| `kind` | string | Output only. The resource type, which is alwayscompute#instanceGroupManager for managed instance groups. |
| `listManagedInstancesResults` | string enum | Pagination behavior of the listManagedInstances API method for this managed instance group. Values: `PAGELESS`, `PAGINATED`. |
| `name` | string | The name of the managed instance group. The name must be 1-63 characters long, and comply withRFC1035. |
| `namedPorts` | `array<NamedPort>` | \[Output Only\] Named ports configured on the Instance Groups complementary to this Instance Group Manager. |
| `region` | string | Output only. \[Output Only\] The URL of theregion where the managed instance group resides (for regional resources). |
| `resourcePolicies` | InstanceGroupManagerResourcePolicies | Resource policies for this managed instance group. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `selfLink` | string | Output only. The URL for this managed instance group. The server defines this URL. |
| `standbyPolicy` | InstanceGroupManagerStandbyPolicy | Standby policy for stopped and suspended instances. |
| `statefulPolicy` | StatefulPolicy | Stateful configuration for this Instanced Group Manager |
| `status` | InstanceGroupManagerStatus | Output only. The status of this managed instance group. |
| `targetPools` | `array<string>` | The URLs for all TargetPool resources to which instances in theinstanceGroup field are added. The target pools automatically apply to all of the instances in the managed instance group. |
| `targetSize` | integer (int32) | The target number of running instances for this managed instance group. You can reduce this number by using the instanceGroupManager deleteInstances or abandonInstances methods. Resizing the group also changes this number. |
| `targetSizePolicy` | InstanceGroupManagerTargetSizePolicy | The policy that specifies how the MIG creates its VMs to achieve the target size. |
| `targetStoppedSize` | integer (int32) | The target number of stopped instances for this managed instance group. This number changes when you: - Stop instance using the stopInstances method or start instances using the startInstances method. - Manually change the targetStoppedSize using the update method. |
| `targetSuspendedSize` | integer (int32) | The target number of suspended instances for this managed instance group. This number changes when you: - Suspend instance using the suspendInstances method or resume instances using the resumeInstances method. - Manually change the targetSuspendedSize using the update method. |
| `updatePolicy` | InstanceGroupManagerUpdatePolicy (definitions by version: [`InstanceGroupManagerUpdatePolicy` (v1)](./compute-6.md#instancegroupmanagerupdatepolicy), [`InstanceGroupManagerUpdatePolicy` (preview)](./compute-6.md#instancegroupmanagerupdatepolicy-preview)) | The update policy for this managed instance group. |
| `versions` | `array<InstanceGroupManagerVersion>` (definition for this version: [`InstanceGroupManagerVersion` (v1, preview, beta)](./compute-6.md#instancegroupmanagerversion)) | Specifies the instance templates used by this managed instance group to create instances. Each version is defined by an instanceTemplate and aname. Every version can appear at most once per instance group. This field overrides the top-level instanceTemplate field. Read more about therelationships between these fields. Exactly one version must leave thetargetSize field unset. That version will be applied to all remaining instances. For more information, read aboutcanary updates. |
| `zone` | string | Output only. The URL of azone where the managed instance group is located (for zonal resources). |

### `InstanceGroupManager` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `allInstancesConfig` | InstanceGroupManagerAllInstancesConfig | Specifies configuration that overrides the instance template configuration for the group. |
| `autoHealingPolicies` | `array<InstanceGroupManagerAutoHealingPolicy>` (definition for this version: [`InstanceGroupManagerAutoHealingPolicy` (alpha)](#instancegroupmanagerautohealingpolicy-alpha)) | The autohealing policy for this managed instance group. You can specify only one value. |
| `baseInstanceName` | string | The base instance name is a prefix that you want to attach to the names of all VMs in a MIG. The maximum character length is 58 and the name must comply with RFC1035 format. When a VM is created in the group, the MIG appends a hyphen and a random four-character string to the base instance name. If you want the MIG to assign sequential numbers instead of a random string, then end the base instance name with a hyphen followed by one or more hash symbols. The hash symbols indicate the number of digits. For example, a base instance name of "vm-###" results in "vm-001" as a VM name. @pattern \[a-z\]((\[-a-z0-9\]{0,57})\|(\[-a-z0-9\]{0,51}-#{1,10}(\\\\\[\[0-9\]{1,10}\\\\\])?)) |
| `creationTimestamp` | string | Output only. The creation timestamp for this managed instance group inRFC3339 text format. |
| `currentActions` | InstanceGroupManagerActionsSummary (definition for this version: [`InstanceGroupManagerActionsSummary` (alpha)](#instancegroupmanageractionssummary-alpha)) | Output only. The list of instance actions and the number of instances in this managed instance group that are scheduled for each of those actions. |
| `description` | string | An optional description of this resource. |
| `distributionPolicy` | DistributionPolicy | Policy specifying the intended distribution of managed instances across zones in a regional managed instance group. |
| `failoverAction` | string enum | The action to perform in case of zone failure. Only one value is supported,NO_FAILOVER. The default is NO_FAILOVER. Values: `NO_FAILOVER`, `UNKNOWN`. |
| `fingerprint` | string (byte) | Fingerprint of this resource. This field may be used in optimistic locking. It will be ignored when inserting an InstanceGroupManager. An up-to-date fingerprint must be provided in order to update the InstanceGroupManager, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an InstanceGroupManager. |
| `id` | string (uint64) | Output only. A unique identifier for this resource type. The server generates this identifier. |
| `instanceFlexibilityPolicy` | InstanceGroupManagerInstanceFlexibilityPolicy (definition for this version: [`InstanceGroupManagerInstanceFlexibilityPolicy` (alpha)](#instancegroupmanagerinstanceflexibilitypolicy-alpha)) | Instance flexibility allowing MIG to create VMs from multiple types of machines. Instance flexibility configuration on MIG overrides instance template configuration. |
| `instanceGroup` | string | Output only. The URL of the Instance Group resource. |
| `instanceLifecyclePolicy` | InstanceGroupManagerInstanceLifecyclePolicy (definition for this version: [`InstanceGroupManagerInstanceLifecyclePolicy` (alpha)](#instancegroupmanagerinstancelifecyclepolicy-alpha)) | The repair policy for this managed instance group. |
| `instanceTemplate` | string | The URL of the instance template that is specified for this managed instance group. The group uses this template to create all new instances in the managed instance group. The templates for existing instances in the group do not change unless you run recreateInstances, runapplyUpdatesToInstances, or set the group'supdatePolicy.type to PROACTIVE. |
| `kind` | string | Output only. The resource type, which is alwayscompute#instanceGroupManager for managed instance groups. |
| `listManagedInstancesResults` | string enum | Pagination behavior of the listManagedInstances API method for this managed instance group. Values: `PAGELESS`, `PAGINATED`. |
| `multiMig` | string | URL to the multi-MIG that this Managed Instance Group belongs to. |
| `name` | string | The name of the managed instance group. The name must be 1-63 characters long, and comply withRFC1035. |
| `namedPorts` | `array<NamedPort>` | \[Output Only\] Named ports configured on the Instance Groups complementary to this Instance Group Manager. |
| `params` | InstanceGroupManagerParams | Input only. Additional params passed with the request, but not persisted as part of resource payload. |
| `region` | string | Output only. \[Output Only\] The URL of theregion where the managed instance group resides (for regional resources). |
| `resourcePolicies` | InstanceGroupManagerResourcePolicies | Resource policies for this managed instance group. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `selfLink` | string | Output only. The URL for this managed instance group. The server defines this URL. |
| `selfLinkWithId` | string | Output only. Server-defined URL for this resource with the resource id. |
| `serviceAccount` | string | The service account to be used as credentials for all operations performed by the managed instance group on instances. The service accounts needs all permissions required to create and delete instances. By default, the service account {projectNumber}@cloudservices.gserviceaccount.com is used. |
| `standbyPolicy` | InstanceGroupManagerStandbyPolicy | Standby policy for stopped and suspended instances. |
| `statefulPolicy` | StatefulPolicy | Stateful configuration for this Instanced Group Manager |
| `status` | InstanceGroupManagerStatus | Output only. The status of this managed instance group. |
| `targetPools` | `array<string>` | The URLs for all TargetPool resources to which instances in theinstanceGroup field are added. The target pools automatically apply to all of the instances in the managed instance group. |
| `targetSize` | integer (int32) | The target number of running instances for this managed instance group. You can reduce this number by using the instanceGroupManager deleteInstances or abandonInstances methods. Resizing the group also changes this number. |
| `targetSizePolicy` | InstanceGroupManagerTargetSizePolicy | The policy that specifies how the MIG creates its VMs to achieve the target size. |
| `targetSizeUnit` | string enum | The unit of measure for the target size. Values: `INSTANCE`, `VCPU`. |
| `targetStoppedSize` | integer (int32) | The target number of stopped instances for this managed instance group. This number changes when you: - Stop instance using the stopInstances method or start instances using the startInstances method. - Manually change the targetStoppedSize using the update method. |
| `targetSuspendedSize` | integer (int32) | The target number of suspended instances for this managed instance group. This number changes when you: - Suspend instance using the suspendInstances method or resume instances using the resumeInstances method. - Manually change the targetSuspendedSize using the update method. |
| `updatePolicy` | InstanceGroupManagerUpdatePolicy (definition for this version: [`InstanceGroupManagerUpdatePolicy` (beta, alpha)](./compute-6.md#instancegroupmanagerupdatepolicy-beta)) | The update policy for this managed instance group. |
| `versions` | `array<InstanceGroupManagerVersion>` (definition for this version: [`InstanceGroupManagerVersion` (alpha)](./compute-6.md#instancegroupmanagerversion-alpha)) | Specifies the instance templates used by this managed instance group to create instances. Each version is defined by an instanceTemplate and aname. Every version can appear at most once per instance group. This field overrides the top-level instanceTemplate field. Read more about therelationships between these fields. Exactly one version must leave thetargetSize field unset. That version will be applied to all remaining instances. For more information, read aboutcanary updates. |
| `zone` | string | Output only. The URL of azone where the managed instance group is located (for zonal resources). |

### `InstanceGroupManager` (beta) fields

| Field | Type | Description |
|---|---|---|
| `allInstancesConfig` | InstanceGroupManagerAllInstancesConfig | Specifies configuration that overrides the instance template configuration for the group. |
| `autoHealingPolicies` | `array<InstanceGroupManagerAutoHealingPolicy>` (definition for this version: [`InstanceGroupManagerAutoHealingPolicy` (v1, preview, beta)](#instancegroupmanagerautohealingpolicy)) | The autohealing policy for this managed instance group. You can specify only one value. |
| `baseInstanceName` | string | The base instance name is a prefix that you want to attach to the names of all VMs in a MIG. The maximum character length is 58 and the name must comply with RFC1035 format. When a VM is created in the group, the MIG appends a hyphen and a random four-character string to the base instance name. If you want the MIG to assign sequential numbers instead of a random string, then end the base instance name with a hyphen followed by one or more hash symbols. The hash symbols indicate the number of digits. For example, a base instance name of "vm-###" results in "vm-001" as a VM name. @pattern \[a-z\]((\[-a-z0-9\]{0,57})\|(\[-a-z0-9\]{0,51}-#{1,10}(\\\\\[\[0-9\]{1,10}\\\\\])?)) |
| `creationTimestamp` | string | Output only. The creation timestamp for this managed instance group inRFC3339 text format. |
| `currentActions` | InstanceGroupManagerActionsSummary (definition for this version: [`InstanceGroupManagerActionsSummary` (beta)](#instancegroupmanageractionssummary-beta)) | Output only. The list of instance actions and the number of instances in this managed instance group that are scheduled for each of those actions. |
| `description` | string | An optional description of this resource. |
| `distributionPolicy` | DistributionPolicy | Policy specifying the intended distribution of managed instances across zones in a regional managed instance group. |
| `failoverAction` | string enum | The action to perform in case of zone failure. Only one value is supported,NO_FAILOVER. The default is NO_FAILOVER. Values: `NO_FAILOVER`, `UNKNOWN`. |
| `fingerprint` | string (byte) | Fingerprint of this resource. This field may be used in optimistic locking. It will be ignored when inserting an InstanceGroupManager. An up-to-date fingerprint must be provided in order to update the InstanceGroupManager, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an InstanceGroupManager. |
| `id` | string (uint64) | Output only. A unique identifier for this resource type. The server generates this identifier. |
| `instanceFlexibilityPolicy` | InstanceGroupManagerInstanceFlexibilityPolicy (definition for this version: [`InstanceGroupManagerInstanceFlexibilityPolicy` (beta)](#instancegroupmanagerinstanceflexibilitypolicy-beta)) | Instance flexibility allowing MIG to create VMs from multiple types of machines. Instance flexibility configuration on MIG overrides instance template configuration. |
| `instanceGroup` | string | Output only. The URL of the Instance Group resource. |
| `instanceLifecyclePolicy` | InstanceGroupManagerInstanceLifecyclePolicy (definition for this version: [`InstanceGroupManagerInstanceLifecyclePolicy` (beta)](#instancegroupmanagerinstancelifecyclepolicy-beta)) | The repair policy for this managed instance group. |
| `instanceTemplate` | string | The URL of the instance template that is specified for this managed instance group. The group uses this template to create all new instances in the managed instance group. The templates for existing instances in the group do not change unless you run recreateInstances, runapplyUpdatesToInstances, or set the group'supdatePolicy.type to PROACTIVE. |
| `kind` | string | Output only. The resource type, which is alwayscompute#instanceGroupManager for managed instance groups. |
| `listManagedInstancesResults` | string enum | Pagination behavior of the listManagedInstances API method for this managed instance group. Values: `PAGELESS`, `PAGINATED`. |
| `multiMig` | string | URL to the multi-MIG that this Managed Instance Group belongs to. |
| `name` | string | The name of the managed instance group. The name must be 1-63 characters long, and comply withRFC1035. |
| `namedPorts` | `array<NamedPort>` | \[Output Only\] Named ports configured on the Instance Groups complementary to this Instance Group Manager. |
| `params` | InstanceGroupManagerParams | Input only. Additional params passed with the request, but not persisted as part of resource payload. |
| `region` | string | Output only. \[Output Only\] The URL of theregion where the managed instance group resides (for regional resources). |
| `resourcePolicies` | InstanceGroupManagerResourcePolicies | Resource policies for this managed instance group. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `selfLink` | string | Output only. The URL for this managed instance group. The server defines this URL. |
| `serviceAccount` | string | The service account to be used as credentials for all operations performed by the managed instance group on instances. The service accounts needs all permissions required to create and delete instances. By default, the service account {projectNumber}@cloudservices.gserviceaccount.com is used. |
| `standbyPolicy` | InstanceGroupManagerStandbyPolicy | Standby policy for stopped and suspended instances. |
| `statefulPolicy` | StatefulPolicy | Stateful configuration for this Instanced Group Manager |
| `status` | InstanceGroupManagerStatus | Output only. The status of this managed instance group. |
| `targetPools` | `array<string>` | The URLs for all TargetPool resources to which instances in theinstanceGroup field are added. The target pools automatically apply to all of the instances in the managed instance group. |
| `targetSize` | integer (int32) | The target number of running instances for this managed instance group. You can reduce this number by using the instanceGroupManager deleteInstances or abandonInstances methods. Resizing the group also changes this number. |
| `targetSizePolicy` | InstanceGroupManagerTargetSizePolicy | The policy that specifies how the MIG creates its VMs to achieve the target size. |
| `targetStoppedSize` | integer (int32) | The target number of stopped instances for this managed instance group. This number changes when you: - Stop instance using the stopInstances method or start instances using the startInstances method. - Manually change the targetStoppedSize using the update method. |
| `targetSuspendedSize` | integer (int32) | The target number of suspended instances for this managed instance group. This number changes when you: - Suspend instance using the suspendInstances method or resume instances using the resumeInstances method. - Manually change the targetSuspendedSize using the update method. |
| `updatePolicy` | InstanceGroupManagerUpdatePolicy (definition for this version: [`InstanceGroupManagerUpdatePolicy` (beta, alpha)](./compute-6.md#instancegroupmanagerupdatepolicy-beta)) | The update policy for this managed instance group. |
| `versions` | `array<InstanceGroupManagerVersion>` (definition for this version: [`InstanceGroupManagerVersion` (v1, preview, beta)](./compute-6.md#instancegroupmanagerversion)) | Specifies the instance templates used by this managed instance group to create instances. Each version is defined by an instanceTemplate and aname. Every version can appear at most once per instance group. This field overrides the top-level instanceTemplate field. Read more about therelationships between these fields. Exactly one version must leave thetargetSize field unset. That version will be applied to all remaining instances. For more information, read aboutcanary updates. |
| `zone` | string | Output only. The URL of azone where the managed instance group is located (for zonal resources). |

### `InstanceGroupManagerActionsSummary` fields

| Field | Type | Description |
|---|---|---|
| `abandoning` | integer (int32) | Output only. The total number of instances in the managed instance group that are scheduled to be abandoned. Abandoning an instance removes it from the managed instance group without deleting it. |
| `creating` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be created or are currently being created. If the group fails to create any of these instances, it tries again until it creates the instance successfully. If you have disabled creation retries, this field will not be populated; instead, the creatingWithoutRetries field will be populated. |
| `creatingWithoutRetries` | integer (int32) | Output only. The number of instances that the managed instance group will attempt to create. The group attempts to create each instance only once. If the group fails to create any of these instances, it decreases the group's targetSize value accordingly. |
| `deleting` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be deleted or are currently being deleted. |
| `none` | integer (int32) | Output only. The number of instances in the managed instance group that are running and have no scheduled actions. |
| `recreating` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be recreated or are currently being being recreated. Recreating an instance deletes the existing root persistent disk and creates a new disk from the image that is defined in the instance template. |
| `refreshing` | integer (int32) | Output only. The number of instances in the managed instance group that are being reconfigured with properties that do not require a restart or a recreate action. For example, setting or removing target pools for the instance. |
| `restarting` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be restarted or are currently being restarted. |
| `resuming` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be resumed or are currently being resumed. |
| `starting` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be started or are currently being started. |
| `stopping` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be stopped or are currently being stopped. |
| `suspending` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be suspended or are currently being suspended. |
| `verifying` | integer (int32) | Output only. The number of instances in the managed instance group that are being verified. See the managedInstances\[\].currentAction property in the listManagedInstances method documentation. |

### `InstanceGroupManagerActionsSummary` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `abandoning` | integer (int32) | Output only. The total number of instances in the managed instance group that are scheduled to be abandoned. Abandoning an instance removes it from the managed instance group without deleting it. |
| `adopting` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be adopted or are currently being adopted. |
| `creating` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be created or are currently being created. If the group fails to create any of these instances, it tries again until it creates the instance successfully. If you have disabled creation retries, this field will not be populated; instead, the creatingWithoutRetries field will be populated. |
| `creatingAtomically` | integer (int32) | Output only. The number of instances that the managed instance group will attempt to create atomically, in a batch mode. If the desired count of instances can not be created, entire batch will be deleted and the group will decrease its targetSize value accordingly. |
| `creatingWithoutRetries` | integer (int32) | Output only. The number of instances that the managed instance group will attempt to create. The group attempts to create each instance only once. If the group fails to create any of these instances, it decreases the group's targetSize value accordingly. |
| `deleting` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be deleted or are currently being deleted. |
| `none` | integer (int32) | Output only. The number of instances in the managed instance group that are running and have no scheduled actions. |
| `queuing` | integer (int32) | Output only. The number of instances that the managed instance group is currently queuing. |
| `recreating` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be recreated or are currently being being recreated. Recreating an instance deletes the existing root persistent disk and creates a new disk from the image that is defined in the instance template. |
| `refreshing` | integer (int32) | Output only. The number of instances in the managed instance group that are being reconfigured with properties that do not require a restart or a recreate action. For example, setting or removing target pools for the instance. |
| `restarting` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be restarted or are currently being restarted. |
| `restartingInPlace` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be restarted or are currently being restarted. |
| `resuming` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be resumed or are currently being resumed. |
| `starting` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be started or are currently being started. |
| `stopping` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be stopped or are currently being stopped. |
| `suspending` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be suspended or are currently being suspended. |
| `verifying` | integer (int32) | Output only. The number of instances in the managed instance group that are being verified. See the managedInstances\[\].currentAction property in the listManagedInstances method documentation. |

### `InstanceGroupManagerActionsSummary` (beta) fields

| Field | Type | Description |
|---|---|---|
| `abandoning` | integer (int32) | Output only. The total number of instances in the managed instance group that are scheduled to be abandoned. Abandoning an instance removes it from the managed instance group without deleting it. |
| `adopting` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be adopted or are currently being adopted. |
| `creating` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be created or are currently being created. If the group fails to create any of these instances, it tries again until it creates the instance successfully. If you have disabled creation retries, this field will not be populated; instead, the creatingWithoutRetries field will be populated. |
| `creatingWithoutRetries` | integer (int32) | Output only. The number of instances that the managed instance group will attempt to create. The group attempts to create each instance only once. If the group fails to create any of these instances, it decreases the group's targetSize value accordingly. |
| `deleting` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be deleted or are currently being deleted. |
| `none` | integer (int32) | Output only. The number of instances in the managed instance group that are running and have no scheduled actions. |
| `recreating` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be recreated or are currently being being recreated. Recreating an instance deletes the existing root persistent disk and creates a new disk from the image that is defined in the instance template. |
| `refreshing` | integer (int32) | Output only. The number of instances in the managed instance group that are being reconfigured with properties that do not require a restart or a recreate action. For example, setting or removing target pools for the instance. |
| `restarting` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be restarted or are currently being restarted. |
| `restartingInPlace` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be restarted or are currently being restarted. |
| `resuming` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be resumed or are currently being resumed. |
| `starting` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be started or are currently being started. |
| `stopping` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be stopped or are currently being stopped. |
| `suspending` | integer (int32) | Output only. The number of instances in the managed instance group that are scheduled to be suspended or are currently being suspended. |
| `verifying` | integer (int32) | Output only. The number of instances in the managed instance group that are being verified. See the managedInstances\[\].currentAction property in the listManagedInstances method documentation. |

### `InstanceGroupManagerAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Output only. Unique identifier for the resource; defined by the server. |
| `items` | `map<string, InstanceGroupManagersScopedList>` | A list of InstanceGroupManagersScopedList resources. |
| `kind` | string | Output only. The resource type, which is alwayscompute#instanceGroupManagerAggregatedList for an aggregated list of managed instance groups. |
| `nextPageToken` | string | Output only. This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. Unreachable resources. |
| `warning` | object | Output only. Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstanceGroupManagerAllInstancesConfig` fields

| Field | Type | Description |
|---|---|---|
| `properties` | InstancePropertiesPatch | Properties to set on all instances in the group. You can add or modify properties using theinstanceGroupManagers.patch orregionInstanceGroupManagers.patch. After settingallInstancesConfig on the group, you must update the group's instances to apply the configuration. To apply the configuration, set the group's updatePolicy.type field to use proactive updates or use the applyUpdatesToInstances method. |

### `InstanceGroupManagerAutoHealingPolicy` fields

| Field | Type | Description |
|---|---|---|
| `healthCheck` | string | The URL for the health check that signals autohealing. |
| `initialDelaySec` | integer (int32) | The initial delay is the number of seconds that a new VM takes to initialize and run its startup script. During a VM's initial delay period, the MIG ignores unsuccessful health checks because the VM might be in the startup process. This prevents the MIG from prematurely recreating a VM. If the health check receives a healthy response during the initial delay, it indicates that the startup process is complete and the VM is ready. The value of initial delay must be between 0 and 3600 seconds. The default value is 0. |

### `InstanceGroupManagerAutoHealingPolicy` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `autoHealingTriggers` | InstanceGroupManagerAutoHealingPolicyAutoHealingTriggers | Restricts what triggers autohealing. |
| `healthCheck` | string | The URL for the health check that signals autohealing. |
| `initialDelaySec` | integer (int32) | The initial delay is the number of seconds that a new VM takes to initialize and run its startup script. During a VM's initial delay period, the MIG ignores unsuccessful health checks because the VM might be in the startup process. This prevents the MIG from prematurely recreating a VM. If the health check receives a healthy response during the initial delay, it indicates that the startup process is complete and the VM is ready. The value of initial delay must be between 0 and 3600 seconds. The default value is 0. |
| `maxUnavailable` | FixedOrPercent | Maximum number of instances that can be unavailable when autohealing. When 'percent' is used, the value is rounded if necessary. The instance is considered available if all of the following conditions are satisfied: 1. Instance's status is RUNNING. 2. Instance's currentAction is NONE (in particular its liveness health check result was observed to be HEALTHY at least once as it passed VERIFYING). 3. There is no outgoing action on an instance triggered by IGM. By default, number of concurrently autohealed instances is smaller than the managed instance group target size. However, if a zonal managed instance group has only one instance, or a regional managed instance group has only one instance per zone, autohealing will recreate these instances when they become unhealthy. |

### `InstanceGroupManagerAutoHealingPolicyAutoHealingTriggers` fields

| Field | Type | Description |
|---|---|---|
| `onHealthCheck` | string enum | If you have configured an application-based health check for the group, this field controls whether to trigger VM autohealing based on a failed health check. Valid values are: - ON (default): The group recreates running VMs that fail the application-based health check. - OFF: When set to OFF, you can still observe instance health state, but the group does not recreate VMs that fail the application-based health check. This is useful for troubleshooting and setting up your health check configuration. Values: `OFF`, `ON`. |

### `InstanceGroupManagerInstanceFlexibilityPolicy` fields

| Field | Type | Description |
|---|---|---|
| `instanceSelections` | `map<string, InstanceGroupManagerInstanceFlexibilityPolicyInstanceSelection>` | Named instance selections configuring properties that the group will use when creating new VMs. |

### `InstanceGroupManagerInstanceFlexibilityPolicy` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `constraints` | InstanceGroupManagerInstanceFlexibilityPolicyConstraints | Constraints applied to instance flexibility spreading and selection. |
| `instanceSelectionLists` | `map<string, InstanceGroupManagerInstanceFlexibilityPolicyInstanceSelection>` | Named instance selections configuring properties that the group will use when creating new VMs. |
| `instanceSelections` | `map<string, InstanceGroupManagerInstanceFlexibilityPolicyInstanceSelection>` | Named instance selections configuring properties that the group will use when creating new VMs. |
| `provisioningModelMix` | InstanceGroupManagerInstanceFlexibilityPolicyProvisioningModelMix | Provisioning model configuration used by this managed instance group to create instances. |

### `InstanceGroupManagerInstanceFlexibilityPolicy` (beta) fields

| Field | Type | Description |
|---|---|---|
| `constraints` | InstanceGroupManagerInstanceFlexibilityPolicyConstraints | Constraints applied to instance flexibility spreading and selection. |
| `instanceSelections` | `map<string, InstanceGroupManagerInstanceFlexibilityPolicyInstanceSelection>` | Named instance selections configuring properties that the group will use when creating new VMs. |
| `provisioningModelMix` | InstanceGroupManagerInstanceFlexibilityPolicyProvisioningModelMix | Provisioning model configuration used by this managed instance group to create instances. |

### `InstanceGroupManagerInstanceFlexibilityPolicyConstraints` fields

| Field | Type | Description |
|---|---|---|
| `singleMachineType` | boolean | When set to true, all instances in the group will be provisioned with the exact same machine type, ensuring cluster homogeneity across zones. Defaults to false. |

### `InstanceGroupManagerInstanceFlexibilityPolicyInstanceSelection` fields

| Field | Type | Description |
|---|---|---|
| `disks` | `array<AttachedDisk>` (definitions by version: [`AttachedDisk` (v1, preview)](./compute-1.md#attacheddisk), [`AttachedDisk` (beta)](./compute-1.md#attacheddisk-beta), [`AttachedDisk` (alpha)](./compute-1.md#attacheddisk-alpha)) | List of disks to be attached to the instances created from this selection. |
| `machineTypes` | `array<string>` | Full machine-type names, e.g. "n1-standard-16". |
| `minCpuPlatform` | string | Name of the minimum CPU platform to be used by this instance selection. e.g. 'Intel Ice Lake'. |
| `rank` | integer (int32) | Preference of this instance selection. Lower number means higher preference. MIG will first try to create a VM based on the machine-type with lowest rank and fallback to next rank based on availability. Machine types and instance selections with the same rank have the same preference. |

### `InstanceGroupManagerInstanceFlexibilityPolicyProvisioningModelMix` fields

| Field | Type | Description |
|---|---|---|
| `standardCapacityBase` | integer (int32) | The base capacity that will always use Standard VMs to avoid risk of more preemption than the minimum capacity user needs. MIG will create only Standard VMs until it reaches standard_capacity_base and only then will start using standard_capacity_percent_above_base to mix Spot with Standard VMs. |
| `standardCapacityPercentAboveBase` | integer (int32) | The percentage of target capacity that should use Standard VM. The remaining percentage will use Spot VMs. The percentage applies only to the capacity above standard_capacity_base. |

### `InstanceGroupManagerInstanceLifecyclePolicy` fields

| Field | Type | Description |
|---|---|---|
| `defaultActionOnFailure` | string enum | The action that a MIG performs on a failed VM. If the value of the onFailedHealthCheck field is `DEFAULT_ACTION`, then the same action also applies to the VMs on which your application fails a health check. Valid values are - REPAIR (default): MIG automatically repairs a failed VM by recreating it. For more information, see About repairing VMs in a MIG. - DO_NOTHING: MIG does not repair a failed VM. Values: `DO_NOTHING`, `REPAIR`. |
| `forceUpdateOnRepair` | string enum | A bit indicating whether to forcefully apply the group's latest configuration when repairing a VM. Valid options are: - NO (default): If configuration updates are available, they are not forcefully applied during repair. Instead, configuration updates are applied according to the group's update policy. - YES: If configuration updates are available, they are applied during repair. Values: `NO`, `YES`. |
| `onFailedHealthCheck` | string enum | The action that a MIG performs on an unhealthy VM. A VM is marked as unhealthy when the application running on that VM fails a health check. Valid values are: - DEFAULT_ACTION (default): MIG uses the same action configured for instanceLifecyclePolicy.defaultActionOnFailure field. - REPAIR: MIG automatically repairs an unhealthy VM by recreating it. - DO_NOTHING: MIG doesn't repair an unhealthy VM. For more information, see About repairing VMs in a MIG. Values: `DEFAULT_ACTION`, `DO_NOTHING`, `REPAIR`. |
| `onRepair` | InstanceGroupManagerInstanceLifecyclePolicyOnRepair | Configuration for VM repairs in the MIG. |

### `InstanceGroupManagerInstanceLifecyclePolicy` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `defaultActionOnFailure` | string enum | The action that a MIG performs on a failed VM. If the value of the onFailedHealthCheck field is `DEFAULT_ACTION`, then the same action also applies to the VMs on which your application fails a health check. Valid values are - REPAIR (default): MIG automatically repairs a failed VM by recreating it. For more information, see About repairing VMs in a MIG. - DO_NOTHING: MIG does not repair a failed VM. Values: `DELETE`, `DO_NOTHING`, `REPAIR`. |
| `forceUpdateOnRepair` | string enum | A bit indicating whether to forcefully apply the group's latest configuration when repairing a VM. Valid options are: - NO (default): If configuration updates are available, they are not forcefully applied during repair. Instead, configuration updates are applied according to the group's update policy. - YES: If configuration updates are available, they are applied during repair. Values: `NO`, `YES`. |
| `metadataBasedReadinessSignal` | InstanceGroupManagerInstanceLifecyclePolicyMetadataBasedReadinessSignal | The configuration for metadata based readiness signal sent by the instance during initialization when stopping / suspending an instance. The Instance Group Manager will wait for a signal that indicates successful initialization before stopping / suspending an instance. If a successful readiness signal is not sent before timeout, the corresponding instance will not be stopped / suspended. Instead, an error will be visible in the lastAttempt.errors field of the managed instance in the listmanagedinstances method. If metadataBasedReadinessSignal.timeoutSec is unset, the Instance Group Manager will directly proceed to suspend / stop instances, skipping initialization on them. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `onFailedHealthCheck` | string enum | The action that a MIG performs on an unhealthy VM. A VM is marked as unhealthy when the application running on that VM fails a health check. Valid values are: - DEFAULT_ACTION (default): MIG uses the same action configured for instanceLifecyclePolicy.defaultActionOnFailure field. - REPAIR: MIG automatically repairs an unhealthy VM by recreating it. - DO_NOTHING: MIG doesn't repair an unhealthy VM. For more information, see About repairing VMs in a MIG. Values: `DEFAULT_ACTION`, `DO_NOTHING`, `REPAIR`. |
| `onRepair` | InstanceGroupManagerInstanceLifecyclePolicyOnRepair | Configuration for VM repairs in the MIG. |

### `InstanceGroupManagerInstanceLifecyclePolicy` (beta) fields

| Field | Type | Description |
|---|---|---|
| `defaultActionOnFailure` | string enum | The action that a MIG performs on a failed VM. If the value of the onFailedHealthCheck field is `DEFAULT_ACTION`, then the same action also applies to the VMs on which your application fails a health check. Valid values are - REPAIR (default): MIG automatically repairs a failed VM by recreating it. For more information, see About repairing VMs in a MIG. - DO_NOTHING: MIG does not repair a failed VM. Values: `DELETE`, `DO_NOTHING`, `REPAIR`. |
| `forceUpdateOnRepair` | string enum | A bit indicating whether to forcefully apply the group's latest configuration when repairing a VM. Valid options are: - NO (default): If configuration updates are available, they are not forcefully applied during repair. Instead, configuration updates are applied according to the group's update policy. - YES: If configuration updates are available, they are applied during repair. Values: `NO`, `YES`. |
| `onFailedHealthCheck` | string enum | The action that a MIG performs on an unhealthy VM. A VM is marked as unhealthy when the application running on that VM fails a health check. Valid values are: - DEFAULT_ACTION (default): MIG uses the same action configured for instanceLifecyclePolicy.defaultActionOnFailure field. - REPAIR: MIG automatically repairs an unhealthy VM by recreating it. - DO_NOTHING: MIG doesn't repair an unhealthy VM. For more information, see About repairing VMs in a MIG. Values: `DEFAULT_ACTION`, `DO_NOTHING`, `REPAIR`. |
| `onRepair` | InstanceGroupManagerInstanceLifecyclePolicyOnRepair | Configuration for VM repairs in the MIG. |

### `InstanceGroupManagerInstanceLifecyclePolicyMetadataBasedReadinessSignal` fields

| Field | Type | Description |
|---|---|---|
| `timeoutSec` | integer (int32) | The number of seconds to wait for a readiness signal during initialization before timing out. |

### `InstanceGroupManagerInstanceLifecyclePolicyOnRepair` fields

| Field | Type | Description |
|---|---|---|
| `allowChangingZone` | string enum | Specifies whether the MIG can change a VM's zone during a repair. Valid values are: - NO (default): MIG cannot change a VM's zone during a repair. - YES: MIG can select a different zone for the VM during a repair. Values: `NO`, `YES`. |

### `InstanceGroupManagerList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Output only. Unique identifier for the resource; defined by the server. |
| `items` | `array<InstanceGroupManager>` (definitions by version: [`InstanceGroupManager` (v1, preview)](./compute-5.md#instancegroupmanager), [`InstanceGroupManager` (beta)](./compute-5.md#instancegroupmanager-beta), [`InstanceGroupManager` (alpha)](./compute-5.md#instancegroupmanager-alpha)) | A list of InstanceGroupManager resources. |
| `kind` | string | Output only. The resource type, which is always compute#instanceGroupManagerList for a list of managed instance groups. |
| `nextPageToken` | string | Output only. This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. Server-defined URL for this resource. |
| `warning` | object | Output only. Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InstanceGroupManagerParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to bind to the managed instance group. The tags are key-value pairs. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/456` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. For more information, seeManage tags for resources. |

### `InstanceGroupManagerResizeRequest` fields

| Field | Type | Description |
|---|---|---|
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
| `state` | string enum | Output only. Current state of the request. Values: `ACCEPTED`, `CANCELLED`, `CREATING`, `FAILED`, `STATE_UNSPECIFIED`, `SUCCEEDED`. |
| `status` | InstanceGroupManagerResizeRequestStatus (definition for this version: [`InstanceGroupManagerResizeRequestStatus` (v1, preview, beta)](./compute-6.md#instancegroupmanagerresizerequeststatus)) | Output only. Status of the request. |
| `zone` | string | Output only. The URL of a zone where the resize request is located. Populated only for zonal resize requests. |

### `InstanceGroupManagerResizeRequest` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | This field is deprecated, please use resize_by instead. The count of instances to create as part of this resize request. REST JSON field name of the replacement (a separate field with its own type; see its row): `resizeBy` (`resize_by` in the description). |
| `creationTimestamp` | string | Output only. The creation timestamp for this resize request inRFC3339 text format. |
| `description` | string | An optional description of this resource. |
| `id` | string (uint64) | Output only. A unique identifier for this resource type. The server generates this identifier. |
| `instances` | `array<PerInstanceConfig>` | The names of instances to be created by this resize request. The number of names specified determines the number of instances to create. The group's target size will be increased by this number. This field cannot be used together with 'resize_by'. |
| `kind` | string | Output only. The resource type, which is alwayscompute#instanceGroupManagerResizeRequest for resize requests. |
| `name` | string | The name of this resize request. The name must be 1-63 characters long, and comply withRFC1035. |
| `queuingPolicy` | QueuingPolicy | This field is deprecated, ResizeRequests would not be provisioned immediately and would stay in the queue until explicitly cancelled. When set, defines queing parameters for the requested deferred capacity. When unset, the request starts provisioning immediately, or fails if immediate provisioning is not possible. |
| `region` | string | Output only. The URL of a region where the resize request is located. Populated only for regional resize requests. |
| `requestedRunDuration` | Duration | Requested run duration for instances that will be created by this request. At the end of the run duration instance will be deleted. |
| `resizeBy` | integer (int32) | The number of instances to be created by this resize request. The group's target size will be increased by this number. This field cannot be used together with 'instances'. |
| `selfLink` | string | Output only. The URL for this resize request. The server defines this URL. |
| `selfLinkWithId` | string | Output only. Server-defined URL for this resource with the resource id. |
| `state` | string enum | Output only. Current state of the request. Values: `ACCEPTED`, `CANCELLED`, `CREATING`, `DELETING` (deprecated, see Notes), `FAILED`, `PROVISIONING` (deprecated, see Notes), `STATE_UNSPECIFIED`, `SUCCEEDED`. |
| `status` | InstanceGroupManagerResizeRequestStatus (definition for this version: [`InstanceGroupManagerResizeRequestStatus` (alpha)](./compute-6.md#instancegroupmanagerresizerequeststatus-alpha)) | Output only. Status of the request. |
| `zone` | string | Output only. The URL of a zone where the resize request is located. Populated only for zonal resize requests. |

## Notes

- Generated from the Discovery document(s) v1, preview, beta, alpha of `compute` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/compute.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.v1.json, preview (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.preview.json, beta (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.beta.json, alpha (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Fields of an inline object (a field whose Discovery definition has its own `properties`) are listed as `parent.child` rows below the parent row; `[]` marks the elements of an array, for example `access[].role`.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `HttpRouteRuleMatch.pathTemplateMatch`, `HttpsHealthCheck.requestPath`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `Image.rawDisk.sha1Checksum` (v1, preview) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `Image.rawDisk.sha1Checksum` (alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `Image.rawDisk.sha1Checksum` (beta) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `Instance.identity` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `Instance.identityCertificate` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `Instance.upcomingMaintenance` (alpha) (its Discovery description). Replacement or status stated in the description: "\[Output Only\] DEPRECATED: Please useresource_status.upcoming_maintenance instead."
- Deprecated: `InstanceGroupManagerInstanceLifecyclePolicy.metadataBasedReadinessSignal` (alpha) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Instead, an error will be visible in the lastAttempt.errors field of the managed instance in the listmanagedinstances method."
- Deprecated: `InstanceGroupManagerResizeRequest.count` (alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "This field is deprecated, please use resize_by instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `resizeBy` (`resize_by` in the description).
- Deprecated: `InstanceGroupManagerResizeRequest.queuingPolicy` (alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Source: https://compute.googleapis.com/$discovery/rest?version=v1, https://compute.googleapis.com/$discovery/rest?version=preview, https://compute.googleapis.com/$discovery/rest?version=beta, https://compute.googleapis.com/$discovery/rest?version=alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
