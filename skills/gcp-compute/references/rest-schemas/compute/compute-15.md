---
source:
  - https://compute.googleapis.com/$discovery/rest?version=v1
  - https://compute.googleapis.com/$discovery/rest?version=preview
  - https://compute.googleapis.com/$discovery/rest?version=beta
  - https://compute.googleapis.com/$discovery/rest?version=alpha
---

# Compute Engine API message schemas (compute) (part 15/15)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/compute/`.

### `VpnTunnel` (preview)

- Represents a Cloud VPN Tunnel resource. For more information about VPN, read the the Cloud VPN Overview.
- Version: preview

### `VpnTunnelAdditionalKeyExchanges`

- User specified list of PQC key exchanges.
- Version: preview (same fields in alpha)

### `VpnTunnelAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `VpnTunnelCipherSuite`

- Version: v1 (same fields in preview, beta, alpha)

### `VpnTunnelList`

- Contains a list of VpnTunnel resources.
- Version: v1 (same fields in preview, beta, alpha)

### `VpnTunnelParams`

- Version: v1 (same fields in preview, beta, alpha)

### `VpnTunnelPhase1Algorithms`

- Version: v1 (same fields in preview, beta, alpha)

### `VpnTunnelPhase2Algorithms`

- Version: v1 (same fields in preview, beta, alpha)

### `VpnTunnelPqc`

- Version: preview (same fields in alpha)

### `VpnTunnelsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `WafExpressionSet`

- Version: v1 (same fields in preview, beta, alpha)

### `WafExpressionSetExpression`

- Version: v1 (same fields in preview, beta, alpha)

### `WaitForReplicationCatchUpRequest`

- Version: alpha

### `WeightedBackendService`

- In contrast to a single BackendService in HttpRouteAction to which all matching traffic is directed to,WeightedBackendService allows traffic to be split across multiple backend services. The volume of traffic for each backend service is proportional to the weight specified in each WeightedBackendService
- Version: v1 (same fields in preview, beta, alpha)

### `Wire`

- A pseudowire that connects two Interconnect connections.
- Version: v1 (same fields in preview, beta, alpha)

### `WireEndpoint`

- Wire endpoints are specific Interconnect connections.
- Version: v1 (same fields in preview, beta, alpha)

### `WireGroup`

- A resource that represents a group of redundant wires.
- Version: v1 (same fields in preview)

### `WireGroup` (alpha)

- A resource that represents a group of redundant wires.
- Version: alpha

### `WireGroup` (beta)

- A resource that represents a group of redundant wires.
- Version: beta

### `WireGroupEndpoint`

- A logical endpoint for the wire group. An endpoint represents a metro that contains redundant Interconnect connections. A wire group is created between two endpoints.
- Version: v1 (same fields in preview, beta, alpha)

### `WireGroupEndpointInterconnect`

- The redundant Interconnect connections for this endpoint.
- Version: v1 (same fields in preview, beta, alpha)

### `WireGroupList`

- Response for the list request.
- Version: v1 (same fields in preview, beta, alpha)

### `WireGroupProperties`

- The properties of a wire group. These properties determine how a group of redundant wires are created and managed.
- Version: beta (same fields in alpha)

### `WireGroupServiceLevel`

- Service level details determined for the wire group configuration.
- Version: alpha

### `WireGroupTopology`

- Topology details for the wire group.
- Version: v1 (same fields in preview, beta, alpha)

### `WireGroupTopologyEndpoint`

- Topology details for a single wire group endpoint.
- Version: v1 (same fields in preview, beta, alpha)

### `WireGroupWireInputs`

- Optional settings for individual wires. Allows wire-level control that can be useful for migration purposes. If you use this field, you opt-out of the SLA for the wire group.
- Version: alpha

### `WireProperties`

- The properties of a wire.
- Version: v1 (same fields in preview)

### `WireProperties` (alpha)

- The properties of a wire.
- Version: alpha

### `WireProperties` (beta)

- The properties of a wire.
- Version: beta

### `WorkloadIdentityConfig`

- Version: v1 (same fields in preview, beta, alpha)

### `XpnHostList`

- Version: v1 (same fields in preview, beta, alpha)

### `XpnResourceId`

- Service resource (a.k.a service project) ID.
- Version: v1 (same fields in preview, beta, alpha)

### `Zone`

- Represents a Zone resource. A zone is a deployment area. These deployment areas are subsets of a region. For example the zone us-east1-b is located in theus-east1 region. For more information, readRegions and Zones.
- Version: v1 (same fields in preview, beta, alpha)

### `ZoneList`

- Contains a list of zone resources.
- Version: v1 (same fields in preview, beta, alpha)

