---
source: https://vmwareengine.googleapis.com/$discovery/rest?version=v1
---

# VMware Engine API message schemas (vmwareengine)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/vmwareengine/`.

### `AcceleratePrivateCloudDeletionRequest`

- Request message for VmwareEngine.AcceleratePrivateCloudDeletion
- Version: v1

### `Announcement`

- Announcement for the resources of Vmware Engine.
- Version: v1

### `AuditConfig`

- Specifies the audit configuration for a service. The configuration determines which permission types are logged, and what identities, if any, are exempted from logging. An AuditConfig must have one or more AuditLogConfigs. If there are AuditConfigs for both `allServices` and a specific service, the union of the two AuditConfigs is used for that service: the log_types specified in each AuditConfig are enabled, and the exempted_members in each AuditLogConfig are exempted. The `Policy` example of this description is shown below with the REST JSON field names. For sampleservice, this policy enables DATA_READ, DATA_WRITE and ADMIN_READ logging. It also exempts `jose@example.com` from DATA_READ logging, and `aliya@example.com` from DATA_WRITE logging.
- Version: v1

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
- Version: v1

### `AutoscalingPolicy`

- Autoscaling policy describes the behavior of the autoscaling with respect to the resource utilization. The scale-out operation is initiated if the utilization exceeds ANY of the respective thresholds. The scale-in operation is initiated if the utilization is below ALL of the respective thresholds.
- Version: v1

### `AutoscalingSettings`

- Autoscaling settings define the rules used by VMware Engine to automatically scale-out and scale-in the clusters in a private cloud.
- Version: v1

### `Binding`

- Associates `members`, or principals, with a `role`.
- Version: v1

### `CapacityAllocation`

- Represents a capacity allocation. Capacity allocation is zonal.
- Version: v1

### `Cluster`

- A cluster in a private cloud.
- Version: v1

### `Constraints`

- Constraints to be applied while editing a schedule. These constraints ensure that `Upgrade` specific requirements are met.
- Version: v1

### `Credentials`

- Credentials for a private cloud.
- Version: v1

### `Datastore`

- Represents a datastore resource.
- Version: v1

### `DatastoreMountConfig`

- The Datastore Mount configuration
- Version: v1

### `DatastoreNetwork`

- The network configuration for the datastore.
- Version: v1

### `DnsBindPermission`

- DnsBindPermission resource that contains the accounts having the consumer DNS bind permission on the corresponding intranet VPC of the consumer project.
- Version: v1

### `DnsForwarding`

- DNS forwarding config. This config defines a list of domain to name server mappings, and is attached to the private cloud for custom domain resolution.
- Version: v1

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EncryptionConfig`

- Encryption configuration for a private cloud.
- Version: v1

### `Expr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec. Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v1

### `ExternalAccessRule`

- External access firewall rules for filtering incoming traffic destined to `ExternalAddress` resources.
- Version: v1

### `ExternalAddress`

- Represents an allocated external IP address and its corresponding internal IP address in a private cloud.
- Version: v1

### `FetchNetworkPolicyExternalAddressesResponse`

- Response message for VmwareEngine.FetchNetworkPolicyExternalAddresses
- Version: v1

### `ForwardingRule`

- A forwarding rule is a mapping of a `domain` to `name_servers`. This mapping allows VMware Engine to resolve domains for attached private clouds by forwarding DNS requests for a given domain to the specified nameservers.
- Version: v1

### `GoogleFileService`

- Google service file service configuration
- Version: v1

### `GoogleVmwareFileService`

- Volume message captures user inputs for creation of file services managed by GCVE
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GrantDnsBindPermissionRequest`

- Request message for VmwareEngine.GrantDnsBindPermission
- Version: v1

### `Hcx`

- Details about a HCX Cloud Manager appliance.
- Version: v1

### `HcxActivationKey`

- HCX activation key. A default key is created during private cloud provisioning, but this behavior is subject to change and you should always verify active keys. Use VmwareEngine.ListHcxActivationKeys to retrieve existing keys and VmwareEngine.CreateHcxActivationKey to create new ones.
- Version: v1

### `Interval`

- Represents a time interval, encoded as a Timestamp start (inclusive) and a Timestamp end (exclusive). The start must be less than or equal to the end. When the start equals the end, the interval is empty (matches no time). When both start and end are unspecified, the interval matches any time.
- Version: v1

### `IpRange`

- An IP range provided in any one of the supported formats.
- Version: v1

### `ListAnnouncementsResponse`

- Response message for VmwareEngine.ListAnnouncements
- Version: v1

### `ListCapacityAllocationsResponse`

- Response message for VmwareEngine.ListCapacityAllocations
- Version: v1

### `ListClustersResponse`

- Response message for VmwareEngine.ListClusters
- Version: v1

### `ListDatastoresResponse`

- Response message for VmwareEngine.ListDatastores
- Version: v1

### `ListExternalAccessRulesResponse`

- Response message for VmwareEngine.ListExternalAccessRules
- Version: v1

### `ListExternalAddressesResponse`

- Response message for VmwareEngine.ListExternalAddresses
- Version: v1

### `ListHcxActivationKeysResponse`

- Response message for VmwareEngine.ListHcxActivationKeys
- Version: v1

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1

### `ListLoggingServersResponse`

- Response message for VmwareEngine.ListLoggingServers
- Version: v1

### `ListManagementDnsZoneBindingsResponse`

- Response message for VmwareEngine.ListManagementDnsZoneBindings
- Version: v1

### `ListNetworkPeeringsResponse`

- Response message for VmwareEngine.ListNetworkPeerings
- Version: v1

### `ListNetworkPoliciesResponse`

- Response message for VmwareEngine.ListNetworkPolicies
- Version: v1

### `ListNodeTypesResponse`

- Response message for VmwareEngine.ListNodeTypes
- Version: v1

### `ListNodesResponse`

- Response message for VmwareEngine.ListNodes
- Version: v1

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1

### `ListPeeringRoutesResponse`

- Response message for VmwareEngine.ListPeeringRoutes
- Version: v1

### `ListPrivateCloudsResponse`

- Response message for VmwareEngine.ListPrivateClouds
- Version: v1

### `ListPrivateConnectionPeeringRoutesResponse`

- Response message for VmwareEngine.ListPrivateConnectionPeeringRoutes
- Version: v1

### `ListPrivateConnectionsResponse`

- Response message for VmwareEngine.ListPrivateConnections
- Version: v1

### `ListSubnetsResponse`

- Response message for VmwareEngine.ListSubnets
- Version: v1

### `ListUpgradesResponse`

- Response message for VmwareEngine.ListUpgrades.
- Version: v1

### `ListVmwareEngineNetworksResponse`

- Response message for VmwareEngine.ListVmwareEngineNetworks
- Version: v1

### `Location`

- A resource that represents a Google Cloud location.
- Version: v1

### `LocationMetadata`

- VmwareEngine specific metadata for the given google.cloud.location.Location. It is returned as a content of the `google.cloud.location.Location.metadata` field.
- Version: v1

### `LoggingServer`

- Logging server to receive vCenter or ESXi logs.
- Version: v1

### `ManagementCluster`

- Management cluster configuration.
- Version: v1

### `ManagementDnsZoneBinding`

- Represents a binding between a network and the management DNS zone. A management DNS zone is the Cloud DNS cross-project binding zone that VMware Engine creates for each private cloud. It contains FQDNs and corresponding IP addresses for the private cloud's ESXi hosts and management VM appliances like vCenter and NSX Manager.
- Version: v1

### `MigrateManagementVmsRequest`

- Request message for VmwareEngine.MigrateManagementVms
- Version: v1

### `MountDatastoreRequest`

- Mount Datastore Request message
- Version: v1

### `NetworkConfig`

- Network configuration in the consumer project with which the peering has to be done.
- Version: v1

### `NetworkPeering`

- Details of a network peering.
- Version: v1

### `NetworkPolicy`

- Represents a network policy resource. Network policies are regional resources. You can use a network policy to enable or disable internet access and external IP access. Network policies are associated with a VMware Engine network, which might span across regions. For a given region, a network policy applies to all private clouds in the VMware Engine network associated with the policy.
- Version: v1

### `NetworkService`

- Represents a network service that is managed by a `NetworkPolicy` resource. A network service provides a way to control an aspect of external access to VMware workloads. For example, whether the VMware workloads in the private clouds governed by a network policy can access or be accessed from the internet.
- Version: v1

### `NfsDatastore`

- The NFS datastore configuration.
- Version: v1

### `Node`

- Node in a cluster.
- Version: v1

### `NodeType`

- Describes node type.
- Version: v1

### `NodeTypeConfig`

- Information about the type and number of nodes associated with the cluster.
- Version: v1

### `Nsx`

- Details about a NSX Manager appliance.
- Version: v1

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1

### `OperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1

### `PeeringRoute`

- Exchanged network peering route.
- Version: v1

### `Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources. A `Policy` is a collection of `bindings`. A `binding` binds one or more `members`, or principals, to a single `role`. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A `role` is a named list of permissions; each `role` can be an IAM predefined role or a user-created custom role. For some types of Google Cloud resources, a `binding` can also specify a `condition`, which is a logical expression that allows access to a resource only if the expression evaluates to `true`. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). The JSON and YAML examples of this description are shown below. For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v1

