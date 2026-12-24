---
source:
  - https://compute.googleapis.com/$discovery/rest?version=v1
  - https://compute.googleapis.com/$discovery/rest?version=preview
  - https://compute.googleapis.com/$discovery/rest?version=beta
  - https://compute.googleapis.com/$discovery/rest?version=alpha
---

# Compute Engine API message schemas (compute) (part 10/15)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/compute/`.

### `Project` (preview)

- Represents a Project resource. A project is used to organize resources in a Google Cloud Platform environment. For more information, read about the Resource Hierarchy.
- Version: preview

### `ProjectView`

- Represents a ProjectView resource. A ProjectView resource contains read-only project data which is available globally.
- Version: v1 (same fields in preview, beta, alpha)

### `ProjectsDisableXpnResourceRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `ProjectsEnableXpnResourceRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `ProjectsGetXpnResources`

- Version: v1 (same fields in preview, beta, alpha)

### `ProjectsListXpnHostsRequest`

- Version: v1 (same fields in preview, beta)

### `ProjectsListXpnHostsRequest` (alpha)

- Version: alpha

### `ProjectsSetCloudArmorTierRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `ProjectsSetDefaultNetworkTierRequest`

- Version: v1 (same fields in preview, beta)

### `ProjectsSetDefaultNetworkTierRequest` (alpha)

- Version: alpha

### `ProjectsSetDefaultServiceAccountRequest`

- Version: alpha

### `ProjectsSetManagedProtectionTierRequest`

- Version: beta (same fields in alpha)

### `PublicAdvertisedPrefix`

- A public advertised prefix represents an aggregated IP prefix or netblock which customers bring to cloud. The IP prefix is a single unit of route advertisement and is announced globally to the internet.
- Version: v1 (same fields in preview)

### `PublicAdvertisedPrefix` (alpha)

- A public advertised prefix represents an aggregated IP prefix or netblock which customers bring to cloud. The IP prefix is a single unit of route advertisement and is announced globally to the internet.
- Version: alpha

### `PublicAdvertisedPrefix` (beta)

- A public advertised prefix represents an aggregated IP prefix or netblock which customers bring to cloud. The IP prefix is a single unit of route advertisement and is announced globally to the internet.
- Version: beta

### `PublicAdvertisedPrefixList`

- Version: v1 (same fields in preview, beta, alpha)

### `PublicAdvertisedPrefixPublicDelegatedPrefix`

- Represents a CIDR range which can be used to assign addresses.
- Version: v1 (same fields in preview, beta, alpha)

### `PublicDelegatedPrefix`

- A PublicDelegatedPrefix resource represents an IP block within a PublicAdvertisedPrefix that is configured within a single cloud scope (global or region). IPs in the block can be allocated to resources within that scope. Public delegated prefixes may be further broken up into smaller IP blocks in the same scope as the parent block.
- Version: v1

### `PublicDelegatedPrefix` (alpha)

- A PublicDelegatedPrefix resource represents an IP block within a PublicAdvertisedPrefix that is configured within a single cloud scope (global or region). IPs in the block can be allocated to resources within that scope. Public delegated prefixes may be further broken up into smaller IP blocks in the same scope as the parent block.
- Version: alpha

### `PublicDelegatedPrefix` (beta)

- A PublicDelegatedPrefix resource represents an IP block within a PublicAdvertisedPrefix that is configured within a single cloud scope (global or region). IPs in the block can be allocated to resources within that scope. Public delegated prefixes may be further broken up into smaller IP blocks in the same scope as the parent block.
- Version: beta

### `PublicDelegatedPrefix` (preview)

- A PublicDelegatedPrefix resource represents an IP block within a PublicAdvertisedPrefix that is configured within a single cloud scope (global or region). IPs in the block can be allocated to resources within that scope. Public delegated prefixes may be further broken up into smaller IP blocks in the same scope as the parent block.
- Version: preview

### `PublicDelegatedPrefixAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `PublicDelegatedPrefixList`

- Version: v1 (same fields in preview, beta, alpha)

### `PublicDelegatedPrefixPublicDelegatedSubPrefix`

- Represents a sub PublicDelegatedPrefix.
- Version: v1 (same fields in beta, alpha)

### `PublicDelegatedPrefixPublicDelegatedSubPrefix` (preview)

- Represents a sub PublicDelegatedPrefix.
- Version: preview

### `PublicDelegatedPrefixesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `QueryFormabilityRequest`

- Query formability of a given set of reservation subblocks.
- Version: preview

### `QueryFormabilityResponse`

- Response message for AcceleratorInterconnects.QueryFormability.
- Version: preview

### `QueuedResource`

- QueuedResource represents a request for future capacity. The capacity is delivered in the form of other GCE resources, either Instances or Reservations.
- Version: alpha

### `QueuedResourceList`

- Version: alpha

### `QueuedResourceStatus`

- \[Output only\] Result of queuing and provisioning based on deferred capacity.
- Version: alpha

### `QueuedResourceStatusFailedData`

- Additional status detail for the FAILED state.
- Version: alpha

### `QueuedResourcesAggregatedList`

- Version: alpha

### `QueuedResourcesScopedList`

- Version: alpha

### `QueuingPolicy`

- Queuing parameters for the requested deferred capacity.
- Version: alpha

### `Quota`

- A quotas entry.
- Version: v1

### `Quota` (alpha)

- A quotas entry.
- Version: alpha

### `Quota` (beta)

- A quotas entry.
- Version: beta

### `QuotaExceededInfo`

- Additional details for quota exceeded error for resource quota.
- Version: v1 (same fields in preview, beta, alpha)

### `RbacPolicy`

- Version: alpha

### `RecoverableSnapshot`

- Represents a RecoverableSnapshot resource. A RecoverableSnapshot represents a snapshot in recycle bin.
- Version: beta (same fields in alpha)

### `RecoverableSnapshotAggregatedList`

- Version: alpha

### `RecoverableSnapshotList`

- Version: beta (same fields in alpha)

### `RecoverableSnapshotOriginalSnapshot`

- Version: beta (same fields in alpha)

### `RecoverableSnapshotsScopedList`

- Version: alpha

### `Reference`

- Represents a reference to a resource.
- Version: v1 (same fields in preview, beta, alpha)

### `RegexRewrite`

- The spec for modifying the path using a regular expression.
- Version: v1 (same fields in preview, beta, alpha)

### `Region`

- Represents a Region resource. A region is a geographical area where a resource is located. For more information, readRegions and Zones.
- Version: v1 (same fields in beta)

### `Region` (alpha)

- Represents a Region resource. A region is a geographical area where a resource is located. For more information, readRegions and Zones.
- Version: alpha

### `Region` (preview)

- Represents a Region resource. A region is a geographical area where a resource is located. For more information, readRegions and Zones.
- Version: preview

### `RegionAddressesMoveRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionAddressesUpdatePublicPtrRequest`

- Version: alpha

### `RegionAutoscalerList`

- Contains a list of autoscalers.
- Version: v1 (same fields in preview, beta, alpha)

### `RegionCommitmentsUpdateReservationsRequest`

- Version: beta (same fields in alpha)

### `RegionDiskTypeList`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionDiskUpdateKmsKeyRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionDisksAddResourcePoliciesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionDisksRemoveResourcePoliciesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionDisksResizeRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionDisksStartAsyncReplicationRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupList`

- Contains a list of InstanceGroup resources.
- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagerDeleteInstanceConfigReq`

- RegionInstanceGroupManagers.deletePerInstanceConfigs
- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagerList`

- Contains a list of managed instance groups.
- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagerPatchInstanceConfigReq`

- RegionInstanceGroupManagers.patchPerInstanceConfigs
- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagerResizeRequestsListResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagerUpdateInstanceConfigReq`

- RegionInstanceGroupManagers.updatePerInstanceConfigs
- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagersAbandonInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagersAdoptInstancesRequest`

- Version: beta (same fields in alpha)

### `RegionInstanceGroupManagersApplyUpdatesRequest`

- RegionInstanceGroupManagers.applyUpdatesToInstances
- Version: v1

### `RegionInstanceGroupManagersApplyUpdatesRequest` (alpha)

- RegionInstanceGroupManagers.applyUpdatesToInstances
- Version: alpha

### `RegionInstanceGroupManagersApplyUpdatesRequest` (preview)

- RegionInstanceGroupManagers.applyUpdatesToInstances
- Version: preview (same fields in beta)

### `RegionInstanceGroupManagersCreateInstancesRequest`

- RegionInstanceGroupManagers.createInstances
- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagersDeleteInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagersListErrorsResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagersListInstanceConfigsResp`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagersListInstancesResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagersRecreateRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagersResizeAdvancedRequest`

- Version: beta

### `RegionInstanceGroupManagersResizeAdvancedRequest` (alpha)

- Version: alpha

### `RegionInstanceGroupManagersResumeInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagersSetAutoHealingRequest`

- Version: beta (same fields in alpha)

### `RegionInstanceGroupManagersSetTargetPoolsRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagersSetTemplateRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagersStartInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagersStopInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupManagersSuspendInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupsListInstances`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupsListInstancesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionInstanceGroupsSetNamedPortsRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionList`

- Contains a list of region resources.
- Version: v1 (same fields in preview, beta, alpha)

### `RegionNetworkEndpointGroupsAttachEndpointsRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionNetworkEndpointGroupsDetachEndpointsRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionNetworkFirewallPoliciesGetEffectiveFirewallsResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionNetworkFirewallPoliciesGetEffectiveFirewallsResponseEffectiveFirewallPolicy`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionSetLabelsRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionSetPolicyRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionSnapshotUpdateKmsKeyRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionTargetHttpsProxiesSetSslCertificatesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionUrlMapsValidateRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `RegionWaitForReplicationCatchUpRequest`

- Version: alpha

### `ReliabilityRisk`

- Represents a ReliabilityRisk resource.
- Version: v1 (same fields in preview, beta, alpha)

### `ReliabilityRisksListResponse`

- Response message for the List method of ReliabilityRisksService.
- Version: v1 (same fields in preview, beta, alpha)

### `ReplicationDetails`

- Version: alpha

### `ReplicationDiskPair`

- Version: alpha

### `RequestMirrorPolicy`

- A policy that specifies how requests intended for the route's backends are shadowed to a separate mirrored backend service. The load balancer doesn't wait for responses from the shadow service. Before sending traffic to the shadow service, the host or authority header is suffixed with-shadow.
- Version: v1 (same fields in preview, beta, alpha)

### `Reservation`

- Represents a reservation resource. A reservation ensures that capacity is held in a specific zone even if the reserved VMs are not running. For more information, read Reserving zonal resources.
- Version: v1 (same fields in preview)

### `Reservation` (alpha)

- Represents a reservation resource. A reservation ensures that capacity is held in a specific zone even if the reserved VMs are not running. For more information, read Reserving zonal resources.
- Version: alpha

### `Reservation` (beta)

- Represents a reservation resource. A reservation ensures that capacity is held in a specific zone even if the reserved VMs are not running. For more information, read Reserving zonal resources.
- Version: beta

### `ReservationAdvancedDeploymentControl`

- Advance control for cluster management, applicable only to DENSE deployment type reservations.
- Version: v1 (same fields in preview, beta, alpha)

### `ReservationAffinity`

- Specifies the reservations that this instance can consume from.
- Version: v1 (same fields in preview)

### `ReservationAffinity` (beta)

- Specifies the reservations that this instance can consume from.
- Version: beta (same fields in alpha)

### `ReservationAggregatedList`

- Contains a list of reservations.
- Version: v1 (same fields in preview, beta, alpha)

### `ReservationBlock`

- Represents a reservation block resource.
- Version: v1 (same fields in beta)

### `ReservationBlock` (alpha)

- Represents a reservation block resource.
- Version: alpha

### `ReservationBlock` (preview)

- Represents a reservation block resource.
- Version: preview

### Shape of `Project` (preview)

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "cloudArmorTier": "string enum",
  "commonInstanceMetadata": "Metadata",
  "creationTimestamp": "string",
  "defaultNetworkTier": "string enum",
  "defaultServiceAccount": "string",
  "description": "string",
  "enabledFeatures": "array<string>",
  "id": "string (uint64)",
  "kind": "string",
  "name": "string",
  "selfLink": "string",
  "usageExportLocation": "UsageExportLocation",
  "vmDnsSetting": "string enum",
  "xpnProjectStatus": "string enum"
}
```

### Example `Project` value (preview)

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "cloudArmorTier": "CA_ENTERPRISE_ANNUAL",
  "commonInstanceMetadata": {},
  "creationTimestamp": "",
  "defaultNetworkTier": "FIXED_STANDARD",
  "defaultServiceAccount": "",
  "description": "",
  "enabledFeatures": [],
  "id": "0",
  "kind": "",
  "name": "",
  "selfLink": "",
  "usageExportLocation": {},
  "vmDnsSetting": "GLOBAL_DEFAULT",
  "xpnProjectStatus": "HOST"
}
```

## Options / Props

### `Project` (preview) fields

| Field | Type | Description |
|---|---|---|
| `cloudArmorTier` | string enum | Output only. \[Output Only\] The Cloud Armor tier for this project. It can be one of the following values: CA_STANDARD,CA_ENTERPRISE_PAYGO. If this field is not specified, it is assumed to beCA_STANDARD. Values: `CA_ENTERPRISE_ANNUAL`, `CA_ENTERPRISE_PAYGO`, `CA_STANDARD`. |
| `commonInstanceMetadata` | Metadata | Metadata key/value pairs available to all instances contained in this project. See Custom metadata for more information. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `defaultNetworkTier` | string enum | This signifies the default network tier used for configuring resources of the project and can only take the following values:PREMIUM, STANDARD. Initially the default network tier is PREMIUM. Values: `FIXED_STANDARD`, `PREMIUM`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `defaultServiceAccount` | string | \[Output Only\] Default service account used by VMs running in this project. |
| `description` | string | An optional textual description of the resource. |
| `enabledFeatures` | `array<string>` | An optional list of restricted features enabled for use on this project. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. This is \*not\* the project ID, and is just a unique ID used by Compute Engine to identify resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#project for projects. |
| `name` | string | The project ID. For example: my-example-project. Use the project ID to make requests to Compute Engine. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `usageExportLocation` | UsageExportLocation | An optional naming prefix for daily usage reports and the Google Cloud Storage bucket where they are stored. |
| `vmDnsSetting` | string enum | Output only. \[Output Only\] Default internal DNS setting used by VMs running in this project. Values: `GLOBAL_DEFAULT`, `UNSPECIFIED_VM_DNS_SETTING`, `ZONAL_DEFAULT`, `ZONAL_ONLY`. |
| `xpnProjectStatus` | string enum | \[Output Only\] The role this project has in a shared VPC configuration. Currently, only projects with the host role, which is specified by the value HOST, are differentiated. Values: `HOST`, `UNSPECIFIED_XPN_PROJECT_STATUS`. |

### `ProjectView` fields