### `ZoneResourceStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `ZoneSetLabelsRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `ZoneSetNestedPolicyRequest`

- Version: v1 (same fields in preview, beta)

### `ZoneSetPolicyRequest`

- Version: v1 (same fields in preview, beta, alpha)

### Shape of `VpnTunnel` (preview)

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "cipherSuite": "VpnTunnelCipherSuite",
  "creationTimestamp": "string",
  "description": "string",
  "detailedStatus": "string",
  "id": "string (uint64)",
  "ikeVersion": "integer (int32)",
  "kind": "string",
  "labelFingerprint": "string (byte)",
  "labels": "map<string, string>",
  "localTrafficSelector": "array<string>",
  "name": "string",
  "params": "VpnTunnelParams",
  "peerExternalGateway": "string",
  "peerExternalGatewayInterface": "integer (int32)",
  "peerGcpGateway": "string",
  "peerIp": "string",
  "pqcPhase1": "VpnTunnelPqc",
  "pqcPhase2": "VpnTunnelPqc",
  "region": "string",
  "remoteTrafficSelector": "array<string>",
  "router": "string",
  "selfLink": "string",
  "sharedSecret": "string",
  "sharedSecretHash": "string",
  "status": "string enum",
  "targetVpnGateway": "string",
  "vpnGateway": "string",
  "vpnGatewayInterface": "integer (int32)"
}
```

### Example `VpnTunnel` value (preview)

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "cipherSuite": {},
  "creationTimestamp": "",
  "description": "",
  "detailedStatus": "",
  "id": "0",
  "ikeVersion": 0,
  "kind": "",
  "labelFingerprint": "",
  "labels": {},
  "localTrafficSelector": [],
  "name": "",
  "params": {},
  "peerExternalGateway": "",
  "peerExternalGatewayInterface": 0,
  "peerGcpGateway": "",
  "peerIp": "",
  "pqcPhase1": {},
  "pqcPhase2": {},
  "region": "",
  "remoteTrafficSelector": [],
  "router": "",
  "selfLink": "",
  "sharedSecret": "",
  "sharedSecretHash": "",
  "status": "ALLOCATING_RESOURCES",
  "targetVpnGateway": "",
  "vpnGateway": "",
  "vpnGatewayInterface": 0
}
```

## Options / Props

### `VpnTunnel` (preview) fields