Adapted (not in the official docs): the JSON example of the Discovery `Policy` description, quoted as a JSON block; only the trailing comma after the `condition.expression` value is removed, so that the block is valid JSON, and the `domain:google.com` member is written as `domain:example.com` (see Notes).

```json
{
  "bindings": [
    {
      "role": "roles/resourcemanager.organizationAdmin",
      "members": [
        "user:mike@example.com",
        "group:admins@example.com",
        "domain:example.com",
        "serviceAccount:my-project-id@appspot.gserviceaccount.com"
      ]
    },
    {
      "role": "roles/resourcemanager.organizationViewer",
      "members": [
        "user:eve@example.com"
      ],
      "condition": {
        "title": "expirable access",
        "description": "Does not grant access after Sep 2020",
        "expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')"
      }
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

Adapted (not in the official docs): the YAML example of the description, with line breaks and indentation restored from the source proto and the `domain:google.com` member written as `domain:example.com` (see Notes).

```yaml
bindings:
- members:
  - user:mike@example.com
  - group:admins@example.com
  - domain:example.com
  - serviceAccount:my-project-id@appspot.gserviceaccount.com
  role: roles/resourcemanager.organizationAdmin
- members:
  - user:eve@example.com
  role: roles/resourcemanager.organizationViewer
  condition:
    title: expirable access
    description: Does not grant access after Sep 2020
    expression: request.time < timestamp('2020-10-01T00:00:00.000Z')
etag: BwWWja0YfJA=
version: 3
```

### `Principal`

- Users/Service accounts which have access for DNS binding on the intranet VPC corresponding to the consumer project. Principal can be a user or a service account. For example: For specifying user `user@example.com` use `{"user": "user@example.com"}` and for specifying service account `service-account@gserviceaccount.com` use `{"serviceAccount": "service-account@gserviceaccount.com"}`.
- Version: v1

### `PrivateCloud`

- Represents a private cloud resource. Private clouds of type `STANDARD` and `TIME_LIMITED` are zonal resources, `STRETCHED` private clouds are regional.
- Version: v1

### `PrivateConnection`

- Private connection resource that provides connectivity for VMware Engine private clouds.
- Version: v1

### `RepairManagementDnsZoneBindingRequest`

- Request message for VmwareEngine.RepairManagementDnsZoneBindings
- Version: v1

### `ResetNsxCredentialsRequest`

- Request message for VmwareEngine.ResetNsxCredentials
- Version: v1

### `ResetVcenterCredentialsRequest`

- Request message for VmwareEngine.ResetVcenterCredentials
- Version: v1

### `RevokeDnsBindPermissionRequest`

- Request message for VmwareEngine.RevokeDnsBindPermission
- Version: v1

### `Schedule`

- Schedule for the upgrade.
- Version: v1

### `SetIamPolicyRequest`

- Request message for `SetIamPolicy` method.
- Version: v1

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1

### `StretchedClusterConfig`

- Configuration of a stretched cluster.
- Version: v1

### `Subnet`

- Subnet in a private cloud. Either `management` subnets (such as vMotion) that are read-only, or `userDefined`, which can also be updated.
- Version: v1

### `TestIamPermissionsRequest`

- Request message for `TestIamPermissions` method.
- Version: v1

### `TestIamPermissionsResponse`

- Response message for `TestIamPermissions` method.
- Version: v1

### `ThirdPartyFileService`

- Third party file service configuration
- Version: v1

### `Thresholds`

- Thresholds define the utilization of resources triggering scale-out and scale-in operations.
- Version: v1

### `TimeOfDay`

- Represents a time of day. The date and time zone are either not significant or are specified elsewhere. An API may choose to allow leap seconds. Related types are google.type.Date and `google.protobuf.Timestamp`.
- Version: v1

### `TimeWindow`

- Represents the time window to perform upgrade activities.
- Version: v1

### `UndeletePrivateCloudRequest`

- Request message for VmwareEngine.UndeletePrivateCloud
- Version: v1

### `UnmountDatastoreRequest`

- Unmount Datastore Request messag
- Version: v1

### `Upgrade`

- Describes Private cloud Upgrade.
- Version: v1

### `Vcenter`

- Details about a vCenter Server management appliance.
- Version: v1

### `VmwareEngineNetwork`

- VMware Engine network resource that provides connectivity for VMware Engine private clouds.
- Version: v1

### `VmwareUpgradeComponent`

- Per component upgrade resource
- Version: v1

### `VpcNetwork`

- Represents a VMware Engine VPC network that is managed by a VMware Engine network resource.
- Version: v1

### `WeeklyTimeInterval`

- Represents a time interval, spanning across days of the week. Until local timezones are supported, this interval is in UTC.
- Version: v1

### Shape of `AcceleratePrivateCloudDeletionRequest`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "etag": "string",
  "requestId": "string"
}
```

### Example `AcceleratePrivateCloudDeletionRequest` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "etag": "",
  "requestId": ""
}
```

## Options / Props

### `AcceleratePrivateCloudDeletionRequest` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | Optional. Checksum used to ensure that the user-provided value is up to date before the server processes the request. The server compares provided checksum with the current checksum of the resource. If the user-provided value is out of date, this request returns an `ABORTED` error. |
| `requestId` | string | Optional. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `Announcement` fields

| Field | Type | Description |
|---|---|---|
| `activityType` | string | Optional. Activity type of the announcement There can be only one active announcement for a given activity type and target resource. |
| `cluster` | string | A Cluster resource name. |
| `code` | string | Required. Code of the announcement. Indicates the presence of a VMware Engine related announcement and corresponds to a related message in the `description` field. |
| `createTime` | string (google-datetime) | Output only. Creation time of this resource. It also serves as start time of notification. |
| `description` | string | Output only. Description of the announcement. |
| `metadata` | `map<string, string>` | Output only. Additional structured details about this announcement. |
| `name` | string | Output only. The resource name of the announcement. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-west1-a/announcements/my-announcement-id` |
| `privateCloud` | string | A Private Cloud resource name. |
| `state` | string enum | Output only. State of the resource. New values may be added to this enum when appropriate. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `INACTIVE`, `DELETING`, `CREATING`. |
| `targetResourceType` | string | Output only. Target Resource Type defines the type of the target for the announcement |
| `updateTime` | string (google-datetime) | Output only. Last update time of this resource. |

### `AuditConfig` fields

| Field | Type | Description |
|---|---|---|
| `auditLogConfigs` | `array<AuditLogConfig>` | The configuration for logging of each type of permission. |
| `service` | string | Specifies a service that will be enabled for audit logging. For example, `storage.googleapis.com`, `cloudsql.googleapis.com`. `allServices` is a special value that covers all services. |

### `AuditLogConfig` fields

| Field | Type | Description |
|---|---|---|
| `exemptedMembers` | `array<string>` | Specifies the identities that do not cause logging for this type of permission. Follows the same format of Binding.members. |
| `logType` | string enum | The log type that this config enables. Values: `LOG_TYPE_UNSPECIFIED`, `ADMIN_READ`, `DATA_WRITE`, `DATA_READ`. |

### `AutoscalingPolicy` fields

| Field | Type | Description |
|---|---|---|
| `consumedMemoryThresholds` | Thresholds | Optional. Utilization thresholds pertaining to amount of consumed memory. |
| `cpuThresholds` | Thresholds | Optional. Utilization thresholds pertaining to CPU utilization. |
| `grantedMemoryThresholds` | Thresholds | Optional. Utilization thresholds pertaining to amount of granted memory. |
| `nodeTypeId` | string | Required. The canonical identifier of the node type to add or remove. Corresponds to the `NodeType`. |
| `scaleOutSize` | integer (int32) | Required. Number of nodes to add to a cluster during a scale-out operation. Must be divisible by 2 for stretched clusters. During a scale-in operation only one node (or 2 for stretched clusters) are removed in a single iteration. |
| `storageThresholds` | Thresholds | Optional. Utilization thresholds pertaining to amount of consumed storage. |

### `AutoscalingSettings` fields