| Field | Type | Description |
|---|---|---|
| `project` | Project (definitions by version: [`Project` (v1)](./compute-9.md#project), [`Project` (preview)](#project-preview), [`Project` (beta)](./compute-9.md#project-beta), [`Project` (alpha)](./compute-9.md#project-alpha)) | The project data. The returned Project data does not contain regional or zonal quota usage data. Global quota limits are present. For accurate, real-time quota usage numbers, query the global projects.get (https://cloud.google.com/compute/docs/reference/rest/v1/projects/get) endpoint. |

### `ProjectsDisableXpnResourceRequest` fields

| Field | Type | Description |
|---|---|---|
| `xpnResource` | XpnResourceId | Service resource (a.k.a service project) ID. |

### `ProjectsEnableXpnResourceRequest` fields

| Field | Type | Description |
|---|---|---|
| `xpnResource` | XpnResourceId | Service resource (a.k.a service project) ID. |

### `ProjectsGetXpnResources` fields

| Field | Type | Description |
|---|---|---|
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#projectsGetXpnResources for lists of service resources (a.k.a service projects) |
| `nextPageToken` | string | Output only. \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `resources` | `array<XpnResourceId>` | Service resources (a.k.a service projects) attached to this project as their shared VPC host. |

### `ProjectsListXpnHostsRequest` fields

| Field | Type | Description |
|---|---|---|
| `organization` | string | Optional organization ID managed by Cloud Resource Manager, for which to list shared VPC host projects. If not specified, the organization will be inferred from the project. |

### `ProjectsListXpnHostsRequest` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `organization` | string | Optional organization ID managed by Cloud Resource Manager, for which to list shared VPC host projects. If not specified, the organization will be inferred from the project. |
| `returnPartialPage` | boolean | Opt-in for partial page behavior which provides a partial filled page (number of items on which may be smaller than maxResults) within the API deadline. If opt-in, then the user should rely on if nextPageToken is empty in the response to determine if there is a next page. Empty page is also valid and possible. The default value is false. |

### `ProjectsSetCloudArmorTierRequest` fields

| Field | Type | Description |
|---|---|---|
| `cloudArmorTier` | string enum | Managed protection tier to be set. Values: `CA_ENTERPRISE_ANNUAL`, `CA_ENTERPRISE_PAYGO`, `CA_STANDARD`. |

### `ProjectsSetDefaultNetworkTierRequest` fields

| Field | Type | Description |
|---|---|---|
| `networkTier` | string enum | Default network tier to be set. Values: `FIXED_STANDARD`, `PREMIUM`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |

### `ProjectsSetDefaultNetworkTierRequest` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `networkTier` | string enum | Default network tier to be set. Values: `FIXED_STANDARD`, `PREMIUM`, `SELECT`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |

### `ProjectsSetDefaultServiceAccountRequest` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Email address of the service account. |

### `ProjectsSetManagedProtectionTierRequest` fields

| Field | Type | Description |
|---|---|---|
| `managedProtectionTier` | string enum | Managed protection tier to be set. Values: `CAMP_PLUS_ANNUAL`, `CAMP_PLUS_PAYGO`, `CA_STANDARD`. |

### `PublicAdvertisedPrefix` fields

| Field | Type | Description |
|---|---|---|
| `byoipApiVersion` | string enum | Output only. \[Output Only\] The version of BYOIP API. Values: `V1`, `V2`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `dnsVerificationIp` | string | The address to be used for reverse DNS verification. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a new PublicAdvertisedPrefix. An up-to-date fingerprint must be provided in order to update thePublicAdvertisedPrefix, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a PublicAdvertisedPrefix. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `ipCidrRange` | string | The address range, in CIDR format, represented by this public advertised prefix. |
| `ipv6AccessType` | string enum | The internet access type for IPv6 Public Advertised Prefixes. Values: `EXTERNAL`, `INTERNAL`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#publicAdvertisedPrefix for public advertised prefixes. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `pdpScope` | string enum | Specifies how child public delegated prefix will be scoped. It could be one of following values: - `REGIONAL`: The public delegated prefix is regional only. The provisioning will take a few minutes. - `GLOBAL`: The public delegated prefix is global only. The provisioning will take ~4 weeks. - `GLOBAL_AND_REGIONAL` \[output only\]: The public delegated prefixes is BYOIP V1 legacy prefix. This is output only value and no longer supported in BYOIP V2. Values: `GLOBAL`, `GLOBAL_AND_REGIONAL`, `REGIONAL`. |
| `publicDelegatedPrefixs` | `array<PublicAdvertisedPrefixPublicDelegatedPrefix>` | Output only. \[Output Only\] The list of public delegated prefixes that exist for this public advertised prefix. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `sharedSecret` | string | \[Output Only\] The shared secret to be used for reverse DNS verification. |
| `status` | string enum | The status of the public advertised prefix. Possible values include: - `INITIAL`: RPKI validation is complete. - `PTR_CONFIGURED`: User has configured the PTR. - `VALIDATED`: Reverse DNS lookup is successful. - `REVERSE_DNS_LOOKUP_FAILED`: Reverse DNS lookup failed. - `PREFIX_CONFIGURATION_IN_PROGRESS`: The prefix is being configured. - `PREFIX_CONFIGURATION_COMPLETE`: The prefix is fully configured. - `PREFIX_REMOVAL_IN_PROGRESS`: The prefix is being removed. Values: `ANNOUNCED_TO_INTERNET`, `INITIAL`, `PREFIX_CONFIGURATION_COMPLETE`, `PREFIX_CONFIGURATION_IN_PROGRESS`, `PREFIX_REMOVAL_IN_PROGRESS`, `PTR_CONFIGURED`, `READY_TO_ANNOUNCE`, `REVERSE_DNS_LOOKUP_FAILED`, `VALIDATED`. |

### `PublicAdvertisedPrefix` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `byoipApiVersion` | string enum | Output only. \[Output Only\] The version of BYOIP API. Values: `V1`, `V2`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `dnsVerificationIp` | string | The address to be used for reverse DNS verification. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a new PublicAdvertisedPrefix. An up-to-date fingerprint must be provided in order to update thePublicAdvertisedPrefix, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a PublicAdvertisedPrefix. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `ipCidrRange` | string | The address range, in CIDR format, represented by this public advertised prefix. |
| `ipv6AccessType` | string enum | The internet access type for IPv6 Public Advertised Prefixes. Values: `EXTERNAL`, `INTERNAL`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#publicAdvertisedPrefix for public advertised prefixes. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `networkTier` | string enum | Network tier to be used for this prefix. All child delegated prefixes will inherit this field. If this field is not specified, it defaults to the network tier of the project that the PublicAdvertisedPrefix belongs to. Values: `FIXED_STANDARD`, `PREMIUM`, `SELECT`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `pdpScope` | string enum | Specifies how child public delegated prefix will be scoped. It could be one of following values: - `REGIONAL`: The public delegated prefix is regional only. The provisioning will take a few minutes. - `GLOBAL`: The public delegated prefix is global only. The provisioning will take ~4 weeks. - `GLOBAL_AND_REGIONAL` \[output only\]: The public delegated prefixes is BYOIP V1 legacy prefix. This is output only value and no longer supported in BYOIP V2. Values: `GLOBAL`, `GLOBAL_AND_REGIONAL`, `REGIONAL`. |
| `publicDelegatedPrefixs` | `array<PublicAdvertisedPrefixPublicDelegatedPrefix>` | Output only. \[Output Only\] The list of public delegated prefixes that exist for this public advertised prefix. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL with id for the resource. |
| `sharedSecret` | string | \[Output Only\] The shared secret to be used for reverse DNS verification. |
| `status` | string enum | The status of the public advertised prefix. Possible values include: - `INITIAL`: RPKI validation is complete. - `PTR_CONFIGURED`: User has configured the PTR. - `VALIDATED`: Reverse DNS lookup is successful. - `REVERSE_DNS_LOOKUP_FAILED`: Reverse DNS lookup failed. - `PREFIX_CONFIGURATION_IN_PROGRESS`: The prefix is being configured. - `PREFIX_CONFIGURATION_COMPLETE`: The prefix is fully configured. - `PREFIX_REMOVAL_IN_PROGRESS`: The prefix is being removed. Values: `ANNOUNCED_TO_INTERNET`, `INITIAL`, `PREFIX_CONFIGURATION_COMPLETE`, `PREFIX_CONFIGURATION_IN_PROGRESS`, `PREFIX_REMOVAL_IN_PROGRESS`, `PTR_CONFIGURED`, `READY_TO_ANNOUNCE`, `REVERSE_DNS_LOOKUP_FAILED`, `VALIDATED`. |

### `PublicAdvertisedPrefix` (beta) fields

| Field | Type | Description |
|---|---|---|
| `byoipApiVersion` | string enum | Output only. \[Output Only\] The version of BYOIP API. Values: `V1`, `V2`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `dnsVerificationIp` | string | The address to be used for reverse DNS verification. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a new PublicAdvertisedPrefix. An up-to-date fingerprint must be provided in order to update thePublicAdvertisedPrefix, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a PublicAdvertisedPrefix. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `ipCidrRange` | string | The address range, in CIDR format, represented by this public advertised prefix. |
| `ipv6AccessType` | string enum | The internet access type for IPv6 Public Advertised Prefixes. Values: `EXTERNAL`, `INTERNAL`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#publicAdvertisedPrefix for public advertised prefixes. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `networkTier` | string enum | Network tier to be used for this prefix. All child delegated prefixes will inherit this field. If this field is not specified, it defaults to the network tier of the project that the PublicAdvertisedPrefix belongs to. Values: `FIXED_STANDARD`, `PREMIUM`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `pdpScope` | string enum | Specifies how child public delegated prefix will be scoped. It could be one of following values: - `REGIONAL`: The public delegated prefix is regional only. The provisioning will take a few minutes. - `GLOBAL`: The public delegated prefix is global only. The provisioning will take ~4 weeks. - `GLOBAL_AND_REGIONAL` \[output only\]: The public delegated prefixes is BYOIP V1 legacy prefix. This is output only value and no longer supported in BYOIP V2. Values: `GLOBAL`, `GLOBAL_AND_REGIONAL`, `REGIONAL`. |
| `publicDelegatedPrefixs` | `array<PublicAdvertisedPrefixPublicDelegatedPrefix>` | Output only. \[Output Only\] The list of public delegated prefixes that exist for this public advertised prefix. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `sharedSecret` | string | \[Output Only\] The shared secret to be used for reverse DNS verification. |
| `status` | string enum | The status of the public advertised prefix. Possible values include: - `INITIAL`: RPKI validation is complete. - `PTR_CONFIGURED`: User has configured the PTR. - `VALIDATED`: Reverse DNS lookup is successful. - `REVERSE_DNS_LOOKUP_FAILED`: Reverse DNS lookup failed. - `PREFIX_CONFIGURATION_IN_PROGRESS`: The prefix is being configured. - `PREFIX_CONFIGURATION_COMPLETE`: The prefix is fully configured. - `PREFIX_REMOVAL_IN_PROGRESS`: The prefix is being removed. Values: `ANNOUNCED_TO_INTERNET`, `INITIAL`, `PREFIX_CONFIGURATION_COMPLETE`, `PREFIX_CONFIGURATION_IN_PROGRESS`, `PREFIX_REMOVAL_IN_PROGRESS`, `PTR_CONFIGURED`, `READY_TO_ANNOUNCE`, `REVERSE_DNS_LOOKUP_FAILED`, `VALIDATED`. |

### `PublicAdvertisedPrefixList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<PublicAdvertisedPrefix>` (definitions by version: [`PublicAdvertisedPrefix` (v1, preview)](#publicadvertisedprefix), [`PublicAdvertisedPrefix` (beta)](#publicadvertisedprefix-beta), [`PublicAdvertisedPrefix` (alpha)](#publicadvertisedprefix-alpha)) | A list of PublicAdvertisedPrefix resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#publicAdvertisedPrefix for public advertised prefixes. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `PublicAdvertisedPrefixPublicDelegatedPrefix` fields

| Field | Type | Description |
|---|---|---|
| `ipRange` | string | The IP address range of the public delegated prefix |
| `name` | string | The name of the public delegated prefix |
| `project` | string | The project number of the public delegated prefix |
| `region` | string | The region of the public delegated prefix if it is regional. If absent, the prefix is global. |
| `status` | string | The status of the public delegated prefix. Possible values are: INITIALIZING: The public delegated prefix is being initialized and addresses cannot be created yet. ANNOUNCED: The public delegated prefix is active. |

### `PublicDelegatedPrefix` fields

| Field | Type | Description |
|---|---|---|
| `allocatablePrefixLength` | integer (int32) | The allocatable prefix length supported by this public delegated prefix. This field is optional and cannot be set for prefixes in DELEGATION mode. It cannot be set for IPv4 prefixes either, and it always defaults to 32. |
| `byoipApiVersion` | string enum | Output only. \[Output Only\] The version of BYOIP API. Values: `V1`, `V2`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `enableEnhancedIpv4Allocation` | boolean | Output only. \[Output Only\] Whether this PDP supports enhanced IPv4 allocations. Applicable for IPv4 PDPs only. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a new PublicDelegatedPrefix. An up-to-date fingerprint must be provided in order to update thePublicDelegatedPrefix, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a PublicDelegatedPrefix. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `ipCidrRange` | string | The IP address range, in CIDR format, represented by this public delegated prefix. |
| `ipv6AccessType` | string enum | Output only. \[Output Only\] The internet access type for IPv6 Public Delegated Prefixes. Inherited from parent prefix. Values: `EXTERNAL`, `INTERNAL`. |
| `isLiveMigration` | boolean | If true, the prefix will be live migrated. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#publicDelegatedPrefix for public delegated prefixes. |
| `mode` | string enum | The public delegated prefix mode for IPv6 only. Values: `DELEGATION`, `EXTERNAL_IPV6_FORWARDING_RULE_CREATION`, `EXTERNAL_IPV6_SUBNETWORK_CREATION`, `INTERNAL_IPV6_SUBNETWORK_CREATION`. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `parentPrefix` | string | The URL of parent prefix. Either PublicAdvertisedPrefix or PublicDelegatedPrefix. |
| `publicDelegatedSubPrefixs` | `array<PublicDelegatedPrefixPublicDelegatedSubPrefix>` (definition for this version: [`PublicDelegatedPrefixPublicDelegatedSubPrefix` (v1, beta, alpha)](#publicdelegatedprefixpublicdelegatedsubprefix)) | The list of sub public delegated prefixes that exist for this public delegated prefix. |
| `purpose` | string enum | Immutable. The purpose of the public delegated prefix. This field can only be set for the top-level global public delegated prefix. It is an output-only field for the sub-delegates that inherit the value from the top-level global public delegated prefix. Once the value is set, it cannot be changed. The field cannot be set for regional public delegated prefixes. The supported values are: - APPLICATION_AND_PROXY_LOAD_BALANCERS: The global public delegated prefix can only be used by Global External Application and Proxy Load Balancers to allocate addresses for forwarding rules. This is the default value. - PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0: The global public delegated prefix can only be used by Global External Passthrough Network Load Balancers to allocate Availability Group 0 addresses for forwarding rules. - PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1: The global public delegated prefix can only be used by Global External Passthrough Network Load Balancers to allocate Availability Group 1 addresses for forwarding rules. Values: `APPLICATION_AND_PROXY_LOAD_BALANCERS`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1`. |
| `region` | string | Output only. \[Output Only\] URL of the region where the public delegated prefix resides. This field applies only to the region resource. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `status` | string enum | \[Output Only\] The status of the public delegated prefix, which can be one of following values: - `INITIALIZING` The public delegated prefix is being initialized and addresses cannot be created yet. - `READY_TO_ANNOUNCE` The public delegated prefix is a live migration prefix and is active. - `ANNOUNCED` The public delegated prefix is announced and ready to use. - `DELETING` The public delegated prefix is being deprovsioned. - `ACTIVE` The public delegated prefix is ready to use. Values: `ACTIVE`, `ANNOUNCED`, `ANNOUNCED_TO_GOOGLE`, `ANNOUNCED_TO_INTERNET`, `DELETING`, `INITIALIZING`, `READY_TO_ANNOUNCE`. |

### `PublicDelegatedPrefix` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `allocatablePrefixLength` | integer (int32) | The allocatable prefix length supported by this public delegated prefix. This field is optional and cannot be set for prefixes in DELEGATION mode. It cannot be set for IPv4 prefixes either, and it always defaults to 32. |
| `byoipApiVersion` | string enum | Output only. \[Output Only\] The version of BYOIP API. Values: `V1`, `V2`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `enableEnhancedIpv4Allocation` | boolean | Output only. \[Output Only\] Whether this PDP supports enhanced IPv4 allocations. Applicable for IPv4 PDPs only. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a new PublicDelegatedPrefix. An up-to-date fingerprint must be provided in order to update thePublicDelegatedPrefix, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a PublicDelegatedPrefix. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `ipCidrRange` | string | The IP address range, in CIDR format, represented by this public delegated prefix. |
| `ipv6AccessType` | string enum | Output only. \[Output Only\] The internet access type for IPv6 Public Delegated Prefixes. Inherited from parent prefix. Values: `EXTERNAL`, `INTERNAL`. |
| `isLiveMigration` | boolean | If true, the prefix will be live migrated. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#publicDelegatedPrefix for public delegated prefixes. |
| `mode` | string enum | The public delegated prefix mode for IPv6 only. Values: `DELEGATION`, `EXTERNAL_IPV6_FORWARDING_RULE_CREATION`, `EXTERNAL_IPV6_SUBNETWORK_CREATION`, `INTERNAL_IPV6_SUBNETWORK_CREATION`. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `networkTier` | string enum | Network tier of the public delegated prefix. If populated, it must match the network tier of the parent public advertised prefix. If not populated, it defaults to the network tier of the parent public advertised prefix. Values: `FIXED_STANDARD`, `PREMIUM`, `SELECT`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `parentPrefix` | string | The URL of parent prefix. Either PublicAdvertisedPrefix or PublicDelegatedPrefix. |
| `publicDelegatedSubPrefixs` | `array<PublicDelegatedPrefixPublicDelegatedSubPrefix>` (definition for this version: [`PublicDelegatedPrefixPublicDelegatedSubPrefix` (v1, beta, alpha)](#publicdelegatedprefixpublicdelegatedsubprefix)) | The list of sub public delegated prefixes that exist for this public delegated prefix. |
| `purpose` | string enum | Immutable. The purpose of the public delegated prefix. This field can only be set for the top-level global public delegated prefix. It is an output-only field for the sub-delegates that inherit the value from the top-level global public delegated prefix. Once the value is set, it cannot be changed. The field cannot be set for regional public delegated prefixes. The supported values are: - APPLICATION_AND_PROXY_LOAD_BALANCERS: The global public delegated prefix can only be used by Global External Application and Proxy Load Balancers to allocate addresses for forwarding rules. This is the default value. - PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0: The global public delegated prefix can only be used by Global External Passthrough Network Load Balancers to allocate Availability Group 0 addresses for forwarding rules. - PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1: The global public delegated prefix can only be used by Global External Passthrough Network Load Balancers to allocate Availability Group 1 addresses for forwarding rules. Values: `APPLICATION_AND_PROXY_LOAD_BALANCERS`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1`. |
| `region` | string | Output only. \[Output Only\] URL of the region where the public delegated prefix resides. This field applies only to the region resource. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL with id for the resource. |
| `status` | string enum | \[Output Only\] The status of the public delegated prefix, which can be one of following values: - `INITIALIZING` The public delegated prefix is being initialized and addresses cannot be created yet. - `READY_TO_ANNOUNCE` The public delegated prefix is a live migration prefix and is active. - `ANNOUNCED` The public delegated prefix is announced and ready to use. - `DELETING` The public delegated prefix is being deprovsioned. - `ACTIVE` The public delegated prefix is ready to use. Values: `ACTIVE`, `ANNOUNCED`, `ANNOUNCED_TO_GOOGLE`, `ANNOUNCED_TO_INTERNET`, `DELETING`, `INITIALIZING`, `READY_TO_ANNOUNCE`. |

### `PublicDelegatedPrefix` (beta) fields

| Field | Type | Description |
|---|---|---|
| `allocatablePrefixLength` | integer (int32) | The allocatable prefix length supported by this public delegated prefix. This field is optional and cannot be set for prefixes in DELEGATION mode. It cannot be set for IPv4 prefixes either, and it always defaults to 32. |
| `byoipApiVersion` | string enum | Output only. \[Output Only\] The version of BYOIP API. Values: `V1`, `V2`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `enableEnhancedIpv4Allocation` | boolean | Output only. \[Output Only\] Whether this PDP supports enhanced IPv4 allocations. Applicable for IPv4 PDPs only. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a new PublicDelegatedPrefix. An up-to-date fingerprint must be provided in order to update thePublicDelegatedPrefix, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a PublicDelegatedPrefix. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `ipCidrRange` | string | The IP address range, in CIDR format, represented by this public delegated prefix. |
| `ipv6AccessType` | string enum | Output only. \[Output Only\] The internet access type for IPv6 Public Delegated Prefixes. Inherited from parent prefix. Values: `EXTERNAL`, `INTERNAL`. |
| `isLiveMigration` | boolean | If true, the prefix will be live migrated. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#publicDelegatedPrefix for public delegated prefixes. |
| `mode` | string enum | The public delegated prefix mode for IPv6 only. Values: `DELEGATION`, `EXTERNAL_IPV6_FORWARDING_RULE_CREATION`, `EXTERNAL_IPV6_SUBNETWORK_CREATION`, `INTERNAL_IPV6_SUBNETWORK_CREATION`. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `networkTier` | string enum | Network tier of the public delegated prefix. If populated, it must match the network tier of the parent public advertised prefix. If not populated, it defaults to the network tier of the parent public advertised prefix. Values: `FIXED_STANDARD`, `PREMIUM`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `parentPrefix` | string | The URL of parent prefix. Either PublicAdvertisedPrefix or PublicDelegatedPrefix. |
| `publicDelegatedSubPrefixs` | `array<PublicDelegatedPrefixPublicDelegatedSubPrefix>` (definition for this version: [`PublicDelegatedPrefixPublicDelegatedSubPrefix` (v1, beta, alpha)](#publicdelegatedprefixpublicdelegatedsubprefix)) | The list of sub public delegated prefixes that exist for this public delegated prefix. |
| `purpose` | string enum | Immutable. The purpose of the public delegated prefix. This field can only be set for the top-level global public delegated prefix. It is an output-only field for the sub-delegates that inherit the value from the top-level global public delegated prefix. Once the value is set, it cannot be changed. The field cannot be set for regional public delegated prefixes. The supported values are: - APPLICATION_AND_PROXY_LOAD_BALANCERS: The global public delegated prefix can only be used by Global External Application and Proxy Load Balancers to allocate addresses for forwarding rules. This is the default value. - PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0: The global public delegated prefix can only be used by Global External Passthrough Network Load Balancers to allocate Availability Group 0 addresses for forwarding rules. - PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1: The global public delegated prefix can only be used by Global External Passthrough Network Load Balancers to allocate Availability Group 1 addresses for forwarding rules. Values: `APPLICATION_AND_PROXY_LOAD_BALANCERS`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1`. |
| `region` | string | Output only. \[Output Only\] URL of the region where the public delegated prefix resides. This field applies only to the region resource. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `status` | string enum | \[Output Only\] The status of the public delegated prefix, which can be one of following values: - `INITIALIZING` The public delegated prefix is being initialized and addresses cannot be created yet. - `READY_TO_ANNOUNCE` The public delegated prefix is a live migration prefix and is active. - `ANNOUNCED` The public delegated prefix is announced and ready to use. - `DELETING` The public delegated prefix is being deprovsioned. - `ACTIVE` The public delegated prefix is ready to use. Values: `ACTIVE`, `ANNOUNCED`, `ANNOUNCED_TO_GOOGLE`, `ANNOUNCED_TO_INTERNET`, `DELETING`, `INITIALIZING`, `READY_TO_ANNOUNCE`. |

### `PublicDelegatedPrefix` (preview) fields

| Field | Type | Description |
|---|---|---|
| `allocatablePrefixLength` | integer (int32) | The allocatable prefix length supported by this public delegated prefix. This field is optional and cannot be set for prefixes in DELEGATION mode. It cannot be set for IPv4 prefixes either, and it always defaults to 32. |
| `byoipApiVersion` | string enum | Output only. \[Output Only\] The version of BYOIP API. Values: `V1`, `V2`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `enableEnhancedIpv4Allocation` | boolean | Output only. \[Output Only\] Whether this PDP supports enhanced IPv4 allocations. Applicable for IPv4 PDPs only. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a new PublicDelegatedPrefix. An up-to-date fingerprint must be provided in order to update thePublicDelegatedPrefix, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a PublicDelegatedPrefix. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `ipCidrRange` | string | The IP address range, in CIDR format, represented by this public delegated prefix. |
| `ipv6AccessType` | string enum | Output only. \[Output Only\] The internet access type for IPv6 Public Delegated Prefixes. Inherited from parent prefix. Values: `EXTERNAL`, `INTERNAL`. |
| `isLiveMigration` | boolean | If true, the prefix will be live migrated. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#publicDelegatedPrefix for public delegated prefixes. |
| `mode` | string enum | The public delegated prefix mode for IPv6 only. Values: `DELEGATION`, `EXTERNAL_IPV6_FORWARDING_RULE_CREATION`, `EXTERNAL_IPV6_SUBNETWORK_CREATION`, `INTERNAL_IPV6_SUBNETWORK_CREATION`. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `parentPrefix` | string | The URL of parent prefix. Either PublicAdvertisedPrefix or PublicDelegatedPrefix. |
| `publicDelegatedSubPrefixs` | `array<PublicDelegatedPrefixPublicDelegatedSubPrefix>` (definition for this version: [`PublicDelegatedPrefixPublicDelegatedSubPrefix` (preview)](#publicdelegatedprefixpublicdelegatedsubprefix-preview)) | The list of sub public delegated prefixes that exist for this public delegated prefix. |
| `region` | string | Output only. \[Output Only\] URL of the region where the public delegated prefix resides. This field applies only to the region resource. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `status` | string enum | \[Output Only\] The status of the public delegated prefix, which can be one of following values: - `INITIALIZING` The public delegated prefix is being initialized and addresses cannot be created yet. - `READY_TO_ANNOUNCE` The public delegated prefix is a live migration prefix and is active. - `ANNOUNCED` The public delegated prefix is announced and ready to use. - `DELETING` The public delegated prefix is being deprovsioned. - `ACTIVE` The public delegated prefix is ready to use. Values: `ACTIVE`, `ANNOUNCED`, `ANNOUNCED_TO_GOOGLE`, `ANNOUNCED_TO_INTERNET`, `DELETING`, `INITIALIZING`, `READY_TO_ANNOUNCE`. |

### `PublicDelegatedPrefixAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, PublicDelegatedPrefixesScopedList>` | A list of PublicDelegatedPrefixesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#publicDelegatedPrefixAggregatedList for aggregated lists of public delegated prefixes. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `PublicDelegatedPrefixList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<PublicDelegatedPrefix>` (definitions by version: [`PublicDelegatedPrefix` (v1)](#publicdelegatedprefix), [`PublicDelegatedPrefix` (preview)](#publicdelegatedprefix-preview), [`PublicDelegatedPrefix` (beta)](#publicdelegatedprefix-beta), [`PublicDelegatedPrefix` (alpha)](#publicdelegatedprefix-alpha)) | A list of PublicDelegatedPrefix resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#publicDelegatedPrefixList for public delegated prefixes. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `PublicDelegatedPrefixPublicDelegatedSubPrefix` fields

| Field | Type | Description |
|---|---|---|
| `allocatablePrefixLength` | integer (int32) | The allocatable prefix length supported by this PublicDelegatedSubPrefix. |
| `delegateeProject` | string | Name of the project scoping this PublicDelegatedSubPrefix. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `enableEnhancedIpv4Allocation` | boolean | Output only. \[Output Only\] Whether this PDP supports enhanced IPv4 allocations. Applicable for IPv4 PDPs only. |
| `ipCidrRange` | string | The IP address range, in CIDR format, represented by this sub public delegated prefix. |
| `ipv6AccessType` | string enum | Output only. \[Output Only\] The internet access type for IPv6 Public Delegated Sub Prefixes. Inherited from parent prefix. Values: `EXTERNAL`, `INTERNAL`. |
| `isAddress` | boolean | Whether the sub prefix is delegated to create Address resources in the delegatee project. |
| `mode` | string enum | The PublicDelegatedSubPrefix mode for IPv6 only. Values: `DELEGATION`, `EXTERNAL_IPV6_FORWARDING_RULE_CREATION`, `EXTERNAL_IPV6_SUBNETWORK_CREATION`, `INTERNAL_IPV6_SUBNETWORK_CREATION`. |
| `name` | string | The name of the sub public delegated prefix. |
| `purpose` | string enum | Output only. \[Output Only\] The purpose of the sub public delegated prefix. Inherited from parent prefix. Values: `APPLICATION_AND_PROXY_LOAD_BALANCERS`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1`. |
| `region` | string | Output only. \[Output Only\] The region of the sub public delegated prefix if it is regional. If absent, the sub prefix is global. |
| `status` | string enum | Output only. \[Output Only\] The status of the sub public delegated prefix. Values: `ACTIVE`, `INACTIVE`. |

### `PublicDelegatedPrefixPublicDelegatedSubPrefix` (preview) fields

| Field | Type | Description |
|---|---|---|
| `allocatablePrefixLength` | integer (int32) | The allocatable prefix length supported by this PublicDelegatedSubPrefix. |
| `delegateeProject` | string | Name of the project scoping this PublicDelegatedSubPrefix. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `enableEnhancedIpv4Allocation` | boolean | Output only. \[Output Only\] Whether this PDP supports enhanced IPv4 allocations. Applicable for IPv4 PDPs only. |
| `ipCidrRange` | string | The IP address range, in CIDR format, represented by this sub public delegated prefix. |
| `ipv6AccessType` | string enum | Output only. \[Output Only\] The internet access type for IPv6 Public Delegated Sub Prefixes. Inherited from parent prefix. Values: `EXTERNAL`, `INTERNAL`. |
| `isAddress` | boolean | Whether the sub prefix is delegated to create Address resources in the delegatee project. |
| `mode` | string enum | The PublicDelegatedSubPrefix mode for IPv6 only. Values: `DELEGATION`, `EXTERNAL_IPV6_FORWARDING_RULE_CREATION`, `EXTERNAL_IPV6_SUBNETWORK_CREATION`, `INTERNAL_IPV6_SUBNETWORK_CREATION`. |
| `name` | string | The name of the sub public delegated prefix. |
| `region` | string | Output only. \[Output Only\] The region of the sub public delegated prefix if it is regional. If absent, the sub prefix is global. |
| `status` | string enum | Output only. \[Output Only\] The status of the sub public delegated prefix. Values: `ACTIVE`, `INACTIVE`. |

### `PublicDelegatedPrefixesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `publicDelegatedPrefixes` | `array<PublicDelegatedPrefix>` (definitions by version: [`PublicDelegatedPrefix` (v1)](#publicdelegatedprefix), [`PublicDelegatedPrefix` (preview)](#publicdelegatedprefix-preview), [`PublicDelegatedPrefix` (beta)](#publicdelegatedprefix-beta), [`PublicDelegatedPrefix` (alpha)](#publicdelegatedprefix-alpha)) | \[Output Only\] A list of PublicDelegatedPrefixes contained in this scope. |
| `warning` | object | \[Output Only\] Informational warning which replaces the list of public delegated prefixes when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `QueryFormabilityRequest` fields

| Field | Type | Description |
|---|---|---|
| `subblocks` | `array<string>` | Explicit list of fully qualified reservation subblock resource URLs. Both full and relative URIs are supported. |

### `QueryFormabilityResponse` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<PartitionFormability>` | Flattened collection of hierarchical partitions and their formability across all requested subblocks. |
| `nextPageToken` | string | This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |

### `QueuedResource` fields

| Field | Type | Description |
|---|---|---|
| `bulkInsertInstanceResource` | BulkInsertInstanceResource | Specification of VM instances to create. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp in RFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#queuedResource for QueuedResources. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `queuingPolicy` | QueuingPolicy | Queuing parameters for the requested capacity. |
| `selfLink` | string | Output only. \[Output only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `state` | string enum | Output only. \[Output only\] High-level status of the request. Values: `ACCEPTED`, `CANCELLED`, `CREATING`, `DELETING`, `FAILED`, `PROVISIONING`, `STATE_UNSPECIFIED`, `SUCCEEDED`. |
| `status` | QueuedResourceStatus | Output only. \[Output only\] Result of queuing and provisioning based on deferred capacity. |
| `zone` | string | Output only. \[Output Only\] URL of the zone where the resource resides. Only applicable for zonal resources. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `QueuedResourceList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Unique identifier for the resource; defined by the server. |
| `items` | `array<QueuedResource>` | A list of QueuedResource resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | This token allows you to get the next page of results formaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output only\] Unreachable resources. |
| `warning` | object | Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `QueuedResourceStatus` fields

| Field | Type | Description |
|---|---|---|
| `failedData` | QueuedResourceStatusFailedData | Output only. Additional status detail for the FAILED state. |
| `provisioningOperations` | `array<string>` | Output only. \[Output only\] Fully qualified URL of the provisioning GCE operation to track the provisioning along with provisioning errors. The referenced operation may not exist after having been deleted or expired. |
| `queuingPolicy` | QueuingPolicy | Output only. Constraints for the time when the resource(s) start provisioning. Always exposed as absolute times. |

### `QueuedResourceStatusFailedData` fields

| Field | Type | Description |
|---|---|---|
| `error` | object | The error(s) that caused the QueuedResource to enter the FAILED state. |
| `error.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `error.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `error.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `error.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `error.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `error.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `error.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `error.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `error.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |

### `QueuedResourcesAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, QueuedResourcesScopedList>` | A list of QueuedResourcesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#queuedResourcesAggregatedList for lists of QueuedResource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `QueuedResourcesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `queuedResources` | `array<QueuedResource>` | List of QueuedResources contained in this scope. |
| `warning` | object | Informational warning which replaces the list of backend services when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `QueuingPolicy` fields

| Field | Type | Description |
|---|---|---|
| `validUntilDuration` | Duration | Relative deadline for waiting for capacity. |
| `validUntilTime` | string | Absolute deadline for waiting for capacity inRFC3339 text format. |

### `Quota` fields

| Field | Type | Description |
|---|---|---|
| `limit` | number (double) | \[Output Only\] Quota limit for this metric. |
| `metric` | string enum | \[Output Only\] Name of the quota metric. Values: `A2_CPUS`, `AFFINITY_GROUPS`, `AUTOSCALERS`, `BACKEND_BUCKETS`, `BACKEND_SERVICES`, `C2D_CPUS`, `C2_CPUS`, `C3_CPUS`, `COMMITMENTS`, `COMMITTED_A2_CPUS`, `COMMITTED_C2D_CPUS`, `COMMITTED_C2_CPUS`, `COMMITTED_C3_CPUS`, `COMMITTED_CPUS`, `COMMITTED_E2_CPUS`, `COMMITTED_LICENSES`, `COMMITTED_LOCAL_SSD_TOTAL_GB`, `COMMITTED_M3_CPUS`, `COMMITTED_MEMORY_OPTIMIZED_CPUS`, `COMMITTED_N2A_CPUS`, `COMMITTED_N2D_CPUS`, `COMMITTED_N2_CPUS`, `COMMITTED_NVIDIA_A100_80GB_GPUS`, `COMMITTED_NVIDIA_A100_GPUS`, `COMMITTED_NVIDIA_H100_GPUS`, `COMMITTED_NVIDIA_K80_GPUS`, `COMMITTED_NVIDIA_L4_GPUS`, `COMMITTED_NVIDIA_P100_GPUS`, `COMMITTED_NVIDIA_P4_GPUS`, `COMMITTED_NVIDIA_T4_GPUS`, `COMMITTED_NVIDIA_V100_GPUS`, `COMMITTED_T2A_CPUS`, `COMMITTED_T2D_CPUS`, `COMMITTED_Z3_CPUS`, `CPUS`, `CPUS_ALL_REGIONS`, `DISKS_TOTAL_GB`, `E2_CPUS`, `EXTERNAL_MANAGED_FORWARDING_RULES`, `EXTERNAL_NETWORK_LB_FORWARDING_RULES`, `EXTERNAL_PROTOCOL_FORWARDING_RULES`, `EXTERNAL_VPN_GATEWAYS`, `FIREWALLS`, `FORWARDING_RULES`, `GLOBAL_EXTERNAL_MANAGED_BACKEND_SERVICES`, `GLOBAL_EXTERNAL_MANAGED_FORWARDING_RULES`, `GLOBAL_EXTERNAL_PROXY_LB_BACKEND_SERVICES`, `GLOBAL_INTERNAL_ADDRESSES`, `GLOBAL_INTERNAL_MANAGED_BACKEND_SERVICES`, `GLOBAL_INTERNAL_TRAFFIC_DIRECTOR_BACKEND_SERVICES`, `GPUS_ALL_REGIONS`, `HDB_TOTAL_GB`, `HDB_TOTAL_IOPS`, `HDB_TOTAL_THROUGHPUT`, `HEALTH_CHECKS`, `IMAGES`, `INSTANCES`, `INSTANCE_GROUPS`, `INSTANCE_GROUP_MANAGERS`, `INSTANCE_TEMPLATES`, `INTERCONNECTS`, `INTERCONNECT_ATTACHMENTS_PER_REGION`, `INTERCONNECT_ATTACHMENTS_TOTAL_MBPS`, `INTERCONNECT_TOTAL_GBPS`, `INTERNAL_ADDRESSES`, `INTERNAL_TRAFFIC_DIRECTOR_FORWARDING_RULES`, `IN_PLACE_SNAPSHOTS`, `IN_USE_ADDRESSES`, `IN_USE_BACKUP_SCHEDULES`, `IN_USE_SNAPSHOT_SCHEDULES`, `LOCAL_SSD_TOTAL_GB`, `M1_CPUS`, `M2_CPUS`, `M3_CPUS`, `MACHINE_IMAGES`, `N2A_CPUS`, `N2D_CPUS`, `N2_CPUS`, `NETWORKS`, `NETWORK_ATTACHMENTS`, `NETWORK_ENDPOINT_GROUPS`, `NETWORK_FIREWALL_POLICIES`, `NET_LB_SECURITY_POLICIES_PER_REGION`, `NET_LB_SECURITY_POLICY_RULES_PER_REGION`, `NET_LB_SECURITY_POLICY_RULE_ATTRIBUTES_PER_REGION`, `NODE_GROUPS`, `NODE_TEMPLATES`, `NVIDIA_A100_80GB_GPUS`, `NVIDIA_A100_GPUS`, `NVIDIA_K80_GPUS`, `NVIDIA_L4_GPUS`, `NVIDIA_P100_GPUS`, `NVIDIA_P100_VWS_GPUS`, `NVIDIA_P4_GPUS`, `NVIDIA_P4_VWS_GPUS`, `NVIDIA_T4_GPUS`, `NVIDIA_T4_VWS_GPUS`, `NVIDIA_V100_GPUS`, `PACKET_MIRRORINGS`, `PD_EXTREME_TOTAL_PROVISIONED_IOPS`, `PREEMPTIBLE_CPUS`, `PREEMPTIBLE_LOCAL_SSD_GB`, `PREEMPTIBLE_NVIDIA_A100_80GB_GPUS`, `PREEMPTIBLE_NVIDIA_A100_GPUS`, `PREEMPTIBLE_NVIDIA_H100_GPUS`, `PREEMPTIBLE_NVIDIA_K80_GPUS`, `PREEMPTIBLE_NVIDIA_L4_GPUS`, `PREEMPTIBLE_NVIDIA_P100_GPUS`, `PREEMPTIBLE_NVIDIA_P100_VWS_GPUS`, `PREEMPTIBLE_NVIDIA_P4_GPUS`, `PREEMPTIBLE_NVIDIA_P4_VWS_GPUS`, `PREEMPTIBLE_NVIDIA_T4_GPUS`, `PREEMPTIBLE_NVIDIA_T4_VWS_GPUS`, `PREEMPTIBLE_NVIDIA_V100_GPUS`, `PREEMPTIBLE_TPU_LITE_DEVICE_V5`, `PREEMPTIBLE_TPU_LITE_PODSLICE_V5`, `PREEMPTIBLE_TPU_PODSLICE_V4`, `PSC_ILB_CONSUMER_FORWARDING_RULES_PER_PRODUCER_NETWORK`, `PSC_INTERNAL_LB_FORWARDING_RULES`, `PUBLIC_ADVERTISED_PREFIXES`, `PUBLIC_DELEGATED_PREFIXES`, `REGIONAL_AUTOSCALERS`, `REGIONAL_EXTERNAL_MANAGED_BACKEND_SERVICES`, `REGIONAL_EXTERNAL_NETWORK_LB_BACKEND_SERVICES`, `REGIONAL_INSTANCE_GROUP_MANAGERS`, `REGIONAL_INTERNAL_LB_BACKEND_SERVICES`, `REGIONAL_INTERNAL_MANAGED_BACKEND_SERVICES`, `REGIONAL_INTERNAL_TRAFFIC_DIRECTOR_BACKEND_SERVICES`, `RESERVATIONS`, `RESOURCE_POLICIES`, `ROUTERS`, `ROUTES`, `SECURITY_POLICIES`, `SECURITY_POLICIES_PER_REGION`, `SECURITY_POLICY_ADVANCED_RULES_PER_REGION`, `SECURITY_POLICY_CEVAL_RULES`, `SECURITY_POLICY_RULES`, `SECURITY_POLICY_RULES_PER_REGION`, `SERVICE_ATTACHMENTS`, `SNAPSHOTS`, `SSD_TOTAL_GB`, `SSL_CERTIFICATES`, `SSL_POLICIES`, `STATIC_ADDRESSES`, `STATIC_BYOIP_ADDRESSES`, `STATIC_EXTERNAL_IPV6_ADDRESS_RANGES`, `SUBNETWORKS`, `T2A_CPUS`, `T2D_CPUS`, `TARGET_HTTPS_PROXIES`, `TARGET_HTTP_PROXIES`, `TARGET_INSTANCES`, `TARGET_POOLS`, `TARGET_SSL_PROXIES`, `TARGET_TCP_PROXIES`, `TARGET_VPN_GATEWAYS`, `TPU_LITE_DEVICE_V5`, `TPU_LITE_PODSLICE_V5`, `TPU_PODSLICE_V4`, `URL_MAPS`, `VARIABLE_IPV6_PUBLIC_DELEGATED_PREFIXES`, `VPN_GATEWAYS`, `VPN_TUNNELS`, `XPN_SERVICE_PROJECTS`. |
| `owner` | string | \[Output Only\] Owning resource. This is the resource on which this quota is applied. |
| `usage` | number (double) | \[Output Only\] Current usage of this metric. |

### `Quota` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `limit` | number (double) | \[Output Only\] Quota limit for this metric. |
| `metric` | string enum | \[Output Only\] Name of the quota metric. Values: `A2_CPUS`, `AFFINITY_GROUPS`, `AMD_S9300_GPUS`, `AUTOSCALERS`, `BACKEND_BUCKETS`, `BACKEND_SERVICES`, `C2D_CPUS`, `C2_CPUS`, `C3_CPUS`, `COMMITMENTS`, `COMMITTED_A2_CPUS`, `COMMITTED_C2D_CPUS`, `COMMITTED_C2_CPUS`, `COMMITTED_C3_CPUS`, `COMMITTED_CPUS`, `COMMITTED_E2_CPUS`, `COMMITTED_LICENSES`, `COMMITTED_LOCAL_SSD_TOTAL_GB`, `COMMITTED_M3_CPUS`, `COMMITTED_MEMORY_OPTIMIZED_CPUS`, `COMMITTED_N2A_CPUS`, `COMMITTED_N2D_CPUS`, `COMMITTED_N2_CPUS`, `COMMITTED_NVIDIA_A100_80GB_GPUS`, `COMMITTED_NVIDIA_A100_GPUS`, `COMMITTED_NVIDIA_H100_GPUS`, `COMMITTED_NVIDIA_K80_GPUS`, `COMMITTED_NVIDIA_L4_GPUS`, `COMMITTED_NVIDIA_P100_GPUS`, `COMMITTED_NVIDIA_P4_GPUS`, `COMMITTED_NVIDIA_T4_GPUS`, `COMMITTED_NVIDIA_V100_GPUS`, `COMMITTED_T2A_CPUS`, `COMMITTED_T2D_CPUS`, `COMMITTED_Z3_CPUS`, `CPUS`, `CPUS_ALL_REGIONS`, `DISKS_TOTAL_GB`, `E2_CPUS`, `EXTERNAL_MANAGED_FORWARDING_RULES`, `EXTERNAL_NETWORK_LB_FORWARDING_RULES`, `EXTERNAL_PROTOCOL_FORWARDING_RULES`, `EXTERNAL_VPN_GATEWAYS`, `FIREWALLS`, `FORWARDING_RULES`, `GLOBAL_EXTERNAL_MANAGED_BACKEND_SERVICES`, `GLOBAL_EXTERNAL_MANAGED_FORWARDING_RULES`, `GLOBAL_EXTERNAL_PROXY_LB_BACKEND_SERVICES`, `GLOBAL_INTERNAL_ADDRESSES`, `GLOBAL_INTERNAL_MANAGED_BACKEND_SERVICES`, `GLOBAL_INTERNAL_TRAFFIC_DIRECTOR_BACKEND_SERVICES`, `GPUS_ALL_REGIONS`, `HDB_TOTAL_GB`, `HDB_TOTAL_IOPS`, `HDB_TOTAL_THROUGHPUT`, `HEALTH_CHECKS`, `IMAGES`, `INSTANCES`, `INSTANCE_GROUPS`, `INSTANCE_GROUP_MANAGERS`, `INSTANCE_TEMPLATES`, `INTERCONNECTS`, `INTERCONNECT_ATTACHMENTS_PER_REGION`, `INTERCONNECT_ATTACHMENTS_TOTAL_MBPS`, `INTERCONNECT_TOTAL_GBPS`, `INTERNAL_ADDRESSES`, `INTERNAL_TRAFFIC_DIRECTOR_FORWARDING_RULES`, `IN_PLACE_SNAPSHOTS`, `IN_USE_ADDRESSES`, `IN_USE_BACKUP_SCHEDULES`, `IN_USE_MAINTENANCE_WINDOWS`, `IN_USE_SNAPSHOT_SCHEDULES`, `LOCAL_SSD_TOTAL_GB`, `M1_CPUS`, `M2_CPUS`, `M3_CPUS`, `MACHINE_IMAGES`, `N2A_CPUS`, `N2D_CPUS`, `N2_CPUS`, `NETWORKS`, `NETWORK_ATTACHMENTS`, `NETWORK_ENDPOINT_GROUPS`, `NETWORK_FIREWALL_POLICIES`, `NET_LB_SECURITY_POLICIES_PER_REGION`, `NET_LB_SECURITY_POLICY_RULES_PER_REGION`, `NET_LB_SECURITY_POLICY_RULE_ATTRIBUTES_PER_REGION`, `NODE_GROUPS`, `NODE_TEMPLATES`, `NVIDIA_A100_80GB_GPUS`, `NVIDIA_A100_GPUS`, `NVIDIA_K80_GPUS`, `NVIDIA_L4_GPUS`, `NVIDIA_P100_GPUS`, `NVIDIA_P100_VWS_GPUS`, `NVIDIA_P4_GPUS`, `NVIDIA_P4_VWS_GPUS`, `NVIDIA_T4_GPUS`, `NVIDIA_T4_VWS_GPUS`, `NVIDIA_V100_GPUS`, `PACKET_MIRRORINGS`, `PD_EXTREME_TOTAL_PROVISIONED_IOPS`, `PREEMPTIBLE_CPUS`, `PREEMPTIBLE_LOCAL_SSD_GB`, `PREEMPTIBLE_NVIDIA_A100_80GB_GPUS`, `PREEMPTIBLE_NVIDIA_A100_GPUS`, `PREEMPTIBLE_NVIDIA_H100_GPUS`, `PREEMPTIBLE_NVIDIA_K80_GPUS`, `PREEMPTIBLE_NVIDIA_L4_GPUS`, `PREEMPTIBLE_NVIDIA_P100_GPUS`, `PREEMPTIBLE_NVIDIA_P100_VWS_GPUS`, `PREEMPTIBLE_NVIDIA_P4_GPUS`, `PREEMPTIBLE_NVIDIA_P4_VWS_GPUS`, `PREEMPTIBLE_NVIDIA_T4_GPUS`, `PREEMPTIBLE_NVIDIA_T4_VWS_GPUS`, `PREEMPTIBLE_NVIDIA_V100_GPUS`, `PREEMPTIBLE_TPU_LITE_DEVICE_V4`, `PREEMPTIBLE_TPU_LITE_DEVICE_V5`, `PREEMPTIBLE_TPU_LITE_PODSLICE_V5`, `PREEMPTIBLE_TPU_PODSLICE_V4`, `PRIVATE_V6_ACCESS_SUBNETWORKS`, `PSC_ILB_CONSUMER_FORWARDING_RULES_PER_PRODUCER_NETWORK`, `PSC_INTERNAL_LB_FORWARDING_RULES`, `PUBLIC_ADVERTISED_PREFIXES`, `PUBLIC_DELEGATED_PREFIXES`, `QUEUED_RESOURCES`, `REGIONAL_AUTOSCALERS`, `REGIONAL_EXTERNAL_MANAGED_BACKEND_SERVICES`, `REGIONAL_EXTERNAL_NETWORK_LB_BACKEND_SERVICES`, `REGIONAL_INSTANCE_GROUP_MANAGERS`, `REGIONAL_INTERNAL_LB_BACKEND_SERVICES`, `REGIONAL_INTERNAL_MANAGED_BACKEND_SERVICES`, `REGIONAL_INTERNAL_TRAFFIC_DIRECTOR_BACKEND_SERVICES`, `REGION_EXTERNAL_MANAGED_BACKEND_BUCKETS`, `REGION_INTERNAL_MANAGED_BACKEND_BUCKETS`, `RESERVATIONS`, `RESOURCE_POLICIES`, `ROUTERS`, `ROUTES`, `SECURITY_POLICIES`, `SECURITY_POLICIES_PER_REGION`, `SECURITY_POLICY_ADVANCED_RULES_PER_REGION`, `SECURITY_POLICY_CEVAL_RULES`, `SECURITY_POLICY_RULES`, `SECURITY_POLICY_RULES_PER_REGION`, `SERVICE_ATTACHMENTS`, `SNAPSHOTS`, `SSD_TOTAL_GB`, `SSL_CERTIFICATES`, `SSL_POLICIES`, `STATIC_ADDRESSES`, `STATIC_BYOIP_ADDRESSES`, `STATIC_EXTERNAL_IPV6_ADDRESS_RANGES`, `SUBNETWORKS`, `T2A_CPUS`, `T2D_CPUS`, `TARGET_HTTPS_PROXIES`, `TARGET_HTTP_PROXIES`, `TARGET_INSTANCES`, `TARGET_POOLS`, `TARGET_SSL_PROXIES`, `TARGET_TCP_PROXIES`, `TARGET_VPN_GATEWAYS`, `TPU_LITE_DEVICE_V4`, `TPU_LITE_DEVICE_V5`, `TPU_LITE_PODSLICE_V5`, `TPU_PODSLICE_V4`, `URL_MAPS`, `VARIABLE_IPV6_PUBLIC_DELEGATED_PREFIXES`, `VPN_GATEWAYS`, `VPN_TUNNELS`, `XPN_SERVICE_PROJECTS`. |
| `owner` | string | \[Output Only\] Owning resource. This is the resource on which this quota is applied. |
| `usage` | number (double) | \[Output Only\] Current usage of this metric. |

### `Quota` (beta) fields

| Field | Type | Description |
|---|---|---|
| `limit` | number (double) | \[Output Only\] Quota limit for this metric. |
| `metric` | string enum | \[Output Only\] Name of the quota metric. Values: `A2_CPUS`, `AFFINITY_GROUPS`, `AUTOSCALERS`, `BACKEND_BUCKETS`, `BACKEND_SERVICES`, `C2D_CPUS`, `C2_CPUS`, `C3_CPUS`, `COMMITMENTS`, `COMMITTED_A2_CPUS`, `COMMITTED_C2D_CPUS`, `COMMITTED_C2_CPUS`, `COMMITTED_C3_CPUS`, `COMMITTED_CPUS`, `COMMITTED_E2_CPUS`, `COMMITTED_LICENSES`, `COMMITTED_LOCAL_SSD_TOTAL_GB`, `COMMITTED_M3_CPUS`, `COMMITTED_MEMORY_OPTIMIZED_CPUS`, `COMMITTED_N2A_CPUS`, `COMMITTED_N2D_CPUS`, `COMMITTED_N2_CPUS`, `COMMITTED_NVIDIA_A100_80GB_GPUS`, `COMMITTED_NVIDIA_A100_GPUS`, `COMMITTED_NVIDIA_H100_GPUS`, `COMMITTED_NVIDIA_K80_GPUS`, `COMMITTED_NVIDIA_L4_GPUS`, `COMMITTED_NVIDIA_P100_GPUS`, `COMMITTED_NVIDIA_P4_GPUS`, `COMMITTED_NVIDIA_T4_GPUS`, `COMMITTED_NVIDIA_V100_GPUS`, `COMMITTED_T2A_CPUS`, `COMMITTED_T2D_CPUS`, `COMMITTED_Z3_CPUS`, `CPUS`, `CPUS_ALL_REGIONS`, `DISKS_TOTAL_GB`, `E2_CPUS`, `EXTERNAL_MANAGED_FORWARDING_RULES`, `EXTERNAL_NETWORK_LB_FORWARDING_RULES`, `EXTERNAL_PROTOCOL_FORWARDING_RULES`, `EXTERNAL_VPN_GATEWAYS`, `FIREWALLS`, `FORWARDING_RULES`, `GLOBAL_EXTERNAL_MANAGED_BACKEND_SERVICES`, `GLOBAL_EXTERNAL_MANAGED_FORWARDING_RULES`, `GLOBAL_EXTERNAL_PROXY_LB_BACKEND_SERVICES`, `GLOBAL_INTERNAL_ADDRESSES`, `GLOBAL_INTERNAL_MANAGED_BACKEND_SERVICES`, `GLOBAL_INTERNAL_TRAFFIC_DIRECTOR_BACKEND_SERVICES`, `GPUS_ALL_REGIONS`, `HDB_TOTAL_GB`, `HDB_TOTAL_IOPS`, `HDB_TOTAL_THROUGHPUT`, `HEALTH_CHECKS`, `IMAGES`, `INSTANCES`, `INSTANCE_GROUPS`, `INSTANCE_GROUP_MANAGERS`, `INSTANCE_TEMPLATES`, `INTERCONNECTS`, `INTERCONNECT_ATTACHMENTS_PER_REGION`, `INTERCONNECT_ATTACHMENTS_TOTAL_MBPS`, `INTERCONNECT_TOTAL_GBPS`, `INTERNAL_ADDRESSES`, `INTERNAL_TRAFFIC_DIRECTOR_FORWARDING_RULES`, `IN_PLACE_SNAPSHOTS`, `IN_USE_ADDRESSES`, `IN_USE_BACKUP_SCHEDULES`, `IN_USE_SNAPSHOT_SCHEDULES`, `LOCAL_SSD_TOTAL_GB`, `M1_CPUS`, `M2_CPUS`, `M3_CPUS`, `MACHINE_IMAGES`, `N2A_CPUS`, `N2D_CPUS`, `N2_CPUS`, `NETWORKS`, `NETWORK_ATTACHMENTS`, `NETWORK_ENDPOINT_GROUPS`, `NETWORK_FIREWALL_POLICIES`, `NET_LB_SECURITY_POLICIES_PER_REGION`, `NET_LB_SECURITY_POLICY_RULES_PER_REGION`, `NET_LB_SECURITY_POLICY_RULE_ATTRIBUTES_PER_REGION`, `NODE_GROUPS`, `NODE_TEMPLATES`, `NVIDIA_A100_80GB_GPUS`, `NVIDIA_A100_GPUS`, `NVIDIA_K80_GPUS`, `NVIDIA_L4_GPUS`, `NVIDIA_P100_GPUS`, `NVIDIA_P100_VWS_GPUS`, `NVIDIA_P4_GPUS`, `NVIDIA_P4_VWS_GPUS`, `NVIDIA_T4_GPUS`, `NVIDIA_T4_VWS_GPUS`, `NVIDIA_V100_GPUS`, `PACKET_MIRRORINGS`, `PD_EXTREME_TOTAL_PROVISIONED_IOPS`, `PREEMPTIBLE_CPUS`, `PREEMPTIBLE_LOCAL_SSD_GB`, `PREEMPTIBLE_NVIDIA_A100_80GB_GPUS`, `PREEMPTIBLE_NVIDIA_A100_GPUS`, `PREEMPTIBLE_NVIDIA_H100_GPUS`, `PREEMPTIBLE_NVIDIA_K80_GPUS`, `PREEMPTIBLE_NVIDIA_L4_GPUS`, `PREEMPTIBLE_NVIDIA_P100_GPUS`, `PREEMPTIBLE_NVIDIA_P100_VWS_GPUS`, `PREEMPTIBLE_NVIDIA_P4_GPUS`, `PREEMPTIBLE_NVIDIA_P4_VWS_GPUS`, `PREEMPTIBLE_NVIDIA_T4_GPUS`, `PREEMPTIBLE_NVIDIA_T4_VWS_GPUS`, `PREEMPTIBLE_NVIDIA_V100_GPUS`, `PREEMPTIBLE_TPU_LITE_DEVICE_V5`, `PREEMPTIBLE_TPU_LITE_PODSLICE_V5`, `PREEMPTIBLE_TPU_PODSLICE_V4`, `PRIVATE_V6_ACCESS_SUBNETWORKS`, `PSC_ILB_CONSUMER_FORWARDING_RULES_PER_PRODUCER_NETWORK`, `PSC_INTERNAL_LB_FORWARDING_RULES`, `PUBLIC_ADVERTISED_PREFIXES`, `PUBLIC_DELEGATED_PREFIXES`, `REGIONAL_AUTOSCALERS`, `REGIONAL_EXTERNAL_MANAGED_BACKEND_SERVICES`, `REGIONAL_EXTERNAL_NETWORK_LB_BACKEND_SERVICES`, `REGIONAL_INSTANCE_GROUP_MANAGERS`, `REGIONAL_INTERNAL_LB_BACKEND_SERVICES`, `REGIONAL_INTERNAL_MANAGED_BACKEND_SERVICES`, `REGIONAL_INTERNAL_TRAFFIC_DIRECTOR_BACKEND_SERVICES`, `RESERVATIONS`, `RESOURCE_POLICIES`, `ROUTERS`, `ROUTES`, `SECURITY_POLICIES`, `SECURITY_POLICIES_PER_REGION`, `SECURITY_POLICY_ADVANCED_RULES_PER_REGION`, `SECURITY_POLICY_CEVAL_RULES`, `SECURITY_POLICY_RULES`, `SECURITY_POLICY_RULES_PER_REGION`, `SERVICE_ATTACHMENTS`, `SNAPSHOTS`, `SSD_TOTAL_GB`, `SSL_CERTIFICATES`, `SSL_POLICIES`, `STATIC_ADDRESSES`, `STATIC_BYOIP_ADDRESSES`, `STATIC_EXTERNAL_IPV6_ADDRESS_RANGES`, `SUBNETWORKS`, `T2A_CPUS`, `T2D_CPUS`, `TARGET_HTTPS_PROXIES`, `TARGET_HTTP_PROXIES`, `TARGET_INSTANCES`, `TARGET_POOLS`, `TARGET_SSL_PROXIES`, `TARGET_TCP_PROXIES`, `TARGET_VPN_GATEWAYS`, `TPU_LITE_DEVICE_V5`, `TPU_LITE_PODSLICE_V5`, `TPU_PODSLICE_V4`, `URL_MAPS`, `VARIABLE_IPV6_PUBLIC_DELEGATED_PREFIXES`, `VPN_GATEWAYS`, `VPN_TUNNELS`, `XPN_SERVICE_PROJECTS`. |
| `owner` | string | \[Output Only\] Owning resource. This is the resource on which this quota is applied. |
| `usage` | number (double) | \[Output Only\] Current usage of this metric. |

### `QuotaExceededInfo` fields

| Field | Type | Description |
|---|---|---|
| `dimensions` | `map<string, string>` | The map holding related quota dimensions. |
| `futureLimit` | number (double) | Future quota limit being rolled out. The limit's unit depends on the quota type or metric. |
| `limit` | number (double) | Current effective quota limit. The limit's unit depends on the quota type or metric. |
| `limitName` | string | The name of the quota limit. |
| `metricName` | string | The Compute Engine quota metric name. |
| `rolloutStatus` | string enum | Rollout status of the future quota limit. Values: `IN_PROGRESS`, `ROLLOUT_STATUS_UNSPECIFIED`. |

### `RbacPolicy` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the RbacPolicy. |
| `permissions` | `array<Permission>` | The list of permissions. |
| `principals` | `array<Principal>` | The list of principals. |

### `RecoverableSnapshot` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | Optional. An optional description of this resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#recoverableSnapshot for RecoverableSnapshot resources. |
| `name` | string | Output only. Identifier. Name of the recoverable snapshot generated on the deletion of the snapshot. The name will be 1-63 characters long, and comply withRFC1035. Specifically, the name will be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character will be a lowercase letter, and all following characters can be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `originalResource` | RecoverableSnapshotOriginalSnapshot | Output only. Output Only\] The original snapshot resource. |
| `purgeTimestamp` | string | Output only. \[Output Only\] Purge timestamp of recoverable snapshot inRFC3339 text format. |
| `satisfiesPzi` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `status` | string enum | Output only. \[Output Only\] Status of the recoverable snapshot. Values: `CREATING`, `DELETING`, `FAILED`, `READY`, `RECOVERING`, `UNKNOWN`. |

### `RecoverableSnapshotAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, RecoverableSnapshotsScopedList>` | A list of RecoverableSnapshotsScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#recoverableSnapshotAggregatedList for aggregated lists of recoverablesnapshots. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RecoverableSnapshotList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<RecoverableSnapshot>` | A list of RecoverableSnapshots resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#recoverableSnapshotList for lists of recoverablesnapshots. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RecoverableSnapshotOriginalSnapshot` fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | Output only. \[Output Only\] The architecture of the snapshot. Valid values are ARM64 or X86_64. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `autoCreated` | boolean | Output only. \[Output Only\] Set to true if snapshots are automatically created by applying resource policy on the target disk. |
| `chainName` | string | Creates the new snapshot in the snapshot chain labeled with the specified name. The chain name must be 1-63 characters long and comply with RFC1035. This is an uncommon option only for advanced service owners who needs to create separate snapshot chains, for example, for chargeback tracking. When you describe your snapshot resource, this field is visible only if it has a non-empty value. |
| `creationSizeBytes` | string (int64) | Output only. \[Output Only\] Size in bytes of the snapshot at creation time. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deletionTimestamp` | string | Output only. \[Output Only\] Deletion timestamp of snapshot inRFC3339 text format. |
| `description` | string | An optional description of this resource. |
| `diskSizeGb` | string (int64) | Output only. \[Output Only\] Size of the source disk, specified in GB. |
| `downloadBytes` | string (int64) | Output only. \[Output Only\] Number of bytes downloaded to restore a snapshot to a disk. |
| `enableConfidentialCompute` | boolean | Output only. Whether this snapshot is created from a confidential compute mode disk. \[Output Only\]: This field is not set by user, but from source disk. |
| `guestOsFeatures` | `array<GuestOsFeature>` | Output only. \[Output Only\] A list of features to enable on the guest operating system. Applicable only for bootable images. Read Enabling guest operating system features to see a list of available options. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the original snapshot. This identifier is defined by the server. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this snapshot, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a snapshot. |
| `labels` | `map<string, string>` | Labels to apply to this snapshot. These can be later modified by the setLabels method. Label values may be empty. |
| `licenseCodes` | `array<string (int64)>` | Output only. \[Output Only\] Integer license codes indicating which licenses are attached to this snapshot. |
| `licenses` | `array<string>` | Output only. \[Output Only\] A list of public visible licenses that apply to this snapshot. |
| `maxRetentionDays` | integer (int32) | Number of days the snapshot should be retained before being deleted automatically. |
| `name` | string | Name of the original snapshot provided by the client. The name must be 1-63 characters long, and comply with RFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `region` | string | Output only. \[Output Only\] URL of the region where the snapshot resides. Only applicable for regional snapshots. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `snapshotEncryptionKey` | CustomerEncryptionKey | Encrypts the snapshot using acustomer-supplied encryption key. After you encrypt a snapshot using a customer-supplied key, you must provide the same key if you use the snapshot later. For example, you must provide the encryption key when you create a disk from the encrypted snapshot in a future request. Customer-supplied encryption keys do not protect access to metadata of the snapshot. If you do not provide an encryption key when creating the snapshot, then the snapshot will be encrypted using an automatically generated key and you do not need to provide a key to use the snapshot later. |
| `snapshotGroupId` | string | Output only. \[Output Only\] The unique ID of the snapshot group that this snapshot belongs to. The usage of snapshot group feature is restricted. |
| `snapshotGroupName` | string | Output only. \[Output only\] The snapshot group that this snapshot belongs to. The usage of snapshot group feature is restricted. |
| `snapshotType` | string enum | Indicates the type of the snapshot. Valid values are ARCHIVE or STANDARD. Values: `ARCHIVE`, `STANDARD`. |
| `sourceDisk` | string | The source disk used to create this snapshot. |
| `sourceDiskEncryptionKey` | CustomerEncryptionKey | The customer-supplied encryption key of the source disk. Required if the source disk is protected by a customer-supplied encryption key. |
| `sourceDiskForRecoveryCheckpoint` | string | The source disk whose recovery checkpoint will be used to create this snapshot. |
| `sourceDiskId` | string | Output only. \[Output Only\] The ID value of the disk used to create this snapshot |
| `sourceInstantSnapshot` | string | The source instant snapshot used to create this snapshot. |
| `sourceInstantSnapshotEncryptionKey` | CustomerEncryptionKey | Customer provided encryption key when creating Snapshot from Instant Snapshot. |
| `sourceInstantSnapshotId` | string | Output only. \[Output Only\] The unique ID of the instant snapshot used to create this snapshot. This value identifies the exact instant snapshot that was used to create this persistent disk. For example, if you created the persistent disk from an instant snapshot that was later deleted and recreated under the same name, the source instant snapshot ID would identify the exact instant snapshot that was used. |
| `sourceSnapshotSchedulePolicy` | string | Output only. \[Output Only\] URL of the resource policy which created this scheduled snapshot. |
| `sourceSnapshotSchedulePolicyId` | string | Output only. \[Output Only\] ID of the resource policy which created this scheduled snapshot. |
| `storageBytes` | string (int64) | Output only. \[Output Only\] A size of the storage used by the snapshot. |
| `storageBytesStatus` | string enum | Output only. \[Deprecated\] Instead, check the storageBytes field. After snapshot creation, the storageBytesStatus field is alwaysUP_TO_DATE. \[Output Only\] An indicator whether storageBytes is in a stable state or it is being adjusted as a result of shared storage reallocation. This status can either be unset, meaning the snapshot is being created, or UP_TO_DATE, meaning the size of the snapshot is up-to-date. Values: `UPDATING`, `UP_TO_DATE`. |
| `storageLocations` | `array<string>` | Cloud Storage bucket storage location of the snapshot (regional or multi-regional). |

### `RecoverableSnapshotsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `recoverablesnapshots` | `array<RecoverableSnapshot>` | \[Output Only\] A list of recoverablesnapshots contained in this scope. |
| `warning` | object | \[Output Only\] Informational warning which replaces the list of recoverablesnapshots when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `Reference` fields

| Field | Type | Description |
|---|---|---|
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#reference for references. |
| `referenceType` | string | A description of the reference type with no implied semantics. Possible values include: 1. MEMBER_OF |
| `referrer` | string | URL of the resource which refers to the target. |
| `target` | string | URL of the resource to which this reference points. |

### `RegexRewrite` fields

| Field | Type | Description |
|---|---|---|
| `pathPattern` | string | Required. The regular expression used to match against the URL path. It uses RE2 syntax with the following constraints: - Any single character operators - Groups are allowed to have only submatch operator inside - Groups are allowed only without any char repetition, e.g. .\* - Any char repetition, e.g. .\*, is only allowed to be used in a single regex together with: - Empty string operators - Other repetitions - Ranges - Repetitions of ranges - Ranges are only allowed to have: - Character range - Digits range - Symbols listed in characters allowed for ranges |
| `pathSubstitution` | string | Required. Required when path pattern is specified. Used to rewrite matching parts of the path. |

### `Region` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definitions by version: [`DeprecationStatus` (v1, preview)](./compute-3.md#deprecationstatus), [`DeprecationStatus` (beta, alpha)](./compute-3.md#deprecationstatus-beta)) | \[Output Only\] The deprecation status associated with this region. |
| `description` | string | \[Output Only\] Textual description of the resource. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#region for regions. |
| `name` | string | \[Output Only\] Name of the resource. |
| `quotaStatusWarning` | object | Output only. \[Output Only\] Warning of fetching the `quotas` field for this region. This field is populated only if fetching of the `quotas` field fails. |
| `quotaStatusWarning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `quotaStatusWarning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `quotaStatusWarning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `quotaStatusWarning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `quotaStatusWarning.message` | string | \[Output Only\] A human-readable description of the warning code. |
| `quotas` | `array<Quota>` (definitions by version: [`Quota` (v1)](#quota), [`Quota` (beta)](#quota-beta)) | \[Output Only\] Quotas assigned to this region. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `status` | string enum | \[Output Only\] Status of the region, either UP orDOWN. Values: `DOWN`, `UP`. |
| `supportsPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `zones` | `array<string>` | \[Output Only\] A list of zones available in this region, in the form of resource URLs. |

### `Region` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definition for this version: [`DeprecationStatus` (beta, alpha)](./compute-3.md#deprecationstatus-beta)) | \[Output Only\] The deprecation status associated with this region. |
| `description` | string | \[Output Only\] Textual description of the resource. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#region for regions. |
| `name` | string | \[Output Only\] Name of the resource. |
| `quotaStatusWarning` | object | Output only. \[Output Only\] Warning of fetching the `quotas` field for this region. This field is populated only if fetching of the `quotas` field fails. |
| `quotaStatusWarning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `quotaStatusWarning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `quotaStatusWarning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `quotaStatusWarning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `quotaStatusWarning.message` | string | \[Output Only\] A human-readable description of the warning code. |
| `quotas` | `array<Quota>` (definition for this version: [`Quota` (alpha)](#quota-alpha)) | \[Output Only\] Quotas assigned to this region. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `status` | string enum | \[Output Only\] Status of the region, either UP orDOWN. Values: `DOWN`, `UP`. |
| `supportsPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `zones` | `array<string>` | \[Output Only\] A list of zones available in this region, in the form of resource URLs. |

### `Region` (preview) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definition for this version: [`DeprecationStatus` (v1, preview)](./compute-3.md#deprecationstatus)) | \[Output Only\] The deprecation status associated with this region. |
| `description` | string | \[Output Only\] Textual description of the resource. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#region for regions. |
| `name` | string | \[Output Only\] Name of the resource. |
| `quotaStatusWarning` | object | Output only. \[Output Only\] Warning of fetching the `quotas` field for this region. This field is populated only if fetching of the `quotas` field fails. |
| `quotaStatusWarning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `quotaStatusWarning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `quotaStatusWarning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `quotaStatusWarning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `quotaStatusWarning.message` | string | \[Output Only\] A human-readable description of the warning code. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `status` | string enum | \[Output Only\] Status of the region, either UP orDOWN. Values: `DOWN`, `UP`. |
| `supportsPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `zones` | `array<string>` | \[Output Only\] A list of zones available in this region, in the form of resource URLs. |

### `RegionAddressesMoveRequest` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | An optional destination address description if intended to be different from the source. |
| `destinationAddress` | string | The URL of the destination address to move to. This can be a full or partial URL. For example, the following are all valid URLs to a address: - https://www.googleapis.com/compute/v1/projects/project/regions/region/addresses/address - projects/project/regions/region/addresses/address Note that destination project must be different from the source project. So/regions/region/addresses/address is not valid partial url. |

### `RegionAddressesUpdatePublicPtrRequest` fields

| Field | Type | Description |
|---|---|---|
| `ptrDomainName` | string | The public DNS PTR record to be configured for this external IP. |
| `ptrDomainNameTtl` | integer (int32) | The TTL in seconds for public DNS PTR record. |

### `RegionAutoscalerList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Autoscaler>` (definitions by version: [`Autoscaler` (v1, preview, beta)](./compute-1.md#autoscaler), [`Autoscaler` (alpha)](./compute-1.md#autoscaler-alpha)) | A list of Autoscaler resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RegionCommitmentsUpdateReservationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `reservations` | `array<Reservation>` (definitions by version: [`Reservation` (beta)](#reservation-beta), [`Reservation` (alpha)](#reservation-alpha)) | A list of two reservations to transfer GPUs and Local SSD disks between. |

### `RegionDiskTypeList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<DiskType>` (definitions by version: [`DiskType` (v1, preview, beta)](./compute-3.md#disktype), [`DiskType` (alpha)](./compute-3.md#disktype-alpha)) | A list of DiskType resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#regionDiskTypeList for region disk types. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RegionDiskUpdateKmsKeyRequest` fields

| Field | Type | Description |
|---|---|---|
| `kmsKeyName` | string | Optional. The new KMS key to replace the current one on the disk. If empty, the disk will be re-encrypted using the primary version of the disk's current KMS key. The KMS key can be provided in the following formats: - projects/project_id/locations/location/keyRings/key_ring/cryptoKeys/key Where project is the project ID or project number. |

### `RegionDisksAddResourcePoliciesRequest` fields

| Field | Type | Description |
|---|---|---|
| `resourcePolicies` | `array<string>` | Resource policies to be added to this disk. |

### `RegionDisksRemoveResourcePoliciesRequest` fields

| Field | Type | Description |
|---|---|---|
| `resourcePolicies` | `array<string>` | Resource policies to be removed from this disk. |

### `RegionDisksResizeRequest` fields

| Field | Type | Description |
|---|---|---|
| `sizeGb` | string (int64) | The new size of the regional persistent disk, which is specified in GB. |

### `RegionDisksStartAsyncReplicationRequest` fields

| Field | Type | Description |
|---|---|---|
| `asyncSecondaryDisk` | string | The secondary disk to start asynchronous replication to. You can provide this as a partial or full URL to the resource. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/disks/disk - https://www.googleapis.com/compute/v1/projects/project/regions/region/disks/disk - projects/project/zones/zone/disks/disk - projects/project/regions/region/disks/disk - zones/zone/disks/disk - regions/region/disks/disk |

### `RegionInstanceGroupList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Output only. \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<InstanceGroup>` (definitions by version: [`InstanceGroup` (v1, preview, beta)](./compute-5.md#instancegroup), [`InstanceGroup` (alpha)](./compute-5.md#instancegroup-alpha)) | A list of InstanceGroup resources. |
| `kind` | string | Output only. The resource type. |
| `nextPageToken` | string | Output only. \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | Output only. \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RegionInstanceGroupManagerDeleteInstanceConfigReq` fields

| Field | Type | Description |
|---|---|---|
| `names` | `array<string>` | The list of instance names for which we want to delete per-instance configs on this managed instance group. |

### `RegionInstanceGroupManagerList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Output only. Unique identifier for the resource; defined by the server. |
| `items` | `array<InstanceGroupManager>` (definitions by version: [`InstanceGroupManager` (v1, preview)](./compute-5.md#instancegroupmanager), [`InstanceGroupManager` (beta)](./compute-5.md#instancegroupmanager-beta), [`InstanceGroupManager` (alpha)](./compute-5.md#instancegroupmanager-alpha)) | A list of InstanceGroupManager resources. |
| `kind` | string | Output only. The resource type, which is always compute#instanceGroupManagerList for a list of managed instance groups that exist in th regional scope. |
| `nextPageToken` | string | Output only. This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. Server-defined URL for this resource. |
| `warning` | object | Output only. Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RegionInstanceGroupManagerPatchInstanceConfigReq` fields

| Field | Type | Description |
|---|---|---|
| `perInstanceConfigs` | `array<PerInstanceConfig>` | The list of per-instance configurations to insert or patch on this managed instance group. |

### `RegionInstanceGroupManagerResizeRequestsListResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | Output only. Unique identifier for the resource; defined by the server. |
| `items` | `array<InstanceGroupManagerResizeRequest>` (definitions by version: [`InstanceGroupManagerResizeRequest` (v1, preview)](./compute-5.md#instancegroupmanagerresizerequest), [`InstanceGroupManagerResizeRequest` (beta)](./compute-6.md#instancegroupmanagerresizerequest-beta), [`InstanceGroupManagerResizeRequest` (alpha)](./compute-5.md#instancegroupmanagerresizerequest-alpha)) | A list of Resize Request resources. |
| `kind` | string | Output only. Type of the resource. Alwayscompute#regionInstanceGroupManagerResizeRequestList for a list of Resize Requests. |
| `nextPageToken` | string | Output only. This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. Unreachable resources. |
| `warning` | object | Output only. Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RegionInstanceGroupManagerUpdateInstanceConfigReq` fields

| Field | Type | Description |
|---|---|---|
| `perInstanceConfigs` | `array<PerInstanceConfig>` | The list of per-instance configurations to insert or patch on this managed instance group. |

### `RegionInstanceGroupManagersAbandonInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<string>` | The URLs of one or more instances to abandon. This can be a full URL or a partial URL, such as zones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |

### `RegionInstanceGroupManagersAdoptInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<PerInstanceConfig>` | The list of per-instance configs specifying instances to adopt. |

### `RegionInstanceGroupManagersApplyUpdatesRequest` fields

| Field | Type | Description |
|---|---|---|
| `allInstances` | boolean | Flag to update all instances instead of specified list of "instances". If the flag is set to true then the instances may not be specified in the request. |
| `instances` | `array<string>` | The list of URLs of one or more instances for which you want to apply updates. Each URL can be a full URL or a partial URL, such aszones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |
| `minimalAction` | string enum | The minimal action that you want to perform on each instance during the update: - REPLACE: At minimum, delete the instance and create it again. - RESTART: Stop the instance and start it again. - REFRESH: Do not stop the instance and limit disruption as much as possible. - NONE: Do not disrupt the instance at all. By default, the minimum action is NONE. If your update requires a more disruptive action than you set with this flag, the necessary action is performed to execute the update. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`. |
| `mostDisruptiveAllowedAction` | string enum | The most disruptive action that you want to perform on each instance during the update: - REPLACE: Delete the instance and create it again. - RESTART: Stop the instance and start it again. - REFRESH: Do not stop the instance and limit disruption as much as possible. - NONE: Do not disrupt the instance at all. By default, the most disruptive allowed action is REPLACE. If your update requires a more disruptive action than you set with this flag, the update request will fail. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`. |

### `RegionInstanceGroupManagersApplyUpdatesRequest` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `allInstances` | boolean | Flag to update all instances instead of specified list of "instances". If the flag is set to true then the instances may not be specified in the request. |
| `allowedActions` | `array<string enum>` | Actions that are allowed to update instances within MIG. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `instances` | `array<string>` | The list of URLs of one or more instances for which you want to apply updates. Each URL can be a full URL or a partial URL, such aszones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |
| `maximalAction` | string enum | The maximal action that should be performed on the instances. By default REPLACE. This field is deprecated, please use most_disruptive_allowed_action. REST JSON field name of the replacement (a separate field with its own type; see its row): `mostDisruptiveAllowedAction` (`most_disruptive_allowed_action` in the description). Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `minimalAction` | string enum | The minimal action that you want to perform on each instance during the update: - REPLACE: At minimum, delete the instance and create it again. - RESTART: Stop the instance and start it again. - REFRESH: Do not stop the instance and limit disruption as much as possible. - NONE: Do not disrupt the instance at all. By default, the minimum action is NONE. If your update requires a more disruptive action than you set with this flag, the necessary action is performed to execute the update. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `mostDisruptiveAllowedAction` | string enum | The most disruptive action that you want to perform on each instance during the update: - REPLACE: Delete the instance and create it again. - RESTART: Stop the instance and start it again. - REFRESH: Do not stop the instance and limit disruption as much as possible. - NONE: Do not disrupt the instance at all. By default, the most disruptive allowed action is REPLACE. If your update requires a more disruptive action than you set with this flag, the update request will fail. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |

### `RegionInstanceGroupManagersApplyUpdatesRequest` (preview) fields

| Field | Type | Description |
|---|---|---|
| `allInstances` | boolean | Flag to update all instances instead of specified list of "instances". If the flag is set to true then the instances may not be specified in the request. |
| `allowedActions` | `array<string enum>` | Actions that are allowed to update instances within MIG. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `instances` | `array<string>` | The list of URLs of one or more instances for which you want to apply updates. Each URL can be a full URL or a partial URL, such aszones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |
| `minimalAction` | string enum | The minimal action that you want to perform on each instance during the update: - REPLACE: At minimum, delete the instance and create it again. - RESTART: Stop the instance and start it again. - REFRESH: Do not stop the instance and limit disruption as much as possible. - NONE: Do not disrupt the instance at all. By default, the minimum action is NONE. If your update requires a more disruptive action than you set with this flag, the necessary action is performed to execute the update. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |
| `mostDisruptiveAllowedAction` | string enum | The most disruptive action that you want to perform on each instance during the update: - REPLACE: Delete the instance and create it again. - RESTART: Stop the instance and start it again. - REFRESH: Do not stop the instance and limit disruption as much as possible. - NONE: Do not disrupt the instance at all. By default, the most disruptive allowed action is REPLACE. If your update requires a more disruptive action than you set with this flag, the update request will fail. Values: `NONE`, `REFRESH`, `REPLACE`, `RESTART`, `RESTART_IN_PLACE`. |

### `RegionInstanceGroupManagersCreateInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<PerInstanceConfig>` | \[Required\] List of specifications of per-instance configs. |

### `RegionInstanceGroupManagersDeleteInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<string>` | The URLs of one or more instances to delete. This can be a full URL or a partial URL, such as zones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |
| `skipInstancesOnValidationError` | boolean | Specifies whether the request should proceed despite the inclusion of instances that are not members of the group or that are already in the process of being deleted or abandoned. If this field is set to `false` and such an instance is specified in the request, the operation fails. The operation always fails if the request contains a malformed instance URL or a reference to an instance that exists in a zone or region other than the group's zone or region. |

### `RegionInstanceGroupManagersListErrorsResponse` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<InstanceManagedByIgmError>` | \[Output Only\] The list of errors of the managed instance group. |
| `nextPageToken` | string | Output only. \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |

### `RegionInstanceGroupManagersListInstanceConfigsResp` fields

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

### `RegionInstanceGroupManagersListInstancesResponse` fields

| Field | Type | Description |
|---|---|---|
| `managedInstances` | `array<ManagedInstance>` (definitions by version: [`ManagedInstance` (v1, preview)](./compute-8.md#managedinstance), [`ManagedInstance` (beta)](./compute-8.md#managedinstance-beta), [`ManagedInstance` (alpha)](./compute-8.md#managedinstance-alpha)) | A list of managed instances. |
| `nextPageToken` | string | Output only. \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |

### `RegionInstanceGroupManagersRecreateRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<string>` | The URLs of one or more instances to recreate. This can be a full URL or a partial URL, such as zones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |

### `RegionInstanceGroupManagersResizeAdvancedRequest` fields

| Field | Type | Description |
|---|---|---|
| `noCreationRetries` | boolean | If this flag is true, the managed instance group attempts to create all instances initiated by this resize request only once. If there is an error during creation, the managed instance group does not retry create this instance, and we will decrease the targetSize of the request instead. If the flag is false, the group attempts to recreate each instance continuously until it succeeds. This flag matters only in the first attempt of creation of an instance. After an instance is successfully created while this flag is enabled, the instance behaves the same way as all the other instances created with a regular resize request. In particular, if a running instance dies unexpectedly at a later time and needs to be recreated, this mode does not affect the recreation behavior in that scenario. This flag is applicable only to the current resize request. It does not influence other resize requests in any way. You can see which instances ar being created in which mode by calling the get or listManagedInstances API. |
| `targetSize` | integer (int32) | The number of running instances that the managed instance group should maintain at any given time. The group automatically adds or removes instances to maintain the number of instances specified by this parameter. |

### `RegionInstanceGroupManagersResizeAdvancedRequest` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `noCreationRetries` | boolean | If this flag is true, the managed instance group attempts to create all instances initiated by this resize request only once. If there is an error during creation, the managed instance group does not retry create this instance, and we will decrease the targetSize of the request instead. If the flag is false, the group attempts to recreate each instance continuously until it succeeds. This flag matters only in the first attempt of creation of an instance. After an instance is successfully created while this flag is enabled, the instance behaves the same way as all the other instances created with a regular resize request. In particular, if a running instance dies unexpectedly at a later time and needs to be recreated, this mode does not affect the recreation behavior in that scenario. This flag is applicable only to the current resize request. It does not influence other resize requests in any way. You can see which instances ar being created in which mode by calling the get or listManagedInstances API. |
| `scaleInProtection` | boolean | If this flag is enabled within a request to decrease a MIG's target size, then the MIG declines that request. |
| `targetSize` | integer (int32) | The number of running instances that the managed instance group should maintain at any given time. The group automatically adds or removes instances to maintain the number of instances specified by this parameter. |

### `RegionInstanceGroupManagersResumeInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<string>` | The URLs of one or more instances to resume. This can be a full URL or a partial URL, such as zones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |

### `RegionInstanceGroupManagersSetAutoHealingRequest` fields

| Field | Type | Description |
|---|---|---|
| `autoHealingPolicies` | `array<InstanceGroupManagerAutoHealingPolicy>` (definitions by version: [`InstanceGroupManagerAutoHealingPolicy` (v1, preview, beta)](./compute-5.md#instancegroupmanagerautohealingpolicy), [`InstanceGroupManagerAutoHealingPolicy` (alpha)](./compute-5.md#instancegroupmanagerautohealingpolicy-alpha)) | — |

### `RegionInstanceGroupManagersSetTargetPoolsRequest` fields

| Field | Type | Description |
|---|---|---|
| `fingerprint` | string (byte) | Fingerprint of the target pools information, which is a hash of the contents. This field is used for optimistic locking when you update the target pool entries. This field is optional. |
| `targetPools` | `array<string>` | The URL of all TargetPool resources to which instances in theinstanceGroup field are added. The target pools automatically apply to all of the instances in the managed instance group. |

### `RegionInstanceGroupManagersSetTemplateRequest` fields

| Field | Type | Description |
|---|---|---|
| `instanceTemplate` | string | URL of the InstanceTemplate resource from which all new instances will be created. |

### `RegionInstanceGroupManagersStartInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<string>` | The URLs of one or more instances to start. This can be a full URL or a partial URL, such as zones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |

### `RegionInstanceGroupManagersStopInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `forceStop` | boolean | If this flag is set to true, the Instance Group Manager will proceed to stop the instances, skipping initialization on them. |
| `instances` | `array<string>` | The URLs of one or more instances to stop. This can be a full URL or a partial URL, such as zones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |

### `RegionInstanceGroupManagersSuspendInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `forceSuspend` | boolean | If this flag is set to true, the Instance Group Manager will proceed to suspend the instances, skipping initialization on them. |
| `instances` | `array<string>` | The URLs of one or more instances to suspend. This can be a full URL or a partial URL, such as zones/\[ZONE\]/instances/\[INSTANCE_NAME\]. |

### `RegionInstanceGroupsListInstances` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Output only. \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<InstanceWithNamedPorts>` | A list of InstanceWithNamedPorts resources. |
| `kind` | string | Output only. The resource type. |
| `nextPageToken` | string | Output only. \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | Output only. \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RegionInstanceGroupsListInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `instanceState` | string enum | Instances in which state should be returned. Valid options are: 'ALL', 'RUNNING'. By default, it lists all instances. Values: `ALL`, `RUNNING`. |
| `portName` | string | Name of port user is interested in. It is optional. If it is set, only information about this ports will be returned. If it is not set, all the named ports will be returned. Always lists all instances. |

### `RegionInstanceGroupsSetNamedPortsRequest` fields

| Field | Type | Description |
|---|---|---|
| `fingerprint` | string (byte) | The fingerprint of the named ports information for this instance group. Use this optional property to prevent conflicts when multiple users change the named ports settings concurrently. Obtain the fingerprint with theinstanceGroups.get method. Then, include the fingerprint in your request to ensure that you do not overwrite changes that were applied from another concurrent request. |
| `namedPorts` | `array<NamedPort>` | The list of named ports to set for this instance group. |

### `RegionList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Region>` (definitions by version: [`Region` (v1, beta)](./compute-10.md#region), [`Region` (preview)](./compute-10.md#region-preview), [`Region` (alpha)](./compute-10.md#region-alpha)) | A list of Region resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#regionList for lists of regions. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RegionNetworkEndpointGroupsAttachEndpointsRequest` fields

| Field | Type | Description |
|---|---|---|
| `networkEndpoints` | `array<NetworkEndpoint>` | The list of network endpoints to be attached. |

### `RegionNetworkEndpointGroupsDetachEndpointsRequest` fields

| Field | Type | Description |
|---|---|---|
| `networkEndpoints` | `array<NetworkEndpoint>` | The list of network endpoints to be detached. |

### `RegionNetworkFirewallPoliciesGetEffectiveFirewallsResponse` fields

| Field | Type | Description |
|---|---|---|
| `firewallPolicys` | `array<RegionNetworkFirewallPoliciesGetEffectiveFirewallsResponseEffectiveFirewallPolicy>` | Output only. \[Output only\] Effective firewalls from firewall policy. It applies to Regional Network Firewall Policies in the specified region, Global Network Firewall Policies and Hierachial Firewall Policies which are associated with the network. |
| `firewalls` | `array<Firewall>` (definitions by version: [`Firewall` (v1, preview)](./compute-3.md#firewall), [`Firewall` (beta)](./compute-3.md#firewall-beta), [`Firewall` (alpha)](./compute-3.md#firewall-alpha)) | Effective firewalls on the network. |

### `RegionNetworkFirewallPoliciesGetEffectiveFirewallsResponseEffectiveFirewallPolicy` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Output only. \[Output Only\] The display name of the firewall policy. |
| `name` | string | Output only. \[Output Only\] The name of the firewall policy. |
| `packetMirroringRules` | `array<FirewallPolicyRule>` | Output only. \[Output only\] The packet mirroring rules that apply to the network. |
| `priority` | integer (int32) | Output only. \[Output only\] Priority of firewall policy association. Not applicable for type=HIERARCHY. |
| `rules` | `array<FirewallPolicyRule>` | Output only. \[Output only\] The rules that apply to the network. |
| `type` | string enum | Output only. \[Output Only\] The type of the firewall policy. Can be one of HIERARCHY, NETWORK, NETWORK_REGIONAL, SYSTEM_GLOBAL, SYSTEM_REGIONAL. Values: `HIERARCHY`, `NETWORK`, `NETWORK_REGIONAL`, `SYSTEM_GLOBAL`, `SYSTEM_REGIONAL`, `UNSPECIFIED`. |

### `RegionSetLabelsRequest` fields

| Field | Type | Description |
|---|---|---|
| `labelFingerprint` | string (byte) | The fingerprint of the previous set of labels for this resource, used to detect conflicts. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels. Make a get() request to the resource to get the latest fingerprint. |
| `labels` | `map<string, string>` | The labels to set for this resource. |

### `RegionSetPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `bindings` | `array<Binding>` | Flatten Policy to create a backwacd compatible wire-format. Deprecated. Use 'policy' to specify bindings. |
| `etag` | string (byte) | Flatten Policy to create a backward compatible wire-format. Deprecated. Use 'policy' to specify the etag. |
| `policy` | Policy | REQUIRED: The complete policy to be applied to the 'resource'. The size of the policy is limited to a few 10s of KB. An empty policy is in general a valid policy but certain services (like Projects) might reject them. |

### `RegionSnapshotUpdateKmsKeyRequest` fields

| Field | Type | Description |
|---|---|---|
| `kmsKeyName` | string | Optional. The new KMS key to replace the current one on the snapshot. If empty, the snapshot will be re-encrypted using the primary version of the snapshot's current KMS key. The KMS key can be provided in the following formats: - projects/project_id/locations/region/keyRings/region/cryptoKeys/key |

### `RegionTargetHttpsProxiesSetSslCertificatesRequest` fields

| Field | Type | Description |
|---|---|---|
| `sslCertificates` | `array<string>` | New set of SslCertificate resources to associate with this TargetHttpsProxy resource. |

### `RegionUrlMapsValidateRequest` fields

| Field | Type | Description |
|---|---|---|
| `resource` | UrlMap (definitions by version: [`UrlMap` (v1, beta, alpha)](./compute-14.md#urlmap), [`UrlMap` (preview)](./compute-14.md#urlmap-preview)) | Content of the UrlMap to be validated. |

### `RegionWaitForReplicationCatchUpRequest` fields

| Field | Type | Description |
|---|---|---|
| `maxWaitDuration` | string (google-duration) | — |

### `ReliabilityRisk` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp in RFC3339 text format. |
| `description` | string | An optional textual description of the resource; provided when the resource is created. |
| `details` | RiskDetails | \[Output Only\] Details of the reliability risk resource |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#reliabilityRisk for reliability risks. |
| `name` | string | Name of the resource. The name must be 1-63 characters long and comply with RFC1035. |
| `recommendation` | RiskRecommendation | The recommendation to mitigate the risk. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |

### `ReliabilityRisksListResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | \[Output Only\] An ETag of the resource. |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<ReliabilityRisk>` | A list of ReliabilityRisk resources. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ReplicationDetails` fields

| Field | Type | Description |
|---|---|---|
| `lastReplicationTime` | string (google-datetime) | Output only. The last sync time of the device pair. |
| `secondsSinceLastReplication` | string (int64) | Output only. Replication lag in seconds. This will only be populated if device is in replicating state. Note that the value is calculated sometime during request processing and at the instant the client receives the response, the current replication_lag may have changed. |

### `ReplicationDiskPair` fields

| Field | Type | Description |
|---|---|---|
| `primaryDisk` | string | Output only. URL of the primary disk. |
| `secondaryDisk` | string | Output only. URL of the secondary disk. |

### `RequestMirrorPolicy` fields

| Field | Type | Description |
|---|---|---|
| `backendService` | string | The full or partial URL to the BackendService resource being mirrored to. The backend service configured for a mirroring policy must reference backends that are of the same type as the original backend service matched in the URL map. Serverless NEG backends are not currently supported as a mirrored backend service. |
| `mirrorPercent` | number (double) | The percentage of requests to be mirrored to `backend_service`. |

### `Reservation` fields

| Field | Type | Description |
|---|---|---|
| `advancedDeploymentControl` | ReservationAdvancedDeploymentControl | Advanced control for cluster management, applicable only to DENSE deployment type reservations. |
| `aggregateReservation` | AllocationAggregateReservation (definitions by version: [`AllocationAggregateReservation` (v1)](./compute-1.md#allocationaggregatereservation), [`AllocationAggregateReservation` (preview)](./compute-1.md#allocationaggregatereservation-preview)) | Reservation for aggregated resources, providing shape flexibility. |
| `commitment` | string | Output only. \[Output Only\] Full or partial URL to a parent commitment. This field displays for reservations that are tied to a commitment. |
| `confidentialComputeType` | string enum | — Values: `CONFIDENTIAL_COMPUTE_TYPE_BMSAI`, `CONFIDENTIAL_COMPUTE_TYPE_TDX`, `CONFIDENTIAL_COMPUTE_TYPE_UNSPECIFIED`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deleteAfterDuration` | Duration | Duration time relative to reservation creation when Compute Engine will automatically delete this resource. |
| `deleteAtTime` | string | Absolute time in future when the reservation will be auto-deleted by Compute Engine. Timestamp is represented inRFC3339 text format. |
| `deploymentType` | string enum | Specifies the deployment strategy for this reservation. Values: `DENSE`, `DEPLOYMENT_TYPE_UNSPECIFIED`. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `earlyAccessMaintenance` | string enum | Indicates the early access maintenance for the reservation. If this field is absent or set to NO_EARLY_ACCESS, the reservation is not enrolled in early access maintenance and the standard notice applies. Values: `NO_EARLY_ACCESS`, `WAVE1`, `WAVE2`. |
| `enableEmergentMaintenance` | boolean | Indicates whether Compute Engine allows unplanned maintenance for your VMs; for example, to fix hardware errors. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#reservations for reservations. |
| `linkedCommitments` | `array<string>` | Output only. \[Output Only\] Full or partial URL to parent commitments. This field displays for reservations that are tied to multiple commitments. |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | ReservationParams | Input only. Additional params passed with the request, but not persisted as part of resource payload. |
| `protectionTier` | string enum | Protection tier for the workload which specifies the workload expectations in the event of infrastructure failures at data center (e.g. power and/or cooling failures). Values: `CAPACITY_OPTIMIZED`, `PROTECTION_TIER_UNSPECIFIED`, `STANDARD`. |
| `reservationSharingPolicy` | AllocationReservationSharingPolicy | Specify the reservation sharing policy. If unspecified, the reservation will not be shared with Google Cloud managed services. |
| `resourceMetadata` | ResourceMetadata | Output only. \[Output Only\] Contains standard resource metadata for an Allocation resource. It is populated for each instance of the Allocation resource, and includes the api_version the instance was retrieved through, and its canonical resource_type name. |
| `resourcePolicies` | `map<string, string>` | Resource policies to be added to this reservation. The key is defined by user, and the value is resource policy url. This is to define placement policy with reservation. |
| `resourceStatus` | AllocationResourceStatus (definitions by version: [`AllocationResourceStatus` (v1, beta)](./compute-1.md#allocationresourcestatus), [`AllocationResourceStatus` (preview)](./compute-1.md#allocationresourcestatus-preview)) | Output only. \[Output Only\] Status information for Reservation resource. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `schedulingType` | string enum | The type of maintenance for the reservation. Values: `GROUPED`, `GROUP_MAINTENANCE_TYPE_UNSPECIFIED`, `INDEPENDENT`. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `shareSettings` | ShareSettings (definition for this version: [`ShareSettings` (v1, preview)](./compute-12.md#sharesettings)) | Specify share-settings to create a shared reservation. This property is optional. For more information about the syntax and options for this field and its subfields, see the guide for creating a shared reservation. |
| `specificReservation` | AllocationSpecificSKUReservation | Reservation for instances with specific machine shapes. |
| `specificReservationRequired` | boolean | Indicates whether the reservation can be consumed by VMs with affinity for "any" reservation. If the field is set, then only VMs that target the reservation by name can consume from this reservation. |
| `status` | string enum | Output only. \[Output Only\] The status of the reservation. - CREATING: Reservation resources are being allocated. - READY: Reservation resources have been allocated, and the reservation is ready for use. - DELETING: Reservation deletion is in progress. - UPDATING: Reservation update is in progress. Values: `CREATING`, `DELETING`, `INVALID`, `READY`, `UPDATING`. |
| `zone` | string | Zone in which the reservation resides. A zone must be provided if the reservation is created within a commitment. |

### `Reservation` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `advancedDeploymentControl` | ReservationAdvancedDeploymentControl | Advanced control for cluster management, applicable only to DENSE deployment type reservations. |
| `aggregateReservation` | AllocationAggregateReservation (definition for this version: [`AllocationAggregateReservation` (alpha)](./compute-1.md#allocationaggregatereservation-alpha)) | Reservation for aggregated resources, providing shape flexibility. |
| `commitment` | string | Output only. \[Output Only\] Full or partial URL to a parent commitment. This field displays for reservations that are tied to a commitment. |
| `confidentialComputeType` | string enum | — Values: `CONFIDENTIAL_COMPUTE_TYPE_BMSAI`, `CONFIDENTIAL_COMPUTE_TYPE_TDX`, `CONFIDENTIAL_COMPUTE_TYPE_UNSPECIFIED`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deleteAfterDuration` | Duration | Duration time relative to reservation creation when Compute Engine will automatically delete this resource. |
| `deleteAtTime` | string | Absolute time in future when the reservation will be auto-deleted by Compute Engine. Timestamp is represented inRFC3339 text format. |
| `deploymentType` | string enum | Specifies the deployment strategy for this reservation. Values: `DENSE`, `DEPLOYMENT_TYPE_UNSPECIFIED`, `FLEXIBLE`. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `earlyAccessMaintenance` | string enum | Indicates the early access maintenance for the reservation. If this field is absent or set to NO_EARLY_ACCESS, the reservation is not enrolled in early access maintenance and the standard notice applies. Values: `NO_EARLY_ACCESS`, `WAVE1`, `WAVE2`. |
| `enableEmergentMaintenance` | boolean | Indicates whether Compute Engine allows unplanned maintenance for your VMs; for example, to fix hardware errors. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#reservations for reservations. |
| `linkedCommitments` | `array<string>` | Output only. \[Output Only\] Full or partial URL to parent commitments. This field displays for reservations that are tied to multiple commitments. |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | ReservationParams | Input only. Additional params passed with the request, but not persisted as part of resource payload. |
| `protectionTier` | string enum | Protection tier for the workload which specifies the workload expectations in the event of infrastructure failures at data center (e.g. power and/or cooling failures). Values: `CAPACITY_OPTIMIZED`, `PROTECTION_TIER_UNSPECIFIED`, `STANDARD`. |
| `reservationMode` | string enum | Output only. \[Output only\] Indicates the reservation mode of the reservation. Values: `CALENDAR`, `DEFAULT`, `RESERVATION_MODE_UNSPECIFIED`. |
| `reservationSharingPolicy` | AllocationReservationSharingPolicy | Specify the reservation sharing policy. If unspecified, the reservation will not be shared with Google Cloud managed services. |
| `resourcePolicies` | `map<string, string>` | Resource policies to be added to this reservation. The key is defined by user, and the value is resource policy url. This is to define placement policy with reservation. |
| `resourceStatus` | AllocationResourceStatus (definition for this version: [`AllocationResourceStatus` (alpha)](./compute-1.md#allocationresourcestatus-alpha)) | Output only. \[Output Only\] Status information for Reservation resource. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `schedulingType` | string enum | The type of maintenance for the reservation. Values: `GROUPED`, `GROUP_MAINTENANCE_TYPE_UNSPECIFIED`, `INDEPENDENT`. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `shareSettings` | ShareSettings (definition for this version: [`ShareSettings` (beta, alpha)](./compute-12.md#sharesettings-beta)) | Specify share-settings to create a shared reservation. This property is optional. For more information about the syntax and options for this field and its subfields, see the guide for creating a shared reservation. |
| `specificReservation` | AllocationSpecificSKUReservation | Reservation for instances with specific machine shapes. |
| `specificReservationRequired` | boolean | Indicates whether the reservation can be consumed by VMs with affinity for "any" reservation. If the field is set, then only VMs that target the reservation by name can consume from this reservation. |
| `status` | string enum | Output only. \[Output Only\] The status of the reservation. - CREATING: Reservation resources are being allocated. - READY: Reservation resources have been allocated, and the reservation is ready for use. - DELETING: Reservation deletion is in progress. - UPDATING: Reservation update is in progress. Values: `CREATING`, `DELETING`, `INVALID`, `READY`, `UPDATING`. |
| `zone` | string | Zone in which the reservation resides. A zone must be provided if the reservation is created within a commitment. |

### `Reservation` (beta) fields

| Field | Type | Description |
|---|---|---|
| `advancedDeploymentControl` | ReservationAdvancedDeploymentControl | Advanced control for cluster management, applicable only to DENSE deployment type reservations. |
| `aggregateReservation` | AllocationAggregateReservation (definition for this version: [`AllocationAggregateReservation` (beta)](./compute-1.md#allocationaggregatereservation-beta)) | Reservation for aggregated resources, providing shape flexibility. |
| `commitment` | string | Output only. \[Output Only\] Full or partial URL to a parent commitment. This field displays for reservations that are tied to a commitment. |
| `confidentialComputeType` | string enum | — Values: `CONFIDENTIAL_COMPUTE_TYPE_BMSAI`, `CONFIDENTIAL_COMPUTE_TYPE_TDX`, `CONFIDENTIAL_COMPUTE_TYPE_UNSPECIFIED`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deleteAfterDuration` | Duration | Duration time relative to reservation creation when Compute Engine will automatically delete this resource. |
| `deleteAtTime` | string | Absolute time in future when the reservation will be auto-deleted by Compute Engine. Timestamp is represented inRFC3339 text format. |
| `deploymentType` | string enum | Specifies the deployment strategy for this reservation. Values: `DENSE`, `DEPLOYMENT_TYPE_UNSPECIFIED`, `FLEXIBLE`. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `earlyAccessMaintenance` | string enum | Indicates the early access maintenance for the reservation. If this field is absent or set to NO_EARLY_ACCESS, the reservation is not enrolled in early access maintenance and the standard notice applies. Values: `NO_EARLY_ACCESS`, `WAVE1`, `WAVE2`. |
| `enableEmergentMaintenance` | boolean | Indicates whether Compute Engine allows unplanned maintenance for your VMs; for example, to fix hardware errors. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#reservations for reservations. |
| `linkedCommitments` | `array<string>` | Output only. \[Output Only\] Full or partial URL to parent commitments. This field displays for reservations that are tied to multiple commitments. |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | ReservationParams | Input only. Additional params passed with the request, but not persisted as part of resource payload. |
| `protectionTier` | string enum | Protection tier for the workload which specifies the workload expectations in the event of infrastructure failures at data center (e.g. power and/or cooling failures). Values: `CAPACITY_OPTIMIZED`, `PROTECTION_TIER_UNSPECIFIED`, `STANDARD`. |
| `reservationMode` | string enum | Output only. \[Output only\] Indicates the reservation mode of the reservation. Values: `CALENDAR`, `DEFAULT`, `RESERVATION_MODE_UNSPECIFIED`. |
| `reservationSharingPolicy` | AllocationReservationSharingPolicy | Specify the reservation sharing policy. If unspecified, the reservation will not be shared with Google Cloud managed services. |
| `resourcePolicies` | `map<string, string>` | Resource policies to be added to this reservation. The key is defined by user, and the value is resource policy url. This is to define placement policy with reservation. |
| `resourceStatus` | AllocationResourceStatus (definition for this version: [`AllocationResourceStatus` (v1, beta)](./compute-1.md#allocationresourcestatus)) | Output only. \[Output Only\] Status information for Reservation resource. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `schedulingType` | string enum | The type of maintenance for the reservation. Values: `GROUPED`, `GROUP_MAINTENANCE_TYPE_UNSPECIFIED`, `INDEPENDENT`. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `shareSettings` | ShareSettings (definition for this version: [`ShareSettings` (beta, alpha)](./compute-12.md#sharesettings-beta)) | Specify share-settings to create a shared reservation. This property is optional. For more information about the syntax and options for this field and its subfields, see the guide for creating a shared reservation. |
| `specificReservation` | AllocationSpecificSKUReservation | Reservation for instances with specific machine shapes. |
| `specificReservationRequired` | boolean | Indicates whether the reservation can be consumed by VMs with affinity for "any" reservation. If the field is set, then only VMs that target the reservation by name can consume from this reservation. |
| `status` | string enum | Output only. \[Output Only\] The status of the reservation. - CREATING: Reservation resources are being allocated. - READY: Reservation resources have been allocated, and the reservation is ready for use. - DELETING: Reservation deletion is in progress. - UPDATING: Reservation update is in progress. Values: `CREATING`, `DELETING`, `INVALID`, `READY`, `UPDATING`. |
| `zone` | string | Zone in which the reservation resides. A zone must be provided if the reservation is created within a commitment. |

### `ReservationAdvancedDeploymentControl` fields

| Field | Type | Description |
|---|---|---|
| `reservationOperationalMode` | string enum | Indicates chosen reservation operational mode for the reservation. Values: `ALL_CAPACITY`, `HIGHLY_AVAILABLE_CAPACITY`, `RESERVATION_OPERATIONAL_MODE_UNSPECIFIED`. |

### `ReservationAffinity` fields

| Field | Type | Description |
|---|---|---|
| `consumeReservationType` | string enum | Specifies the type of reservation from which this instance can consume resources: ANY_RESERVATION (default),SPECIFIC_RESERVATION, or NO_RESERVATION. See Consuming reserved instances for examples. Values: `ANY_RESERVATION`, `NO_RESERVATION`, `SPECIFIC_RESERVATION`, `UNSPECIFIED`. |
| `key` | string | Corresponds to the label key of a reservation resource. To target aSPECIFIC_RESERVATION by name, specifygoogleapis.com/reservation-name as the key and specify the name of your reservation as its value. |
| `values` | `array<string>` | Corresponds to the label values of a reservation resource. This can be either a name to a reservation in the same project or "projects/different-project/reservations/some-reservation-name" to target a shared reservation in the same zone but in a different project. |

### `ReservationAffinity` (beta) fields

| Field | Type | Description |
|---|---|---|
| `consumeReservationType` | string enum | Specifies the type of reservation from which this instance can consume resources: ANY_RESERVATION (default),SPECIFIC_RESERVATION, or NO_RESERVATION. See Consuming reserved instances for examples. Values: `ANY_RESERVATION`, `ANY_RESERVATION_THEN_FAIL`, `NO_RESERVATION`, `SPECIFIC_RESERVATION`, `SPECIFIC_THEN_ANY_RESERVATION`, `SPECIFIC_THEN_NO_RESERVATION`, `UNSPECIFIED`. |
| `key` | string | Corresponds to the label key of a reservation resource. To target aSPECIFIC_RESERVATION by name, specifygoogleapis.com/reservation-name as the key and specify the name of your reservation as its value. |
| `values` | `array<string>` | Corresponds to the label values of a reservation resource. This can be either a name to a reservation in the same project or "projects/different-project/reservations/some-reservation-name" to target a shared reservation in the same zone but in a different project. |

### `ReservationAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, ReservationsScopedList>` | A list of Allocation resources. |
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

### `ReservationBlock` fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | Output only. \[Output Only\] The number of resources that are allocated in this reservation block. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `healthInfo` | ReservationBlockHealthInfo | Output only. \[Output Only\] Health information for the reservation block. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `inUseCount` | integer (int32) | Output only. \[Output Only\] The number of instances that are currently in use on this reservation block. |
| `inUseHostCount` | integer (int32) | Output only. Number of hosts currently in use. If there is one or more Instances running on the host, it is considered in use. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#reservationBlock for reservation blocks. |
| `name` | string | Output only. \[Output Only\] The name of this reservation block generated by Google Compute Engine. The name must be 1-63 characters long, and comply with RFC1035 @pattern \[a-z\](?:\[-a-z0-9\]{0,61}\[a-z0-9\])? |
| `physicalTopology` | ReservationBlockPhysicalTopology | Output only. \[Output Only\] The physical topology of the reservation block. |
| `reservationMaintenance` | GroupMaintenanceInfo | Output only. \[Output Only\] Maintenance information for this reservation block. |
| `reservationSubBlockCount` | integer (int32) | Output only. \[Output Only\] The number of reservation subBlocks associated with this reservation block. |
| `reservationSubBlockInUseCount` | integer (int32) | Output only. \[Output Only\] The number of in-use reservation subBlocks associated with this reservation block. If at least one VM is running on a subBlock, it is considered in-use. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `status` | string enum | Output only. \[Output Only\] Status of the reservation block. Values: `CREATING`, `DELETING`, `INVALID`, `READY`. |
| `zone` | string | Output only. \[Output Only\] Zone in which the reservation block resides. |

### `ReservationBlock` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | Output only. \[Output Only\] The number of resources that are allocated in this reservation block. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `healthInfo` | ReservationBlockHealthInfo | Output only. \[Output Only\] Health information for the reservation block. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `inUseCount` | integer (int32) | Output only. \[Output Only\] The number of instances that are currently in use on this reservation block. |
| `inUseHostCount` | integer (int32) | Output only. Number of hosts currently in use. If there is one or more Instances running on the host, it is considered in use. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#reservationBlock for reservation blocks. |
| `locationPrefix` | string | Output only. \[Output Only\] Obfuscated location where this reservation block physically resides in format /CCCC/GGGG. This matches the tripod specified in the VM topology information. Example: /USEAB1/0101/ is the location prefix in /USEAB1/0101/031/003 Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `name` | string | Output only. \[Output Only\] The name of this reservation block generated by Google Compute Engine. The name must be 1-63 characters long, and comply with RFC1035 @pattern \[a-z\](?:\[-a-z0-9\]{0,61}\[a-z0-9\])? |
| `physicalTopology` | ReservationBlockPhysicalTopology | Output only. \[Output Only\] The physical topology of the reservation block. |
| `reservationMaintenance` | GroupMaintenanceInfo | Output only. \[Output Only\] Maintenance information for this reservation block. |
| `reservationSubBlockCount` | integer (int32) | Output only. \[Output Only\] The number of reservation subBlocks associated with this reservation block. |
| `reservationSubBlockInUseCount` | integer (int32) | Output only. \[Output Only\] The number of in-use reservation subBlocks associated with this reservation block. If at least one VM is running on a subBlock, it is considered in-use. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `status` | string enum | Output only. \[Output Only\] Status of the reservation block. Values: `CREATING`, `DELETING`, `INVALID`, `READY`. |
| `zone` | string | Output only. \[Output Only\] Zone in which the reservation block resides. |

### `ReservationBlock` (preview) fields

| Field | Type | Description |
|---|---|---|
| `blockStatus` | ReservationBlockBlockStatus | Output only. \[Output Only\] Resource status for the reservation block. |
| `count` | integer (int32) | Output only. \[Output Only\] The number of resources that are allocated in this reservation block. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `healthInfo` | ReservationBlockHealthInfo | Output only. \[Output Only\] Health information for the reservation block. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `inUseCount` | integer (int32) | Output only. \[Output Only\] The number of instances that are currently in use on this reservation block. |
| `inUseHostCount` | integer (int32) | Output only. Number of hosts currently in use. If there is one or more Instances running on the host, it is considered in use. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#reservationBlock for reservation blocks. |
| `machineCount` | integer (int32) | Output only. \[Output Only\] The number of machines in the reservation block. Only populated for families where machine to host ratio is not 1:1 such as TPU8i. |
| `name` | string | Output only. \[Output Only\] The name of this reservation block generated by Google Compute Engine. The name must be 1-63 characters long, and comply with RFC1035 @pattern \[a-z\](?:\[-a-z0-9\]{0,61}\[a-z0-9\])? |
| `physicalTopology` | ReservationBlockPhysicalTopology | Output only. \[Output Only\] The physical topology of the reservation block. |
| `reservationMaintenance` | GroupMaintenanceInfo | Output only. \[Output Only\] Maintenance information for this reservation block. |
| `reservationSubBlockCount` | integer (int32) | Output only. \[Output Only\] The number of reservation subBlocks associated with this reservation block. |
| `reservationSubBlockInUseCount` | integer (int32) | Output only. \[Output Only\] The number of in-use reservation subBlocks associated with this reservation block. If at least one VM is running on a subBlock, it is considered in-use. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `status` | string enum | Output only. \[Output Only\] Status of the reservation block. Values: `CREATING`, `DELETING`, `INVALID`, `READY`. |
| `zone` | string | Output only. \[Output Only\] Zone in which the reservation block resides. |

## Notes

- Generated from the Discovery document(s) v1, preview, beta, alpha of `compute` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/compute.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.v1.json, preview (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.preview.json, beta (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.beta.json, alpha (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Fields of an inline object (a field whose Discovery definition has its own `properties`) are listed as `parent.child` rows below the parent row; `[]` marks the elements of an array, for example `access[].role`.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `RecoverableSnapshotOriginalSnapshot.storageBytesStatus` (beta, alpha) (its Discovery description). Replacement or status stated in the description: "\[Deprecated\] Instead, check the storageBytes field."
- Deprecated: `RegionInstanceGroupManagersApplyUpdatesRequest.maximalAction` (alpha) (its Discovery description). Replacement or status stated in the description: "By default REPLACE." "This field is deprecated, please use most_disruptive_allowed_action." REST JSON field name of the replacement (a separate field with its own type; see its row): `mostDisruptiveAllowedAction` (`most_disruptive_allowed_action` in the description).
- Deprecated: `ReservationBlock.locationPrefix` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://compute.googleapis.com/$discovery/rest?version=v1, https://compute.googleapis.com/$discovery/rest?version=preview, https://compute.googleapis.com/$discovery/rest?version=beta, https://compute.googleapis.com/$discovery/rest?version=alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