| Field | Type | Description |
|---|---|---|
| `cipherSuite` | VpnTunnelCipherSuite | User specified list of ciphers to use for the phase 1 and phase 2 of the IKE protocol. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `detailedStatus` | string | \[Output Only\] Detailed status message for the VPN tunnel. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `ikeVersion` | integer (int32) | IKE protocol version to use when establishing the VPN tunnel with the peer VPN gateway. Acceptable IKE versions are 1 or 2. The default version is 2. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#vpnTunnel for VPN tunnels. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this VpnTunnel, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a VpnTunnel. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `localTrafficSelector` | `array<string>` | Local traffic selector to use when establishing the VPN tunnel with the peer VPN gateway. The value should be a CIDR formatted string, for example: 192.168.0.0/16. The ranges must be disjoint. Only IPv4 is supported for Classic VPN tunnels. This field is output only for HA VPN tunnels. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | VpnTunnelParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `peerExternalGateway` | string | URL of the peer side external VPN gateway to which this VPN tunnel is connected. Provided by the client when the VPN tunnel is created. This field is exclusive with the field peerGcpGateway. |
| `peerExternalGatewayInterface` | integer (int32) | The interface ID of the external VPN gateway to which this VPN tunnel is connected. Provided by the client when the VPN tunnel is created. Possible values are: `0`, `1`, `2`, `3`. The number of IDs in use depends on the external VPN gateway redundancy type. |
| `peerGcpGateway` | string | URL of the peer side HA VPN gateway to which this VPN tunnel is connected. Provided by the client when the VPN tunnel is created. This field can be used when creating highly available VPN from VPC network to VPC network, the field is exclusive with the field peerExternalGateway. If provided, the VPN tunnel will automatically use the same vpnGatewayInterface ID in the peer Google Cloud VPN gateway. |
| `peerIp` | string | IP address of the peer VPN gateway. Only IPv4 is supported. This field can be set only for Classic VPN tunnels. |
| `pqcPhase1` | VpnTunnelPqc | User specified list of PQC key exchange mechanisms (KEMs) to use for the phase 1 of the IKE protocol. |
| `pqcPhase2` | VpnTunnelPqc | User specified list of PQC key exchange mechanisms (KEMs) to use for the phase 2 of the IKE protocol. |
| `region` | string | \[Output Only\] URL of the region where the VPN tunnel resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `remoteTrafficSelector` | `array<string>` | Remote traffic selectors to use when establishing the VPN tunnel with the peer VPN gateway. The value should be a CIDR formatted string, for example: 192.168.0.0/16. The ranges should be disjoint. Only IPv4 is supported for Classic VPN tunnels. This field is output only for HA VPN tunnels. |
| `router` | string | URL of the router resource to be used for dynamic routing. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `sharedSecret` | string | Shared secret used to set the secure session between the Cloud VPN gateway and the peer VPN gateway. |
| `sharedSecretHash` | string | Hash of the shared secret. |
| `status` | string enum | \[Output Only\] The status of the VPN tunnel, which can be one of the following: - PROVISIONING: Resource is being allocated for the VPN tunnel. - WAITING_FOR_FULL_CONFIG: Waiting to receive all VPN-related configs from the user. Network, TargetVpnGateway, VpnTunnel, ForwardingRule, and Route resources are needed to setup the VPN tunnel. - FIRST_HANDSHAKE: Successful first handshake with the peer VPN. - ESTABLISHED: Secure session is successfully established with the peer VPN. - NETWORK_ERROR: Deprecated, replaced by NO_INCOMING_PACKETS - AUTHORIZATION_ERROR: Auth error (for example, bad shared secret). - NEGOTIATION_FAILURE: Handshake failed. - DEPROVISIONING: Resources are being deallocated for the VPN tunnel. - FAILED: Tunnel creation has failed and the tunnel is not ready to be used. - NO_INCOMING_PACKETS: No incoming packets from peer. - REJECTED: Tunnel configuration was rejected, can be result of being denied access. - ALLOCATING_RESOURCES: Cloud VPN is in the process of allocating all required resources. - STOPPED: Tunnel is stopped due to its Forwarding Rules being deleted for Classic VPN tunnels or the project is in frozen state. - PEER_IDENTITY_MISMATCH: Peer identity does not match peer IP, probably behind NAT. - TS_NARROWING_NOT_ALLOWED: Traffic selector narrowing not allowed for an HA-VPN tunnel. Values: `ALLOCATING_RESOURCES`, `AUTHORIZATION_ERROR`, `DEPROVISIONING`, `ESTABLISHED`, `FAILED`, `FIRST_HANDSHAKE`, `NEGOTIATION_FAILURE`, `NETWORK_ERROR` (deprecated, see Notes), `NO_INCOMING_PACKETS`, `PROVISIONING`, `REJECTED`, `STOPPED`, `WAITING_FOR_FULL_CONFIG`. |
| `targetVpnGateway` | string | URL of the Target VPN gateway with which this VPN tunnel is associated. Provided by the client when the VPN tunnel is created. This field can be set only for Classic VPN tunnels. |
| `vpnGateway` | string | URL of the VPN gateway with which this VPN tunnel is associated. Provided by the client when the VPN tunnel is created. This must be used (instead of target_vpn_gateway) if a High Availability VPN gateway resource is created. |
| `vpnGatewayInterface` | integer (int32) | The interface ID of the VPN gateway with which this VPN tunnel is associated. Possible values are: `0`, `1`. |

### `VpnTunnelAdditionalKeyExchanges` fields

| Field | Type | Description |
|---|---|---|
| `ke1s` | `array<string enum>` | — Values: `KEY_ENCAPSULATION_MECHANISM_UNSPECIFIED`, `KE_NONE`, `ML_KEM_1024`, `ML_KEM_768`. |
| `ke2s` | `array<string enum>` | — Values: `KEY_ENCAPSULATION_MECHANISM_UNSPECIFIED`, `KE_NONE`, `ML_KEM_1024`, `ML_KEM_768`. |
| `ke3s` | `array<string enum>` | — Values: `KEY_ENCAPSULATION_MECHANISM_UNSPECIFIED`, `KE_NONE`, `ML_KEM_1024`, `ML_KEM_768`. |
| `ke4s` | `array<string enum>` | — Values: `KEY_ENCAPSULATION_MECHANISM_UNSPECIFIED`, `KE_NONE`, `ML_KEM_1024`, `ML_KEM_768`. |
| `ke5s` | `array<string enum>` | — Values: `KEY_ENCAPSULATION_MECHANISM_UNSPECIFIED`, `KE_NONE`, `ML_KEM_1024`, `ML_KEM_768`. |
| `ke6s` | `array<string enum>` | — Values: `KEY_ENCAPSULATION_MECHANISM_UNSPECIFIED`, `KE_NONE`, `ML_KEM_1024`, `ML_KEM_768`. |
| `ke7s` | `array<string enum>` | — Values: `KEY_ENCAPSULATION_MECHANISM_UNSPECIFIED`, `KE_NONE`, `ML_KEM_1024`, `ML_KEM_768`. |