| Field | Type | Description |
|---|---|---|
| `autoscalingPolicies` | `map<string, AutoscalingPolicy>` | Required. The map with autoscaling policies applied to the cluster. The key is the identifier of the policy. It must meet the following requirements: \* Only contains 1-63 alphanumeric characters and hyphens \* Begins with an alphabetical character \* Ends with a non-hyphen character \* Not formatted as a UUID \* Complies with RFC 1034 (https://datatracker.ietf.org/doc/html/rfc1034) (section 3.5) Currently there map must contain only one element that describes the autoscaling policy for compute nodes. |
| `coolDownPeriod` | string (google-duration) | Optional. The minimum duration between consecutive autoscale operations. It starts once addition or removal of nodes is fully completed. Defaults to 30 minutes if not specified. Cool down period must be in whole minutes (for example, 30, 31, 50, 180 minutes). |
| `maxClusterNodeCount` | integer (int32) | Optional. Maximum number of nodes of any type in a cluster. If not specified the default limits apply. |
| `minClusterNodeCount` | integer (int32) | Optional. Minimum number of nodes of any type in a cluster. If not specified the default limits apply. |

### `Binding` fields

| Field | Type | Description |
|---|---|---|
| `condition` | Expr | The condition that is associated with this binding. If the condition evaluates to `true`, then this binding applies to the current request. If the condition evaluates to `false`, then this binding does not apply to the current request. However, a different role binding might grant the same role to one or more of the principals in this binding. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |
| `members` | `array<string>` | Specifies the principals requesting access for a Google Cloud resource. `members` can have the following values: \* `allUsers`: A special identifier that represents anyone who is on the internet; with or without a Google account. \* `allAuthenticatedUsers`: A special identifier that represents anyone who is authenticated with a Google account or a service account. Does not include identities that come from external identity providers (IdPs) through identity federation. \* `user:{emailid}`: An email address that represents a specific Google account. For example, `alice@example.com` . \* `serviceAccount:{emailid}`: An email address that represents a Google service account. For example, `my-other-app@appspot.gserviceaccount.com`. \* `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`: An identifier for a Kubernetes service account (https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts). For example, `my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`. \* `group:{emailid}`: An email address that represents a Google group. For example, `admins@example.com`. \* `domain:{domain}`: The G Suite domain (primary) that represents all the users of that domain. For example, `google.com` or `example.com`. \* `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workforce identity pool. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}`: All workforce identities in a group. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All workforce identities with a specific attribute value. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/*`: All identities in a workforce identity pool. \* `principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workload identity pool. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}`: A workload identity pool group. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All identities in a workload identity pool with a certain attribute. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/*`: All identities in a workload identity pool. \* `deleted:user:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a user that has been recently deleted. For example, `alice@example.com?uid=123456789012345678901`. If the user is recovered, this value reverts to `user:{emailid}` and the recovered user retains the role in the binding. \* `deleted:serviceAccount:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a service account that has been recently deleted. For example, `my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`. If the service account is undeleted, this value reverts to `serviceAccount:{emailid}` and the undeleted service account retains the role in the binding. \* `deleted:group:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a Google group that has been recently deleted. For example, `admins@example.com?uid=123456789012345678901`. If the group is recovered, this value reverts to `group:{emailid}` and the recovered group retains the role in the binding. \* `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: Deleted single identity in a workforce identity pool. For example, `deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`. |
| `role` | string | Role that is assigned to the list of `members`, or principals. For example, `roles/viewer`, `roles/editor`, or `roles/owner`. For an overview of the IAM roles and permissions, see the IAM documentation (https://cloud.google.com/iam/docs/roles-overview). For a list of the available pre-defined roles, see here (https://cloud.google.com/iam/docs/understanding-roles). |

### `CapacityAllocation` fields

| Field | Type | Description |
|---|---|---|
| `allocatedCapacityCount` | integer (int32) | Output only. The allocated capacity for the capacity allocation. |
| `consumedCapacityCount` | integer (int32) | Output only. The consumed capacity for the capacity allocation. |
| `machineFamily` | string | Output only. The machine family of the capacity allocation. |
| `name` | string | Output only. Identifier. The resource name of the capacity allocation. The last segment of the name is the placement group name. For example: `projects/my-project/locations/us-central1-a/capacityAllocations/pg-123` |
| `privateClouds` | `array<string>` | Output only. The private cloud names using the capacity allocation. |

### `Cluster` fields

| Field | Type | Description |
|---|---|---|
| `autoscalingSettings` | AutoscalingSettings | Optional. Configuration of the autoscaling applied to this cluster. |
| `createTime` | string (google-datetime) | Output only. Creation time of this resource. |
| `datastoreMountConfig` | `array<DatastoreMountConfig>` | Output only. Configuration of a mounted datastore. |
| `management` | boolean | Output only. True if the cluster is a management cluster; false otherwise. There can only be one management cluster in a private cloud and it has to be the first one. |
| `name` | string | Output only. Identifier. The resource name of this cluster. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/clusters/my-cluster` |
| `nodeTypeConfigs` | `map<string, NodeTypeConfig>` | Required. The map of cluster node types in this cluster, where the key is canonical identifier of the node type (corresponds to the `NodeType`). |
| `placementGroup` | string | Optional. The identifier of the placement group for cluster nodes. A placement group is an internal Google identifier for a group of resources that are physically located within the same fault domain. If provided, nodes for this cluster are placed within the specified placement group. If this field is omitted, the system selects an appropriate placement group. |
| `state` | string enum | Output only. State of the resource. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `CREATING`, `UPDATING`, `DELETING`, `REPAIRING`. |
| `stretchedClusterConfig` | StretchedClusterConfig | Optional. Configuration of a stretched cluster. Required for clusters that belong to a STRETCHED private cloud. |
| `uid` | string | Output only. System-generated unique identifier for the resource. |
| `updateTime` | string (google-datetime) | Output only. Last update time of this resource. |

### `Constraints` fields

| Field | Type | Description |
|---|---|---|
| `disallowedIntervals` | `array<WeeklyTimeInterval>` | Output only. Output Only. A list of intervals in which maintenance windows are not allowed. Any time window that overlaps with any of these intervals will be considered invalid. |
| `minHoursDay` | integer (int32) | Output only. Minimum number of hours must be allotted for the upgrade activities for each selected day. This is a minimum; the upgrade schedule can allot more hours for the given day. |
| `minHoursWeek` | integer (int32) | Output only. The minimum number of weekly hours must be allotted for the upgrade activities. This is just a minimum; the schedule can assign more weekly hours. |
| `rescheduleDateRange` | Interval | Output only. Output Only. The user can only reschedule an upgrade that starts within this range. |

### `Credentials` fields

| Field | Type | Description |
|---|---|---|
| `password` | string | Initial password. |
| `username` | string | Initial username. |

### `Datastore` fields

| Field | Type | Description |
|---|---|---|
| `clusters` | `array<string>` | Output only. Clusters to which the datastore is attached. |
| `createTime` | string (google-datetime) | Output only. Creation time of this resource. |
| `description` | string | Optional. User-provided description for this datastore |
| `etag` | string | Optional. Checksum that may be sent on update and delete requests to ensure that the user-provided value is up to date before the server processes a request. The server computes checksums based on the value of other fields in the request. |
| `name` | string | Output only. Identifier. The resource name of this datastore. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/datastores/datastore` |
| `nfsDatastore` | NfsDatastore | Required. Settings for the NFS datastore. |
| `state` | string enum | Output only. The state of the Datastore. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `UPDATING`, `DELETING`. |
| `uid` | string | Output only. System-generated unique identifier for the resource. |
| `updateTime` | string (google-datetime) | Output only. Last update time of this resource. |

### `DatastoreMountConfig` fields

| Field | Type | Description |
|---|---|---|
| `accessMode` | string enum | Optional. The access mode of the NFS volume. Optional. Default value used will be READ_WRITE Values: `ACCESS_MODE_UNSPECIFIED`, `READ_ONLY`, `READ_WRITE`. |
| `datastore` | string | Required. The resource name of the datastore to mount. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/datastores/my-datastore` |
| `datastoreNetwork` | DatastoreNetwork | Required. The network configuration for the datastore. |
| `fileShare` | string | Output only. File share name. |
| `nfsVersion` | string enum | Optional. The NFS protocol supported by the NFS volume. Default value used will be NFS_V3 Values: `NFS_VERSION_UNSPECIFIED`, `NFS_V3`. |
| `servers` | `array<string>` | Output only. Server IP addresses of the NFS volume. For NFS 3, you can only provide a single server IP address or DNS names. |

### `DatastoreNetwork` fields

| Field | Type | Description |
|---|---|---|
| `connectionCount` | integer (int32) | Optional. connection_count is used to set multiple connections from NFS client on ESXi host to NFS server. A higher number of connections results in better performance on datastores. In MountDatastore API by default max 4 connections are configured. User can set value of connection_count between 1 to 4. Connection_count is supported from vsphere 8.0u1 for earlier version 1 connection count is set on the ESXi hosts. |
| `mtu` | integer (int32) | Optional. MTU value is set on the VMKernel adapter for the NFS traffic. By default standard 1500 MTU size is set in MountDatastore API which is good for typical setups. However google VPC networks supports jumbo MTU 8896. We recommend to tune this value based on the NFS traffic performance. Performance can be determined using benchmarking I/O tools like fio (Flexible I/O Tester) utility. |
| `networkPeering` | string | Output only. The resource name of the network peering, used to access the file share by clients on private cloud. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. e.g. projects/my-project/locations/us-central1/networkPeerings/my-network-peering |
| `subnet` | string | Required. The resource name of the subnet Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. e.g. projects/my-project/locations/us-central1/subnets/my-subnet |

### `DnsBindPermission` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Output only. The name of the resource which stores the users/service accounts having the permission to bind to the corresponding intranet VPC of the consumer project. DnsBindPermission is a global resource and location can only be global. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global/dnsBindPermission` |
| `principals` | `array<Principal>` | Output only. Users/Service accounts which have access for binding on the intranet VPC project corresponding to the consumer project. |

### `DnsForwarding` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Creation time of this resource. |
| `forwardingRules` | `array<ForwardingRule>` | Required. List of domain mappings to configure |
| `name` | string | Output only. Identifier. The resource name of this DNS profile. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/dnsForwarding` |
| `updateTime` | string (google-datetime) | Output only. Last update time of this resource. |

### `EncryptionConfig` fields

| Field | Type | Description |
|---|---|---|
| `cryptoKeyName` | string | Optional. The resource name of the Cloud KMS key to be used for CMEK encryption. The format of this field is `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`. The key must be in the same region as the private cloud. This key is used for wrapping the key-encrypting key of vSAN clusters. This field must be provided when `type` is `CMEK` or `LEGACY_CMEK`, and must not be set when `type` is `OTHER`. |
| `type` | string enum | Required. The encryption type of the private cloud. Values: `TYPE_UNSPECIFIED`, `CMEK`, `LEGACY_CMEK`, `OTHER`. |

### `Expr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. |
| `location` | string | Optional. String indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | Optional. Title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

### `ExternalAccessRule` fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | The action that the external access rule performs. Values: `ACTION_UNSPECIFIED`, `ALLOW`, `DENY`. |
| `createTime` | string (google-datetime) | Output only. Creation time of this resource. |
| `description` | string | User-provided description for this external access rule. |
| `destinationIpRanges` | `array<IpRange>` | If destination ranges are specified, the external access rule applies only to the traffic that has a destination IP address in these ranges. The specified IP addresses must have reserved external IP addresses in the scope of the parent network policy. To match all external IP addresses in the scope of the parent network policy, specify `0.0.0.0/0`. To match a specific external IP address, specify it using the `IpRange.external_address` property. |
| `destinationPorts` | `array<string>` | A list of destination ports to which the external access rule applies. This field is only applicable for the UDP or TCP protocol. Each entry must be either an integer or a range. For example: `["22"]`, `["80","443"]`, or `["12345-12349"]`. To match all destination ports, specify `["0-65535"]`. |
| `ipProtocol` | string | The IP protocol to which the external access rule applies. This value can be one of the following three protocol strings (not case-sensitive): `tcp`, `udp`, or `icmp`. |
| `name` | string | Output only. The resource name of this external access rule. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/networkPolicies/my-policy/externalAccessRules/my-rule` |
| `priority` | integer (int32) | External access rule priority, which determines the external access rule to use when multiple rules apply. If multiple rules have the same priority, their ordering is non-deterministic. If specific ordering is required, assign unique priorities to enforce such ordering. The external access rule priority is an integer from 100 to 4096, both inclusive. Lower integers indicate higher precedence. For example, a rule with priority `100` has higher precedence than a rule with priority `101`. |
| `sourceIpRanges` | `array<IpRange>` | If source ranges are specified, the external access rule applies only to traffic that has a source IP address in these ranges. These ranges can either be expressed in the CIDR format or as an IP address. As only inbound rules are supported, `ExternalAddress` resources cannot be the source IP addresses of an external access rule. To match all source addresses, specify `0.0.0.0/0`. |
| `sourcePorts` | `array<string>` | A list of source ports to which the external access rule applies. This field is only applicable for the UDP or TCP protocol. Each entry must be either an integer or a range. For example: `["22"]`, `["80","443"]`, or `["12345-12349"]`. To match all source ports, specify `["0-65535"]`. |
| `state` | string enum | Output only. The state of the resource. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `CREATING`, `UPDATING`, `DELETING`. |
| `uid` | string | Output only. System-generated unique identifier for the resource. |
| `updateTime` | string (google-datetime) | Output only. Last update time of this resource. |

### `ExternalAddress` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Creation time of this resource. |
| `description` | string | User-provided description for this resource. |
| `externalIp` | string | Output only. The external IP address of a workload VM. |
| `internalIp` | string | The internal IP address of a workload VM. |
| `name` | string | Output only. Identifier. The resource name of this external IP address. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/externalAddresses/my-address` |
| `state` | string enum | Output only. The state of the resource. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `CREATING`, `UPDATING`, `DELETING`. |
| `uid` | string | Output only. System-generated unique identifier for the resource. |
| `updateTime` | string (google-datetime) | Output only. Last update time of this resource. |

### `FetchNetworkPolicyExternalAddressesResponse` fields

| Field | Type | Description |
|---|---|---|
| `externalAddresses` | `array<ExternalAddress>` | A list of external IP addresses assigned to VMware workload VMs within the scope of the given network policy. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ForwardingRule` fields

| Field | Type | Description |
|---|---|---|
| `domain` | string | Required. Domain used to resolve a `name_servers` list. |
| `nameServers` | `array<string>` | Required. List of DNS servers to use for domain resolution |

### `GoogleFileService` fields

| Field | Type | Description |
|---|---|---|
| `filestoreInstance` | string | Google filestore instance resource name e.g. projects/my-project/locations/me-west1-b/instances/my-instance |
| `netappVolume` | string | Google netapp volume resource name e.g. projects/my-project/locations/me-west1-b/volumes/my-volume |

### `GrantDnsBindPermissionRequest` fields

| Field | Type | Description |
|---|---|---|
| `principal` | Principal | Required. The consumer provided user/service account which needs to be granted permission to bind with the intranet VPC corresponding to the consumer project. Principal can be a user or a service account. For example, to specify the user `user@example.com`, use `"principal": {"user": "user@example.com"}` and to specify the service account `service-account@gserviceaccount.com`, use `"principal": {"serviceAccount": "service-account@gserviceaccount.com"}`. |
| `requestId` | string | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `Hcx` fields

| Field | Type | Description |
|---|---|---|
| `fqdn` | string | Fully qualified domain name of the appliance. |
| `internalIp` | string | Internal IP address of the appliance. |
| `state` | string enum | Output only. The state of the appliance. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `CREATING`, `ACTIVATING`. |
| `version` | string | Version of the appliance. |

### `HcxActivationKey` fields

| Field | Type | Description |
|---|---|---|
| `activationKey` | string | Output only. HCX activation key. |
| `createTime` | string (google-datetime) | Output only. Creation time of HCX activation key. |
| `name` | string | Output only. The resource name of this HcxActivationKey. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/privateClouds/my-cloud/hcxActivationKeys/my-key` |
| `state` | string enum | Output only. State of HCX activation key. Values: `STATE_UNSPECIFIED`, `AVAILABLE`, `CONSUMED`, `CREATING`. |
| `uid` | string | Output only. System-generated unique identifier for the resource. |

### `Interval` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `startTime` | string (google-datetime) | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |

### `IpRange` fields

| Field | Type | Description |
|---|---|---|
| `externalAddress` | string | The name of an `ExternalAddress` resource. The external address must have been reserved in the scope of this external access rule's parent network policy. Provide the external address name in the form of `projects/{project}/locations/{location}/privateClouds/{private_cloud}/externalAddresses/{external_address}`. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/externalAddresses/my-address`. |
| `ipAddress` | string | A single IP address. For example: `10.0.0.5`. |
| `ipAddressRange` | string | An IP address range in the CIDR format. For example: `10.0.0.0/24`. |

### `ListAnnouncementsResponse` fields

| Field | Type | Description |
|---|---|---|
| `announcements` | `array<Announcement>` | A list of announcement runs. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | list of unreachable locations |

### `ListCapacityAllocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `capacityAllocations` | `array<CapacityAllocation>` | A list of capacity allocations. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Unordered list. Locations that could not be reached when making an aggregated query using wildcards. |

### `ListClustersResponse` fields

| Field | Type | Description |
|---|---|---|
| `clusters` | `array<Cluster>` | A list of private cloud clusters. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Locations that could not be reached when making an aggregated query using wildcards. |

### `ListDatastoresResponse` fields

| Field | Type | Description |
|---|---|---|
| `datastores` | `array<Datastore>` | A list of Datastores. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Unreachable resources. |

### `ListExternalAccessRulesResponse` fields

| Field | Type | Description |
|---|---|---|
| `externalAccessRules` | `array<ExternalAccessRule>` | A list of external access firewall rules. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Locations that could not be reached when making an aggregated query using wildcards. |

### `ListExternalAddressesResponse` fields

| Field | Type | Description |
|---|---|---|
| `externalAddresses` | `array<ExternalAddress>` | A list of external IP addresses. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Locations that could not be reached when making an aggregated query using wildcards. |

### `ListHcxActivationKeysResponse` fields

| Field | Type | Description |
|---|---|---|
| `hcxActivationKeys` | `array<HcxActivationKey>` | List of HCX activation keys. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Locations that could not be reached when making an aggregated query using wildcards. |

### `ListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<Location>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `ListLoggingServersResponse` fields

| Field | Type | Description |
|---|---|---|
| `loggingServers` | `array<LoggingServer>` | A list of Logging Servers. |
| `nextPageToken` | string | A token, which can be send as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Locations that could not be reached when making an aggregated query using wildcards. |

### `ListManagementDnsZoneBindingsResponse` fields

| Field | Type | Description |
|---|---|---|
| `managementDnsZoneBindings` | `array<ManagementDnsZoneBinding>` | A list of management DNS zone bindings. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Locations that could not be reached when making an aggregated query using wildcards. |

### `ListNetworkPeeringsResponse` fields

| Field | Type | Description |
|---|---|---|
| `networkPeerings` | `array<NetworkPeering>` | A list of network peerings. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Unreachable resources. |

### `ListNetworkPoliciesResponse` fields

| Field | Type | Description |
|---|---|---|
| `networkPolicies` | `array<NetworkPolicy>` | A list of network policies. |
| `nextPageToken` | string | A token, which can be send as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Locations that could not be reached when making an aggregated query using wildcards. |

### `ListNodeTypesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `nodeTypes` | `array<NodeType>` | A list of Node Types. |
| `unreachable` | `array<string>` | Locations that could not be reached when making an aggregated query using wildcards. |

### `ListNodesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `nodes` | `array<Node>` | The nodes. |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `ListPeeringRoutesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `peeringRoutes` | `array<PeeringRoute>` | A list of peering routes. |

### `ListPrivateCloudsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `privateClouds` | `array<PrivateCloud>` | A list of private clouds. |
| `unreachable` | `array<string>` | Locations that could not be reached when making an aggregated query using wildcards. |

### `ListPrivateConnectionPeeringRoutesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `peeringRoutes` | `array<PeeringRoute>` | A list of peering routes. |

### `ListPrivateConnectionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `privateConnections` | `array<PrivateConnection>` | A list of private connections. |
| `unreachable` | `array<string>` | Unreachable resources. |

### `ListSubnetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `subnets` | `array<Subnet>` | A list of subnets. |
| `unreachable` | `array<string>` | Locations that could not be reached when making an aggregated query using wildcards. |

### `ListUpgradesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | List of unreachable resources. |
| `upgrades` | `array<Upgrade>` | A list of `Upgrades`. |

### `ListVmwareEngineNetworksResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Unreachable resources. |
| `vmwareEngineNetworks` | `array<VmwareEngineNetwork>` | A list of VMware Engine networks. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `LocationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `capabilities` | `array<string enum>` | Output only. Capabilities of this location. Values: `CAPABILITY_UNSPECIFIED`, `STRETCHED_CLUSTERS`. |

### `LoggingServer` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Creation time of this resource. |
| `hostname` | string | Required. Fully-qualified domain name (FQDN) or IP Address of the logging server. |
| `name` | string | Output only. The resource name of this logging server. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/loggingServers/my-logging-server` |
| `port` | integer (int32) | Required. Port number at which the logging server receives logs. |
| `protocol` | string enum | Required. Protocol used by vCenter to send logs to a logging server. Values: `PROTOCOL_UNSPECIFIED`, `UDP`, `TCP`, `TLS`, `SSL`, `RELP`. |
| `sourceType` | string enum | Required. The type of component that produces logs that will be forwarded to this logging server. Values: `SOURCE_TYPE_UNSPECIFIED`, `ESXI`, `VCSA`. |
| `uid` | string | Output only. System-generated unique identifier for the resource. |
| `updateTime` | string (google-datetime) | Output only. Last update time of this resource. |

### `ManagementCluster` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Required. The user-provided identifier of the new `Cluster`. The identifier must meet the following requirements: \* Only contains 1-63 alphanumeric characters and hyphens \* Begins with an alphabetical character \* Ends with a non-hyphen character \* Not formatted as a UUID \* Complies with RFC 1034 (https://datatracker.ietf.org/doc/html/rfc1034) (section 3.5) |
| `nodeTypeConfigs` | `map<string, NodeTypeConfig>` | Required. The map of cluster node types in this cluster, where the key is canonical identifier of the node type (corresponds to the `NodeType`). |
| `placementGroup` | string | Optional. The identifier of the placement group for management cluster nodes. A placement group is an internal Google identifier for a group of resources that are physically located within the same fault domain. If provided, nodes for this cluster are placed within the specified placement group. If this field is omitted, the system selects an appropriate placement group. |
| `stretchedClusterConfig` | StretchedClusterConfig | Optional. Configuration of a stretched cluster. Required for STRETCHED private clouds. |

### `ManagementDnsZoneBinding` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Creation time of this resource. |
| `description` | string | User-provided description for this resource. |
| `name` | string | Output only. The resource name of this binding. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/managementDnsZoneBindings/my-management-dns-zone-binding` |
| `state` | string enum | Output only. The state of the resource. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `CREATING`, `UPDATING`, `DELETING`, `FAILED`. |
| `uid` | string | Output only. System-generated unique identifier for the resource. |
| `updateTime` | string (google-datetime) | Output only. Last update time of this resource. |
| `vmwareEngineNetwork` | string | Network to bind is a VMware Engine network. Specify the name in the following form for VMware engine network: `projects/{project}/locations/global/vmwareEngineNetworks/{vmware_engine_network_id}`. `{project}` can either be a project number or a project ID. |
| `vpcNetwork` | string | Network to bind is a standard consumer VPC. Specify the name in the following form for consumer VPC network: `projects/{project}/global/networks/{network_id}`. `{project}` can either be a project number or a project ID. |

### `MigrateManagementVmsRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Required. The user-provided identifier of the workload cluster to which the management VMs are to be migrated. The cluster must be in the same private cloud as the one specified in `name`, and must be a workload cluster. The eventual cluster name will be constructed from the private cloud name and this cluster ID. |
| `etag` | string | Optional. Checksum used to ensure that the user-provided value is up to date before the server processes the request. The server compares provided checksum with the current checksum of the resource. If the user-provided value is out of date, this request returns an `ABORTED` error. |
| `requestId` | string | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if the original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `MountDatastoreRequest` fields

| Field | Type | Description |
|---|---|---|
| `datastoreMountConfig` | DatastoreMountConfig | Required. The datastore mount configuration. |
| `ignoreColocation` | boolean | Optional. If set to true, the colocation requirement will be ignored. If set to false, the colocation requirement will be enforced. If not set, the colocation requirement will be enforced. Colocation requirement is the requirement that the cluster must be in the same region/zone of datastore(regional/zonal datastore). |
| `requestId` | string | Optional. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | boolean | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

### `NetworkConfig` fields

| Field | Type | Description |
|---|---|---|
| `dnsServerIp` | string | Output only. DNS Server IP of the Private Cloud. All DNS queries can be forwarded to this address for name resolution of Private Cloud's management entities like vCenter, NSX-T Manager and ESXi hosts. |
| `managementCidr` | string | Required. Management CIDR used by VMware management appliances. |
| `managementIpAddressLayoutVersion` | integer (int32) | Output only. The IP address layout version of the management IP address range. Possible versions include: \* `managementIpAddressLayoutVersion=1`: Indicates the legacy IP address layout used by some existing private clouds. This is no longer supported for new private clouds as it does not support all features. \* `managementIpAddressLayoutVersion=2`: Indicates the latest IP address layout used by all newly created private clouds. This version supports all current features. |
| `vmwareEngineNetwork` | string | Optional. The relative resource name of the VMware Engine network attached to the private cloud. Specify the name in the following form: `projects/{project}/locations/{location}/vmwareEngineNetworks/{vmware_engine_network_id}` where `{project}` can either be a project number or a project ID. |
| `vmwareEngineNetworkCanonical` | string | Output only. The canonical name of the VMware Engine network in the form: `projects/{project_number}/locations/{location}/vmwareEngineNetworks/{vmware_engine_network_id}` |

### `NetworkPeering` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Creation time of this resource. |
| `description` | string | Optional. User-provided description for this network peering. |
| `exchangeSubnetRoutes` | boolean | Optional. True if full mesh connectivity is created and managed automatically between peered networks; false otherwise. Currently this field is always true because Google Compute Engine automatically creates and manages subnetwork routes between two VPC networks when peering state is 'ACTIVE'. |
| `exportCustomRoutes` | boolean | Optional. True if custom routes are exported to the peered network; false otherwise. The default value is true. |
| `exportCustomRoutesWithPublicIp` | boolean | Optional. True if all subnet routes with a public IP address range are exported; false otherwise. The default value is true. IPv4 special-use ranges (https://en.wikipedia.org/wiki/IPv4#Special_addresses) are always exported to peers and are not controlled by this field. |
| `importCustomRoutes` | boolean | Optional. True if custom routes are imported from the peered network; false otherwise. The default value is true. |
| `importCustomRoutesWithPublicIp` | boolean | Optional. True if all subnet routes with public IP address range are imported; false otherwise. The default value is true. IPv4 special-use ranges (https://en.wikipedia.org/wiki/IPv4#Special_addresses) are always imported to peers and are not controlled by this field. |
| `name` | string | Output only. Identifier. The resource name of the network peering. NetworkPeering is a global resource and location can only be global. Resource names are scheme-less URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global/networkPeerings/my-peering` |
| `peerMtu` | integer (int32) | Optional. Maximum transmission unit (MTU) in bytes. The default value is `1500`. If a value of `0` is provided for this field, VMware Engine uses the default value instead. |
| `peerNetwork` | string | Required. The relative resource name of the network to peer with a standard VMware Engine network. The provided network can be a consumer VPC network or another standard VMware Engine network. If the `peer_network_type` is VMWARE_ENGINE_NETWORK, specify the name in the form: `projects/{project}/locations/global/vmwareEngineNetworks/{vmware_engine_network_id}`. Otherwise specify the name in the form: `projects/{project}/global/networks/{network_id}`, where `{project}` can either be a project number or a project ID. |
| `peerNetworkType` | string enum | Required. The type of the network to peer with the VMware Engine network. Values: `PEER_NETWORK_TYPE_UNSPECIFIED`, `STANDARD`, `VMWARE_ENGINE_NETWORK`, `PRIVATE_SERVICES_ACCESS`, `NETAPP_CLOUD_VOLUMES`, `THIRD_PARTY_SERVICE`, `DELL_POWERSCALE`, `GOOGLE_CLOUD_NETAPP_VOLUMES`, `GOOGLE_CLOUD_FILESTORE_INSTANCES`. |
| `state` | string enum | Output only. State of the network peering. This field has a value of 'ACTIVE' when there's a matching configuration in the peer network. New values may be added to this enum when appropriate. Values: `STATE_UNSPECIFIED`, `INACTIVE`, `ACTIVE`, `CREATING`, `DELETING`. |
| `stateDetails` | string | Output only. Output Only. Details about the current state of the network peering. |
| `uid` | string | Output only. System-generated unique identifier for the resource. |
| `updateTime` | string (google-datetime) | Output only. Last update time of this resource. |
| `vmwareEngineNetwork` | string | Required. The relative resource name of the VMware Engine network. Specify the name in the following form: `projects/{project}/locations/{location}/vmwareEngineNetworks/{vmware_engine_network_id}` where `{project}` can either be a project number or a project ID. |

### `NetworkPolicy` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Creation time of this resource. |
| `description` | string | Optional. User-provided description for this network policy. |
| `edgeServicesCidr` | string | Required. IP address range in CIDR notation used to create internet access and external IP access. An RFC 1918 CIDR block, with a "/26" prefix, is required. The range cannot overlap with any prefixes either in the consumer VPC network or in use by the private clouds attached to that VPC network. |
| `externalIp` | NetworkService | Network service that allows External IP addresses to be assigned to VMware workloads. This service can only be enabled when `internet_access` is also enabled. |
| `internetAccess` | NetworkService | Network service that allows VMware workloads to access the internet. |
| `name` | string | Output only. Identifier. The resource name of this network policy. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/networkPolicies/my-network-policy` |
| `uid` | string | Output only. System-generated unique identifier for the resource. |
| `updateTime` | string (google-datetime) | Output only. Last update time of this resource. |
| `vmwareEngineNetwork` | string | Optional. The relative resource name of the VMware Engine network. Specify the name in the following form: `projects/{project}/locations/{location}/vmwareEngineNetworks/{vmware_engine_network_id}` where `{project}` can either be a project number or a project ID. |
| `vmwareEngineNetworkCanonical` | string | Output only. The canonical name of the VMware Engine network in the form: `projects/{project_number}/locations/{location}/vmwareEngineNetworks/{vmware_engine_network_id}` |

### `NetworkService` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | True if the service is enabled; false otherwise. |
| `state` | string enum | Output only. State of the service. New values may be added to this enum when appropriate. Values: `STATE_UNSPECIFIED`, `UNPROVISIONED`, `RECONCILING`, `ACTIVE`. |

### `NfsDatastore` fields

| Field | Type | Description |
|---|---|---|
| `googleFileService` | GoogleFileService | Google file service configuration |
| `googleVmwareFileService` | GoogleVmwareFileService | GCVE file service configuration |
| `thirdPartyFileService` | ThirdPartyFileService | Third party file service configuration |

### `Node` fields

| Field | Type | Description |
|---|---|---|
| `customCoreCount` | string (int64) | Output only. Customized number of cores |
| `fqdn` | string | Output only. Fully qualified domain name of the node. |
| `internalIp` | string | Output only. Internal IP address of the node. |
| `name` | string | Output only. The resource name of this node. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: projects/my-project/locations/us-central1-a/privateClouds/my-cloud/clusters/my-cluster/nodes/my-node |
| `nodeTypeId` | string | Output only. The canonical identifier of the node type (corresponds to the `NodeType`). For example: standard-72. |
| `state` | string enum | Output only. The state of the appliance. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `CREATING`, `FAILED`, `UPGRADING`. |
| `version` | string | Output only. The version number of the VMware ESXi management component in this cluster. |

### `NodeType` fields

| Field | Type | Description |
|---|---|---|
| `availableCustomCoreCounts` | `array<integer (int32)>` | Output only. List of possible values of custom core count. |
| `capabilities` | `array<string enum>` | Output only. Capabilities of this node type. Values: `CAPABILITY_UNSPECIFIED`, `STRETCHED_CLUSTERS`. |
| `diskSizeGb` | integer (int32) | Output only. The amount of storage available, defined in GB. |
| `displayName` | string | Output only. The friendly name for this node type. For example: ve1-standard-72 |
| `families` | `array<string>` | Output only. Families of the node type. For node types to be in the same cluster they must share at least one element in the `families`. |
| `kind` | string enum | Output only. The type of the resource. Values: `KIND_UNSPECIFIED`, `STANDARD`, `STORAGE_ONLY`. |
| `memoryGb` | integer (int32) | Output only. The amount of physical memory available, defined in GB. |
| `name` | string | Output only. The resource name of this node type. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-proj/locations/us-central1-a/nodeTypes/standard-72` |
| `nodeTypeId` | string | Output only. The canonical identifier of the node type (corresponds to the `NodeType`). For example: standard-72. |
| `totalCoreCount` | integer (int32) | Output only. The total number of CPU cores in a single node. |
| `virtualCpuCount` | integer (int32) | Output only. The total number of virtual CPUs in a single node. |

### `NodeTypeConfig` fields

| Field | Type | Description |
|---|---|---|
| `customCoreCount` | integer (int32) | Optional. Customized number of cores available to each node of the type. This number must always be one of `nodeType.availableCustomCoreCounts`. If zero is provided max value from `nodeType.availableCustomCoreCounts` will be used. |
| `nodeCount` | integer (int32) | Required. The number of nodes of this type in the cluster |

### `Nsx` fields

| Field | Type | Description |
|---|---|---|
| `fqdn` | string | Fully qualified domain name of the appliance. |
| `internalIp` | string | Internal IP address of the appliance. |
| `state` | string enum | Output only. The state of the appliance. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `CREATING`. |
| `version` | string | Version of the appliance. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `OperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. True if the user has requested cancellation of the operation; false otherwise. Operations that have successfully been cancelled have Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `PeeringRoute` fields

| Field | Type | Description |
|---|---|---|
| `destRange` | string | Output only. Destination range of the peering route in CIDR notation. |
| `direction` | string enum | Output only. Direction of the routes exchanged with the peer network, from the VMware Engine network perspective: \* Routes of direction `INCOMING` are imported from the peer network. \* Routes of direction `OUTGOING` are exported from the intranet VPC network of the VMware Engine network. Values: `DIRECTION_UNSPECIFIED`, `INCOMING`, `OUTGOING`. |
| `imported` | boolean | Output only. True if the peering route has been imported from a peered VPC network; false otherwise. The import happens if the field `NetworkPeering.importCustomRoutes` is true for this network, `NetworkPeering.exportCustomRoutes` is true for the peer VPC network, and the import does not result in a route conflict. |
| `nextHopRegion` | string | Output only. Region containing the next hop of the peering route. This field only applies to dynamic routes in the peer VPC network. |
| `priority` | string (int64) | Output only. The priority of the peering route. |
| `type` | string enum | Output only. Type of the route in the peer VPC network. Values: `TYPE_UNSPECIFIED`, `DYNAMIC_PEERING_ROUTE`, `STATIC_PEERING_ROUTE`, `SUBNET_PEERING_ROUTE`. |

### `Policy` fields

| Field | Type | Description |
|---|---|---|
| `auditConfigs` | `array<AuditConfig>` | Specifies cloud audit logging configuration for this policy. |
| `bindings` | `array<Binding>` | Associates a list of `members`, or principals, with a `role`. Optionally, may specify a `condition` that determines how and when the `bindings` are applied. Each of the `bindings` must contain at least one principal. The `bindings` in a `Policy` can refer to up to 1,500 principals; up to 250 of these principals can be Google groups. Each occurrence of a principal counts towards these limits. For example, if the `bindings` grant 50 different roles to `user:alice@example.com`, and not to any other principal, then you can add another 1,450 principals to the `bindings` in the `Policy`. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform policy updates in order to avoid race conditions: An `etag` is returned in the response to `getIamPolicy`, and systems are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy. \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. |
| `version` | integer (int32) | Specifies the format of the policy. Valid values are `0`, `1`, and `3`. Requests that specify an invalid value are rejected. Any operation that affects conditional role bindings must specify version `3`. This requirement applies to the following operations: \* Getting a policy that includes a conditional role binding \* Adding a conditional role binding to a policy \* Changing a conditional role binding in a policy \* Removing any role binding, with or without a condition, from a policy that includes conditions \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. If a policy does not include any conditions, operations on that policy may specify any valid version or leave the field unset. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `Principal` fields

| Field | Type | Description |
|---|---|---|
| `serviceAccount` | string | The service account which needs to be granted the permission. |
| `user` | string | The user who needs to be granted permission. |

### `PrivateCloud` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Creation time of this resource. |
| `deleteTime` | string (google-datetime) | Output only. Time when the resource was scheduled for deletion. |
| `description` | string | User-provided description for this private cloud. |
| `encryptionConfig` | EncryptionConfig | Optional. Encryption configuration for the private cloud. If this field is left unspecified, Google default encryption is used. |
| `expireTime` | string (google-datetime) | Output only. Time when the resource will be irreversibly deleted. |
| `hcx` | Hcx | Output only. HCX appliance. |
| `managementCluster` | ManagementCluster | Required. Input only. The management cluster for this private cloud. This field is required during creation of the private cloud to provide details for the default cluster. The following fields can't be changed after private cloud creation: `ManagementCluster.clusterId`, `ManagementCluster.nodeTypeId`. |
| `name` | string | Output only. Identifier. The resource name of this private cloud. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` |
| `networkConfig` | NetworkConfig | Required. Network configuration of the private cloud. |
| `nsx` | Nsx | Output only. NSX appliance. |
| `state` | string enum | Output only. State of the resource. New values may be added to this enum when appropriate. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `CREATING`, `UPDATING`, `FAILED`, `DELETED`, `PURGING`. |
| `type` | string enum | Optional. Type of the private cloud. Defaults to STANDARD. Values: `STANDARD`, `TIME_LIMITED`, `STRETCHED`. |
| `uid` | string | Output only. System-generated unique identifier for the resource. |
| `updateTime` | string (google-datetime) | Output only. Last update time of this resource. |
| `vcenter` | Vcenter | Output only. Vcenter appliance. |

### `PrivateConnection` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Creation time of this resource. |
| `description` | string | Optional. User-provided description for this private connection. |
| `name` | string | Output only. The resource name of the private connection. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/privateConnections/my-connection` |
| `peeringId` | string | Output only. VPC network peering id between given network VPC and VMwareEngineNetwork. |
| `peeringState` | string enum | Output only. Peering state between service network and VMware Engine network. Values: `PEERING_STATE_UNSPECIFIED`, `PEERING_ACTIVE`, `PEERING_INACTIVE`. |
| `routingMode` | string enum | Optional. Routing Mode. Default value is set to GLOBAL. For type = PRIVATE_SERVICE_ACCESS, this field can be set to GLOBAL or REGIONAL, for other types only GLOBAL is supported. Values: `ROUTING_MODE_UNSPECIFIED`, `GLOBAL`, `REGIONAL`. |
| `serviceNetwork` | string | Required. Service network to create private connection. Specify the name in the following form: `projects/{project}/global/networks/{network_id}` For type = PRIVATE_SERVICE_ACCESS, this field represents servicenetworking VPC, e.g. projects/project-tp/global/networks/servicenetworking. For type = NETAPP_CLOUD_VOLUME, this field represents NetApp service VPC, e.g. projects/project-tp/global/networks/netapp-tenant-vpc. For type = DELL_POWERSCALE, this field represent Dell service VPC, e.g. projects/project-tp/global/networks/dell-tenant-vpc. For type= THIRD_PARTY_SERVICE, this field could represent a consumer VPC or any other producer VPC to which the VMware Engine Network needs to be connected, e.g. projects/project/global/networks/vpc. |
| `state` | string enum | Output only. State of the private connection. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `UPDATING`, `DELETING`, `UNPROVISIONED`, `FAILED`. |
| `type` | string enum | Required. Private connection type. Values: `TYPE_UNSPECIFIED`, `PRIVATE_SERVICE_ACCESS`, `NETAPP_CLOUD_VOLUMES`, `DELL_POWERSCALE`, `THIRD_PARTY_SERVICE`. |
| `uid` | string | Output only. System-generated unique identifier for the resource. |
| `updateTime` | string (google-datetime) | Output only. Last update time of this resource. |
| `vmwareEngineNetwork` | string | Required. The relative resource name of Legacy VMware Engine network. Specify the name in the following form: `projects/{project}/locations/{location}/vmwareEngineNetworks/{vmware_engine_network_id}` where `{project}`, `{location}` will be same as specified in private connection resource name and `{vmware_engine_network_id}` will be in the form of `{location}`-default e.g. projects/project/locations/us-central1/vmwareEngineNetworks/us-central1-default. |
| `vmwareEngineNetworkCanonical` | string | Output only. The canonical name of the VMware Engine network in the form: `projects/{project_number}/locations/{location}/vmwareEngineNetworks/{vmware_engine_network_id}` |

### `RepairManagementDnsZoneBindingRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if the original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `ResetNsxCredentialsRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `ResetVcenterCredentialsRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `username` | string | Optional. The username of the user to be to reset the credentials. The default value of this field is CloudOwner@gve.local. The provided value should be one of the following: solution-user-01@gve.local, solution-user-02@gve.local, solution-user-03@gve.local, solution-user-04@gve.local, solution-user-05@gve.local, zertoadmin@gve.local. |

### `RevokeDnsBindPermissionRequest` fields

| Field | Type | Description |
|---|---|---|
| `principal` | Principal | Required. The consumer provided user/service account which needs to be granted permission to bind with the intranet VPC corresponding to the consumer project. Principal can be a user or a service account. For example, to specify the user `user@example.com`, use `"principal": {"user": "user@example.com"}` and to specify the service account `service-account@gserviceaccount.com`, use `"principal": {"serviceAccount": "service-account@gserviceaccount.com"}`. |
| `requestId` | string | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `Schedule` fields

| Field | Type | Description |
|---|---|---|
| `constraints` | Constraints | Output only. Output Only. Constraints applied to the schedule. These constraints should be applicable at the time of any rescheduling. |
| `editWindow` | Interval | Output only. Output Only. The schedule is open for edits during this time interval or window. |
| `lastEditor` | string enum | Output only. Output Only. Indicates who most recently edited the upgrade schedule. The value is updated whenever the upgrade is rescheduled. Values: `EDITOR_UNSPECIFIED`, `SYSTEM`, `USER`. |
| `startTime` | string (google-datetime) | Required. The scheduled start time for the upgrade. |
| `weeklyWindows` | `array<TimeWindow>` | Required. Weekly time windows for upgrade activities. The server performs upgrade activities during these time windows to minimize disruptions. |

### `SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | Policy | REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |
| `updateMask` | string (google-fieldmask) | OPTIONAL: A FieldMask specifying which fields of the policy to modify. Only the fields in the mask will be modified. If no mask is provided, the following default mask is used: `paths: "bindings, etag"` |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `StretchedClusterConfig` fields

| Field | Type | Description |
|---|---|---|
| `preferredLocation` | string | Required. Zone that will remain operational when connection between the two zones is lost. Specify the resource name or ID of a zone that belongs to the region of the private cloud. For example: `projects/{project}/locations/europe-west3-a` or `europe-west3-a`, where `{project}` can either be a project number or a project ID. |
| `preferredLocationPlacementGroup` | string | Optional. The identifier of the placement group for preferred location cluster nodes. A placement group is an internal Google identifier for a group of resources that are physically located within the same fault domain. If provided, nodes for this cluster are placed within the specified placement group. If this field is omitted, the system selects an appropriate placement group. |
| `secondaryLocation` | string | Required. Additional zone for a higher level of availability and load balancing. Specify the resource name or ID of a zone that belongs to the region of the private cloud. For example: `projects/{project}/locations/europe-west3-b` or `europe-west3-b`, where `{project}` can either be a project number or a project ID. |
| `secondaryLocationPlacementGroup` | string | Optional. The identifier of the placement group for secondary location cluster nodes. A placement group is an internal Google identifier for a group of resources that are physically located within the same fault domain. If provided, nodes for this cluster are placed within the specified placement group. If this field is omitted, the system selects an appropriate placement group. |

### `Subnet` fields

| Field | Type | Description |
|---|---|---|
| `gatewayIp` | string | The IP address of the gateway of this subnet. Must fall within the IP prefix defined above. |
| `ipCidrRange` | string | The IP address range of the subnet in CIDR format '10.0.0.0/24'. |
| `name` | string | Output only. Identifier. The resource name of this subnet. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/subnets/my-subnet` |
| `state` | string enum | Output only. The state of the resource. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `CREATING`, `UPDATING`, `DELETING`, `RECONCILING`, `FAILED`. |
| `type` | string | Output only. The type of the subnet. For example "management" or "userDefined". |
| `vlanId` | integer (int32) | Output only. VLAN ID of the VLAN on which the subnet is configured |

### `TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of `TestIamPermissionsRequest.permissions` that the caller is allowed (request type name corrected; see Notes). |

### `ThirdPartyFileService` fields

| Field | Type | Description |
|---|---|---|
| `fileShare` | string | Required. Required Mount Folder name |
| `network` | string | Required. Required to identify vpc peering used for NFS access network name of NFS's vpc e.g. projects/project-id/global/networks/my-network_id |
| `servers` | `array<string>` | Required. Server IP addresses of the NFS file service. NFS v3, provide a single IP address or DNS name. Multiple servers can be supported in future when NFS 4.1 protocol support is enabled. |

### `Thresholds` fields

| Field | Type | Description |
|---|---|---|
| `scaleIn` | integer (int32) | Required. The utilization triggering the scale-in operation in percent. |
| `scaleOut` | integer (int32) | Required. The utilization triggering the scale-out operation in percent. |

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
| `dayOfWeek` | string enum | Required. Day of the week for this window. Values: `DAY_OF_WEEK_UNSPECIFIED`, `MONDAY`, `TUESDAY`, `WEDNESDAY`, `THURSDAY`, `FRIDAY`, `SATURDAY`, `SUNDAY`. |
| `duration` | string (google-duration) | Required. The duration of the window. The max allowed duration for any window is 24 hours. |
| `startTime` | TimeOfDay | Required. Time in UTC when the window starts. |

### `UndeletePrivateCloudRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Optional. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `UnmountDatastoreRequest` fields

| Field | Type | Description |
|---|---|---|
| `datastore` | string | Required. The resource name of the datastore to unmount. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/datastores/my-datastore` |
| `requestId` | string | Optional. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | boolean | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

### `Upgrade` fields

| Field | Type | Description |
|---|---|---|
| `componentUpgrades` | `array<VmwareUpgradeComponent>` | Output only. Output Only. The list of component upgrades. |
| `createTime` | string (google-datetime) | Output only. Output Only. Creation time of this resource. |
| `description` | string | Output only. Output Only. The description of the upgrade. This is used to provide additional information about the private cloud upgrade, such as the upgrade's purpose, the changes included in the upgrade, or any other relevant information about the upgrade. |
| `endTime` | string (google-datetime) | Output only. Output Only. End time of the upgrade. |
| `estimatedDuration` | string (google-duration) | Output only. Output Only. The estimated total duration of the upgrade. This information can be used to plan or schedule upgrades to minimize disruptions. Please note that the estimated duration is only an estimate. The actual upgrade duration may vary. |
| `etag` | string | The etag for the upgrade resource. If this is provided on update, it must match the server's etag. |
| `name` | string | Output only. Identifier. The resource name of the private cloud `Upgrade`. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-west1-a/privateClouds/my-cloud/upgrades/my-upgrade` |
| `schedule` | Schedule | Schedule details for the upgrade. |
| `startVersion` | string | Output only. Output Only. The start version |
| `state` | string enum | Output only. The current state of the upgrade. Values: `STATE_UNSPECIFIED`, `SCHEDULED`, `ONGOING`, `SUCCEEDED`, `PAUSED`, `FAILED`, `CANCELLING`, `CANCELLED`, `RESCHEDULING`. |
| `targetVersion` | string | Output only. Output Only. The target version |
| `type` | string enum | Output only. Output Only. The type of upgrade. Values: `TYPE_UNSPECIFIED`, `VSPHERE_UPGRADE`, `VSPHERE_PATCH`, `WORKAROUND`, `FIRMWARE_UPGRADE`, `SWITCH_UPGRADE`, `OTHER`, `INFRASTRUCTURE_UPGRADE`. |
| `uid` | string | Output only. System-generated unique identifier for the resource. |
| `updateTime` | string (google-datetime) | Output only. Output Only. Last update time of this resource. |
| `version` | string | Output only. |

### `Vcenter` fields

| Field | Type | Description |
|---|---|---|
| `fqdn` | string | Fully qualified domain name of the appliance. |
| `internalIp` | string | Internal IP address of the appliance. |
| `state` | string enum | Output only. The state of the appliance. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `CREATING`. |
| `version` | string | Version of the appliance. |

### `VmwareEngineNetwork` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Creation time of this resource. |
| `description` | string | User-provided description for this VMware Engine network. |
| `etag` | string | Checksum that may be sent on update and delete requests to ensure that the user-provided value is up to date before the server processes a request. The server computes checksums based on the value of other fields in the request. |
| `name` | string | Output only. Identifier. The resource name of the VMware Engine network. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global/vmwareEngineNetworks/my-network` |
| `state` | string enum | Output only. State of the VMware Engine network. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `UPDATING`, `DELETING`. |
| `type` | string enum | Required. VMware Engine network type. Values: `TYPE_UNSPECIFIED`, `LEGACY`, `STANDARD`. |
| `uid` | string | Output only. System-generated unique identifier for the resource. |
| `updateTime` | string (google-datetime) | Output only. Last update time of this resource. |
| `vpcNetworks` | `array<VpcNetwork>` | Output only. VMware Engine service VPC networks that provide connectivity from a private cloud to customer projects, the internet, and other Google Cloud services. |

### `VmwareUpgradeComponent` fields

| Field | Type | Description |
|---|---|---|
| `componentType` | string enum | Output only. Type of component Values: `VMWARE_COMPONENT_TYPE_UNSPECIFIED`, `VCENTER`, `ESXI`, `NSXT_UC`, `NSXT_EDGE`, `NSXT_MGR`, `HCX`, `VSAN`, `DVS`, `NAMESERVER_VM`, `KMS_VM`, `WITNESS_VM`, `NSXT`, `CLUSTER`, `VM_TOOLS`. |
| `state` | string enum | Output only. Component's upgrade state. Values: `STATE_UNSPECIFIED`, `RUNNING`, `PAUSED`, `SUCCEEDED`, `FAILED`, `NOT_STARTED`, `NOT_APPLICABLE`. |

### `VpcNetwork` fields

| Field | Type | Description |
|---|---|---|
| `network` | string | Output only. The relative resource name of the service VPC network this VMware Engine network is attached to. For example: `projects/123123/global/networks/my-network` |
| `type` | string enum | Output only. Type of VPC network (INTRANET, INTERNET, or GOOGLE_CLOUD) Values: `TYPE_UNSPECIFIED`, `INTRANET`, `INTERNET`, `GOOGLE_CLOUD`. |

### `WeeklyTimeInterval` fields

| Field | Type | Description |
|---|---|---|
| `endDay` | string enum | Output only. The day on which the interval ends. Can be same as start day. Values: `DAY_OF_WEEK_UNSPECIFIED`, `MONDAY`, `TUESDAY`, `WEDNESDAY`, `THURSDAY`, `FRIDAY`, `SATURDAY`, `SUNDAY`. |
| `endTime` | TimeOfDay | Output only. The time on the end day at which the interval ends. |
| `startDay` | string enum | Output only. The day on which the interval starts. Values: `DAY_OF_WEEK_UNSPECIFIED`, `MONDAY`, `TUESDAY`, `WEDNESDAY`, `THURSDAY`, `FRIDAY`, `SATURDAY`, `SUNDAY`. |
| `startTime` | TimeOfDay | Output only. The time on the start day at which the interval starts. |

## Notes

- Generated from the Discovery document(s) v1 of `vmwareengine` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/vmwareengine.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261012) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vmwareengine.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource.
- Adapted from the Discovery document: the `AuditConfig` description embeds an "Example Policy with multiple AuditConfigs" in one line with the proto field names (`audit_configs`, `audit_log_configs`, `log_type`, `exempted_members`); this page shows it as a JSON block of a `Policy` with the REST JSON (camelCase) field names; the values are unchanged.
- Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value (`"expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Corrected from the Discovery document (the text above is verbatim): the `serviceNetwork` description of `PrivateConnection` says "For type = NETAPP_CLOUD_VOLUME", but the `type` field of the same schema has no such value; its NetApp value is `NETAPP_CLOUD_VOLUMES` (Values: `TYPE_UNSPECIFIED`, `PRIVATE_SERVICE_ACCESS`, `NETAPP_CLOUD_VOLUMES`, `DELL_POWERSCALE`, `THIRD_PARTY_SERVICE`).
- Source inconsistency (the text above is verbatim): the `managementCluster` description of `PrivateCloud` says "The following fields can't be changed after private cloud creation: `ManagementCluster.clusterId`, `ManagementCluster.nodeTypeId`.", but `ManagementCluster` has no `nodeTypeId` field in the Discovery document; its fields are `clusterId`, `nodeTypeConfigs`, `placementGroup` and `stretchedClusterConfig`, and the node type is given as a key of `nodeTypeConfigs` ("the key is canonical identifier of the node type (corresponds to the `NodeType`)"). The proto comment has the same reference (`google/cloud/vmwareengine/v1/vmwareengine_resources.proto`, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/vmwareengine/v1/vmwareengine_resources.proto, commit `97f6460`, retrieved 2026-11-30), so it appears to be left from an earlier field; this page does not state which other fields can be changed after creation.
- Corrected from the Discovery document (the text above is verbatim): the `principal` description of `RevokeDnsBindPermissionRequest` repeats the text of `GrantDnsBindPermissionRequest.principal`, "The consumer provided user/service account which needs to be granted permission to bind with the intranet VPC corresponding to the consumer project."; in a revoke request, `principal` is the user or service account whose permission is revoked. The RPC comment of `RevokeDnsBindPermission` says "Revokes the bind permission from the customer provided principal(user / service account) on the intranet VPC associated with the consumer project." (`google/cloud/vmwareengine/v1/vmwareengine.proto`, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/vmwareengine/v1/vmwareengine.proto, commit `97f6460`, retrieved 2026-11-30; the request comment there has the same repeated text), and the `--user` / `--service-account` flags of `gcloud vmware dns-bind-permission revoke` say "whose permission needs to be revoked". The `Principal` fields ("needs to be granted the permission") describe the shared type, which is also used by grant requests and by `DnsBindPermission.principals`.
- Corrected from the Discovery document: the `AuditLogConfig` description gives the example `{ "audit_log_configs": [ { "log_type": "DATA_READ", "exempted_members": [ "user:jose@example.com" ] }, { "log_type": "DATA_WRITE" } ] }`, which is the `auditLogConfigs` array of the parent `AuditConfig` written with proto field names, not an `AuditLogConfig` value; the table shows the two array elements as `AuditLogConfig` values with the REST JSON (camelCase) field names `logType` and `exemptedMembers` (a whole `AuditConfig` with the same values in REST JSON: `{ "service": "allServices", "auditLogConfigs": [ { "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }, { "logType": "DATA_WRITE" } ] }`).
- Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Source: https://vmwareengine.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
