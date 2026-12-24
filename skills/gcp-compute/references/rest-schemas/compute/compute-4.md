---
source:
  - https://compute.googleapis.com/$discovery/rest?version=v1
  - https://compute.googleapis.com/$discovery/rest?version=preview
  - https://compute.googleapis.com/$discovery/rest?version=beta
  - https://compute.googleapis.com/$discovery/rest?version=alpha
---

# Compute Engine API message schemas (compute) (part 4/15)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/compute/`.

### `ForwardingRule` (alpha)

- Represents a Forwarding Rule resource. Forwarding rule resources in Google Cloud can be either regional or global in scope: \* Global (https://cloud.google.com/compute/docs/reference/rest/alpha/globalForwardingRules) \* Regional (https://cloud.google.com/compute/docs/reference/rest/alpha/forwardingRules) A forwarding rule and its corresponding IP address represent the frontend configuration of a Google Cloud load balancer. Forwarding rules can also reference target instances and Cloud VPN Classic gateways (targetVpnGateway). For more information, read Forwarding rule concepts and Using protocol forwarding.
- Version: alpha

### `ForwardingRule` (preview)

- Represents a Forwarding Rule resource. Forwarding rule resources in Google Cloud can be either regional or global in scope: \* Global (https://cloud.google.com/compute/docs/reference/rest/v1/globalForwardingRules) \* Regional (https://cloud.google.com/compute/docs/reference/rest/v1/forwardingRules) A forwarding rule and its corresponding IP address represent the frontend configuration of a Google Cloud load balancer. Forwarding rules can also reference target instances and Cloud VPN Classic gateways (targetVpnGateway). For more information, read Forwarding rule concepts and Using protocol forwarding.
- Version: preview

### `ForwardingRuleAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `ForwardingRuleAttachedExtension`

- Reference to an extension resource that is attached to this ForwardingRule.
- Version: v1 (same fields in preview, beta, alpha)

### `ForwardingRuleList`

- Contains a list of ForwardingRule resources.
- Version: v1 (same fields in preview, beta, alpha)

### `ForwardingRuleReference`

- Version: v1 (same fields in preview, beta, alpha)

### `ForwardingRuleServiceDirectoryRegistration`

- Describes the auto-registration of the forwarding rule to Service Directory. The region and project of the Service Directory resource generated from this registration will be the same as this forwarding rule.
- Version: v1 (same fields in preview, beta, alpha)

### `ForwardingRulesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `FutureReservation`

- Version: v1 (same fields in preview)

### `FutureReservation` (beta)

- Version: beta (same fields in alpha)

### `FutureReservationCommitmentInfo`

- Version: v1 (same fields in preview, beta)

### `FutureReservationCommitmentInfo` (alpha)

- Version: alpha

### `FutureReservationParams`

- Additional future reservation params.
- Version: v1 (same fields in preview, beta, alpha)

### `FutureReservationSpecificSKUProperties`

- Version: v1 (same fields in preview, beta, alpha)

### `FutureReservationStatus`

- \[Output only\] Represents status related to the future reservation.
- Version: v1 (same fields in preview, beta, alpha)

### `FutureReservationStatusExistingMatchingUsageInfo`

- \[Output Only\] Represents the existing matching usage for the future reservation.
- Version: v1 (same fields in preview, beta, alpha)

### `FutureReservationStatusLastKnownGoodState`

- The state that the future reservation will be reverted to should the amendment be declined.
- Version: v1 (same fields in preview, beta, alpha)

### `FutureReservationStatusLastKnownGoodStateFutureReservationSpecs`

- The properties of the last known good state for the Future Reservation.
- Version: v1 (same fields in preview, beta, alpha)

### `FutureReservationStatusSpecificSKUProperties`

- Properties to be set for the Future Reservation.
- Version: v1 (same fields in preview, beta, alpha)

### `FutureReservationStoragePoolProperties`

- Storage pool properties for the future reservation.
- Version: v1 (same fields in preview, beta, alpha)

### `FutureReservationStoragePoolProvisionedCapacity`

- Storage pool provisioned capacities for each SKU type.
- Version: v1 (same fields in preview, beta, alpha)

### `FutureReservationTimeWindow`

- Version: v1 (same fields in preview, beta, alpha)

### `FutureReservationsAggregatedListResponse`

- Contains a list of future reservations.
- Version: v1 (same fields in preview, beta, alpha)

### `FutureReservationsListResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `FutureReservationsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `FutureResourcesRecommendation`

- Recommendation for single resources specification, to be created in the future.
- Version: v1 (same fields in preview, beta, alpha)

### `FutureResourcesRecommendationOtherLocation`

- Information about recommendation status for locations that were allowed but not used by the response.
- Version: v1 (same fields in preview, beta, alpha)

### `FutureResourcesSpec`

- Specification of resources to be created at some time in the future within an optionally specified set of locations, and within the specified time range.
- Version: v1 (same fields in preview)

### `FutureResourcesSpec` (beta)

- Specification of resources to be created at some time in the future within an optionally specified set of locations, and within the specified time range.
- Version: beta (same fields in alpha)

### `FutureResourcesSpecAggregateResources`

- Version: v1 (same fields in beta)

### `FutureResourcesSpecAggregateResources` (alpha)

- Version: alpha

### `FutureResourcesSpecAggregateResources` (preview)

- Version: preview

### `FutureResourcesSpecLocalSsdPartition`

- Version: v1 (same fields in preview, beta)

### `FutureResourcesSpecLocalSsdPartition` (alpha)

- Version: alpha

### `FutureResourcesSpecLocationPolicy`

- Specification of locations to create resources in.
- Version: v1 (same fields in preview, beta, alpha)

### `FutureResourcesSpecLocationPolicyLocation`

- Preference for a single specified location.
- Version: v1 (same fields in preview, beta, alpha)

### `FutureResourcesSpecSpecificSKUResources`

- Version: v1 (same fields in preview, beta, alpha)

### `FutureResourcesSpecTargetResources`

- Specification of reserved resources.
- Version: v1 (same fields in preview, beta, alpha)

### `GRPCHealthCheck`

- Version: v1 (same fields in preview, beta, alpha)

### `GRPCTLSHealthCheck`

- Version: v1 (same fields in preview, beta, alpha)

### `GetAsyncReplicationStatusResponse`

- Version: alpha

### `GetHealthOperationMetadata`

- Metadata for GetHealth operations.
- Version: v1 (same fields in preview, beta, alpha)

### `GetHealthOperationMetadataHealthInfo`

- Health information.
- Version: v1 (same fields in preview, beta, alpha)

### `GetOwnerInstanceResponse`

- Version: alpha

### `GetVersionOperationMetadata`

- Version: v1 (same fields in preview, beta, alpha)

### `GetVersionOperationMetadataSbomInfo`

- Version: v1 (same fields in preview, beta, alpha)

### `GlobalAddressesMoveRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `GlobalFrontendSettings`

- Represents the Global Frontend Bundle settings for a single project.
- Version: v1 (same fields in preview, beta, alpha)

### `GlobalFrontendSettingsPatchResponse`

- Response to an UpdateGlobalFrontendSettingsRequest.
- Version: v1 (same fields in preview, beta, alpha)

### `GlobalListVmExtensionsResponse`

- Version: preview (same fields in alpha)

### `GlobalNetworkEndpointGroupsAttachEndpointsRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `GlobalNetworkEndpointGroupsDetachEndpointsRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `GlobalOrganizationSetPolicyRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `GlobalSetLabelsRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `GlobalSetPolicyRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `GlobalVmExtension`

- Version: preview (same fields in alpha)

### `GlobalVmExtensionPolicy`

- Message describing GlobalVmExtensionPolicy object.
- Version: v1 (same fields in preview, beta, alpha)

### `GlobalVmExtensionPolicyExtensionPolicy`

- Policy for a single extension.
- Version: v1 (same fields in preview, beta)

### `GlobalVmExtensionPolicyExtensionPolicy` (alpha)

- Policy for a single extension.
- Version: alpha

### `GlobalVmExtensionPolicyInstalledSoftwareSelector`

- Defines the software requirements for a VM extension policy.
- Version: alpha

### `GlobalVmExtensionPolicyInstalledSoftwareSelectorSelectorSet`

- Version: alpha

### `GlobalVmExtensionPolicyInstanceSelector`

- Selector to target VMs for a zone VM extension policy.
- Version: v1 (same fields in preview, beta, alpha)

### `GlobalVmExtensionPolicyLabelSelector`

- A LabelSelector is applicable for a VM only if it matches all labels in the LabelSelector.
- Version: v1 (same fields in preview, beta, alpha)

### `GlobalVmExtensionPolicyList`

- Response to list global VM extension policy resources.
- Version: v1 (same fields in preview, beta, alpha)

### `GlobalVmExtensionPolicyRolloutOperation`

- Represents the rollout operation
- Version: v1 (same fields in preview, beta, alpha)

### `GlobalVmExtensionPolicyRolloutOperationRolloutInput`

- Version: v1 (same fields in preview, beta, alpha)

### `GlobalVmExtensionPolicyRolloutOperationRolloutStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `GlobalVmExtensionPolicyRolloutOperationRolloutStatusRolloutMetadata`

- Version: v1 (same fields in preview, beta, alpha)

### `GlobalVmExtensionPolicyRolloutOperationRolloutStatusRolloutMetadataLocationRolloutStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `GroupMaintenanceInfo`

- Maintenance Info for ReservationBlocks.
- Version: v1 (same fields in preview, beta, alpha)

### `GrpcServiceConfig`

- \[Deprecated\] gRPC config to access the SDS server. gRPC config to access the SDS server.
- Version: alpha

### `GuestAttributes`

- A guest attributes entry.
- Version: v1 (same fields in preview, beta, alpha)

### `GuestAttributesEntry`

- A guest attributes namespace/key/value entry.
- Version: v1 (same fields in preview, beta, alpha)

### `GuestAttributesValue`

- Array of guest attribute namespace/key/value tuples.
- Version: v1 (same fields in preview, beta, alpha)

### `GuestOsFeature`

- Guest OS features.
- Version: v1 (same fields in preview, beta, alpha)

### `HTTP2HealthCheck`

- Version: v1 (same fields in preview, beta)

### `HTTP2HealthCheck` (alpha)

- Version: alpha

### `HTTPHealthCheck`

- Version: v1 (same fields in preview, beta)

### `HTTPHealthCheck` (alpha)

- Version: alpha

### `HTTPSHealthCheck`

- Version: v1 (same fields in preview, beta)

### `HTTPSHealthCheck` (alpha)

- Version: alpha

### `HaController`

- HaController handles failover for a VM Instance.
- Version: preview

### `HaController` (alpha)

- HaController handles failover for a VM Instance.
- Version: alpha

### `HaControllerInstanceNetworkInterface`

- The network interface configuration of the VM instance.
- Version: preview

### `HaControllerNetworkingAutoConfiguration`

- Basic networking configuration. Required backend services and forwarding rules will be automatically created with default parameters.
- Version: preview (same fields in alpha)

### `HaControllerNetworkingAutoConfigurationInternal`

- Internal networking configuration
- Version: preview (same fields in alpha)

### `HaControllerParams`

- Additional HA Controller params.
- Version: preview

### `HaControllerStatus`

- Contains information about current status of the HaController.
- Version: preview (same fields in alpha)

### `HaControllerStatusFailoverProgress`

- Contains information about the current failover operation.
- Version: preview (same fields in alpha)

### `HaControllerStatusFailoverProgressLastFailoverAttempt`

- Version: preview (same fields in alpha)

### `HaControllerStatusZoneStatus`

- Contains the status of a specific zone.
- Version: preview (same fields in alpha)

### `HaControllerStatusZoneStatusLastError`

- Contains details of the last failed operation.
- Version: preview (same fields in alpha)

### `HaControllerZoneConfiguration`

- Config for a zone that the HaController may use for running the VM instance.
- Version: preview

### `HaControllerZoneConfiguration` (alpha)

- Config for a zone that the HaController may use for running the VM instance.
- Version: alpha

### `HaControllerZoneConfigurationNodeAffinity`

- Node Affinity: the configuration of desired nodes onto which the Instance could be scheduled. This message should be an exact copy of the Instances representation of NodeAffinity.
- Version: preview (same fields in alpha)

### `HaControllerZoneConfigurationReservationAffinity`

- Specifies the reservations that this instance can consume from. This message should be an exact copy of the Instances representation of AllocationAffinity.
- Version: preview (same fields in alpha)

### `HaControllersAggregatedList`

- Version: preview (same fields in alpha)

### `HaControllersFailoverRequest`

- Version: preview (same fields in alpha)

### `HaControllersList`

- Version: preview (same fields in alpha)

### `HaControllersScopedList`

- Version: preview (same fields in alpha)

### `HealthAggregationPoliciesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `HealthAggregationPolicy`

- Represents a health aggregation policy. A health aggregation policy resource defines a policy to aggregate health. For more information, see Health checks overview.
- Version: v1 (same fields in preview, beta, alpha)

### `HealthAggregationPolicyAggregatedList`

- Contains a list of HealthAggregationPoliciesScopedList.
- Version: v1 (same fields in preview, beta, alpha)

### `HealthAggregationPolicyList`

- Version: v1 (same fields in preview, beta, alpha)

### `HealthCheck`

- Represents a health check resource. Google Compute Engine has two health check resources: \* Regional \* Global These health check resources can be used for load balancing and for autohealing VMs in a managed instance group (MIG). \*\*Load balancing\*\* Health check requirements vary depending on the type of load balancer. For details about the type of health check supported for each load balancer and corresponding backend type, see Health checks overview: Load balancer guide. \*\*Autohealing in MIGs\*\* The health checks that you use for autohealing VMs in a MIG can be either regional or global. For more information, see Set up an application health check and autohealing. For more information, seeHealth checks overview.
- Version: v1 (same fields in preview, beta)

### `HealthCheck` (alpha)

- Represents a health check resource. Google Compute Engine has two health check resources: \* Regional \* Global These health check resources can be used for load balancing and for autohealing VMs in a managed instance group (MIG). \*\*Load balancing\*\* Health check requirements vary depending on the type of load balancer. For details about the type of health check supported for each load balancer and corresponding backend type, see Health checks overview: Load balancer guide. \*\*Autohealing in MIGs\*\* The health checks that you use for autohealing VMs in a MIG can be either regional or global. For more information, see Set up an application health check and autohealing. For more information, seeHealth checks overview.
- Version: alpha

### `HealthCheckList`

- Contains a list of HealthCheck resources.
- Version: v1 (same fields in preview, beta, alpha)

### `HealthCheckLogConfig`

- Configuration of logging on a health check. If logging is enabled, logs will be exported to Stackdriver.
- Version: v1 (same fields in preview, beta, alpha)

### `HealthCheckReference`

- A full or valid partial URL to a health check. For example, the following are valid URLs: - https://www.googleapis.com/compute/beta/projects/project-id/global/httpHealthChecks/health-check - projects/project-id/global/httpHealthChecks/health-check - global/httpHealthChecks/health-check
- Version: v1 (same fields in preview, beta, alpha)

### `HealthCheckService`

- Represents a Health-Check as a Service resource.
- Version: v1 (same fields in preview)

### `HealthCheckService` (alpha)

- Represents a Health-Check as a Service resource.
- Version: alpha

### `HealthCheckService` (beta)

- Represents a Health-Check as a Service resource.
- Version: beta

### `HealthCheckServiceAggregatedList`

- Contains a list of HealthCheckServicesScopedList.
- Version: v1 (same fields in preview, beta, alpha)

### `HealthCheckServiceReference`

- A full or valid partial URL to a health check service. For example, the following are valid URLs: - https://www.googleapis.com/compute/beta/projects/project-id/regions/us-west1/healthCheckServices/health-check-service - projects/project-id/regions/us-west1/healthCheckServices/health-check-service - regions/us-west1/healthCheckServices/health-check-service
- Version: v1 (same fields in preview, beta, alpha)

### `HealthCheckServicesList`

- Version: v1 (same fields in preview, beta, alpha)

### `HealthCheckServicesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `HealthChecksAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### Shape of `ForwardingRule` (alpha)

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "IPAddress": "string",
  "IPAddresses": "array<string>",
  "IPProtocol": "string enum",
  "allPorts": "boolean",
  "allowGlobalAccess": "boolean",
  "allowPscGlobalAccess": "boolean",
  "attachedExtensions": "array<ForwardingRuleAttachedExtension>",
  "availabilityGroup": "string enum",
  "backendService": "string",
  "baseForwardingRule": "string",
  "childForwardingRules": "array<string>",
  "creationTimestamp": "string",
  "description": "string",
  "externalManagedBackendBucketMigrationState": "string enum",
  "externalManagedBackendBucketMigrationTestingPercentage": "number (float)",
  "fingerprint": "string (byte)",
  "id": "string (uint64)",
  "ipCollection": "string",
  "ipVersion": "string enum",
  "isMirroringCollector": "boolean",
  "kind": "string",
  "labelFingerprint": "string (byte)",
  "labels": "map<string, string>",
  "loadBalancingScheme": "string enum",
  "metadataFilters": "array<MetadataFilter>",
  "name": "string",
  "network": "string",
  "networkAttachment": "string",
  "networkTier": "string enum",
  "noAutomateDnsZone": "boolean",
  "parentForwardingRule": "string",
  "portRange": "string",
  "ports": "array<string>",
  "pscConnectionId": "string (uint64)",
  "pscConnectionStatus": "string enum",
  "region": "string",
  "selfLink": "string",
  "selfLinkWithId": "string",
  "serviceClassId": "string",
  "serviceDirectoryRegistrations": "array<ForwardingRuleServiceDirectoryRegistration>",
  "serviceLabel": "string",
  "serviceName": "string",
  "sourceIpRanges": "array<string>",
  "subnetwork": "string",
  "target": "string"
}
```

### Example `ForwardingRule` value (alpha)

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "IPAddress": "",
  "IPAddresses": [],
  "IPProtocol": "AH",
  "allPorts": false,
  "allowGlobalAccess": false,
  "allowPscGlobalAccess": false,
  "attachedExtensions": [],
  "availabilityGroup": "AVAILABILITY_GROUP0",
  "backendService": "",
  "baseForwardingRule": "",
  "childForwardingRules": [],
  "creationTimestamp": "",
  "description": "",
  "externalManagedBackendBucketMigrationState": "PREPARE",
  "externalManagedBackendBucketMigrationTestingPercentage": 0,
  "fingerprint": "",
  "id": "0",
  "ipCollection": "",
  "ipVersion": "IPV4",
  "isMirroringCollector": false,
  "kind": "",
  "labelFingerprint": "",
  "labels": {},
  "loadBalancingScheme": "EXTERNAL",
  "metadataFilters": [],
  "name": "",
  "network": "",
  "networkAttachment": "",
  "networkTier": "FIXED_STANDARD",
  "noAutomateDnsZone": false,
  "parentForwardingRule": "",
  "portRange": "",
  "ports": [],
  "pscConnectionId": "0",
  "pscConnectionStatus": "ACCEPTED",
  "region": "",
  "selfLink": "",
  "selfLinkWithId": "",
  "serviceClassId": "",
  "serviceDirectoryRegistrations": [],
  "serviceLabel": "",
  "serviceName": "",
  "sourceIpRanges": [],
  "subnetwork": "",
  "target": ""
}
```

## Options / Props

### `ForwardingRule` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `IPAddress` | string | IP address for which this forwarding rule accepts traffic. When a client sends traffic to this IP address, the forwarding rule directs the traffic to the referenced target or backendService. While creating a forwarding rule, specifying an IPAddress is required under the following circumstances: - When the target is set to targetGrpcProxy andvalidateForProxyless is set to true, theIPAddress should be set to 0.0.0.0. - When the target is a Private Service Connect Google APIs bundle, you must specify an IPAddress. Otherwise, you can optionally specify an IP address that references an existing static (reserved) IP address resource. When omitted, Google Cloud assigns an ephemeral IP address. Use one of the following formats to specify an IP address while creating a forwarding rule: \* IP address number, as in `100.1.2.3` \* IPv6 address range, as in `2600:1234::/96` \* Full resource URL, as inhttps://www.googleapis.com/compute/v1/projects/project_id/regions/region/addresses/address-name \* Partial URL or by name, as in: - projects/project_id/regions/region/addresses/address-name - regions/region/addresses/address-name - global/addresses/address-name - address-name The IP address can only be set at creation. Once set, it cannot be updated. The forwarding rule's target or backendService, and in most cases, also the loadBalancingScheme, determine the type of IP address that you can use. For detailed information, see IP address specifications (https://cloud.google.com/load-balancing/docs/forwarding-rule-concepts#ip_address_specifications). When reading an IPAddress, the API always returns the IP address number. When creating a global external Passthrough Network Load Balancer forwarding rule (a parent forwarding rule), you must use theIPAddresses field, but the Google Cloud generated child forwarding rules set the IPAddress field instead. Refer to theavailabilityGroup field for further details. |
| `IPAddresses` | `array<string>` | IP addresses for which this forwarding rule accepts traffic. All IP addresses must have the same IP version, IPv4 or IPv6. When a client sends traffic that matches one of the specified IP addresses, protocol and ports, the forwarding rule directs the traffic to the referencedbackendService. All IP addresses are served by the same set of backends, and they share the target capacities specified in the backend service fairly. Global external Passthrough Network Load Balancer requires two IP addresses for each forwarding rule to provide high availability when both IP addresses are used to serve client requests. The two IP addresses must come from global IP pools that belong to two distinct Availability Groups, represented by the purposePASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0 andPASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1. TheIPAddresses field specifies zero, one, or two IP addresses: - If omitted, Google Cloud assigns two ephemeral IP addresses, one from each Availability Group. - If you specify one IP address that references an existing static IP address resource from one Availability Group, Google Cloud assigns an ephemeral IP address from the other Availability Group. - If you specify two IP addresses that reference existing static IP address resources, they are required to be from different Availability Groups. For global external Passthrough Network Load Balancer, each IP address can be one of the following: - A static or ephemeral IPv4 address from a Google-owned IP pool. - A static IPv4 address from a global public delegated prefix. - A static or ephemeral IPv6 /96 prefix from a Google-owned IP pool. For global external Passthrough Network Load Balancer, the two IP addresses can be of different types. One IP address can be from a BYOIP prefix while the other is from a Google-owned IP pool. One IP address can be static while the other is ephemeral. However, both IP addresses must have the same IP version, IPv4 or IPv6. The IP addresses can only be set at creation and cannot be updated. When creating a global external Passthrough Network Load Balancer forwarding rule (a parent forwarding rule), you must use theIPAddresses field, but the Google Cloud-generated child forwarding rules set the IPAddress field instead. Refer to theavailabilityGroup field for further details. Refer to the IPAddress field for the formats that can be used to specify IP addresses while creating a forwarding rule. Because Passthrough Network Load Balancers do not terminate or translate traffic, the backend stack types must be compatible with the forwarding rule IP version: - If the forwarding rule IP version is IPv4, backends should be configured as dual-stack or IPv4-only. - If the forwarding rule IP version is IPv6, backends should be configured as dual-stack or IPv6-only. |
| `IPProtocol` | string enum | The IP protocol to which this rule applies. For protocol forwarding, valid options are TCP, UDP, ESP,AH, SCTP, ICMP andL3_DEFAULT. The valid IP protocols are different for different load balancing products as described in Load balancing features (https://cloud.google.com/load-balancing/docs/features#protocols_from_the_load_balancer_to_the_backends). Values: `AH`, `ALL`, `ESP`, `ICMP`, `L3_DEFAULT`, `SCTP`, `TCP`, `UDP`. |
| `allPorts` | boolean | The ports, portRange, and allPorts fields are mutually exclusive. Only packets addressed to ports in the specified range will be forwarded to the backends configured with this forwarding rule. The allPorts field has the following limitations: - It requires that the forwarding rule IPProtocol be TCP, UDP, SCTP, or L3_DEFAULT. - It's applicable only to the following products: internal passthrough Network Load Balancers, backend service-based external passthrough Network Load Balancers, and internal and external protocol forwarding. - Set this field to true to allow packets addressed to any port or packets lacking destination port information (for example, UDP fragments after the first fragment) to be forwarded to the backends configured with this forwarding rule. The L3_DEFAULT protocol requiresallPorts be set to true. |
| `allowGlobalAccess` | boolean | If set to true, clients can access the internal passthrough Network Load Balancers, the regional internal Application Load Balancer, and the regional internal proxy Network Load Balancer from all regions. If false, only allows access from the local region the load balancer is located at. Note that for INTERNAL_MANAGED forwarding rules, this field cannot be changed after the forwarding rule is created. |
| `allowPscGlobalAccess` | boolean | This is used in PSC consumer ForwardingRule to control whether the PSC endpoint can be accessed from another region. |
| `attachedExtensions` | `array<ForwardingRuleAttachedExtension>` | Output only. \[Output Only\]. The extensions that are attached to this ForwardingRule. |
| `availabilityGroup` | string enum | Output only. \[Output Only\] Specifies the load balancing availability group, one of the two that collectively provide high availability. Specifies the availability group of the forwarding rule. This field is for use by global external passthrough load balancers (load balancing scheme EXTERNAL_PASSTHROUGH) and is set for the child forwarding rules only. The possible values are: - AVAILABILITY_GROUP0: Set for the child forwarding rule that is programmed on the AVAILABILITY_GROUP0 load balancing stack. The child forwarding rule has the same IP protocol, port, and backend service settings as the parent forwarding rule, but has only one of the two IP addresses of the parent forwarding rule, the one with the purpose PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0. - AVAILABILITY_GROUP1: Set for the child forwarding rule that is programmed on the AVAILABILITY_GROUP1 load balancing stack. The child forwarding rule has the same IP protocol, port and backend service settings as the parent forwarding rule, but has only one of the two IP addresses of the parent forwarding rule, the one with the purposePASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1. For each global external Passthrough Network Load Balancer forwarding rule (a parent forwarding rule) that you create, Google Cloud generates two output-only child forwarding rules, one forAVAILABILITY_GROUP0 and one forAVAILABILITY_GROUP1. Values: `AVAILABILITY_GROUP0`, `AVAILABILITY_GROUP1`, `AVAILABILITY_GROUP_UNSPECIFIED`. |
| `backendService` | string | Identifies the backend service to which the forwarding rule sends traffic. It is a required field for the following load balancers: - Internal passthrough Network Load Balancers - Backend service-based regional external passthrough Network Load Balancers - Global external passthrough Network Load Balancers It cannot be set by other load balancer types and protocol forwarding rules. |
| `baseForwardingRule` | string | Output only. \[Output Only\] The URL for the corresponding base forwarding rule. By base forwarding rule, we mean the forwarding rule that has the same IP address, protocol, and port settings with the current forwarding rule, but without sourceIPRanges specified. Always empty if the current forwarding rule does not have sourceIPRanges specified. |
| `childForwardingRules` | `array<string>` | Output only. \[Output Only\] The resource URLs for the child forwarding rules. Applicable only to the parent forwarding rule of global external passthrough load balancers. This field contains the list of child forwarding rule URLs associated with the parent forwarding rule: one for each availability group. AVAILABILITY_GROUP0 will be the first element, and AVAILABILITY_GROUP1 will be the second element. Refer to theavailabilityGroup field for further details. It cannot be set by any other forwarding rules. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `externalManagedBackendBucketMigrationState` | string enum | Specifies the canary migration state for the backend buckets attached to this forwarding rule. Possible values are PREPARE, TEST_BY_PERCENTAGE, and TEST_ALL_TRAFFIC. To begin the migration from EXTERNAL to EXTERNAL_MANAGED, the state must be changed to PREPARE. The state must be changed to TEST_ALL_TRAFFIC before the loadBalancingScheme can be changed to EXTERNAL_MANAGED. Optionally, the TEST_BY_PERCENTAGE state can be used to migrate traffic to backend buckets attached to this forwarding rule by percentage using externalManagedBackendBucketMigrationTestingPercentage. Rolling back a migration requires the states to be set in reverse order. So changing the scheme from EXTERNAL_MANAGED to EXTERNAL requires the state to be set to TEST_ALL_TRAFFIC at the same time. Optionally, the TEST_BY_PERCENTAGE state can be used to migrate some traffic back to EXTERNAL or PREPARE can be used to migrate all traffic back to EXTERNAL. Values: `PREPARE`, `TEST_ALL_TRAFFIC`, `TEST_BY_PERCENTAGE`. |
| `externalManagedBackendBucketMigrationTestingPercentage` | number (float) | Determines the fraction of requests to backend buckets that should be processed by the global external Application Load Balancer. The value of this field must be in the range \[0, 100\]. This value can only be set if the loadBalancingScheme in the BackendService is set to EXTERNAL (when using the classic Application Load Balancer) and the migration state is TEST_BY_PERCENTAGE. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a ForwardingRule. Include the fingerprint in patch request to ensure that you do not overwrite changes that were applied from another concurrent request. To see the latest fingerprint, make a get() request to retrieve a ForwardingRule. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `ipCollection` | string | Resource reference of a PublicDelegatedPrefix. The PDP must be a sub-PDP in EXTERNAL_IPV6_FORWARDING_RULE_CREATION mode. Use one of the following formats to specify a sub-PDP when creating an IPv6 NetLB forwarding rule using BYOIP: Full resource URL, as inhttps://www.googleapis.com/compute/v1/projects/project_id/regions/region/publicDelegatedPrefixes/sub-pdp-name Partial URL, as in: - projects/project_id/regions/region/publicDelegatedPrefixes/sub-pdp-name - regions/region/publicDelegatedPrefixes/sub-pdp-name |
| `ipVersion` | string enum | The IP Version that will be used by this forwarding rule. Valid options are IPV4 or IPV6. Values: `IPV4`, `IPV6`, `UNSPECIFIED_VERSION`. |
| `isMirroringCollector` | boolean | Indicates whether or not this load balancer can be used as a collector for packet mirroring. To prevent mirroring loops, instances behind this load balancer will not have their traffic mirrored even if aPacketMirroring rule applies to them. This can only be set to true for load balancers that have theirloadBalancingScheme set to INTERNAL. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#forwardingRule for forwarding rule resources. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this resource, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a ForwardingRule. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `loadBalancingScheme` | string enum | Specifies the forwarding rule type. For more information, refer to Forwarding rule product and scheme table. Values: `EXTERNAL`, `EXTERNAL_MANAGED`, `EXTERNAL_PASSTHROUGH`, `INTERNAL`, `INTERNAL_MANAGED`, `INTERNAL_SELF_MANAGED`, `INVALID`. |
| `metadataFilters` | `array<MetadataFilter>` | Opaque filter criteria used by load balancer to restrict routing configuration to a limited set of xDS compliant clients. In their xDS requests to load balancer, xDS clients present node metadata. When there is a match, the relevant configuration is made available to those proxies. Otherwise, all the resources (e.g.TargetHttpProxy, UrlMap) referenced by the ForwardingRule are not visible to those proxies. For each metadataFilter in this list, if itsfilterMatchCriteria is set to MATCH_ANY, at least one of thefilterLabels must match the corresponding label provided in the metadata. If its filterMatchCriteria is set to MATCH_ALL, then all of its filterLabels must match with corresponding labels provided in the metadata. If multiplemetadataFilters are specified, all of them need to be satisfied in order to be considered a match. metadataFilters specified here will be applifed before those specified in the UrlMap that thisForwardingRule references. metadataFilters only applies to Loadbalancers that have their loadBalancingScheme set toINTERNAL_SELF_MANAGED. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. For Private Service Connect forwarding rules that forward traffic to Google APIs, the forwarding rule name must be a 1-20 characters string with lowercase letters and numbers and must start with a letter. For global external Passthrough Network Load Balancer forwarding rules, the forwarding rule name must be 1-43 characters long. For each global external Passthrough Network Load Balancer forwarding rule (a parent forwarding rule) that you create, Google Cloud generates two output-only child forwarding rules that are named by concatenating the parent forwarding rule name with the `-ag0` and `-ag1` suffixes, respectively. Refer to theavailabilityGroup field for further details. |
| `network` | string | This field is not used for global external load balancing. For internal passthrough Network Load Balancers, this field identifies the network that the load balanced IP should belong to for this forwarding rule. If the subnetwork is specified, the network of the subnetwork will be used. If neither subnetwork nor this field is specified, the default network will be used. For Private Service Connect forwarding rules that forward traffic to Google APIs, a network must be provided. |
| `networkAttachment` | string | Optional. The URL of the network attachment that this resource belongs to.projects/{project}/regions/{region_name}/networkAttachments/{network_attachment_name}. |
| `networkTier` | string enum | This signifies the networking tier used for configuring this load balancer and can only take the following values:PREMIUM, STANDARD. For regional ForwardingRule, the valid values are PREMIUM andSTANDARD. For GlobalForwardingRule, the valid value isPREMIUM. If this field is not specified, it is assumed to be PREMIUM. If IPAddress is specified, this value must be equal to the networkTier of the Address. Values: `FIXED_STANDARD`, `PREMIUM`, `SELECT`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `noAutomateDnsZone` | boolean | This is used in PSC consumer ForwardingRule to control whether it should try to auto-generate a DNS zone or not. Non-PSC forwarding rules do not use this field. Once set, this field is not mutable. |
| `parentForwardingRule` | string | Output only. \[Output Only\] The resource URL for the parent forwarding rule. Applicable only to the child forwarding rules of global external passthrough load balancers. This field contains the URL of the parent forwarding rule. |
| `portRange` | string | The ports, portRange, and allPorts fields are mutually exclusive. Only packets addressed to ports in the specified range will be forwarded to the backends configured with this forwarding rule. The portRange field has the following limitations: - It requires that the forwarding rule IPProtocol be TCP, UDP, or SCTP, and - It's applicable only to the following products: external passthrough Network Load Balancers, internal and external proxy Network Load Balancers, internal and external Application Load Balancers, external protocol forwarding, and Classic VPN. - Some products have restrictions on what ports can be used. See port specifications for details. For external forwarding rules, two or more forwarding rules cannot use the same \[IPAddress, IPProtocol\] pair (specified inIPAddress, IPAddresses, IPProtocol fields) if they have overlapping portRanges. For internal forwarding rules within the same VPC network, two or more forwarding rules cannot use the same \[IPAddress, IPProtocol\] pair, and cannot have overlapping portRanges. @pattern: \\\d+(?:-\\\d+)? |
| `ports` | `array<string>` | The ports, portRange, and allPorts fields are mutually exclusive. Only packets addressed to ports in the specified range will be forwarded to the backends configured with this forwarding rule. The ports field has the following limitations: - It requires that the forwarding rule IPProtocol be TCP, UDP, or SCTP, and - It's applicable only to the following products: internal passthrough Network Load Balancers, backend service-based external passthrough Network Load Balancers, and internal protocol forwarding. - You can specify a list of up to five ports by number, separated by commas. The ports can be contiguous or discontiguous. For external forwarding rules, two or more forwarding rules cannot use the same \[IPAddress, IPProtocol\] pair (specified inIPAddress, IPAddresses, IPProtocol fields) if they share at least one port number. For internal forwarding rules within the same VPC network, two or more forwarding rules cannot use the same \[IPAddress, IPProtocol\] pair if they share at least one port number. @pattern: \\\d+(?:-\\\d+)? |
| `pscConnectionId` | string (uint64) | \[Output Only\] The PSC connection id of the PSC forwarding rule. |
| `pscConnectionStatus` | string enum | Output only. Values: `ACCEPTED`, `ACCEPTED_LIMITED_CAPACITY`, `CLOSED`, `NEEDS_ATTENTION`, `PENDING`, `REJECTED`, `STATUS_UNSPECIFIED`. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional forwarding rule resides. This field is not applicable to global forwarding rules. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `serviceClassId` | string | Optional. Producer Service's Service class ID for the region of this forwarding rule. Can only be used with network_attachment. It is not possible to use on its own; however, network_attachment can be used without service_class_id. |
| `serviceDirectoryRegistrations` | `array<ForwardingRuleServiceDirectoryRegistration>` | Service Directory resources to register this forwarding rule with. Currently, only supports a single Service Directory resource. |
| `serviceLabel` | string | An optional prefix to the service name for this forwarding rule. If specified, the prefix is the first label of the fully qualified service name. The label must be 1-63 characters long, and comply withRFC1035. Specifically, the label must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. This field is only used for internal load balancing. |
| `serviceName` | string | \[Output Only\] The internal fully qualified service name for this forwarding rule. This field is only used for internal load balancing. |
| `sourceIpRanges` | `array<string>` | If not empty, this forwarding rule will only forward the traffic when the source IP address matches one of the IP addresses or CIDR ranges set here. Note that a forwarding rule can only have up to 64 source IP ranges, and this field can only be used with a regional forwarding rule whose scheme isEXTERNAL. Each source_ip_range entry should be either an IP address (for example, 1.2.3.4) or a CIDR range (for example, 1.2.3.0/24). |
| `subnetwork` | string | This field identifies the subnetwork that the load balanced IP should belong to for this forwarding rule, used with internal load balancers and external passthrough Network Load Balancers with IPv6. If the network specified is in auto subnet mode, this field is optional. However, a subnetwork must be specified if the network is in custom subnet mode or when creating external forwarding rule with IPv6. |
| `target` | string | The URL of the target resource to receive the matched traffic. For regional forwarding rules, this target must be in the same region as the forwarding rule. For global forwarding rules, this target must be a global load balancing resource. The forwarded traffic must be of a type appropriate to the target object. - For load balancers, see the "Target" column in Port specifications (https://cloud.google.com/load-balancing/docs/forwarding-rule-concepts#ip_address_specifications). - For Private Service Connect forwarding rules that forward traffic to Google APIs, provide the name of a supported Google API bundle: - vpc-sc - APIs that support VPC Service Controls. - all-apis - All supported Google APIs. - For Private Service Connect forwarding rules that forward traffic to managed services, the target must be a service attachment. The target is not mutable once set as a service attachment. The following load balancers cannot set the target field (they should set the backendService field instead): - Internal passthrough Network Load Balancers - Backend service-based regional external passthrough Network Load Balancers - Global external passthrough Network Load Balancers |

### `ForwardingRule` (preview) fields

| Field | Type | Description |
|---|---|---|
| `IPAddress` | string | IP address for which this forwarding rule accepts traffic. When a client sends traffic to this IP address, the forwarding rule directs the traffic to the referenced target or backendService. While creating a forwarding rule, specifying an IPAddress is required under the following circumstances: - When the target is set to targetGrpcProxy andvalidateForProxyless is set to true, theIPAddress should be set to 0.0.0.0. - When the target is a Private Service Connect Google APIs bundle, you must specify an IPAddress. Otherwise, you can optionally specify an IP address that references an existing static (reserved) IP address resource. When omitted, Google Cloud assigns an ephemeral IP address. Use one of the following formats to specify an IP address while creating a forwarding rule: \* IP address number, as in `100.1.2.3` \* IPv6 address range, as in `2600:1234::/96` \* Full resource URL, as inhttps://www.googleapis.com/compute/v1/projects/project_id/regions/region/addresses/address-name \* Partial URL or by name, as in: - projects/project_id/regions/region/addresses/address-name - regions/region/addresses/address-name - global/addresses/address-name - address-name The IP address can only be set at creation. Once set, it cannot be updated. The forwarding rule's target or backendService, and in most cases, also the loadBalancingScheme, determine the type of IP address that you can use. For detailed information, see IP address specifications (https://cloud.google.com/load-balancing/docs/forwarding-rule-concepts#ip_address_specifications). When reading an IPAddress, the API always returns the IP address number. When creating a global external Passthrough Network Load Balancer forwarding rule (a parent forwarding rule), you must use theIPAddresses field, but the Google Cloud generated child forwarding rules set the IPAddress field instead. Refer to theavailabilityGroup field for further details. |
| `IPProtocol` | string enum | The IP protocol to which this rule applies. For protocol forwarding, valid options are TCP, UDP, ESP,AH, SCTP, ICMP andL3_DEFAULT. The valid IP protocols are different for different load balancing products as described in Load balancing features (https://cloud.google.com/load-balancing/docs/features#protocols_from_the_load_balancer_to_the_backends). Values: `AH`, `ESP`, `ICMP`, `L3_DEFAULT`, `SCTP`, `TCP`, `UDP`. |
| `allPorts` | boolean | The ports, portRange, and allPorts fields are mutually exclusive. Only packets addressed to ports in the specified range will be forwarded to the backends configured with this forwarding rule. The allPorts field has the following limitations: - It requires that the forwarding rule IPProtocol be TCP, UDP, SCTP, or L3_DEFAULT. - It's applicable only to the following products: internal passthrough Network Load Balancers, backend service-based external passthrough Network Load Balancers, and internal and external protocol forwarding. - Set this field to true to allow packets addressed to any port or packets lacking destination port information (for example, UDP fragments after the first fragment) to be forwarded to the backends configured with this forwarding rule. The L3_DEFAULT protocol requiresallPorts be set to true. |
| `allowGlobalAccess` | boolean | If set to true, clients can access the internal passthrough Network Load Balancers, the regional internal Application Load Balancer, and the regional internal proxy Network Load Balancer from all regions. If false, only allows access from the local region the load balancer is located at. Note that for INTERNAL_MANAGED forwarding rules, this field cannot be changed after the forwarding rule is created. |
| `allowPscGlobalAccess` | boolean | This is used in PSC consumer ForwardingRule to control whether the PSC endpoint can be accessed from another region. |
| `attachedExtensions` | `array<ForwardingRuleAttachedExtension>` | Output only. \[Output Only\]. The extensions that are attached to this ForwardingRule. |
| `backendService` | string | Identifies the backend service to which the forwarding rule sends traffic. It is a required field for the following load balancers: - Internal passthrough Network Load Balancers - Backend service-based regional external passthrough Network Load Balancers - Global external passthrough Network Load Balancers It cannot be set by other load balancer types and protocol forwarding rules. |
| `baseForwardingRule` | string | Output only. \[Output Only\] The URL for the corresponding base forwarding rule. By base forwarding rule, we mean the forwarding rule that has the same IP address, protocol, and port settings with the current forwarding rule, but without sourceIPRanges specified. Always empty if the current forwarding rule does not have sourceIPRanges specified. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `externalManagedBackendBucketMigrationState` | string enum | Specifies the canary migration state for the backend buckets attached to this forwarding rule. Possible values are PREPARE, TEST_BY_PERCENTAGE, and TEST_ALL_TRAFFIC. To begin the migration from EXTERNAL to EXTERNAL_MANAGED, the state must be changed to PREPARE. The state must be changed to TEST_ALL_TRAFFIC before the loadBalancingScheme can be changed to EXTERNAL_MANAGED. Optionally, the TEST_BY_PERCENTAGE state can be used to migrate traffic to backend buckets attached to this forwarding rule by percentage using externalManagedBackendBucketMigrationTestingPercentage. Rolling back a migration requires the states to be set in reverse order. So changing the scheme from EXTERNAL_MANAGED to EXTERNAL requires the state to be set to TEST_ALL_TRAFFIC at the same time. Optionally, the TEST_BY_PERCENTAGE state can be used to migrate some traffic back to EXTERNAL or PREPARE can be used to migrate all traffic back to EXTERNAL. Values: `PREPARE`, `TEST_ALL_TRAFFIC`, `TEST_BY_PERCENTAGE`. |
| `externalManagedBackendBucketMigrationTestingPercentage` | number (float) | Determines the fraction of requests to backend buckets that should be processed by the global external Application Load Balancer. The value of this field must be in the range \[0, 100\]. This value can only be set if the loadBalancingScheme in the BackendService is set to EXTERNAL (when using the classic Application Load Balancer) and the migration state is TEST_BY_PERCENTAGE. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a ForwardingRule. Include the fingerprint in patch request to ensure that you do not overwrite changes that were applied from another concurrent request. To see the latest fingerprint, make a get() request to retrieve a ForwardingRule. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `ipCollection` | string | Resource reference of a PublicDelegatedPrefix. The PDP must be a sub-PDP in EXTERNAL_IPV6_FORWARDING_RULE_CREATION mode. Use one of the following formats to specify a sub-PDP when creating an IPv6 NetLB forwarding rule using BYOIP: Full resource URL, as inhttps://www.googleapis.com/compute/v1/projects/project_id/regions/region/publicDelegatedPrefixes/sub-pdp-name Partial URL, as in: - projects/project_id/regions/region/publicDelegatedPrefixes/sub-pdp-name - regions/region/publicDelegatedPrefixes/sub-pdp-name |
| `ipVersion` | string enum | The IP Version that will be used by this forwarding rule. Valid options are IPV4 or IPV6. Values: `IPV4`, `IPV6`, `UNSPECIFIED_VERSION`. |
| `isMirroringCollector` | boolean | Indicates whether or not this load balancer can be used as a collector for packet mirroring. To prevent mirroring loops, instances behind this load balancer will not have their traffic mirrored even if aPacketMirroring rule applies to them. This can only be set to true for load balancers that have theirloadBalancingScheme set to INTERNAL. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#forwardingRule for forwarding rule resources. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this resource, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a ForwardingRule. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `loadBalancingScheme` | string enum | Specifies the forwarding rule type. For more information, refer to Forwarding rule product and scheme table. Values: `EXTERNAL`, `EXTERNAL_MANAGED`, `INTERNAL`, `INTERNAL_MANAGED`, `INTERNAL_SELF_MANAGED`, `INVALID`. |
| `metadataFilters` | `array<MetadataFilter>` | Opaque filter criteria used by load balancer to restrict routing configuration to a limited set of xDS compliant clients. In their xDS requests to load balancer, xDS clients present node metadata. When there is a match, the relevant configuration is made available to those proxies. Otherwise, all the resources (e.g.TargetHttpProxy, UrlMap) referenced by the ForwardingRule are not visible to those proxies. For each metadataFilter in this list, if itsfilterMatchCriteria is set to MATCH_ANY, at least one of thefilterLabels must match the corresponding label provided in the metadata. If its filterMatchCriteria is set to MATCH_ALL, then all of its filterLabels must match with corresponding labels provided in the metadata. If multiplemetadataFilters are specified, all of them need to be satisfied in order to be considered a match. metadataFilters specified here will be applifed before those specified in the UrlMap that thisForwardingRule references. metadataFilters only applies to Loadbalancers that have their loadBalancingScheme set toINTERNAL_SELF_MANAGED. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. For Private Service Connect forwarding rules that forward traffic to Google APIs, the forwarding rule name must be a 1-20 characters string with lowercase letters and numbers and must start with a letter. For global external Passthrough Network Load Balancer forwarding rules, the forwarding rule name must be 1-43 characters long. For each global external Passthrough Network Load Balancer forwarding rule (a parent forwarding rule) that you create, Google Cloud generates two output-only child forwarding rules that are named by concatenating the parent forwarding rule name with the `-ag0` and `-ag1` suffixes, respectively. Refer to theavailabilityGroup field for further details. |
| `network` | string | This field is not used for global external load balancing. For internal passthrough Network Load Balancers, this field identifies the network that the load balanced IP should belong to for this forwarding rule. If the subnetwork is specified, the network of the subnetwork will be used. If neither subnetwork nor this field is specified, the default network will be used. For Private Service Connect forwarding rules that forward traffic to Google APIs, a network must be provided. |
| `networkAttachment` | string | Optional. The URL of the network attachment that this resource belongs to.projects/{project}/regions/{region_name}/networkAttachments/{network_attachment_name}. |
| `networkTier` | string enum | This signifies the networking tier used for configuring this load balancer and can only take the following values:PREMIUM, STANDARD. For regional ForwardingRule, the valid values are PREMIUM andSTANDARD. For GlobalForwardingRule, the valid value isPREMIUM. If this field is not specified, it is assumed to be PREMIUM. If IPAddress is specified, this value must be equal to the networkTier of the Address. Values: `FIXED_STANDARD`, `PREMIUM`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `noAutomateDnsZone` | boolean | This is used in PSC consumer ForwardingRule to control whether it should try to auto-generate a DNS zone or not. Non-PSC forwarding rules do not use this field. Once set, this field is not mutable. |
| `portRange` | string | The ports, portRange, and allPorts fields are mutually exclusive. Only packets addressed to ports in the specified range will be forwarded to the backends configured with this forwarding rule. The portRange field has the following limitations: - It requires that the forwarding rule IPProtocol be TCP, UDP, or SCTP, and - It's applicable only to the following products: external passthrough Network Load Balancers, internal and external proxy Network Load Balancers, internal and external Application Load Balancers, external protocol forwarding, and Classic VPN. - Some products have restrictions on what ports can be used. See port specifications for details. For external forwarding rules, two or more forwarding rules cannot use the same \[IPAddress, IPProtocol\] pair (specified inIPAddress, IPAddresses, IPProtocol fields) if they have overlapping portRanges. For internal forwarding rules within the same VPC network, two or more forwarding rules cannot use the same \[IPAddress, IPProtocol\] pair, and cannot have overlapping portRanges. @pattern: \\\d+(?:-\\\d+)? |
| `ports` | `array<string>` | The ports, portRange, and allPorts fields are mutually exclusive. Only packets addressed to ports in the specified range will be forwarded to the backends configured with this forwarding rule. The ports field has the following limitations: - It requires that the forwarding rule IPProtocol be TCP, UDP, or SCTP, and - It's applicable only to the following products: internal passthrough Network Load Balancers, backend service-based external passthrough Network Load Balancers, and internal protocol forwarding. - You can specify a list of up to five ports by number, separated by commas. The ports can be contiguous or discontiguous. For external forwarding rules, two or more forwarding rules cannot use the same \[IPAddress, IPProtocol\] pair (specified inIPAddress, IPAddresses, IPProtocol fields) if they share at least one port number. For internal forwarding rules within the same VPC network, two or more forwarding rules cannot use the same \[IPAddress, IPProtocol\] pair if they share at least one port number. @pattern: \\\d+(?:-\\\d+)? |
| `pscConnectionId` | string (uint64) | \[Output Only\] The PSC connection id of the PSC forwarding rule. |
| `pscConnectionStatus` | string enum | Output only. Values: `ACCEPTED`, `CLOSED`, `NEEDS_ATTENTION`, `PENDING`, `REJECTED`, `STATUS_UNSPECIFIED`. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional forwarding rule resides. This field is not applicable to global forwarding rules. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `serviceClassId` | string | Optional. Producer Service's Service class ID for the region of this forwarding rule. Can only be used with network_attachment. It is not possible to use on its own; however, network_attachment can be used without service_class_id. |
| `serviceDirectoryRegistrations` | `array<ForwardingRuleServiceDirectoryRegistration>` | Service Directory resources to register this forwarding rule with. Currently, only supports a single Service Directory resource. |
| `serviceLabel` | string | An optional prefix to the service name for this forwarding rule. If specified, the prefix is the first label of the fully qualified service name. The label must be 1-63 characters long, and comply withRFC1035. Specifically, the label must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. This field is only used for internal load balancing. |
| `serviceName` | string | \[Output Only\] The internal fully qualified service name for this forwarding rule. This field is only used for internal load balancing. |
| `sourceIpRanges` | `array<string>` | If not empty, this forwarding rule will only forward the traffic when the source IP address matches one of the IP addresses or CIDR ranges set here. Note that a forwarding rule can only have up to 64 source IP ranges, and this field can only be used with a regional forwarding rule whose scheme isEXTERNAL. Each source_ip_range entry should be either an IP address (for example, 1.2.3.4) or a CIDR range (for example, 1.2.3.0/24). |
| `subnetwork` | string | This field identifies the subnetwork that the load balanced IP should belong to for this forwarding rule, used with internal load balancers and external passthrough Network Load Balancers with IPv6. If the network specified is in auto subnet mode, this field is optional. However, a subnetwork must be specified if the network is in custom subnet mode or when creating external forwarding rule with IPv6. |
| `target` | string | The URL of the target resource to receive the matched traffic. For regional forwarding rules, this target must be in the same region as the forwarding rule. For global forwarding rules, this target must be a global load balancing resource. The forwarded traffic must be of a type appropriate to the target object. - For load balancers, see the "Target" column in Port specifications (https://cloud.google.com/load-balancing/docs/forwarding-rule-concepts#ip_address_specifications). - For Private Service Connect forwarding rules that forward traffic to Google APIs, provide the name of a supported Google API bundle: - vpc-sc - APIs that support VPC Service Controls. - all-apis - All supported Google APIs. - For Private Service Connect forwarding rules that forward traffic to managed services, the target must be a service attachment. The target is not mutable once set as a service attachment. The following load balancers cannot set the target field (they should set the backendService field instead): - Internal passthrough Network Load Balancers - Backend service-based regional external passthrough Network Load Balancers - Global external passthrough Network Load Balancers |

### `ForwardingRuleAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, ForwardingRulesScopedList>` | A list of ForwardingRulesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#forwardingRuleAggregatedList for lists of forwarding rules. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ForwardingRuleAttachedExtension` fields

| Field | Type | Description |
|---|---|---|
| `reference` | string | Output only. The resource name. |

### `ForwardingRuleList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<ForwardingRule>` (definitions by version: [`ForwardingRule` (v1, beta)](./compute-3.md#forwardingrule), [`ForwardingRule` (preview)](#forwardingrule-preview), [`ForwardingRule` (alpha)](#forwardingrule-alpha)) | A list of ForwardingRule resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ForwardingRuleReference` fields

| Field | Type | Description |
|---|---|---|
| `forwardingRule` | string | — |

### `ForwardingRuleServiceDirectoryRegistration` fields

| Field | Type | Description |
|---|---|---|
| `namespace` | string | Service Directory namespace to register the forwarding rule under. |
| `service` | string | Service Directory service to register the forwarding rule under. |
| `serviceDirectoryRegion` | string | \[Optional\] Service Directory region to register this global forwarding rule under. Default to "us-central1". Only used for PSC for Google APIs. All PSC for Google APIs forwarding rules on the same network should use the same Service Directory region. |

### `ForwardingRulesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `forwardingRules` | `array<ForwardingRule>` (definitions by version: [`ForwardingRule` (v1, beta)](./compute-3.md#forwardingrule), [`ForwardingRule` (preview)](#forwardingrule-preview), [`ForwardingRule` (alpha)](#forwardingrule-alpha)) | A list of forwarding rules contained in this scope. |
| `warning` | object | Informational warning which replaces the list of forwarding rules when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `FutureReservation` fields

| Field | Type | Description |
|---|---|---|
| `aggregateReservation` | AllocationAggregateReservation (definitions by version: [`AllocationAggregateReservation` (v1)](./compute-1.md#allocationaggregatereservation), [`AllocationAggregateReservation` (preview)](./compute-1.md#allocationaggregatereservation-preview)) | Aggregate reservation details for the future reservation. |
| `autoCreatedReservationsDeleteTime` | string | Future timestamp when the FR auto-created reservations will be deleted by Compute Engine. Format of this field must be a valid href="https://www.ietf.org/rfc/rfc3339.txt">RFC3339 value. |
| `autoCreatedReservationsDuration` | Duration | Specifies the duration of auto-created reservations. It represents relative time to future reservation start_time when auto-created reservations will be automatically deleted by Compute Engine. Duration time unit is represented as a count of seconds and fractions of seconds at nanosecond resolution. |
| `autoDeleteAutoCreatedReservations` | boolean | Setting for enabling or disabling automatic deletion for auto-created reservation. If set to true, auto-created reservations will be deleted at Future Reservation's end time (default) or at user's defined timestamp if any of the \[auto_created_reservations_delete_time, auto_created_reservations_duration\] values is specified. For keeping auto-created reservation indefinitely, this value should be set to false. |
| `colocationResource` | string | Full or partial URL of an existing future reservation to indicate intent for reserving capacity in the same cluster as the colocation resource. |
| `commitmentInfo` | FutureReservationCommitmentInfo (definition for this version: [`FutureReservationCommitmentInfo` (v1, preview, beta)](#futurereservationcommitmentinfo)) | If not present, then FR will not deliver a new commitment or update an existing commitment. |
| `confidentialComputeType` | string enum | — Values: `CONFIDENTIAL_COMPUTE_TYPE_BMSAI`, `CONFIDENTIAL_COMPUTE_TYPE_TDX`, `CONFIDENTIAL_COMPUTE_TYPE_UNSPECIFIED`. |
| `creationTimestamp` | string | Output only. \[Output Only\] The creation timestamp for this future reservation inRFC3339 text format. |
| `deploymentType` | string enum | Type of the deployment requested as part of future reservation. Values: `DENSE`, `DEPLOYMENT_TYPE_UNSPECIFIED`. |
| `description` | string | An optional description of this resource. Provide this property when you create the future reservation. |
| `enableEmergentMaintenance` | boolean | Indicates if this group of VMs have emergent maintenance enabled. |
| `id` | string (uint64) | Output only. \[Output Only\] A unique identifier for this future reservation. The server defines this identifier. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#futureReservation for future reservations. |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `namePrefix` | string | Name prefix for the reservations to be created at the time of delivery. The name prefix must comply with RFC1035. Maximum allowed length for name prefix is 20. Automatically created reservations name format will be -date-####. |
| `params` | FutureReservationParams | Input only. Additional params passed with the request, but not persisted as part of resource payload. |
| `planningStatus` | string enum | Planning state before being submitted for evaluation Values: `DRAFT`, `PLANNING_STATUS_UNSPECIFIED`, `SUBMITTED`. |
| `reservationMode` | string enum | The reservation mode which determines reservation-termination behavior and expected pricing. Values: `CALENDAR`, `DEFAULT`, `RESERVATION_MODE_UNSPECIFIED`. |
| `reservationName` | string | Name of reservations where the capacity is provisioned at the time of delivery of future reservations. If the reservation with the given name does not exist already, it is created automatically at the time of Approval with INACTIVE state till specified start-time. Either provide the reservation_name or a name_prefix. |
| `resourceMetadata` | ResourceMetadata | Output only. Contains standard resource metadata for an FutureReservation resource. It is populated for each instance of the FutureReservation resource, and includes the api_version the instance was retrieved through, and its canonical resource_type name. |
| `resourceName` | string | Name of the resource intended to be delivered. Name should conform to RFC1035. This will be the name of storage pool or Exapool for persistent disk FRs. |
| `schedulingType` | string enum | Maintenance information for this reservation Values: `GROUPED`, `GROUP_MAINTENANCE_TYPE_UNSPECIFIED`, `INDEPENDENT`. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `shareSettings` | ShareSettings (definition for this version: [`ShareSettings` (v1, preview)](./compute-12.md#sharesettings)) | List of Projects/Folders to share with. |
| `specificReservationRequired` | boolean | Indicates whether the auto-created reservation can be consumed by VMs with affinity for "any" reservation. If the field is set, then only VMs that target the reservation by name can consume from the delivered reservation. |
| `specificSkuProperties` | FutureReservationSpecificSKUProperties | Future Reservation configuration to indicate instance properties and total count. |
| `status` | FutureReservationStatus | Output only. \[Output only\] Status of the Future Reservation |
| `storagePoolProperties` | FutureReservationStoragePoolProperties | Storage pool details for the future reservation. |
| `timeWindow` | FutureReservationTimeWindow | Time window for this Future Reservation. |
| `zone` | string | Output only. \[Output Only\] URL of the Zone where this future reservation resides. |

### `FutureReservation` (beta) fields

| Field | Type | Description |
|---|---|---|
| `advancedDeploymentControl` | ReservationAdvancedDeploymentControl | Advanced control for cluster management, applicable only to DENSE deployment type future reservations. |
| `aggregateReservation` | AllocationAggregateReservation (definitions by version: [`AllocationAggregateReservation` (beta)](./compute-1.md#allocationaggregatereservation-beta), [`AllocationAggregateReservation` (alpha)](./compute-1.md#allocationaggregatereservation-alpha)) | Aggregate reservation details for the future reservation. |
| `autoCreatedReservationsDeleteTime` | string | Future timestamp when the FR auto-created reservations will be deleted by Compute Engine. Format of this field must be a valid href="https://www.ietf.org/rfc/rfc3339.txt">RFC3339 value. |
| `autoCreatedReservationsDuration` | Duration | Specifies the duration of auto-created reservations. It represents relative time to future reservation start_time when auto-created reservations will be automatically deleted by Compute Engine. Duration time unit is represented as a count of seconds and fractions of seconds at nanosecond resolution. |
| `autoDeleteAutoCreatedReservations` | boolean | Setting for enabling or disabling automatic deletion for auto-created reservation. If set to true, auto-created reservations will be deleted at Future Reservation's end time (default) or at user's defined timestamp if any of the \[auto_created_reservations_delete_time, auto_created_reservations_duration\] values is specified. For keeping auto-created reservation indefinitely, this value should be set to false. |
| `colocationResource` | string | Full or partial URL of an existing future reservation to indicate intent for reserving capacity in the same cluster as the colocation resource. |
| `commitmentInfo` | FutureReservationCommitmentInfo (definitions by version: [`FutureReservationCommitmentInfo` (v1, preview, beta)](#futurereservationcommitmentinfo), [`FutureReservationCommitmentInfo` (alpha)](#futurereservationcommitmentinfo-alpha)) | If not present, then FR will not deliver a new commitment or update an existing commitment. |
| `confidentialComputeType` | string enum | — Values: `CONFIDENTIAL_COMPUTE_TYPE_BMSAI`, `CONFIDENTIAL_COMPUTE_TYPE_TDX`, `CONFIDENTIAL_COMPUTE_TYPE_UNSPECIFIED`. |
| `creationTimestamp` | string | Output only. \[Output Only\] The creation timestamp for this future reservation inRFC3339 text format. |
| `deploymentType` | string enum | Type of the deployment requested as part of future reservation. Values: `DENSE`, `DEPLOYMENT_TYPE_UNSPECIFIED`, `FLEXIBLE`. |
| `description` | string | An optional description of this resource. Provide this property when you create the future reservation. |
| `enableEmergentMaintenance` | boolean | Indicates if this group of VMs have emergent maintenance enabled. |
| `id` | string (uint64) | Output only. \[Output Only\] A unique identifier for this future reservation. The server defines this identifier. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#futureReservation for future reservations. |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `namePrefix` | string | Name prefix for the reservations to be created at the time of delivery. The name prefix must comply with RFC1035. Maximum allowed length for name prefix is 20. Automatically created reservations name format will be -date-####. |
| `params` | FutureReservationParams | Input only. Additional params passed with the request, but not persisted as part of resource payload. |
| `planningStatus` | string enum | Planning state before being submitted for evaluation Values: `DRAFT`, `PLANNING_STATUS_UNSPECIFIED`, `SUBMITTED`. |
| `protectionTier` | string enum | Protection tier for the workload. Values: `CAPACITY_OPTIMIZED`, `PROTECTION_TIER_UNSPECIFIED`, `STANDARD`. |
| `reservationMode` | string enum | The reservation mode which determines reservation-termination behavior and expected pricing. Values: `CALENDAR`, `DEFAULT`, `RESERVATION_MODE_UNSPECIFIED`. |
| `reservationName` | string | Name of reservations where the capacity is provisioned at the time of delivery of future reservations. If the reservation with the given name does not exist already, it is created automatically at the time of Approval with INACTIVE state till specified start-time. Either provide the reservation_name or a name_prefix. |
| `resourceName` | string | Name of the resource intended to be delivered. Name should conform to RFC1035. This will be the name of storage pool or Exapool for persistent disk FRs. |
| `schedulingType` | string enum | Maintenance information for this reservation Values: `GROUPED`, `GROUP_MAINTENANCE_TYPE_UNSPECIFIED`, `INDEPENDENT`. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `shareSettings` | ShareSettings (definition for this version: [`ShareSettings` (beta, alpha)](./compute-12.md#sharesettings-beta)) | List of Projects/Folders to share with. |
| `specificReservationRequired` | boolean | Indicates whether the auto-created reservation can be consumed by VMs with affinity for "any" reservation. If the field is set, then only VMs that target the reservation by name can consume from the delivered reservation. |
| `specificSkuProperties` | FutureReservationSpecificSKUProperties | Future Reservation configuration to indicate instance properties and total count. |
| `status` | FutureReservationStatus | Output only. \[Output only\] Status of the Future Reservation |
| `storagePoolProperties` | FutureReservationStoragePoolProperties | Storage pool details for the future reservation. |
| `timeWindow` | FutureReservationTimeWindow | Time window for this Future Reservation. |
| `zone` | string | Output only. \[Output Only\] URL of the Zone where this future reservation resides. |

### `FutureReservationCommitmentInfo` fields

| Field | Type | Description |
|---|---|---|
| `commitmentName` | string | name of the commitment where capacity is being delivered to. |
| `commitmentPlan` | string enum | Indicates if a Commitment needs to be created as part of FR delivery. If this field is not present, then no commitment needs to be created. Values: `INVALID`, `THIRTY_SIX_MONTH`, `TWELVE_MONTH`. |
| `previousCommitmentTerms` | string enum | Only applicable if FR is delivering to the same reservation. If set, all parent commitments will be extended to match the end date of the plan for this commitment. Values: `EXTEND`, `PREVIOUSCOMMITMENTTERM_UNSPECIFIED`. |

### `FutureReservationCommitmentInfo` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `commitmentName` | string | name of the commitment where capacity is being delivered to. |
| `commitmentPlan` | string enum | Indicates if a Commitment needs to be created as part of FR delivery. If this field is not present, then no commitment needs to be created. Values: `INVALID`, `SIXTY_MONTH`, `THIRTY_SIX_MONTH`, `TWELVE_MONTH`, `TWENTY_FOUR_MONTH`. |
| `previousCommitmentTerms` | string enum | Only applicable if FR is delivering to the same reservation. If set, all parent commitments will be extended to match the end date of the plan for this commitment. Values: `EXTEND`, `PREVIOUSCOMMITMENTTERM_UNSPECIFIED`. |

### `FutureReservationParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the future reservation. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |

### `FutureReservationSpecificSKUProperties` fields

| Field | Type | Description |
|---|---|---|
| `instanceProperties` | AllocationSpecificSKUAllocationReservedInstanceProperties (definitions by version: [`AllocationSpecificSKUAllocationReservedInstanceProperties` (v1, preview)](./compute-1.md#allocationspecificskuallocationreservedinstanceproperties), [`AllocationSpecificSKUAllocationReservedInstanceProperties` (beta, alpha)](./compute-1.md#allocationspecificskuallocationreservedinstanceproperties-beta)) | Properties of the SKU instances being reserved. |
| `sourceInstanceTemplate` | string | The instance template that will be used to populate the ReservedInstanceProperties of the future reservation |
| `totalCount` | string (int64) | Total number of instances for which capacity assurance is requested at a future time period. |

### `FutureReservationStatus` fields

| Field | Type | Description |
|---|---|---|
| `amendmentStatus` | string enum | Output only. \[Output Only\] The current status of the requested amendment. Values: `AMENDMENT_APPROVED`, `AMENDMENT_DECLINED`, `AMENDMENT_IN_REVIEW`, `AMENDMENT_STATUS_UNSPECIFIED`. |
| `autoCreatedReservations` | `array<string>` | Output only. Fully qualified urls of the automatically created reservations at start_time. |
| `exapoolProvisionedCapacityGb` | StoragePoolExapoolProvisionedCapacityGb | Output only. Exapool provisioned capacities for each SKU type. |
| `existingMatchingUsageInfo` | FutureReservationStatusExistingMatchingUsageInfo | Output only. \[Output Only\] Represents the existing matching usage for the future reservation. |
| `fulfilledCount` | string (int64) | Output only. This count indicates the fulfilled capacity so far. This is set during "PROVISIONING" state. This count also includes capacity delivered as part of existing matching reservations. |
| `lastKnownGoodState` | FutureReservationStatusLastKnownGoodState | Output only. \[Output Only\] This field represents the future reservation before an amendment was requested. If the amendment is declined, the Future Reservation will be reverted to the last known good state. The last known good state is not set when updating a future reservation whose Procurement Status is DRAFTING. |
| `lockTime` | string | Output only. Time when Future Reservation would become LOCKED, after which no modifications to Future Reservation will be allowed. Applicable only after the Future Reservation is in the APPROVED state. The lock_time is an RFC3339 string. The procurement_status will transition to PROCURING state at this time. |
| `procurementStatus` | string enum | Output only. Current state of this Future Reservation Values: `APPROVED`, `CANCELLED`, `COMMITTED`, `DECLINED`, `DRAFTING`, `FAILED`, `FAILED_PARTIALLY_FULFILLED`, `FULFILLED`, `PENDING_AMENDMENT_APPROVAL`, `PENDING_APPROVAL`, `PROCUREMENT_STATUS_UNSPECIFIED`, `PROCURING`, `PROVISIONING`. |
| `specificSkuProperties` | FutureReservationStatusSpecificSKUProperties | — |
| `storagePoolProvisionedCapacity` | FutureReservationStoragePoolProvisionedCapacity | Output only. Storage pool provisioned capacities for each SKU type. |

### `FutureReservationStatusExistingMatchingUsageInfo` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | Output only. Count to represent min(FR total_count, matching_reserved_capacity+matching_unreserved_instances) |
| `timestamp` | string | Output only. Timestamp when the matching usage was calculated |

### `FutureReservationStatusLastKnownGoodState` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. \[Output Only\] The description of the FutureReservation before an amendment was requested. |
| `existingMatchingUsageInfo` | FutureReservationStatusExistingMatchingUsageInfo | Output only. \[Output Only\] Represents the matching usage for the future reservation before an amendment was requested. |
| `futureReservationSpecs` | FutureReservationStatusLastKnownGoodStateFutureReservationSpecs | Output only. |
| `lockTime` | string | Output only. \[Output Only\] The lock time of the FutureReservation before an amendment was requested. |
| `namePrefix` | string | Output only. \[Output Only\] The name prefix of the Future Reservation before an amendment was requested. |
| `procurementStatus` | string enum | Output only. \[Output Only\] The status of the last known good state for the Future Reservation. Values: `APPROVED`, `CANCELLED`, `COMMITTED`, `DECLINED`, `DRAFTING`, `FAILED`, `FAILED_PARTIALLY_FULFILLED`, `FULFILLED`, `PENDING_AMENDMENT_APPROVAL`, `PENDING_APPROVAL`, `PROCUREMENT_STATUS_UNSPECIFIED`, `PROCURING`, `PROVISIONING`. |

### `FutureReservationStatusLastKnownGoodStateFutureReservationSpecs` fields

| Field | Type | Description |
|---|---|---|
| `shareSettings` | ShareSettings (definitions by version: [`ShareSettings` (v1, preview)](./compute-12.md#sharesettings), [`ShareSettings` (beta, alpha)](./compute-12.md#sharesettings-beta)) | Output only. \[Output Only\] The previous share settings of the Future Reservation. |
| `specificSkuProperties` | FutureReservationSpecificSKUProperties | Output only. \[Output Only\] The previous instance related properties of the Future Reservation. |
| `timeWindow` | FutureReservationTimeWindow | Output only. \[Output Only\] The previous time window of the Future Reservation. |

### `FutureReservationStatusSpecificSKUProperties` fields

| Field | Type | Description |
|---|---|---|
| `sourceInstanceTemplateId` | string | ID of the instance template used to populate the Future Reservation properties. |

### `FutureReservationStoragePoolProperties` fields

| Field | Type | Description |
|---|---|---|
| `requestedExapoolProvisionedCapacityGb` | StoragePoolExapoolProvisionedCapacityGb | Requested exapool provisioned capacity in GiB. |
| `requestedStoragePoolProvisionedCapacity` | FutureReservationStoragePoolProvisionedCapacity | Requested storage pool provisioned capacity. |
| `storagePoolType` | string | Type of the storage pool. |

### `FutureReservationStoragePoolProvisionedCapacity` fields

| Field | Type | Description |
|---|---|---|
| `poolProvisionedCapacityGb` | string (int64) | Size of the storage pool in GiB. |
| `poolProvisionedIops` | string (int64) | Provisioned IOPS of the storage pool. Only relevant if the storage pool type is hyperdisk-balanced. |
| `poolProvisionedThroughput` | string (int64) | Provisioned throughput of the storage pool in MiB/s. Only relevant if the storage pool type is hyperdisk-balanced or hyperdisk-throughput. |

### `FutureReservationTimeWindow` fields

| Field | Type | Description |
|---|---|---|
| `duration` | Duration | — |
| `endTime` | string | — |
| `startTime` | string | Start time of the Future Reservation. The start_time is an RFC3339 string. |

### `FutureReservationsAggregatedListResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, FutureReservationsScopedList>` | A list of Future reservation resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#futureReservationsAggregatedListResponse for future resevation aggregated list response. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `FutureReservationsListResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `items` | `array<FutureReservation>` (definitions by version: [`FutureReservation` (v1, preview)](#futurereservation), [`FutureReservation` (beta, alpha)](#futurereservation-beta)) | \[Output Only\] A list of future reservation resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource.Alwayscompute#FutureReservationsListResponse for lists of reservations |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `FutureReservationsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `futureReservations` | `array<FutureReservation>` (definitions by version: [`FutureReservation` (v1, preview)](#futurereservation), [`FutureReservation` (beta, alpha)](#futurereservation-beta)) | A list of future reservations contained in this scope. |
| `warning` | object | Informational warning which replaces the list of future reservations when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `FutureResourcesRecommendation` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | — |
| `location` | string | The advised location for resource usage. When a zone, in format 'zones/'. If not set, it means that no location is recommended - see other_locations for details. |
| `otherLocations` | `map<string, FutureResourcesRecommendationOtherLocation>` | List of locations in the request scope that were not recommended. Keys of the map are zones, in format 'zones/'. The values are status information indicating the recommendation status. |
| `recommendationId` | string | Unique id of the recommendation, a UUID string generated by the API. |
| `recommendationType` | string enum | Type of recommendation. Currently only FUTURE_RESERVATION is supported. Values: `FUTURE_RESERVATION`, `RECOMMENDATION_TYPE_UNSPECIFIED`. |
| `startTime` | string (google-datetime) | — |

### `FutureResourcesRecommendationOtherLocation` fields

| Field | Type | Description |
|---|---|---|
| `details` | string | Details (human readable) describing the situation. For example, if status is CONDITION_NOT_MET, then details contain information about the parameters of the time window that did not meet the required conditions. |
| `status` | string enum | Status of recommendation in this location. Values: `CONDITIONS_NOT_MET`, `NOT_SUPPORTED`, `NO_CAPACITY`, `OTHER_LOCATION_STATUS_UNDEFINED`, `RECOMMENDED`. |

### `FutureResourcesSpec` fields

| Field | Type | Description |
|---|---|---|
| `deploymentType` | string enum | Indicates if the reservation allocation strategy is static (DENSE) or dynamic (STANDARD). Defaults to DENSE. Values: `DENSE`, `DEPLOYMENT_TYPE_UNSPECIFIED`. |
| `locationPolicy` | FutureResourcesSpecLocationPolicy | Optional location policy allowing to exclude some zone(s) in which the resources must not be created. |
| `targetResources` | FutureResourcesSpecTargetResources | Specification of the reserved resources. |
| `timeRangeSpec` | FlexibleTimeRange (definition for this version: [`FlexibleTimeRange` (v1, preview)](./compute-3.md#flexibletimerange)) | Specification of a time range in which the resources may be created. The time range specifies start of resource use and planned end of resource use. |

### `FutureResourcesSpec` (beta) fields

| Field | Type | Description |
|---|---|---|
| `deploymentType` | string enum | Indicates if the reservation allocation strategy is static (DENSE) or dynamic (STANDARD). Defaults to DENSE. Values: `DENSE`, `DEPLOYMENT_TYPE_UNSPECIFIED`, `FLEXIBLE`. |
| `locationPolicy` | FutureResourcesSpecLocationPolicy | Optional location policy allowing to exclude some zone(s) in which the resources must not be created. |
| `targetResources` | FutureResourcesSpecTargetResources | Specification of the reserved resources. |
| `timeRangeSpec` | FlexibleTimeRange (definition for this version: [`FlexibleTimeRange` (beta, alpha)](./compute-3.md#flexibletimerange-beta)) | Specification of a time range in which the resources may be created. The time range specifies start of resource use and planned end of resource use. |

### `FutureResourcesSpecAggregateResources` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorCount` | string (int64) | Size of the request, in accelerator (chip) count. |
| `vmFamily` | string enum | The VM family that all instances scheduled against this reservation must belong to. Use for TPU reservations. Values: `VM_FAMILY_CLOUD_TPU_DEVICE_CT3`, `VM_FAMILY_CLOUD_TPU_LITE_DEVICE_CT5L`, `VM_FAMILY_CLOUD_TPU_LITE_POD_SLICE_CT5LP`, `VM_FAMILY_CLOUD_TPU_LITE_POD_SLICE_CT6E`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT3P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT4P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT5P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_TPU7X`. |
| `workloadType` | string enum | Workload type. Use for TPU reservations. Values: `BATCH`, `SERVING`, `UNSPECIFIED`. |

### `FutureResourcesSpecAggregateResources` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `acceleratorCount` | string (int64) | Size of the request, in accelerator (chip) count. |
| `vmFamily` | string enum | The VM family that all instances scheduled against this reservation must belong to. Use for TPU reservations. Values: `VM_FAMILY_CLOUD_TPU_DEVICE_CT3`, `VM_FAMILY_CLOUD_TPU_LITE_DEVICE_CT5L`, `VM_FAMILY_CLOUD_TPU_LITE_POD_SLICE_CT5LP`, `VM_FAMILY_CLOUD_TPU_LITE_POD_SLICE_CT6E`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT3P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT4P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT5P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_TPU7`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_TPU7X`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_TPU8I_METAL`. |
| `workloadType` | string enum | Workload type. Use for TPU reservations. Values: `BATCH`, `SERVING`, `UNSPECIFIED`. |

### `FutureResourcesSpecAggregateResources` (preview) fields

| Field | Type | Description |
|---|---|---|
| `acceleratorCount` | string (int64) | Size of the request, in accelerator (chip) count. |
| `vmFamily` | string enum | The VM family that all instances scheduled against this reservation must belong to. Use for TPU reservations. Values: `VM_FAMILY_CLOUD_TPU_DEVICE_CT3`, `VM_FAMILY_CLOUD_TPU_LITE_DEVICE_CT5L`, `VM_FAMILY_CLOUD_TPU_LITE_POD_SLICE_CT5LP`, `VM_FAMILY_CLOUD_TPU_LITE_POD_SLICE_CT6E`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT3P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT4P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_CT5P`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_TPU7X`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_TPU8T`, `VM_FAMILY_CLOUD_TPU_POD_SLICE_TPU8T_METAL`. |
| `workloadType` | string enum | Workload type. Use for TPU reservations. Values: `BATCH`, `SERVING`, `UNSPECIFIED`. |

### `FutureResourcesSpecLocalSsdPartition` fields

| Field | Type | Description |
|---|---|---|
| `diskInterface` | string enum | Disk interface. Defaults to SCSI. Values: `NVME`, `SCSI`. |
| `diskSizeGb` | string (int64) | The size of the disk in GB. |

### `FutureResourcesSpecLocalSsdPartition` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `diskInterface` | string enum | Disk interface. Defaults to SCSI. Values: `NVDIMM`, `NVME`, `SCSI`. |
| `diskSizeGb` | string (int64) | The size of the disk in GB. |

### `FutureResourcesSpecLocationPolicy` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `map<string, FutureResourcesSpecLocationPolicyLocation>` | Preferences for specified locations. Keys of the map are locations - zones, in format of 'zones/'. Values are preferences for the zones. If a zone is not specified in this map, it is ALLOWed. |

### `FutureResourcesSpecLocationPolicyLocation` fields

| Field | Type | Description |
|---|---|---|
| `preference` | string enum | Preference for this location. Values: `ALLOW`, `DENY`, `PREFERENCE_UNSPECIFIED`. |

### `FutureResourcesSpecSpecificSKUResources` fields

| Field | Type | Description |
|---|---|---|
| `instanceCount` | string (int64) | Size of the request, in instance count. |
| `localSsdPartitions` | `array<FutureResourcesSpecLocalSsdPartition>` (definitions by version: [`FutureResourcesSpecLocalSsdPartition` (v1, preview, beta)](#futureresourcesspeclocalssdpartition), [`FutureResourcesSpecLocalSsdPartition` (alpha)](#futureresourcesspeclocalssdpartition-alpha)) | Local SSD partitions. You do not have to include SSD partitions that are built in the machine type. |
| `machineType` | string | The machine type to use for instances that will use the reservation. This field only accepts machine type names. e.g. n2-standard-4 and does not accept machine type full or partial url. e.g. projects/my-l7ilb-project/zones/us-central1-a/machineTypes/n2-standard-4. Use for GPU reservations. |

### `FutureResourcesSpecTargetResources` fields

| Field | Type | Description |
|---|---|---|
| `aggregateResources` | FutureResourcesSpecAggregateResources (definitions by version: [`FutureResourcesSpecAggregateResources` (v1, beta)](#futureresourcesspecaggregateresources), [`FutureResourcesSpecAggregateResources` (preview)](#futureresourcesspecaggregateresources-preview), [`FutureResourcesSpecAggregateResources` (alpha)](#futureresourcesspecaggregateresources-alpha)) | — |
| `specificSkuResources` | FutureResourcesSpecSpecificSKUResources | — |

### `GRPCHealthCheck` fields

| Field | Type | Description |
|---|---|---|
| `grpcServiceName` | string | The gRPC service name for the health check. This field is optional. The value of grpc_service_name has the following meanings by convention: - Empty service_name means the overall status of all services at the backend. - Non-empty service_name means the health of that gRPC service, as defined by the owner of the service. The grpc_service_name can only be ASCII. |
| `port` | integer (int32) | The TCP port number to which the health check prober sends packets. Valid values are 1 through 65535. |
| `portName` | string | Not supported. |
| `portSpecification` | string enum | Specifies how a port is selected for health checking. Can be one of the following values: USE_FIXED_PORT: Specifies a port number explicitly using theport field in the health check. Supported by backend services for passthrough load balancers and backend services for proxy load balancers. Not supported by target pools. The health check supports all backends supported by the backend service provided the backend can be health checked. For example, GCE_VM_IP network endpoint groups, GCE_VM_IP_PORT network endpoint groups, and instance group backends. USE_NAMED_PORT: Not supported. USE_SERVING_PORT: Provides an indirect method of specifying the health check port by referring to the backend service. Only supported by backend services for proxy load balancers. Not supported by target pools. Not supported by backend services for passthrough load balancers. Supports all backends that can be health checked; for example,GCE_VM_IP_PORT network endpoint groups and instance group backends. For GCE_VM_IP_PORT network endpoint group backends, the health check uses the port number specified for each endpoint in the network endpoint group. For instance group backends, the health check uses the port number determined by looking up the backend service's named port in the instance group's list of named ports. Values: `USE_FIXED_PORT`, `USE_NAMED_PORT`, `USE_SERVING_PORT`. |

### `GRPCTLSHealthCheck` fields

| Field | Type | Description |
|---|---|---|
| `grpcServiceName` | string | The gRPC service name for the health check. This field is optional. The value of grpc_service_name has the following meanings by convention: - Empty service_name means the overall status of all services at the backend. - Non-empty service_name means the health of that gRPC service, as defined by the owner of the service. The grpc_service_name can only be ASCII. |
| `port` | integer (int32) | The TCP port number to which the health check prober sends packets. Valid values are 1 through 65535. |
| `portSpecification` | string enum | Specifies how a port is selected for health checking. Can be one of the following values: USE_FIXED_PORT: Specifies a port number explicitly using theport field in the health check. Supported by backend services for passthrough load balancers and backend services for proxy load balancers. Not supported by target pools. The health check supports all backends supported by the backend service provided the backend can be health checked. For example, GCE_VM_IP network endpoint groups, GCE_VM_IP_PORT network endpoint groups, and instance group backends. USE_NAMED_PORT: Not supported. USE_SERVING_PORT: Provides an indirect method of specifying the health check port by referring to the backend service. Only supported by backend services for proxy load balancers. Not supported by target pools. Not supported by backend services for passthrough load balancers. Supports all backends that can be health checked; for example,GCE_VM_IP_PORT network endpoint groups and instance group backends. For GCE_VM_IP_PORT network endpoint group backends, the health check uses the port number specified for each endpoint in the network endpoint group. For instance group backends, the health check uses the port number determined by looking up the backend service's named port in the instance group's list of named ports. Values: `USE_FIXED_PORT`, `USE_NAMED_PORT`, `USE_SERVING_PORT`. |

### `GetAsyncReplicationStatusResponse` fields

| Field | Type | Description |
|---|---|---|
| `asyncReplicationStatus` | AsyncReplicationStatus | — |
| `etag` | string | — |

### `GetHealthOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `healthInfo` | GetHealthOperationMetadataHealthInfo | Output only. The health information. |

### `GetHealthOperationMetadataHealthInfo` fields

| Field | Type | Description |
|---|---|---|
| `availabilitySloStatus` | string enum | Output only. The availability SLO status. Values: `AVAILABILITY_SLO_STATUS_IN_SLO`, `AVAILABILITY_SLO_STATUS_OUT_OF_SLO`, `AVAILABILITY_SLO_STATUS_SLO_UNKNOWN`, `AVAILABILITY_SLO_STATUS_UNSPECIFIED`. |
| `healthStatus` | string enum | Output only. The health status. Values: `HEALTH_STATUS_HEALTHY`, `HEALTH_STATUS_UNHEALTHY`, `HEALTH_STATUS_UNSPECIFIED`. |
| `repairCategory` | string enum | Output only. The repair category. Values: `REPAIR_CATEGORY_CRITICAL_FAILURE`, `REPAIR_CATEGORY_EMERGENT_MAINTENANCE`, `REPAIR_CATEGORY_PLANNED_MAINTENANCE`, `REPAIR_CATEGORY_UNSPECIFIED`, `REPAIR_CATEGORY_USER_REPORTED_FAULT`. |
| `unhealthyReason` | string enum | Output only. The reason for unhealthy status. Values: `UNHEALTHY_REASON_PENDING_USER_APPROVAL`, `UNHEALTHY_REASON_REPAIRING`, `UNHEALTHY_REASON_UNSCHEDULABLE`, `UNHEALTHY_REASON_UNSPECIFIED`. |
| `updateTime` | string (google-datetime) | Output only. The time when health info was updated. |

### `GetOwnerInstanceResponse` fields

| Field | Type | Description |
|---|---|---|
| `instance` | string | Full instance resource URL. |

### `GetVersionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `inlineSbomInfo` | GetVersionOperationMetadataSbomInfo | — |

### `GetVersionOperationMetadataSbomInfo` fields

| Field | Type | Description |
|---|---|---|
| `currentComponentVersions` | `map<string, string>` | A mapping of components to their currently-applied versions or other appropriate identifiers. |
| `targetComponentVersions` | `map<string, string>` | A mapping of components to their target versions or other appropriate identifiers. |

### `GlobalAddressesMoveRequest` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | An optional destination address description if intended to be different from the source. |
| `destinationAddress` | string | The URL of the destination address to move to. This can be a full or partial URL. For example, the following are all valid URLs to a address: - https://www.googleapis.com/compute/v1/projects/project/global/addresses/address - projects/project/global/addresses/address Note that destination project must be different from the source project. So/global/addresses/address is not valid partial url. |

### `GlobalFrontendSettings` fields

| Field | Type | Description |
|---|---|---|
| `bundleType` | string enum | Customer-settable bundle type. Values: `BUNDLE_TYPE_UNSPECIFIED`, `GLOBAL_FRONT_END`, `INDIVIDUAL`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp in RFC3339 text format. |
| `description` | string | Output only. \[Output Only\] An optional description of this resource. |
| `etag` | string | Output only. For optimistic locking. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `name` | string | Output only. OUTPUT_ONLY fields \[Output Only\] Name of the resource. Must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |

### `GlobalFrontendSettingsPatchResponse` fields

| Field | Type | Description |
|---|---|---|
| `operation` | Operation (definitions by version: [`Operation` (v1, beta)](./compute-9.md#operation), [`Operation` (preview)](./compute-9.md#operation-preview), [`Operation` (alpha)](./compute-9.md#operation-alpha)) | The Operation resource for this long-running operation. |

### `GlobalListVmExtensionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | Output only. Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a VmExtensionPolicy. An up-to-date fingerprint must be provided in order to update the VmExtensionPolicy. To see the latest value of the fingerprint, make a get() request to retrieve a VmExtensionPolicy. |
| `id` | string | Output only. Unique identifier for the resource; defined by the server. |
| `items` | `array<GlobalVmExtension>` | Output only. A list of VM extensions. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | Output only. This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. Unreachable resources. |
| `warning` | object | Output only. Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `GlobalNetworkEndpointGroupsAttachEndpointsRequest` fields

| Field | Type | Description |
|---|---|---|
| `networkEndpoints` | `array<NetworkEndpoint>` | The list of network endpoints to be attached. |

### `GlobalNetworkEndpointGroupsDetachEndpointsRequest` fields

| Field | Type | Description |
|---|---|---|
| `networkEndpoints` | `array<NetworkEndpoint>` | The list of network endpoints to be detached. |

### `GlobalOrganizationSetPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `bindings` | `array<Binding>` | Flatten Policy to create a backward compatible wire-format. Deprecated. Use 'policy' to specify bindings. |
| `etag` | string (byte) | Flatten Policy to create a backward compatible wire-format. Deprecated. Use 'policy' to specify the etag. |
| `policy` | Policy | REQUIRED: The complete policy to be applied to the 'resource'. The size of the policy is limited to a few 10s of KB. An empty policy is in general a valid policy but certain services (like Projects) might reject them. |

### `GlobalSetLabelsRequest` fields

| Field | Type | Description |
|---|---|---|
| `labelFingerprint` | string (byte) | The fingerprint of the previous set of labels for this resource, used to detect conflicts. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash when updating or changing labels, otherwise the request will fail with error412 conditionNotMet. Make a get() request to the resource to get the latest fingerprint. |
| `labels` | `map<string, string>` | A list of labels to apply for this resource. Each label must comply with the requirements for labels. For example,"webserver-frontend": "images". A label value can also be empty (e.g. "my-label": ""). |

### `GlobalSetPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `bindings` | `array<Binding>` | Flatten Policy to create a backward compatible wire-format. Deprecated. Use 'policy' to specify bindings. |
| `etag` | string (byte) | Flatten Policy to create a backward compatible wire-format. Deprecated. Use 'policy' to specify the etag. |
| `policy` | Policy | REQUIRED: The complete policy to be applied to the 'resource'. The size of the policy is limited to a few 10s of KB. An empty policy is in general a valid policy but certain services (like Projects) might reject them. |

### `GlobalVmExtension` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | Output only. \[Output Only\] An optional textual description of the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#globalVmExtension. |
| `name` | string | Output only. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `versions` | `array<string>` | — |

### `GlobalVmExtensionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `extensionPolicies` | `map<string, GlobalVmExtensionPolicyExtensionPolicy>` (definitions by version: [`GlobalVmExtensionPolicyExtensionPolicy` (v1, preview, beta)](#globalvmextensionpolicyextensionpolicy), [`GlobalVmExtensionPolicyExtensionPolicy` (alpha)](#globalvmextensionpolicyextensionpolicy-alpha)) | Required. Map from extension (eg: "cloudops") to its policy configuration. The key is the name of the extension. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `instanceSelectors` | `array<GlobalVmExtensionPolicyInstanceSelector>` | Optional. Selector to target VMs for a policy. There is a logical "AND" between instance_selectors. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#globalVmExtensionPolicy for globalVmExtensionPolicies. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `priority` | integer (int32) | Optional. Used to resolve conflicts when multiple policies are active for the same extension. Defaults to 0. Larger the number, higher the priority. When the priority is the same, the policy with the newer create time has higher priority. |
| `rolloutOperation` | GlobalVmExtensionPolicyRolloutOperation | Required. The rollout strategy and status. |
| `scopedResourceStatus` | string enum | Output only. \[Output Only\] The scoped resource status. It's only for tracking the purging status of the policy. Values: `SCOPED_RESOURCE_STATUS_DELETING`, `SCOPED_RESOURCE_STATUS_UNSPECIFIED`. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `updateTimestamp` | string | Output only. \[Output Only\] Update timestamp inRFC3339 text format. |

### `GlobalVmExtensionPolicyExtensionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `pinnedVersion` | string | Optional. The version pinning for the extension. If empty, the extension will be installed with the latest version released by the extension producer. |
| `stringConfig` | string | Optional. String configuration. Any string payload that the extension understands. |

### `GlobalVmExtensionPolicyExtensionPolicy` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `installedSoftwareSelector` | GlobalVmExtensionPolicyInstalledSoftwareSelector | Optional. Only deploy this extension if the specified software is detected on the VM. For a live list of valid software values, see: https://cloud.google.com/compute/docs/vm-extensions/supported-software |
| `pinnedVersion` | string | Optional. The version pinning for the extension. If empty, the extension will be installed with the latest version released by the extension producer. |
| `stringConfig` | string | Optional. String configuration. Any string payload that the extension understands. |

### `GlobalVmExtensionPolicyInstalledSoftwareSelector` fields

| Field | Type | Description |
|---|---|---|
| `anyOfSelectors` | `map<string, GlobalVmExtensionPolicyInstalledSoftwareSelectorSelectorSet>` | Optional. If any of these SelectorSets are satisfied, the condition is met (OR logic). The key is a user-provided name for this set. |

### `GlobalVmExtensionPolicyInstalledSoftwareSelectorSelectorSet` fields

| Field | Type | Description |
|---|---|---|
| `allOfSelectors` | `array<string>` | Optional. All software in this list must be detected (AND logic). Valid software names (e.g. "Apache Web Server"). |

### `GlobalVmExtensionPolicyInstanceSelector` fields

| Field | Type | Description |
|---|---|---|
| `labelSelector` | GlobalVmExtensionPolicyLabelSelector | Optional. Labels within the LabelSelector are OR'd. |

### `GlobalVmExtensionPolicyLabelSelector` fields

| Field | Type | Description |
|---|---|---|
| `inclusionLabels` | `map<string, string>` | Optional. Labels as key value pairs. A VM should contain all the pairs specified in this map to be selected; Labels within the LabelSelector are OR'ed. |

### `GlobalVmExtensionPolicyList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<GlobalVmExtensionPolicy>` | A list of GlobalVmExtensionPolicy resources. |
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

### `GlobalVmExtensionPolicyRolloutOperation` fields

| Field | Type | Description |
|---|---|---|
| `rolloutInput` | GlobalVmExtensionPolicyRolloutOperationRolloutInput | Required. The rollout input which defines the rollout plan. |
| `rolloutStatus` | GlobalVmExtensionPolicyRolloutOperationRolloutStatus | Output only. \[Output Only\] The rollout status of the policy. |

### `GlobalVmExtensionPolicyRolloutOperationRolloutInput` fields

| Field | Type | Description |
|---|---|---|
| `conflictBehavior` | string | Optional. Specifies the behavior of the rollout if a conflict is detected in a project during a rollout. This only applies to `insert` and `update` methods. A conflict occurs in the following cases: \* `insert` method: If the zonal policy already exists when the insert happens. \* `update` method: If the zonal policy was modified by a zonal API call outside of this rollout. Possible values are the following: \* `""` (empty string): If a conflict occurs, the local value is not overwritten. This is the default behavior. \* `"overwrite"`: If a conflict occurs, the local value is overwritten with the rollout value. |
| `name` | string | Optional. The name of the rollout plan. Ex. projects//locations/global/rolloutPlans/. |
| `predefinedRolloutPlan` | string enum | Optional. Specifies the predefined rollout plan for the policy. Valid values are `SLOW_ROLLOUT` and `FAST_ROLLOUT`. The recommended value is `SLOW_ROLLOUT` for progressive rollout. For more information, see Rollout plans for global policies. Values: `FAST_ROLLOUT`, `ROLLOUT_PLAN_UNSPECIFIED`, `SLOW_ROLLOUT`. |
| `retryUuid` | string | Optional. The UUID that identifies a policy rollout retry attempt for update and delete operations. Set this field only when retrying a rollout for an existing extension policy. \* `update` method: Lets you retry policy rollout without changes. An error occurs if you set retry_uuid but the policy is modified. \* `delete` method: Lets you retry policy deletion rollout if the previous deletion rollout is not finished and the policy is in the DELETING state. If you set this field when the policy is not in the DELETING state, an error occurs. |

### `GlobalVmExtensionPolicyRolloutOperationRolloutStatus` fields

| Field | Type | Description |
|---|---|---|
| `currentRollouts` | `array<GlobalVmExtensionPolicyRolloutOperationRolloutStatusRolloutMetadata>` | Output only. \[Output Only\] The current rollouts for the latest version of the resource. There should be only one current rollout, but for scalability, we make it repeated. |
| `previousRollout` | GlobalVmExtensionPolicyRolloutOperationRolloutStatusRolloutMetadata | Output only. \[Output Only\] The last completed rollout resource. This field will not be populated until the first rollout is completed. |

### `GlobalVmExtensionPolicyRolloutOperationRolloutStatusRolloutMetadata` fields

| Field | Type | Description |
|---|---|---|
| `locationRolloutStatus` | `map<string, GlobalVmExtensionPolicyRolloutOperationRolloutStatusRolloutMetadataLocationRolloutStatus>` | Output only. \[Output Only\] The rollout status for each location. The list of the locations is the same as the list of locations in the rollout plan. |
| `rollout` | string | Output only. \[Output Only\] The name of the rollout. Ex. projects//locations/global/rollouts/. |
| `rolloutPlan` | string | Output only. \[Output Only\] The name of the rollout plan. Ex. projects//locations/global/rolloutPlans/. |
| `state` | string enum | Output only. \[Output Only\] The overall state of the rollout. Values: `STATE_CANCELLED`, `STATE_COMPLETED`, `STATE_FAILED`, `STATE_PAUSED`, `STATE_PROCESSING`, `STATE_UNKNOWN`, `STATE_UNSPECIFIED`. |

### `GlobalVmExtensionPolicyRolloutOperationRolloutStatusRolloutMetadataLocationRolloutStatus` fields

| Field | Type | Description |
|---|---|---|
| `state` | string enum | Output only. \[Output Only\] The state of the location rollout. Values: `LOCATION_ROLLOUT_STATE_COMPLETED`, `LOCATION_ROLLOUT_STATE_FAILED`, `LOCATION_ROLLOUT_STATE_NOT_STARTED`, `LOCATION_ROLLOUT_STATE_SKIPPED`, `LOCATION_ROLLOUT_STATE_UNSPECIFIED`. |

### `GroupMaintenanceInfo` fields

| Field | Type | Description |
|---|---|---|
| `instanceMaintenanceOngoingCount` | integer (int32) | Describes number of instances that have ongoing maintenance. |
| `instanceMaintenancePendingCount` | integer (int32) | Describes number of instances that have pending maintenance. |
| `maintenanceOngoingCount` | integer (int32) | Progress for ongoing maintenance for this group of VMs/hosts. Describes number of hosts in the block that have ongoing maintenance. |
| `maintenancePendingCount` | integer (int32) | Progress for ongoing maintenance for this group of VMs/hosts. Describes number of hosts in the block that have pending maintenance. |
| `schedulingType` | string enum | The type of maintenance for the reservation. Values: `GROUPED`, `GROUP_MAINTENANCE_TYPE_UNSPECIFIED`, `INDEPENDENT`. |
| `subblockInfraMaintenanceOngoingCount` | integer (int32) | Describes number of subblock Infrastructure that has ongoing maintenance. Here, Subblock Infrastructure Maintenance pertains to upstream hardware contained in the Subblock that is necessary for a VM Family(e.g. NVLink Domains). Not all VM Families will support this field. |
| `subblockInfraMaintenancePendingCount` | integer (int32) | Describes number of subblock Infrastructure that has pending maintenance. Here, Subblock Infrastructure Maintenance pertains to upstream hardware contained in the Subblock that is necessary for a VM Family (e.g. NVLink Domains). Not all VM Families will support this field. |
| `upcomingGroupMaintenance` | UpcomingMaintenance (definitions by version: [`UpcomingMaintenance` (v1, preview)](./compute-14.md#upcomingmaintenance), [`UpcomingMaintenance` (beta)](./compute-14.md#upcomingmaintenance-beta), [`UpcomingMaintenance` (alpha)](./compute-14.md#upcomingmaintenance-alpha)) | Maintenance information on this group of VMs. |

### `GrpcServiceConfig` fields

| Field | Type | Description |
|---|---|---|
| `callCredentials` | CallCredentials | The call credentials to access the SDS server. |
| `channelCredentials` | ChannelCredentials | The channel credentials to access the SDS server. |
| `targetUri` | string | The target URI of the SDS server. |

### `GuestAttributes` fields

| Field | Type | Description |
|---|---|---|
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#guestAttributes for guest attributes entry. |
| `queryPath` | string | The path to be queried. This can be the default namespace ('') or a nested namespace ('\\/') or a specified key ('\\/\\'). |
| `queryValue` | GuestAttributesValue | Output only. \[Output Only\] The value of the requested queried path. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `variableKey` | string | The key to search for. |
| `variableValue` | string | Output only. \[Output Only\] The value found for the requested key. |

### `GuestAttributesEntry` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Key for the guest attribute entry. |
| `namespace` | string | Namespace for the guest attribute entry. |
| `value` | string | Value for the guest attribute entry. |

### `GuestAttributesValue` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<GuestAttributesEntry>` | — |

### `GuestOsFeature` fields

| Field | Type | Description |
|---|---|---|
| `type` | string enum | The ID of a supported feature. To add multiple values, use commas to separate values. Set to one or more of the following values: - VIRTIO_SCSI_MULTIQUEUE - WINDOWS - MULTI_IP_SUBNET - UEFI_COMPATIBLE - GVNIC - SEV_CAPABLE - SUSPEND_RESUME_COMPATIBLE - SEV_LIVE_MIGRATABLE_V2 - SEV_SNP_CAPABLE - TDX_CAPABLE - IDPF - SNP_SVSM_CAPABLE - CCA_CAPABLE - SUSPEND_SAFE_FPR For more information, see Enabling guest operating system features. Values: `BARE_METAL_LINUX_COMPATIBLE`, `BMSAI_CAPABLE`, `CCA_CAPABLE`, `FEATURE_TYPE_UNSPECIFIED`, `GVNIC`, `IDPF`, `MULTI_IP_SUBNET`, `SECURE_BOOT`, `SEV_CAPABLE`, `SEV_LIVE_MIGRATABLE`, `SEV_LIVE_MIGRATABLE_V2`, `SEV_SNP_CAPABLE`, `SNP_SVSM_CAPABLE`, `SUSPEND_SAFE_FPR`, `TDX_CAPABLE`, `UEFI_COMPATIBLE`, `VIRTIO_SCSI_MULTIQUEUE`, `WINDOWS`. |

### `HTTP2HealthCheck` fields

| Field | Type | Description |
|---|---|---|
| `host` | string | The value of the host header in the HTTP/2 health check request. If left empty (default value), the host header is set to the destination IP address to which health check packets are sent. The destination IP address depends on the type of load balancer. For details, see: https://cloud.google.com/load-balancing/docs/health-check-concepts#hc-packet-dest |
| `port` | integer (int32) | The TCP port number to which the health check prober sends packets. The default value is 443. Valid values are 1 through65535. |
| `portName` | string | Not supported. |
| `portSpecification` | string enum | Specifies how a port is selected for health checking. Can be one of the following values: USE_FIXED_PORT: Specifies a port number explicitly using theport field in the health check. Supported by backend services for passthrough load balancers and backend services for proxy load balancers. Not supported by target pools. The health check supports all backends supported by the backend service provided the backend can be health checked. For example, GCE_VM_IP network endpoint groups, GCE_VM_IP_PORT network endpoint groups, and instance group backends. USE_NAMED_PORT: Not supported. USE_SERVING_PORT: Provides an indirect method of specifying the health check port by referring to the backend service. Only supported by backend services for proxy load balancers. Not supported by target pools. Not supported by backend services for passthrough load balancers. Supports all backends that can be health checked; for example,GCE_VM_IP_PORT network endpoint groups and instance group backends. For GCE_VM_IP_PORT network endpoint group backends, the health check uses the port number specified for each endpoint in the network endpoint group. For instance group backends, the health check uses the port number determined by looking up the backend service's named port in the instance group's list of named ports. Values: `USE_FIXED_PORT`, `USE_NAMED_PORT`, `USE_SERVING_PORT`. |
| `proxyHeader` | string enum | Specifies the type of proxy header to append before sending data to the backend, either NONE or PROXY_V1. The default is NONE. Values: `NONE`, `PROXY_V1`. |
| `requestPath` | string | The request path of the HTTP/2 health check request. The default value is/. Must comply withRFC3986. |
| `response` | string | Creates a content-based HTTP/2 health check. In addition to the required HTTP 200 (OK) status code, you can configure the health check to pass only when the backend sends this specific ASCII response string within the first 1024 bytes of the HTTP response body. For details, see: https://cloud.google.com/load-balancing/docs/health-check-concepts#criteria-protocol-http |

### `HTTP2HealthCheck` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `host` | string | The value of the host header in the HTTP/2 health check request. If left empty (default value), the host header is set to the destination IP address to which health check packets are sent. The destination IP address depends on the type of load balancer. For details, see: https://cloud.google.com/load-balancing/docs/health-check-concepts#hc-packet-dest |
| `port` | integer (int32) | The TCP port number to which the health check prober sends packets. The default value is 443. Valid values are 1 through65535. |
| `portName` | string | Not supported. |
| `portSpecification` | string enum | Specifies how a port is selected for health checking. Can be one of the following values: USE_FIXED_PORT: Specifies a port number explicitly using theport field in the health check. Supported by backend services for passthrough load balancers and backend services for proxy load balancers. Not supported by target pools. The health check supports all backends supported by the backend service provided the backend can be health checked. For example, GCE_VM_IP network endpoint groups, GCE_VM_IP_PORT network endpoint groups, and instance group backends. USE_NAMED_PORT: Not supported. USE_SERVING_PORT: Provides an indirect method of specifying the health check port by referring to the backend service. Only supported by backend services for proxy load balancers. Not supported by target pools. Not supported by backend services for passthrough load balancers. Supports all backends that can be health checked; for example,GCE_VM_IP_PORT network endpoint groups and instance group backends. For GCE_VM_IP_PORT network endpoint group backends, the health check uses the port number specified for each endpoint in the network endpoint group. For instance group backends, the health check uses the port number determined by looking up the backend service's named port in the instance group's list of named ports. Values: `USE_FIXED_PORT`, `USE_NAMED_PORT`, `USE_SERVING_PORT`. |
| `proxyHeader` | string enum | Specifies the type of proxy header to append before sending data to the backend, either NONE or PROXY_V1. The default is NONE. Values: `NONE`, `PROXY_V1`. |
| `requestPath` | string | The request path of the HTTP/2 health check request. The default value is/. Must comply withRFC3986. |
| `response` | string | Creates a content-based HTTP/2 health check. In addition to the required HTTP 200 (OK) status code, you can configure the health check to pass only when the backend sends this specific ASCII response string within the first 1024 bytes of the HTTP response body. For details, see: https://cloud.google.com/load-balancing/docs/health-check-concepts#criteria-protocol-http |
| `weightReportMode` | string enum | Weight report mode. used for weighted Load Balancing. Values: `DISABLE`, `DRY_RUN`, `ENABLE`. |

### `HTTPHealthCheck` fields

| Field | Type | Description |
|---|---|---|
| `host` | string | The value of the host header in the HTTP health check request. If left empty (default value), the host header is set to the destination IP address to which health check packets are sent. The destination IP address depends on the type of load balancer. For details, see: https://cloud.google.com/load-balancing/docs/health-check-concepts#hc-packet-dest |
| `port` | integer (int32) | The TCP port number to which the health check prober sends packets. The default value is 80. Valid values are 1 through65535. |
| `portName` | string | Not supported. |
| `portSpecification` | string enum | Specifies how a port is selected for health checking. Can be one of the following values: USE_FIXED_PORT: Specifies a port number explicitly using theport field in the health check. Supported by backend services for passthrough load balancers and backend services for proxy load balancers. Also supported in legacy HTTP health checks for target pools. The health check supports all backends supported by the backend service provided the backend can be health checked. For example,GCE_VM_IP network endpoint groups, GCE_VM_IP_PORT network endpoint groups, and instance group backends. USE_NAMED_PORT: Not supported. USE_SERVING_PORT: Provides an indirect method of specifying the health check port by referring to the backend service. Only supported by backend services for proxy load balancers. Not supported by target pools. Not supported by backend services for pass-through load balancers. Supports all backends that can be health checked; for example,GCE_VM_IP_PORT network endpoint groups and instance group backends. For GCE_VM_IP_PORT network endpoint group backends, the health check uses the port number specified for each endpoint in the network endpoint group. For instance group backends, the health check uses the port number determined by looking up the backend service's named port in the instance group's list of named ports. Values: `USE_FIXED_PORT`, `USE_NAMED_PORT`, `USE_SERVING_PORT`. |
| `proxyHeader` | string enum | Specifies the type of proxy header to append before sending data to the backend, either NONE or PROXY_V1. The default is NONE. Values: `NONE`, `PROXY_V1`. |
| `requestPath` | string | The request path of the HTTP health check request. The default value is/. Must comply withRFC3986. |
| `response` | string | Creates a content-based HTTP health check. In addition to the required HTTP 200 (OK) status code, you can configure the health check to pass only when the backend sends this specific ASCII response string within the first 1024 bytes of the HTTP response body. For details, see: https://cloud.google.com/load-balancing/docs/health-check-concepts#criteria-protocol-http |

### `HTTPHealthCheck` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `host` | string | The value of the host header in the HTTP health check request. If left empty (default value), the host header is set to the destination IP address to which health check packets are sent. The destination IP address depends on the type of load balancer. For details, see: https://cloud.google.com/load-balancing/docs/health-check-concepts#hc-packet-dest |
| `port` | integer (int32) | The TCP port number to which the health check prober sends packets. The default value is 80. Valid values are 1 through65535. |
| `portName` | string | Not supported. |
| `portSpecification` | string enum | Specifies how a port is selected for health checking. Can be one of the following values: USE_FIXED_PORT: Specifies a port number explicitly using theport field in the health check. Supported by backend services for passthrough load balancers and backend services for proxy load balancers. Also supported in legacy HTTP health checks for target pools. The health check supports all backends supported by the backend service provided the backend can be health checked. For example,GCE_VM_IP network endpoint groups, GCE_VM_IP_PORT network endpoint groups, and instance group backends. USE_NAMED_PORT: Not supported. USE_SERVING_PORT: Provides an indirect method of specifying the health check port by referring to the backend service. Only supported by backend services for proxy load balancers. Not supported by target pools. Not supported by backend services for pass-through load balancers. Supports all backends that can be health checked; for example,GCE_VM_IP_PORT network endpoint groups and instance group backends. For GCE_VM_IP_PORT network endpoint group backends, the health check uses the port number specified for each endpoint in the network endpoint group. For instance group backends, the health check uses the port number determined by looking up the backend service's named port in the instance group's list of named ports. Values: `USE_FIXED_PORT`, `USE_NAMED_PORT`, `USE_SERVING_PORT`. |
| `proxyHeader` | string enum | Specifies the type of proxy header to append before sending data to the backend, either NONE or PROXY_V1. The default is NONE. Values: `NONE`, `PROXY_V1`. |
| `requestPath` | string | The request path of the HTTP health check request. The default value is/. Must comply withRFC3986. |
| `response` | string | Creates a content-based HTTP health check. In addition to the required HTTP 200 (OK) status code, you can configure the health check to pass only when the backend sends this specific ASCII response string within the first 1024 bytes of the HTTP response body. For details, see: https://cloud.google.com/load-balancing/docs/health-check-concepts#criteria-protocol-http |
| `weightReportMode` | string enum | Weight report mode. used for weighted Load Balancing. Values: `DISABLE`, `DRY_RUN`, `ENABLE`. |

### `HTTPSHealthCheck` fields

| Field | Type | Description |
|---|---|---|
| `host` | string | The value of the host header in the HTTPS health check request. If left empty (default value), the host header is set to the destination IP address to which health check packets are sent. The destination IP address depends on the type of load balancer. For details, see: https://cloud.google.com/load-balancing/docs/health-check-concepts#hc-packet-dest |
| `port` | integer (int32) | The TCP port number to which the health check prober sends packets. The default value is 443. Valid values are 1 through65535. |
| `portName` | string | Not supported. |
| `portSpecification` | string enum | Specifies how a port is selected for health checking. Can be one of the following values: USE_FIXED_PORT: Specifies a port number explicitly using theport field in the health check. Supported by backend services for passthrough load balancers and backend services for proxy load balancers. Not supported by target pools. The health check supports all backends supported by the backend service provided the backend can be health checked. For example, GCE_VM_IP network endpoint groups, GCE_VM_IP_PORT network endpoint groups, and instance group backends. USE_NAMED_PORT: Not supported. USE_SERVING_PORT: Provides an indirect method of specifying the health check port by referring to the backend service. Only supported by backend services for proxy load balancers. Not supported by target pools. Not supported by backend services for passthrough load balancers. Supports all backends that can be health checked; for example,GCE_VM_IP_PORT network endpoint groups and instance group backends. For GCE_VM_IP_PORT network endpoint group backends, the health check uses the port number specified for each endpoint in the network endpoint group. For instance group backends, the health check uses the port number determined by looking up the backend service's named port in the instance group's list of named ports. Values: `USE_FIXED_PORT`, `USE_NAMED_PORT`, `USE_SERVING_PORT`. |
| `proxyHeader` | string enum | Specifies the type of proxy header to append before sending data to the backend, either NONE or PROXY_V1. The default is NONE. Values: `NONE`, `PROXY_V1`. |
| `requestPath` | string | The request path of the HTTPS health check request. The default value is/. Must comply withRFC3986. |
| `response` | string | Creates a content-based HTTPS health check. In addition to the required HTTP 200 (OK) status code, you can configure the health check to pass only when the backend sends this specific ASCII response string within the first 1024 bytes of the HTTP response body. For details, see: https://cloud.google.com/load-balancing/docs/health-check-concepts#criteria-protocol-http |

### `HTTPSHealthCheck` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `host` | string | The value of the host header in the HTTPS health check request. If left empty (default value), the host header is set to the destination IP address to which health check packets are sent. The destination IP address depends on the type of load balancer. For details, see: https://cloud.google.com/load-balancing/docs/health-check-concepts#hc-packet-dest |
| `port` | integer (int32) | The TCP port number to which the health check prober sends packets. The default value is 443. Valid values are 1 through65535. |
| `portName` | string | Not supported. |
| `portSpecification` | string enum | Specifies how a port is selected for health checking. Can be one of the following values: USE_FIXED_PORT: Specifies a port number explicitly using theport field in the health check. Supported by backend services for passthrough load balancers and backend services for proxy load balancers. Not supported by target pools. The health check supports all backends supported by the backend service provided the backend can be health checked. For example, GCE_VM_IP network endpoint groups, GCE_VM_IP_PORT network endpoint groups, and instance group backends. USE_NAMED_PORT: Not supported. USE_SERVING_PORT: Provides an indirect method of specifying the health check port by referring to the backend service. Only supported by backend services for proxy load balancers. Not supported by target pools. Not supported by backend services for passthrough load balancers. Supports all backends that can be health checked; for example,GCE_VM_IP_PORT network endpoint groups and instance group backends. For GCE_VM_IP_PORT network endpoint group backends, the health check uses the port number specified for each endpoint in the network endpoint group. For instance group backends, the health check uses the port number determined by looking up the backend service's named port in the instance group's list of named ports. Values: `USE_FIXED_PORT`, `USE_NAMED_PORT`, `USE_SERVING_PORT`. |
| `proxyHeader` | string enum | Specifies the type of proxy header to append before sending data to the backend, either NONE or PROXY_V1. The default is NONE. Values: `NONE`, `PROXY_V1`. |
| `requestPath` | string | The request path of the HTTPS health check request. The default value is/. Must comply withRFC3986. |
| `response` | string | Creates a content-based HTTPS health check. In addition to the required HTTP 200 (OK) status code, you can configure the health check to pass only when the backend sends this specific ASCII response string within the first 1024 bytes of the HTTP response body. For details, see: https://cloud.google.com/load-balancing/docs/health-check-concepts#criteria-protocol-http |
| `weightReportMode` | string enum | Weight report mode. used for weighted Load Balancing. Values: `DISABLE`, `DRY_RUN`, `ENABLE`. |

### `HaController` fields

| Field | Type | Description |
|---|---|---|
| `backendServices` | `array<string>` | Advanced configuration option. If specified, these Backend Services need to be pre-created. Currently, only one backend service can be specified, and it must be L4 Internal Load Balancer (ILB). |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp in RFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `failoverInitiation` | string enum | Indicates how failover should be initiated. Values: `AUTOMATIC`, `FAILOVER_INITIATION_UNSPECIFIED`, `MANUAL_ONLY`. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `instanceName` | string | Name of the instance that HaController is in charge of. If not specified the HaController's resource name will be used instead. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#haController for HaControllers. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `networkingAutoConfiguration` | HaControllerNetworkingAutoConfiguration | Basic networking configuration. Required backend services and forwarding rules will be automatically created with default parameters. |
| `params` | HaControllerParams | Input only. Additional parameters passed with the request, but not persisted as part of the resource. Both `params: null` and `params: {}` are treated identically as a no-op. |
| `region` | string | Output only. \[Output Only\] URL of the region where the resource resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `state` | string enum | Output only. The current state of the HA Controller. Values: `ACTIVE`, `CREATING`, `DELETING`, `FAILOVER_IN_PROGRESS`, `FAILOVER_UNAVAILABLE`, `MULTI_ZONE_FAILURE`, `PENDING_FAILOVER`, `STARTING`, `STATE_UNSPECIFIED`, `STOPPED`, `STOPPING`, `UPDATING`. |
| `status` | HaControllerStatus | Output only. \[Output Only\] Status information for the HaController resource. |
| `zoneConfigurations` | `map<string, HaControllerZoneConfiguration>` (definition for this version: [`HaControllerZoneConfiguration` (preview)](#hacontrollerzoneconfiguration)) | Map of zone configurations Key: name of the zone Value: ZoneConfiguration |

### `HaController` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `backendServices` | `array<string>` | Advanced configuration option. If specified, these Backend Services need to be pre-created. Currently, only one backend service can be specified, and it must be L4 Internal Load Balancer (ILB). |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp in RFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `failoverInitiation` | string enum | Indicates how failover should be initiated. Values: `AUTOMATIC`, `FAILOVER_INITIATION_UNSPECIFIED`, `MANUAL_ONLY`. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `instanceName` | string | Name of the instance that HaController is in charge of. If not specified the HaController's resource name will be used instead. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#haController for HaControllers. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `networkingAutoConfiguration` | HaControllerNetworkingAutoConfiguration | Basic networking configuration. Required backend services and forwarding rules will be automatically created with default parameters. |
| `region` | string | Output only. \[Output Only\] URL of the region where the resource resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `state` | string enum | Output only. The current state of the HA Controller. Values: `ACTIVE`, `CREATING`, `DELETING`, `FAILOVER_IN_PROGRESS`, `FAILOVER_UNAVAILABLE`, `MULTI_ZONE_FAILURE`, `PENDING_FAILOVER`, `STARTING`, `STATE_UNSPECIFIED`, `STOPPED`, `STOPPING`, `UPDATING`. |
| `status` | HaControllerStatus | Output only. \[Output Only\] Status information for the HaController resource. |
| `zoneConfigurations` | `map<string, HaControllerZoneConfiguration>` (definition for this version: [`HaControllerZoneConfiguration` (alpha)](#hacontrollerzoneconfiguration-alpha)) | Map of zone configurations Key: name of the zone Value: ZoneConfiguration |

### `HaControllerInstanceNetworkInterface` fields

| Field | Type | Description |
|---|---|---|
| `ipv6Address` | string | Optional. Optional IPv6 address to assign to the instance's network interface. If omitted, an ephemeral IP may be assigned depending on the instance's network interface stack type. |
| `networkIP` | string | Optional. Optional IPv4 address to assign to the instance's network interface. If omitted, an ephemeral IP may be assigned depending on the instance's network interface stack type. |

### `HaControllerNetworkingAutoConfiguration` fields

| Field | Type | Description |
|---|---|---|
| `internal` | HaControllerNetworkingAutoConfigurationInternal | Internal networking configuration |

### `HaControllerNetworkingAutoConfigurationInternal` fields

| Field | Type | Description |
|---|---|---|
| `ipAddress` | string | Optional. IP addresses will be automatically allocated according to StackType if not provided. |
| `ipv6Address` | string | — |
| `stackType` | string enum | Determine which IP addresses to automatically create. Field and option naming consistent with NetworkInterface configuration on Instances. Values: `IPV4_IPV6`, `IPV4_ONLY`, `IPV6_ONLY`. |

### `HaControllerParams` fields

| Field | Type | Description |
|---|---|---|
| `migrateDisksToRegional` | boolean | Specifies whether to automatically migrate all disks of an instance from zonal to regional before attempting to create the HaController. |

### `HaControllerStatus` fields

| Field | Type | Description |
|---|---|---|
| `failoverProgress` | HaControllerStatusFailoverProgress | Output only. \[Output Only\] Contains the details of the ongoing failover. This message is not displayed if failover is NOT in progress. |
| `lastFailoverInfo` | HaControllerStatusFailoverProgress | Output only. \[Output Only\] Contains the details of the last successful failover. |
| `ongoingFailover` | boolean | Output only. \[Output Only\] Indicates if the failover is currently in-progress. |
| `primaryInstance` | string | Output only. \[Output Only\] The URL to the instance that is intended to be primary at this moment. Primary instance will be changed at the very beginning of a failover operation. |
| `primaryZone` | string | Output only. \[Output Only\] The name of the zone that is intended to be primary at this moment. Primary zone will be changed at the very beginning of a failover operation. The zone may not be operational in the middle of a failover operation. |
| `readyForFailover` | boolean | Output only. \[Output Only\] Indicates if the resource is ready for initiating a failover to the secondary zone. |
| `zoneStatus` | `map<string, HaControllerStatusZoneStatus>` | Output only. \[Output Only\] Map of zone statuses. Key: name of the zone Value: ZoneStatus |

### `HaControllerStatusFailoverProgress` fields

| Field | Type | Description |
|---|---|---|
| `failoverCompleteTimestamp` | string (google-datetime) | Output only. \[Output Only\] Timestamp of the failover completion. Filled only if the failover is completed, in lastFailoverInfo. |
| `failoverDuration` | string (google-duration) | Output only. The duration of the last failover. |
| `failoverTrigger` | string enum | Output only. \[Output Only\] Indicates if failover has been triggered automatically or manually. Values: `AUTOMATIC`, `FAILOVER_TRIGGER_UNSPECIFIED`, `MANUAL`. |
| `failoverTriggerTimestamp` | string (google-datetime) | Output only. \[Output Only\] Timestamp of the last failover trigger. |
| `lastFailoverAttempt` | HaControllerStatusFailoverProgressLastFailoverAttempt | Output only. \[Output Only\] Contains details of the last failed failover. This field is filled only if the current failover is failing |

### `HaControllerStatusFailoverProgressLastFailoverAttempt` fields

| Field | Type | Description |
|---|---|---|
| `errors` | object | Output only. \[Output Only\] Encountered errors during the last attempt to process failover. |
| `errors.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `errors.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `errors.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `errors.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `errors.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `errors.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `errors.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `errors.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `errors.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |
| `timestamp` | string (google-datetime) | Output only. \[Output Only\] Show timestamp only if there is an error.RFC3339 text format. |

### `HaControllerStatusZoneStatus` fields

| Field | Type | Description |
|---|---|---|
| `isPrimary` | boolean | Output only. \[Output Only\] Indicates if the zone is primary at this moment. |
| `isZoneReady` | boolean | Output only. \[Output Only\] Indicates if the zone is ready for initiating a failover. |
| `lastError` | HaControllerStatusZoneStatusLastError | Output only. \[Output Only\] This field is filled only if the current operation is failing. |

### `HaControllerStatusZoneStatusLastError` fields

| Field | Type | Description |
|---|---|---|
| `errors` | object | Output only. \[Output Only\] Encountered errors. |
| `errors.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `errors.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `errors.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `errors.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `errors.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `errors.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `errors.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `errors.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `errors.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |
| `timestamp` | string (google-datetime) | Output only. \[Output Only\] Show timestamp only if there is an error.RFC3339 text format. |

### `HaControllerZoneConfiguration` fields

| Field | Type | Description |
|---|---|---|
| `instanceNetworkInterfaces` | `map<string, HaControllerInstanceNetworkInterface>` | Optional. The network interface configuration of a VM instance in this zone, keyed by the name of the network interface. A VM network interface uses the nicN naming format, where N is a value between 0 and 7. The default interface is nic0. Use this field to choose the internal IP addresses of the VM instance in this zone instead of letting Compute Engine assign them automatically. - Each key must be a name of a network interface that exists on the VM instance. Otherwise, the request fails. - Network interfaces that are omitted are assigned an ephemeral internal IP address. - Every zone must configure the same network interfaces and the same IP address families. - For the zone that currently holds the VM instance, this field is populated automatically, and any addresses you specify must match the instance's current addresses. - Only internal IP addresses are supported, and this field can only be set when the HA Controller is created. |
| `nodeAffinities` | `array<HaControllerZoneConfigurationNodeAffinity>` | A set of node affinity configurations. Refer toConfiguring node affinity for more information. Overrides reservationAffinity. |
| `reservationAffinity` | HaControllerZoneConfigurationReservationAffinity | Specifies the reservations that the instance can consume from. |

### `HaControllerZoneConfiguration` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `nodeAffinities` | `array<HaControllerZoneConfigurationNodeAffinity>` | A set of node affinity configurations. Refer toConfiguring node affinity for more information. Overrides reservationAffinity. |
| `reservationAffinity` | HaControllerZoneConfigurationReservationAffinity | Specifies the reservations that the instance can consume from. |

### `HaControllerZoneConfigurationNodeAffinity` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Corresponds to the label key of Node resource. |
| `operator` | string enum | Defines the operation of node selection. Valid operators areIN for affinity and NOT_IN for anti-affinity. Values: `IN`, `NOT_IN`, `OPERATOR_UNSPECIFIED`. |
| `values` | `array<string>` | Corresponds to the label values of Node resource. |

### `HaControllerZoneConfigurationReservationAffinity` fields

| Field | Type | Description |
|---|---|---|
| `consumeReservationType` | string enum | Specifies the type of reservation from which this instance can consume resources: ANY_RESERVATION (default),SPECIFIC_RESERVATION, or NO_RESERVATION. See Consuming reserved instances for examples. Values: `ANY_RESERVATION`, `ANY_RESERVATION_THEN_FAIL`, `NO_RESERVATION`, `SPECIFIC_RESERVATION`, `SPECIFIC_THEN_ANY_RESERVATION`, `SPECIFIC_THEN_NO_RESERVATION`, `UNSPECIFIED`. |
| `key` | string | Corresponds to the label key of a reservation resource. To target aSPECIFIC_RESERVATION by name, specifycompute.googleapis.com/reservation-name as the key and specify the name of your reservation as its value. |
| `values` | `array<string>` | Corresponds to the label values of a reservation resource. This can be either a name to a reservation in the same project or "projects/different-project/reservations/some-reservation-name" to target a shared reservation in the same zone but in a different project. |

### `HaControllersAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, HaControllersScopedList>` | A list of HaControllersScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#haControllersAggregatedList for lists of HaControllers. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `HaControllersFailoverRequest` fields

| Field | Type | Description |
|---|---|---|
| `failoverToZone` | string | Name of the destination zone for the failover. |

### `HaControllersList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | Unique identifier for the resource; defined by the server. |
| `items` | `array<HaController>` (definitions by version: [`HaController` (preview)](#hacontroller), [`HaController` (alpha)](#hacontroller-alpha)) | A list of HaControllers in the specified project and region. |
| `nextPageToken` | string | This token allows you to get the next page of results formaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output only\] Unreachable resources. |
| `warning` | object | Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `HaControllersScopedList` fields

| Field | Type | Description |
|---|---|---|
| `haControllers` | `array<HaController>` (definitions by version: [`HaController` (preview)](#hacontroller), [`HaController` (alpha)](#hacontroller-alpha)) | List of HaControllers contained in this scope. |
| `warning` | object | Informational warning which replaces the list of backend services when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `HealthAggregationPoliciesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `healthAggregationPolicies` | `array<HealthAggregationPolicy>` | A list of HealthAggregationPolicys contained in this scope. |
| `warning` | object | Informational warning which replaces the list of health aggregation policies when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `HealthAggregationPolicy` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a HealthAggregationPolicy. An up-to-date fingerprint must be provided in order to patch the HealthAggregationPolicy; Otherwise, the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the HealthAggregationPolicy. |
| `healthyPercentThreshold` | integer (uint32) | Can only be set if the policyType field isBACKEND_SERVICE_POLICY. Specifies the threshold (as a percentage) of healthy endpoints required in order to consider the aggregated health result HEALTHY. Defaults to 60. Must be in range \[0, 100\]. Not applicable if the policyType field isDNB_PUBLIC_IP_POLICY. Can be mutated. This field is optional, and will be set to the default if unspecified. Note that both this threshold and minHealthyThreshold must be satisfied in order for HEALTHY to be the aggregated result. "Endpoints" refers to network endpoints within a Network Endpoint Group or instances within an Instance Group. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#healthAggregationPolicy for health aggregation policies. |
| `minHealthyThreshold` | integer (uint32) | Can only be set if the policyType field isBACKEND_SERVICE_POLICY. Specifies the minimum number of healthy endpoints required in order to consider the aggregated health result HEALTHY. Defaults to 1. Must be positive. Not applicable if the policyType field isDNB_PUBLIC_IP_POLICY. Can be mutated. This field is optional, and will be set to the default if unspecified. Note that both this threshold and healthyPercentThreshold must be satisfied in order for HEALTHY to be the aggregated result. "Endpoints" refers to network endpoints within a Network Endpoint Group or instances within an Instance Group. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `policyType` | string enum | Specifies the type of the healthAggregationPolicy. The only allowed value for global resources is DNS_PUBLIC_IP_POLICY. The only allowed value for regional resources is BACKEND_SERVICE_POLICY. Must be specified when the healthAggregationPolicy is created, and cannot be mutated. Values: `BACKEND_SERVICE_POLICY`, `DNS_PUBLIC_IP_POLICY`. |
| `region` | string | Output only. \[Output Only\] URL of the region where the health aggregation policy resides. This field applies only to the regional resource. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL with id for the resource. |

### `HealthAggregationPolicyAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, HealthAggregationPoliciesScopedList>` | A list of HealthAggregationPoliciesScopedList resources. |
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

### `HealthAggregationPolicyList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<HealthAggregationPolicy>` | A list of HealthAggregationPolicy resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#healthAggregationPolicy for health aggregation policies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `HealthCheck` fields

| Field | Type | Description |
|---|---|---|
| `checkIntervalSec` | integer (int32) | How often (in seconds) to send a health check. The default value is 5 seconds. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp in3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `grpcHealthCheck` | GRPCHealthCheck | — |
| `grpcTlsHealthCheck` | GRPCTLSHealthCheck | — |
| `healthyThreshold` | integer (int32) | A so-far unhealthy instance will be marked healthy after this many consecutive successes. The default value is 2. |
| `http2HealthCheck` | HTTP2HealthCheck (definition for this version: [`HTTP2HealthCheck` (v1, preview, beta)](#http2healthcheck)) | — |
| `httpHealthCheck` | HTTPHealthCheck (definition for this version: [`HTTPHealthCheck` (v1, preview, beta)](#httphealthcheck)) | — |
| `httpsHealthCheck` | HTTPSHealthCheck (definition for this version: [`HTTPSHealthCheck` (v1, preview, beta)](#httpshealthcheck)) | — |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. Type of the resource. |
| `logConfig` | HealthCheckLogConfig | Configure logging on this health check. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. For example, a name that is 1-63 characters long, matches the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`, and otherwise complies with RFC1035. This regular expression describes a name where the first character is a lowercase letter, and all following characters are a dash, lowercase letter, or digit, except the last character, which isn't a dash. |
| `region` | string | Output only. \[Output Only\] Region where the health check resides. Not applicable to global health checks. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `sourceRegions` | `array<string>` | The list of cloud regions from which health checks are performed. If any regions are specified, then exactly 3 regions should be specified. The region names must be valid names of Google Cloud regions. This can only be set for global health check. If this list is non-empty, then there are restrictions on what other health check fields are supported and what other resources can use this health check: - SSL, HTTP2, GRPC, and GRPC_WITH_TLS protocols are not supported. - The TCP request field is not supported. - The proxyHeader field for HTTP, HTTPS, and TCP is not supported. - The checkIntervalSec field must be at least 30. - The health check cannot be used with BackendService nor with managed instance group auto-healing. |
| `sslHealthCheck` | SSLHealthCheck | — |
| `tcpHealthCheck` | TCPHealthCheck | — |
| `timeoutSec` | integer (int32) | How long (in seconds) to wait before claiming failure. The default value is 5 seconds. It is invalid for timeoutSec to have greater value than checkIntervalSec. |
| `type` | string enum | Specifies the type of the healthCheck, either TCP,SSL, HTTP, HTTPS,HTTP2, GRPC or GRPC_WITH_TLS. Exactly one of the protocol-specific health check fields must be specified, which must match type field. Values: `GRPC`, `GRPC_WITH_TLS`, `HTTP`, `HTTP2`, `HTTPS`, `INVALID`, `SSL`, `TCP`. |
| `unhealthyThreshold` | integer (int32) | A so-far healthy instance will be marked unhealthy after this many consecutive failures. The default value is 2. |

### `HealthCheck` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `checkIntervalSec` | integer (int32) | How often (in seconds) to send a health check. The default value is 5 seconds. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp in3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `grpcHealthCheck` | GRPCHealthCheck | — |
| `grpcTlsHealthCheck` | GRPCTLSHealthCheck | — |
| `healthyThreshold` | integer (int32) | A so-far unhealthy instance will be marked healthy after this many consecutive successes. The default value is 2. |
| `http2HealthCheck` | HTTP2HealthCheck (definition for this version: [`HTTP2HealthCheck` (alpha)](#http2healthcheck-alpha)) | — |
| `httpHealthCheck` | HTTPHealthCheck (definition for this version: [`HTTPHealthCheck` (alpha)](#httphealthcheck-alpha)) | — |
| `httpsHealthCheck` | HTTPSHealthCheck (definition for this version: [`HTTPSHealthCheck` (alpha)](#httpshealthcheck-alpha)) | — |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. Type of the resource. |
| `logConfig` | HealthCheckLogConfig | Configure logging on this health check. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. For example, a name that is 1-63 characters long, matches the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`, and otherwise complies with RFC1035. This regular expression describes a name where the first character is a lowercase letter, and all following characters are a dash, lowercase letter, or digit, except the last character, which isn't a dash. |
| `region` | string | Output only. \[Output Only\] Region where the health check resides. Not applicable to global health checks. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `sourceRegions` | `array<string>` | The list of cloud regions from which health checks are performed. If any regions are specified, then exactly 3 regions should be specified. The region names must be valid names of Google Cloud regions. This can only be set for global health check. If this list is non-empty, then there are restrictions on what other health check fields are supported and what other resources can use this health check: - SSL, HTTP2, GRPC, and GRPC_WITH_TLS protocols are not supported. - The TCP request field is not supported. - The proxyHeader field for HTTP, HTTPS, and TCP is not supported. - The checkIntervalSec field must be at least 30. - The health check cannot be used with BackendService nor with managed instance group auto-healing. |
| `sslHealthCheck` | SSLHealthCheck | — |
| `tcpHealthCheck` | TCPHealthCheck | — |
| `timeoutSec` | integer (int32) | How long (in seconds) to wait before claiming failure. The default value is 5 seconds. It is invalid for timeoutSec to have greater value than checkIntervalSec. |
| `type` | string enum | Specifies the type of the healthCheck, either TCP,SSL, HTTP, HTTPS,HTTP2, GRPC or GRPC_WITH_TLS. Exactly one of the protocol-specific health check fields must be specified, which must match type field. Values: `GRPC`, `GRPC_WITH_TLS`, `HTTP`, `HTTP2`, `HTTPS`, `INVALID`, `SSL`, `TCP`, `UDP`. |
| `udpHealthCheck` | UDPHealthCheck | — |
| `unhealthyThreshold` | integer (int32) | A so-far healthy instance will be marked unhealthy after this many consecutive failures. The default value is 2. |

### `HealthCheckList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<HealthCheck>` (definitions by version: [`HealthCheck` (v1, preview, beta)](#healthcheck), [`HealthCheck` (alpha)](#healthcheck-alpha)) | A list of HealthCheck resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `HealthCheckLogConfig` fields

| Field | Type | Description |
|---|---|---|
| `enable` | boolean | Indicates whether or not to export logs. This is false by default, which means no health check logging will be done. |

### `HealthCheckReference` fields

| Field | Type | Description |
|---|---|---|
| `healthCheck` | string | — |

### `HealthCheckService` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a HealthCheckService. An up-to-date fingerprint must be provided in order to patch/update the HealthCheckService; Otherwise, the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the HealthCheckService. |
| `healthChecks` | `array<string>` | A list of URLs to the HealthCheck resources. Must have at least one HealthCheck, and not more than 10 for regionalHealthCheckService, and not more than 1 for globalHealthCheckService.HealthCheck resources must haveportSpecification=USE_SERVING_PORT orportSpecification=USE_FIXED_PORT. For regional HealthCheckService, theHealthCheck must be regional and in the same region. For global HealthCheckService,HealthCheck must be global. Mix of regional and globalHealthChecks is not supported. Multiple regionalHealthChecks must belong to the same region. RegionalHealthChecks must belong to the same region as zones ofNetworkEndpointGroups. For globalHealthCheckService using globalINTERNET_IP_PORT NetworkEndpointGroups, the global HealthChecks must specify sourceRegions, and HealthChecks that specify sourceRegions can only be used with global INTERNET_IP_PORTNetworkEndpointGroups. |
| `healthStatusAggregationPolicy` | string enum | Optional. Policy for how the results from multiple health checks for the same endpoint are aggregated. Defaults to NO_AGGREGATION if unspecified. - NO_AGGREGATION. An EndpointHealth message is returned for each pair in the health check service. - AND. If any health check of an endpoint reportsUNHEALTHY, then UNHEALTHY is theHealthState of the endpoint. If all health checks reportHEALTHY, the HealthState of the endpoint isHEALTHY. . This is only allowed with regional HealthCheckService. Values: `AND`, `NO_AGGREGATION`. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#healthCheckServicefor health check services. |
| `name` | string | Name of the resource. The name must be 1-63 characters long, and comply with RFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `networkEndpointGroups` | `array<string>` | A list of URLs to the NetworkEndpointGroup resources. Must not have more than 100. For regionalHealthCheckService, NEGs must be in zones in the region of the HealthCheckService. For globalHealthCheckServices, the NetworkEndpointGroups must be global INTERNET_IP_PORT. |
| `notificationEndpoints` | `array<string>` | A list of URLs to the NotificationEndpoint resources. Must not have more than 10. A list of endpoints for receiving notifications of change in health status. For regionalHealthCheckService,NotificationEndpoint must be regional and in the same region. For global HealthCheckService,NotificationEndpoint must be global. |
| `region` | string | Output only. \[Output Only\] URL of the region where the health check service resides. This field is not applicable to global health check services. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |

### `HealthCheckService` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a HealthCheckService. An up-to-date fingerprint must be provided in order to patch/update the HealthCheckService; Otherwise, the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the HealthCheckService. |
| `healthChecks` | `array<string>` | A list of URLs to the HealthCheck resources. Must have at least one HealthCheck, and not more than 10 for regionalHealthCheckService, and not more than 1 for globalHealthCheckService.HealthCheck resources must haveportSpecification=USE_SERVING_PORT orportSpecification=USE_FIXED_PORT. For regional HealthCheckService, theHealthCheck must be regional and in the same region. For global HealthCheckService,HealthCheck must be global. Mix of regional and globalHealthChecks is not supported. Multiple regionalHealthChecks must belong to the same region. RegionalHealthChecks must belong to the same region as zones ofNetworkEndpointGroups. For globalHealthCheckService using globalINTERNET_IP_PORT NetworkEndpointGroups, the global HealthChecks must specify sourceRegions, and HealthChecks that specify sourceRegions can only be used with global INTERNET_IP_PORTNetworkEndpointGroups. |
| `healthStatusAggregationPolicy` | string enum | Optional. Policy for how the results from multiple health checks for the same endpoint are aggregated. Defaults to NO_AGGREGATION if unspecified. - NO_AGGREGATION. An EndpointHealth message is returned for each pair in the health check service. - AND. If any health check of an endpoint reportsUNHEALTHY, then UNHEALTHY is theHealthState of the endpoint. If all health checks reportHEALTHY, the HealthState of the endpoint isHEALTHY. . This is only allowed with regional HealthCheckService. Values: `AND`, `NO_AGGREGATION`. |
| `healthStatusAggregationStrategy` | string enum | This field is deprecated. Use health_status_aggregation_policy instead. Policy for how the results from multiple health checks for the same endpoint are aggregated. - NO_AGGREGATION. An EndpointHealth message is returned for each backend in the health check service. - AND. If any backend's health check reportsUNHEALTHY, then UNHEALTHY is theHealthState of the entire health check service. If all backend's are healthy, the HealthState of the health check service is HEALTHY. . REST JSON field name of the replacement (a separate field with its own type; see its row): `healthStatusAggregationPolicy` (`health_status_aggregation_policy` in the description). Values: `AND`, `NO_AGGREGATION`. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#healthCheckServicefor health check services. |
| `name` | string | Name of the resource. The name must be 1-63 characters long, and comply with RFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `networkEndpointGroups` | `array<string>` | A list of URLs to the NetworkEndpointGroup resources. Must not have more than 100. For regionalHealthCheckService, NEGs must be in zones in the region of the HealthCheckService. For globalHealthCheckServices, the NetworkEndpointGroups must be global INTERNET_IP_PORT. |
| `notificationEndpoints` | `array<string>` | A list of URLs to the NotificationEndpoint resources. Must not have more than 10. A list of endpoints for receiving notifications of change in health status. For regionalHealthCheckService,NotificationEndpoint must be regional and in the same region. For global HealthCheckService,NotificationEndpoint must be global. |
| `region` | string | Output only. \[Output Only\] URL of the region where the health check service resides. This field is not applicable to global health check services. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL with id for the resource. |

### `HealthCheckService` (beta) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a HealthCheckService. An up-to-date fingerprint must be provided in order to patch/update the HealthCheckService; Otherwise, the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the HealthCheckService. |
| `healthChecks` | `array<string>` | A list of URLs to the HealthCheck resources. Must have at least one HealthCheck, and not more than 10 for regionalHealthCheckService, and not more than 1 for globalHealthCheckService.HealthCheck resources must haveportSpecification=USE_SERVING_PORT orportSpecification=USE_FIXED_PORT. For regional HealthCheckService, theHealthCheck must be regional and in the same region. For global HealthCheckService,HealthCheck must be global. Mix of regional and globalHealthChecks is not supported. Multiple regionalHealthChecks must belong to the same region. RegionalHealthChecks must belong to the same region as zones ofNetworkEndpointGroups. For globalHealthCheckService using globalINTERNET_IP_PORT NetworkEndpointGroups, the global HealthChecks must specify sourceRegions, and HealthChecks that specify sourceRegions can only be used with global INTERNET_IP_PORTNetworkEndpointGroups. |
| `healthStatusAggregationPolicy` | string enum | Optional. Policy for how the results from multiple health checks for the same endpoint are aggregated. Defaults to NO_AGGREGATION if unspecified. - NO_AGGREGATION. An EndpointHealth message is returned for each pair in the health check service. - AND. If any health check of an endpoint reportsUNHEALTHY, then UNHEALTHY is theHealthState of the endpoint. If all health checks reportHEALTHY, the HealthState of the endpoint isHEALTHY. . This is only allowed with regional HealthCheckService. Values: `AND`, `NO_AGGREGATION`. |
| `healthStatusAggregationStrategy` | string enum | This field is deprecated. Use health_status_aggregation_policy instead. Policy for how the results from multiple health checks for the same endpoint are aggregated. - NO_AGGREGATION. An EndpointHealth message is returned for each backend in the health check service. - AND. If any backend's health check reportsUNHEALTHY, then UNHEALTHY is theHealthState of the entire health check service. If all backend's are healthy, the HealthState of the health check service is HEALTHY. . REST JSON field name of the replacement (a separate field with its own type; see its row): `healthStatusAggregationPolicy` (`health_status_aggregation_policy` in the description). Values: `AND`, `NO_AGGREGATION`. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#healthCheckServicefor health check services. |
| `name` | string | Name of the resource. The name must be 1-63 characters long, and comply with RFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `networkEndpointGroups` | `array<string>` | A list of URLs to the NetworkEndpointGroup resources. Must not have more than 100. For regionalHealthCheckService, NEGs must be in zones in the region of the HealthCheckService. For globalHealthCheckServices, the NetworkEndpointGroups must be global INTERNET_IP_PORT. |
| `notificationEndpoints` | `array<string>` | A list of URLs to the NotificationEndpoint resources. Must not have more than 10. A list of endpoints for receiving notifications of change in health status. For regionalHealthCheckService,NotificationEndpoint must be regional and in the same region. For global HealthCheckService,NotificationEndpoint must be global. |
| `region` | string | Output only. \[Output Only\] URL of the region where the health check service resides. This field is not applicable to global health check services. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |

### `HealthCheckServiceAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, HealthCheckServicesScopedList>` | A list of HealthCheckServicesScopedList resources. |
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

### `HealthCheckServiceReference` fields

| Field | Type | Description |
|---|---|---|
| `healthCheckService` | string | — |

### `HealthCheckServicesList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Output only. \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<HealthCheckService>` (definitions by version: [`HealthCheckService` (v1, preview)](#healthcheckservice), [`HealthCheckService` (beta)](#healthcheckservice-beta), [`HealthCheckService` (alpha)](#healthcheckservice-alpha)) | Output only. A list of HealthCheckService resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#healthCheckServicesList for lists of HealthCheckServices. |
| `nextPageToken` | string | Output only. \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `HealthCheckServicesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `resources` | `array<HealthCheckService>` (definitions by version: [`HealthCheckService` (v1, preview)](#healthcheckservice), [`HealthCheckService` (beta)](#healthcheckservice-beta), [`HealthCheckService` (alpha)](#healthcheckservice-alpha)) | A list of HealthCheckServices contained in this scope. |
| `warning` | object | Informational warning which replaces the list of backend services when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `HealthChecksAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, HealthChecksScopedList>` | A list of HealthChecksScopedList resources. |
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

## Notes

- Generated from the Discovery document(s) v1, preview, beta, alpha of `compute` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/compute.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.v1.json, preview (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.preview.json, beta (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.beta.json, alpha (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Fields of an inline object (a field whose Discovery definition has its own `properties`) are listed as `parent.child` rows below the parent row; `[]` marks the elements of an array, for example `access[].role`.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `GlobalVmExtensionPolicyRolloutOperationRolloutInput.name`, `GlobalVmExtensionPolicyRolloutOperationRolloutStatusRolloutMetadata.rollout`, `GlobalVmExtensionPolicyRolloutOperationRolloutStatusRolloutMetadata.rolloutPlan`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GrpcServiceConfig` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `HealthCheckService.healthStatusAggregationStrategy` (alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use health_status_aggregation_policy instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `healthStatusAggregationPolicy` (`health_status_aggregation_policy` in the description).
- Deprecated: `HealthCheckService.healthStatusAggregationStrategy` (beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use health_status_aggregation_policy instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `healthStatusAggregationPolicy` (`health_status_aggregation_policy` in the description).
- Source: https://compute.googleapis.com/$discovery/rest?version=v1, https://compute.googleapis.com/$discovery/rest?version=preview, https://compute.googleapis.com/$discovery/rest?version=beta, https://compute.googleapis.com/$discovery/rest?version=alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