### `VpnTunnelAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, VpnTunnelsScopedList>` | A list of VpnTunnelsScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#vpnTunnel for VPN tunnels. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `VpnTunnelCipherSuite` fields

| Field | Type | Description |
|---|---|---|
| `phase1` | VpnTunnelPhase1Algorithms | Cipher algorithms for IKE phase 1. |
| `phase2` | VpnTunnelPhase2Algorithms | Cipher algorithms for IKE phase 2. |

### `VpnTunnelList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<VpnTunnel>` (definitions by version: [`VpnTunnel` (v1)](./compute-14.md#vpntunnel), [`VpnTunnel` (preview)](#vpntunnel-preview), [`VpnTunnel` (beta)](./compute-14.md#vpntunnel-beta), [`VpnTunnel` (alpha)](./compute-14.md#vpntunnel-alpha)) | A list of VpnTunnel resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#vpnTunnel for VPN tunnels. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `VpnTunnelParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Tag keys/values directly bound to this resource. Tag keys and values have the same definition as resource manager tags. The field is allowed for INSERT only. The keys/values to set on the resource should be specified in either ID { : } or Namespaced format { : }. For example the following are valid inputs: \* {"tagKeys/333" : "tagValues/444", "tagKeys/123" : "tagValues/456"} \* {"123/environment" : "production", "345/abc" : "xyz"} Note: \* Invalid combinations of ID & namespaced format is not supported. For instance: {"123/environment" : "tagValues/444"} is invalid. \* Inconsistent format is not supported. For instance: {"tagKeys/333" : "tagValues/444", "123/env" : "prod"} is invalid. |

### `VpnTunnelPhase1Algorithms` fields

| Field | Type | Description |
|---|---|---|
| `dh` | `array<string>` | Diffie-Hellman groups for IKE phase 1. |
| `encryption` | `array<string>` | Encryption algorithms for IKE phase 1. |
| `integrity` | `array<string>` | Integrity algorithms for IKE phase 1. |
| `prf` | `array<string>` | Pseudo-random functions (PRF) for IKE phase 1. |

### `VpnTunnelPhase2Algorithms` fields

| Field | Type | Description |
|---|---|---|
| `encryption` | `array<string>` | Encryption algorithms for IKE phase 2. |
| `integrity` | `array<string>` | Integrity algorithms for IKE phase 2. |
| `pfs` | `array<string>` | Perfect Forward Secrecy (PFS) groups for IKE phase 2. |

### `VpnTunnelPqc` fields

| Field | Type | Description |
|---|---|---|
| `keys` | VpnTunnelAdditionalKeyExchanges | — |
| `mode` | string enum | — Values: `DISABLED`, `ENABLED`, `PQC_MODE_UNSPECIFIED`. |

### `VpnTunnelsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `vpnTunnels` | `array<VpnTunnel>` (definitions by version: [`VpnTunnel` (v1)](./compute-14.md#vpntunnel), [`VpnTunnel` (preview)](#vpntunnel-preview), [`VpnTunnel` (beta)](./compute-14.md#vpntunnel-beta), [`VpnTunnel` (alpha)](./compute-14.md#vpntunnel-alpha)) | A list of VPN tunnels contained in this scope. |
| `warning` | object | Informational warning which replaces the list of addresses when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `WafExpressionSet` fields

| Field | Type | Description |
|---|---|---|
| `aliases` | `array<string>` | A list of alternate IDs. The format should be: - E.g. XSS-stable Generic suffix like "stable" is particularly useful if a policy likes to avail newer set of expressions without having to change the policy. A given alias name can't be used for more than one entity set. |
| `expressions` | `array<WafExpressionSetExpression>` | List of available expressions. |
| `id` | string | Google specified expression set ID. The format should be: - E.g. XSS-20170329 required |

### `WafExpressionSetExpression` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Expression ID should uniquely identify the origin of the expression. E.g. owasp-crs-v020901-id973337 identifies Owasp core rule set version 2.9.1 rule id 973337. The ID could be used to determine the individual attack definition that has been detected. It could also be used to exclude it from the policy in case of false positive. required |
| `sensitivity` | integer (int32) | The sensitivity value associated with the WAF rule ID. This corresponds to the ModSecurity paranoia level, ranging from 1 to 4. 0 is reserved for opt-in only rules. |

### `WaitForReplicationCatchUpRequest` fields

| Field | Type | Description |
|---|---|---|
| `maxWaitDuration` | string (google-duration) | — |

### `WeightedBackendService` fields

| Field | Type | Description |
|---|---|---|
| `backendService` | string | The full or partial URL to the default BackendService resource. Before forwarding the request to backendService, the load balancer applies any relevant headerActions specified as part of thisbackendServiceWeight. |
| `headerAction` | HttpHeaderAction | Specifies changes to request and response headers that need to take effect for the selected backendService. headerAction specified here take effect beforeheaderAction in the enclosing HttpRouteRule,PathMatcher and UrlMap. headerAction is not supported for load balancers that have their loadBalancingScheme set to EXTERNAL. Not supported when the URL map is bound to a target gRPC proxy that has validateForProxyless field set to true. |
| `weight` | integer (uint32) | Specifies the fraction of traffic sent to a backend service, computed asweight / (sum of all weightedBackendService weights in routeAction). The selection of a backend service is determined only for new traffic. Once a user's request has been directed to a backend service, subsequent requests are sent to the same backend service as determined by the backend service's session affinity policy. Don't configure session affinity if you're using weighted traffic splitting. If you do, the weighted traffic splitting configuration takes precedence. The value must be from 0 to 1000. |

### `Wire` fields

| Field | Type | Description |
|---|---|---|
| `adminEnabled` | boolean | Output only. \[Output Only\] Indicates whether the wire is enabled. When false, the wire is disabled. When true and when the wire group of the wire is also enabled, the wire is enabled. Defaults to true. |
| `endpoints` | `array<WireEndpoint>` | Output only. Wire endpoints are specific Interconnect connections. |
| `label` | string | Output only. \[Output Only\] A label that identifies the wire. The format of this label combines the existing labels of the wire group endpoints and Interconnect connections used by this wire in alphabetical order as follows: `ENDPOINT_A+CONNECTION_A1,ENDPOINT_B+CONNECTION_B1`, where: - ENDPOINT_A and ENDPOINT_B: are the labels that you entered as map keys when you specified the wire group endpoint objects. - CONNECTION_A1 and CONNECTION_B1: are the labels that you entered as map keys when you specified the wire group Interconnect objects. |
| `wireProperties` | WireProperties (definitions by version: [`WireProperties` (v1, preview)](#wireproperties), [`WireProperties` (beta)](#wireproperties-beta), [`WireProperties` (alpha)](#wireproperties-alpha)) | Output only. \[Output Only\] Properties of the wire. |

### `WireEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `interconnect` | string | Output only. |
| `vlanTag` | integer (int32) | Output only. |

### `WireGroup` fields

| Field | Type | Description |
|---|---|---|
| `adminEnabled` | boolean | Indicates whether the wires in the wire group are enabled. When false, the wires in the wire group are disabled. When true and when there is simultaneously no wire-specific override of `adminEnabled` to false, a given wire is enabled. Defaults to true. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of the wire group. |
| `endpoints` | `map<string, WireGroupEndpoint>` | A map that contains the logical endpoints of the wire group. Specify key-value pairs for the map as follows: - Key: an RFC1035 user-specified label. - Value: an Endpoint object. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#wireGroups for wire groups. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `reconciling` | boolean | Output only. \[Output Only\] Indicates whether there are wire changes yet to be processed. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `topology` | WireGroupTopology | Output only. Topology details for the wire group configuration. |
| `wireProperties` | WireProperties (definition for this version: [`WireProperties` (v1, preview)](#wireproperties)) | Properties for all wires in the wire group. |
| `wires` | `array<Wire>` | Output only. The single/redundant wire(s) managed by the wire group. |

### `WireGroup` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `adminEnabled` | boolean | Indicates whether the wires in the wire group are enabled. When false, the wires in the wire group are disabled. When true and when there is simultaneously no wire-specific override of `adminEnabled` to false, a given wire is enabled. Defaults to true. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of the wire group. |
| `endpoints` | `map<string, WireGroupEndpoint>` | A map that contains the logical endpoints of the wire group. Specify key-value pairs for the map as follows: - Key: an RFC1035 user-specified label. - Value: an Endpoint object. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#wireGroups for wire groups. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `reconciling` | boolean | Output only. \[Output Only\] Indicates whether there are wire changes yet to be processed. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. |
| `serviceLevel` | WireGroupServiceLevel | Output only. Service level details determined for the wire group configuration. |
| `topology` | WireGroupTopology | Output only. Topology details for the wire group configuration. |
| `wireGroupProperties` | WireGroupProperties | Properties of the wire group. |
| `wireInputs` | `map<string, WireGroupWireInputs>` | A map that contains optional settings for individual wires. Specify key-value pairs for the map as follows: - Key: the label of an existing wire. To view a wire label and its format, see the wires\[\].label field. - Value: a WireInputs object. |
| `wireProperties` | WireProperties (definition for this version: [`WireProperties` (alpha)](#wireproperties-alpha)) | Properties for all wires in the wire group. |
| `wires` | `array<Wire>` | Output only. The single/redundant wire(s) managed by the wire group. |

### `WireGroup` (beta) fields

| Field | Type | Description |
|---|---|---|
| `adminEnabled` | boolean | Indicates whether the wires in the wire group are enabled. When false, the wires in the wire group are disabled. When true and when there is simultaneously no wire-specific override of `adminEnabled` to false, a given wire is enabled. Defaults to true. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of the wire group. |
| `endpoints` | `map<string, WireGroupEndpoint>` | A map that contains the logical endpoints of the wire group. Specify key-value pairs for the map as follows: - Key: an RFC1035 user-specified label. - Value: an Endpoint object. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#wireGroups for wire groups. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `reconciling` | boolean | Output only. \[Output Only\] Indicates whether there are wire changes yet to be processed. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `topology` | WireGroupTopology | Output only. Topology details for the wire group configuration. |
| `wireGroupProperties` | WireGroupProperties | Properties of the wire group. |
| `wireProperties` | WireProperties (definition for this version: [`WireProperties` (beta)](#wireproperties-beta)) | Properties for all wires in the wire group. |
| `wires` | `array<Wire>` | Output only. The single/redundant wire(s) managed by the wire group. |

### `WireGroupEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `interconnects` | `map<string, WireGroupEndpointInterconnect>` | A map that contains the redundant Interconnect connections. Specify key-value pairs for the map as follows: - Key: an RFC1035 user-specified label. - Value: an Interconnect object. |

### `WireGroupEndpointInterconnect` fields

| Field | Type | Description |
|---|---|---|
| `interconnect` | string | Required. An Interconnect connection. You can specify the connection as a partial or full URL. If the connection is in a different project from the cross-site network, use a format that specifies the project. See the following examples of partial and full URLs: global/interconnects/NAME projects/PROJECT_ID/global/interconnects/NAME - https://compute.googleapis.com/compute/projects/PROJECT_ID/global/interconnects/NAME |
| `vlanTags` | `array<integer (int32)>` | Required. To configure the wire group for VLAN mode, enter a VLAN tag, which is a number from `2` to `4093`. You can autoallocate a tag by entering `0`. To configure the wire group for port mode, enter `-1`. Review the following guidelines: - A VLAN tag must be unique for an Interconnect connection across all attachments and wire groups. - Both endpoints of a wire must use the same VLAN tag value. - Single wire and redundant type wire groups must have only one VLAN tag. - Port mode pseudowires must have a single VLAN tag with a value of `-1` for both endpoints. - Box and cross type wire groups must have two VLAN tags. The first is for the same-zone pseudowire, and the second is for the cross-zone pseudowire. |

### `WireGroupList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<WireGroup>` (definitions by version: [`WireGroup` (v1, preview)](#wiregroup), [`WireGroup` (beta)](#wiregroup-beta), [`WireGroup` (alpha)](#wiregroup-alpha)) | A list of wire group resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#wireGroups for wire groups. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `WireGroupProperties` fields

| Field | Type | Description |
|---|---|---|
| `type` | string enum | The type of the wire group, one of the following: - WIRE: a single pseudowire over two Interconnect connections with no redundancy. - REDUNDANT: two pseudowires over four Interconnect connections, with two connections in one metro and two connections in another metro. Each redundant pair of Interconnect connections spans both edge availability domains of the metro. Each pseudowire connects Interconnect connections in matching edge availability domains of the two metros. - BOX_AND_CROSS: four pseudowires over four Interconnect connections, with two connections in one metro and two connections in another metro. Each redundant pair of Interconnect connections spans both edge availability domains of the metro. Two pseudowires connect Interconnect connections in matching edge availability domains of the two metros. Two additional pseudowires connect the non-matching edge availability domains of the two metros. Values: `BOX_AND_CROSS`, `REDUNDANT`, `WIRE`. |

### `WireGroupServiceLevel` fields

| Field | Type | Description |
|---|---|---|
| `availabilityClass` | string enum | Output only. \[Output Only\] The availability SLA that the wire group qualifies for. One of the following: `NO_AVAILABILITY_SLA`, `AVAILABILITY_99`, `AVAILABILITY_999`, or `AVAILABILITY_9995`. Values: `AVAILABILITY_99`, `AVAILABILITY_999`, `AVAILABILITY_9995`, `NO_AVAILABILITY_SLA`. |

### `WireGroupTopology` fields

| Field | Type | Description |
|---|---|---|
| `endpoints` | `array<WireGroupTopologyEndpoint>` | Output only. Topology details for all endpoints in the wire group. |

### `WireGroupTopologyEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `city` | string | Output only. The InterconnectLocation.city (metropolitan area designator) that all interconnects are located in. |
| `label` | string | Output only. Endpoint label from the wire group. |

### `WireGroupWireInputs` fields

| Field | Type | Description |
|---|---|---|
| `adminEnabled` | boolean | Indicates whether the wire is enabled. When false, the wire is disabled. When true and when the wire group of the wire is also enabled, the wire is enabled. Defaults to true. |
| `wirePropertyOverrides` | WireProperties (definition for this version: [`WireProperties` (alpha)](#wireproperties-alpha)) | The overridden properties for the wire. Any properties that are not overridden are omitted from the object. Review the following guidelines: - If you apply wire overrides to a wire and its wire group bandwidth configuration is set to `SHARED_WITH_WIRE_GROUP`, the `meteredBandwidth` and `unmeteredBandwidth` properties must not differ from the wire group. - Overrides generate a `configurationNotice`. Ensure that differences in wire configuration are temporary. An example use case for wire overrides is slowly rolling out configuration changes to individual wires in a wire group. |

### `WireProperties` fields

| Field | Type | Description |
|---|---|---|
| `bandwidthAllocation` | string enum | The configuration of the bandwidth allocation, one of the following: - ALLOCATE_PER_WIRE: configures a separate unmetered bandwidth allocation (and associated charges) for each wire in the group. - SHARED_WITH_WIRE_GROUP: this is the default behavior, which configures one unmetered bandwidth allocation for the wire group. The unmetered bandwidth is divided equally across each wire in the group, but dynamic throttling reallocates unused unmetered bandwidth from unused or underused wires to other wires in the group. Values: `ALLOCATE_PER_WIRE`, `SHARED_WITH_WIRE_GROUP`. |
| `bandwidthUnmetered` | string (int64) | The unmetered bandwidth in Gigabits per second, using decimal units. `10` is 10 Gbps, `100` is 100 Gbps. The bandwidth must be greater than 0. |
| `faultResponse` | string enum | Response when a fault is detected in a pseudowire: - NONE: default. - DISABLE_PORT: set the port line protocol down when inline probes detect a fault. This setting is only permitted on port mode pseudowires. Values: `DISABLE_PORT`, `NONE`. |
| `flowManagement` | string enum | The flow management configuration for the wire. Values: `DYNAMIC_PATH`, `FIXED_PATH`. |

### `WireProperties` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `bandwidthAllocation` | string enum | The configuration of the bandwidth allocation, one of the following: - ALLOCATE_PER_WIRE: configures a separate unmetered bandwidth allocation (and associated charges) for each wire in the group. - SHARED_WITH_WIRE_GROUP: this is the default behavior, which configures one unmetered bandwidth allocation for the wire group. The unmetered bandwidth is divided equally across each wire in the group, but dynamic throttling reallocates unused unmetered bandwidth from unused or underused wires to other wires in the group. Values: `ALLOCATE_PER_WIRE`, `SHARED_WITH_WIRE_GROUP`. |
| `bandwidthMetered` | string (int64) | The metered bandwidth in Gigabits per second, using decimal units. `10` is 10 Gbps, `100` is 100 Gbps. The default value is `0`. You can specify unlimited bandwidth by entering `-1`. However, actual data transfer is limited by the port speed. |
| `bandwidthUnmetered` | string (int64) | The unmetered bandwidth in Gigabits per second, using decimal units. `10` is 10 Gbps, `100` is 100 Gbps. The bandwidth must be greater than 0. |
| `faultResponse` | string enum | Response when a fault is detected in a pseudowire: - NONE: default. - DISABLE_PORT: set the port line protocol down when inline probes detect a fault. This setting is only permitted on port mode pseudowires. Values: `DISABLE_PORT`, `NONE`. |
| `flowManagement` | string enum | The flow management configuration for the wire. Values: `DYNAMIC_PATH`, `FIXED_PATH`. |
| `networkServiceClass` | string enum | The network service class. Values: `BRONZE`, `GOLD`. |

### `WireProperties` (beta) fields

| Field | Type | Description |
|---|---|---|
| `bandwidthAllocation` | string enum | The configuration of the bandwidth allocation, one of the following: - ALLOCATE_PER_WIRE: configures a separate unmetered bandwidth allocation (and associated charges) for each wire in the group. - SHARED_WITH_WIRE_GROUP: this is the default behavior, which configures one unmetered bandwidth allocation for the wire group. The unmetered bandwidth is divided equally across each wire in the group, but dynamic throttling reallocates unused unmetered bandwidth from unused or underused wires to other wires in the group. Values: `ALLOCATE_PER_WIRE`, `SHARED_WITH_WIRE_GROUP`. |
| `bandwidthUnmetered` | string (int64) | The unmetered bandwidth in Gigabits per second, using decimal units. `10` is 10 Gbps, `100` is 100 Gbps. The bandwidth must be greater than 0. |
| `faultResponse` | string enum | Response when a fault is detected in a pseudowire: - NONE: default. - DISABLE_PORT: set the port line protocol down when inline probes detect a fault. This setting is only permitted on port mode pseudowires. Values: `DISABLE_PORT`, `NONE`. |

### `WorkloadIdentityConfig` fields

| Field | Type | Description |
|---|---|---|
| `identity` | string | — |
| `identityCertificateEnabled` | boolean | — |
| `identityType` | string enum | — Values: `AGENT_IDENTITY`, `IDENTITY_TYPE_UNSPECIFIED`, `SERVICE_ACCOUNT`. |

### `XpnHostList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Project>` (definitions by version: [`Project` (v1)](./compute-9.md#project), [`Project` (preview)](./compute-10.md#project-preview), [`Project` (beta)](./compute-9.md#project-beta), [`Project` (alpha)](./compute-9.md#project-alpha)) | \[Output Only\] A list of shared VPC host project URLs. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#xpnHostList for lists of shared VPC hosts. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `XpnResourceId` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The ID of the service resource. In the case of projects, this field supports project id (e.g., my-project-123) and project number (e.g. 12345678). |
| `type` | string enum | The type of the service resource. Values: `PROJECT`, `XPN_RESOURCE_TYPE_UNSPECIFIED`. |

### `Zone` fields

| Field | Type | Description |
|---|---|---|
| `availableCpuPlatforms` | `array<string>` | \[Output Only\] Available cpu/platform selections for the zone. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definitions by version: [`DeprecationStatus` (v1, preview)](./compute-3.md#deprecationstatus), [`DeprecationStatus` (beta, alpha)](./compute-3.md#deprecationstatus-beta)) | \[Output Only\] The deprecation status associated with this zone. |
| `description` | string | \[Output Only\] Textual description of the resource. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#zone for zones. |
| `name` | string | \[Output Only\] Name of the resource. |
| `region` | string | \[Output Only\] Full URL reference to the region which hosts the zone. |
| `resourceStatus` | ZoneResourceStatus | Output only. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `status` | string enum | \[Output Only\] Status of the zone, either UP orDOWN. Values: `DOWN`, `UP`. |
| `supportsPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |

### `ZoneList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Zone>` | A list of Zone resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ZoneResourceStatus` fields

| Field | Type | Description |
|---|---|---|
| `upcomingMaintenances` | `array<PeriodicPartialMaintenanceSchedule>` | Output only. \[Output Only\] The upcoming maintenance schedule. |

### `ZoneSetLabelsRequest` fields

| Field | Type | Description |
|---|---|---|
| `labelFingerprint` | string (byte) | The fingerprint of the previous set of labels for this resource, used to detect conflicts. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels. Make a get() request to the resource to get the latest fingerprint. |
| `labels` | `map<string, string>` | The labels to set for this resource. |

### `ZoneSetNestedPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `bindings` | `array<Binding>` | Flatten Policy to create a backwacd compatible wire-format. Deprecated. Use 'policy' to specify bindings. |
| `etag` | string (byte) | Flatten Policy to create a backward compatible wire-format. Deprecated. Use 'policy' to specify the etag. |
| `policy` | Policy | REQUIRED: The complete policy to be applied to the 'resource'. The size of the policy is limited to a few 10s of KB. An empty policy is in general a valid policy but certain services (like Projects) might reject them. |

### `ZoneSetPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `bindings` | `array<Binding>` | Flatten Policy to create a backwacd compatible wire-format. Deprecated. Use 'policy' to specify bindings. |
| `etag` | string (byte) | Flatten Policy to create a backward compatible wire-format. Deprecated. Use 'policy' to specify the etag. |
| `policy` | Policy | REQUIRED: The complete policy to be applied to the 'resource'. The size of the policy is limited to a few 10s of KB. An empty policy is in general a valid policy but certain services (like Projects) might reject them. |

## Notes

- Generated from the Discovery document(s) v1, preview, beta, alpha of `compute` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/compute.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.v1.json, preview (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.preview.json, beta (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.beta.json, alpha (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Fields of an inline object (a field whose Discovery definition has its own `properties`) are listed as `parent.child` rows below the parent row; `[]` marks the elements of an array, for example `access[].role`.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Source: https://compute.googleapis.com/$discovery/rest?version=v1, https://compute.googleapis.com/$discovery/rest?version=preview, https://compute.googleapis.com/$discovery/rest?version=beta, https://compute.googleapis.com/$discovery/rest?version=alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
