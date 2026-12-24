---
source:
  - https://compute.googleapis.com/$discovery/rest?version=v1
  - https://compute.googleapis.com/$discovery/rest?version=preview
  - https://compute.googleapis.com/$discovery/rest?version=beta
  - https://compute.googleapis.com/$discovery/rest?version=alpha
---

# Compute Engine API message schemas (compute) (part 14/15)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/compute/`.

### `TargetHttpsProxiesSetQuicOverrideRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetHttpsProxiesSetSslCertificatesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetHttpsProxy`

- Represents a Target HTTPS Proxy resource. Google Compute Engine has two Target HTTPS Proxy resources: \* Global \* Regional A target HTTPS proxy is a component of Google Cloud HTTPS load balancers. \* targetHttpsProxies are used by global external Application Load Balancers, classic Application Load Balancers, cross-region internal Application Load Balancers, and Traffic Director. \* regionTargetHttpsProxies are used by regional internal Application Load Balancers and regional external Application Load Balancers. Forwarding rules reference a target HTTPS proxy, and the target proxy then references a URL map. For more information, readUsing Target Proxies and Forwarding rule concepts.
- Version: v1 (same fields in preview)

### `TargetHttpsProxy` (alpha)

- Represents a Target HTTPS Proxy resource. Google Compute Engine has two Target HTTPS Proxy resources: \* Global \* Regional A target HTTPS proxy is a component of Google Cloud HTTPS load balancers. \* targetHttpsProxies are used by global external Application Load Balancers, classic Application Load Balancers, cross-region internal Application Load Balancers, and Traffic Director. \* regionTargetHttpsProxies are used by regional internal Application Load Balancers and regional external Application Load Balancers. Forwarding rules reference a target HTTPS proxy, and the target proxy then references a URL map. For more information, readUsing Target Proxies and Forwarding rule concepts.
- Version: alpha

### `TargetHttpsProxy` (beta)

- Represents a Target HTTPS Proxy resource. Google Compute Engine has two Target HTTPS Proxy resources: \* Global \* Regional A target HTTPS proxy is a component of Google Cloud HTTPS load balancers. \* targetHttpsProxies are used by global external Application Load Balancers, classic Application Load Balancers, cross-region internal Application Load Balancers, and Traffic Director. \* regionTargetHttpsProxies are used by regional internal Application Load Balancers and regional external Application Load Balancers. Forwarding rules reference a target HTTPS proxy, and the target proxy then references a URL map. For more information, readUsing Target Proxies and Forwarding rule concepts.
- Version: beta

### `TargetHttpsProxyAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetHttpsProxyList`

- Contains a list of TargetHttpsProxy resources.
- Version: v1 (same fields in preview, beta, alpha)

### `TargetInstance`

- Represents a Target Instance resource. You can use a target instance to handle traffic for one or more forwarding rules, which is ideal for forwarding protocol traffic that is managed by a single source. For example, ESP, AH, TCP, or UDP. For more information, readTarget instances.
- Version: v1 (same fields in beta)

### `TargetInstance` (alpha)

- Represents a Target Instance resource. You can use a target instance to handle traffic for one or more forwarding rules, which is ideal for forwarding protocol traffic that is managed by a single source. For example, ESP, AH, TCP, or UDP. For more information, readTarget instances.
- Version: alpha

### `TargetInstance` (preview)

- Represents a Target Instance resource. You can use a target instance to handle traffic for one or more forwarding rules, which is ideal for forwarding protocol traffic that is managed by a single source. For example, ESP, AH, TCP, or UDP. For more information, readTarget instances.
- Version: preview

### `TargetInstanceAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetInstanceList`

- Contains a list of TargetInstance resources.
- Version: v1 (same fields in preview, beta, alpha)

### `TargetInstanceParams`

- Additional target instance parameters.
- Version: preview

### `TargetInstancesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetPool`

- Represents a Target Pool resource. Target pools are used with external passthrough Network Load Balancers. A target pool references member instances, an associated legacy HttpHealthCheck resource, and, optionally, a backup target pool. For more information, readUsing target pools.
- Version: v1 (same fields in beta)

### `TargetPool` (alpha)

- Represents a Target Pool resource. Target pools are used with external passthrough Network Load Balancers. A target pool references member instances, an associated legacy HttpHealthCheck resource, and, optionally, a backup target pool. For more information, readUsing target pools.
- Version: alpha

### `TargetPool` (preview)

- Represents a Target Pool resource. Target pools are used with external passthrough Network Load Balancers. A target pool references member instances, an associated legacy HttpHealthCheck resource, and, optionally, a backup target pool. For more information, readUsing target pools.
- Version: preview

### `TargetPoolAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetPoolInstanceHealth`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetPoolList`

- Contains a list of TargetPool resources.
- Version: v1 (same fields in preview, beta, alpha)

### `TargetPoolParams`

- Additional target pool parameters.
- Version: preview

### `TargetPoolsAddHealthCheckRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetPoolsAddInstanceRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetPoolsRemoveHealthCheckRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetPoolsRemoveInstanceRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetPoolsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetReference`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetSslProxiesSetBackendServiceRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetSslProxiesSetCertificateMapRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetSslProxiesSetProxyHeaderRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetSslProxiesSetSslCertificatesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetSslProxy`

- Represents a Target SSL Proxy resource. A target SSL proxy is a component of a Proxy Network Load Balancer. The forwarding rule references the target SSL proxy, and the target proxy then references a backend service. For more information, readProxy Network Load Balancer overview.
- Version: v1 (same fields in preview, beta, alpha)

### `TargetSslProxyList`

- Contains a list of TargetSslProxy resources.
- Version: v1 (same fields in preview, beta, alpha)

### `TargetTcpProxiesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetTcpProxiesSetBackendServiceRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetTcpProxiesSetProxyHeaderRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetTcpProxy`

- Represents a Target TCP Proxy resource. A target TCP proxy is a component of a Proxy Network Load Balancer. The forwarding rule references the target TCP proxy, and the target proxy then references a backend service. For more information, readProxy Network Load Balancer overview.
- Version: v1 (same fields in preview, beta, alpha)

### `TargetTcpProxyAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetTcpProxyList`

- Contains a list of TargetTcpProxy resources.
- Version: v1 (same fields in preview, beta, alpha)

### `TargetVpnGateway`

- Represents a Target VPN Gateway resource. The target VPN gateway resource represents a Classic Cloud VPN gateway. For more information, read thethe Cloud VPN Overview.
- Version: v1 (same fields in preview, beta, alpha)

### `TargetVpnGatewayAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetVpnGatewayList`

- Contains a list of TargetVpnGateway resources.
- Version: v1 (same fields in preview, beta, alpha)

### `TargetVpnGatewayParams`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetVpnGatewaysScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `TestFailure`

- Version: v1 (same fields in preview, beta, alpha)

### `TestPermissionsRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `TestPermissionsResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `TimeZone`

- Represents a time zone from the IANA Time Zone Database (https://www.iana.org/time-zones).
- Version: v1 (same fields in preview, beta, alpha)

### `TlsCertificateContext`

- \[Deprecated\] Defines the mechanism to obtain the client or server certificate. Defines the mechanism to obtain the client or server certificate.
- Version: alpha

### `TlsCertificatePaths`

- \[Deprecated\] The paths to the mounted TLS Certificates and private key. The paths to the mounted TLS Certificates and private key.
- Version: alpha

### `TlsContext`

- \[Deprecated\] The TLS settings for the client or server. The TLS settings for the client or server.
- Version: alpha

### `TlsValidationContext`

- \[Deprecated\] Defines the mechanism to obtain the Certificate Authority certificate to validate the client/server certificate. validate the client/server certificate.
- Version: alpha

### `UDPHealthCheck`

- Version: alpha

### `Uint128`

- Version: v1 (same fields in preview, beta, alpha)

### `UpcomingMaintenance`

- Upcoming Maintenance notification information.
- Version: v1 (same fields in preview)

### `UpcomingMaintenance` (alpha)

- Upcoming Maintenance notification information.
- Version: alpha

### `UpcomingMaintenance` (beta)

- Upcoming Maintenance notification information.
- Version: beta

### `UpcomingMaintenanceTimeWindow`

- Represents a window of time using two timestamps: `earliest` and `latest`.
- Version: alpha

### `UrlMap`

- Represents a URL Map resource. Compute Engine has two URL Map resources: \* Global \* Regional A URL map resource is a component of certain types of cloud load balancers and Traffic Director: \* urlMaps are used by global external Application Load Balancers, classic Application Load Balancers, and cross-region internal Application Load Balancers. \* regionUrlMaps are used by internal Application Load Balancers, regional external Application Load Balancers and regional internal Application Load Balancers. For a list of supported URL map features by the load balancer type, see the Load balancing features: Routing and traffic management table. For a list of supported URL map features for Traffic Director, see the Traffic Director features: Routing and traffic management table. This resource defines mappings from hostnames and URL paths to either a backend service or a backend bucket. To use the global urlMaps resource, the backend service must have a loadBalancingScheme of either EXTERNAL,EXTERNAL_MANAGED, or INTERNAL_SELF_MANAGED. To use the regionUrlMaps resource, the backend service must have aloadBalancingScheme of INTERNAL_MANAGED. For more information, read URL Map Concepts.
- Version: v1 (same fields in beta, alpha)

### `UrlMap` (preview)

- Represents a URL Map resource. Compute Engine has two URL Map resources: \* Global \* Regional A URL map resource is a component of certain types of cloud load balancers and Traffic Director: \* urlMaps are used by global external Application Load Balancers, classic Application Load Balancers, and cross-region internal Application Load Balancers. \* regionUrlMaps are used by internal Application Load Balancers, regional external Application Load Balancers and regional internal Application Load Balancers. For a list of supported URL map features by the load balancer type, see the Load balancing features: Routing and traffic management table. For a list of supported URL map features for Traffic Director, see the Traffic Director features: Routing and traffic management table. This resource defines mappings from hostnames and URL paths to either a backend service or a backend bucket. To use the global urlMaps resource, the backend service must have a loadBalancingScheme of either EXTERNAL,EXTERNAL_MANAGED, or INTERNAL_SELF_MANAGED. To use the regionUrlMaps resource, the backend service must have aloadBalancingScheme of INTERNAL_MANAGED. For more information, read URL Map Concepts.
- Version: preview

### `UrlMapList`

- Contains a list of UrlMap resources.
- Version: v1 (same fields in preview, beta, alpha)

### `UrlMapQuotaUsage`

- Message representing the quota usage for a UrlMap.
- Version: v1 (same fields in beta, alpha)

### `UrlMapReference`

- Version: v1 (same fields in preview, beta, alpha)

### `UrlMapStatus`

- \[Output Only\] The status of the URL map.
- Version: v1 (same fields in beta, alpha)

### `UrlMapTest`

- Message for the expected URL mappings.
- Version: v1 (same fields in preview, beta)

### `UrlMapTest` (alpha)

- Message for the expected URL mappings.
- Version: alpha

### `UrlMapTestHeader`

- HTTP headers used in UrlMapTests.
- Version: v1 (same fields in preview, beta, alpha)

### `UrlMapValidationResult`

- Message representing the validation result for a UrlMap.
- Version: v1 (same fields in beta, alpha)

### `UrlMapValidationResult` (preview)

- Message representing the validation result for a UrlMap.
- Version: preview

### `UrlMapsAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `UrlMapsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `UrlMapsValidateRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `UrlMapsValidateResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `UrlRewrite`

- The spec for modifying the path before sending the request to the matched backend service.
- Version: v1 (same fields in preview, beta, alpha)

### `UsableSubnetwork`

- Subnetwork which the current user has compute.subnetworks.use permission on.
- Version: v1 (same fields in preview)

### `UsableSubnetwork` (alpha)

- Subnetwork which the current user has compute.subnetworks.use permission on.
- Version: alpha

### `UsableSubnetwork` (beta)

- Subnetwork which the current user has compute.subnetworks.use permission on.
- Version: beta

### `UsableSubnetworkSecondaryRange`

- Secondary IP range of a usable subnetwork.
- Version: v1 (same fields in preview, beta, alpha)

### `UsableSubnetworksAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `UsageExportLocation`

- The location in Cloud Storage and naming method of the daily usage report. Contains bucket_name and report_name prefix.
- Version: v1 (same fields in preview, beta, alpha)

### `UtilizationRange`

- Represents a range of acceptable utilization values. This message is used to configure range-based scaling policies, allowing Autoscaler to maintain utilization within a specified range instead of aiming for a single target point.
- Version: alpha

### `VmEndpointNatMappings`

- Contain information of Nat mapping for a VM endpoint (i.e., NIC).
- Version: v1 (same fields in preview, beta, alpha)

### `VmEndpointNatMappingsInterfaceNatMappings`

- Contain information of Nat mapping for an interface of this endpoint.
- Version: v1 (same fields in preview, beta, alpha)

### `VmEndpointNatMappingsInterfaceNatMappingsNatRuleMappings`

- Contains information of NAT Mappings provided by a NAT Rule.
- Version: v1 (same fields in preview, beta, alpha)

### `VmEndpointNatMappingsList`

- Contains a list of VmEndpointNatMappings.
- Version: v1 (same fields in preview, beta, alpha)

### `VmExtension`

- A VM extension that can be installed on a VM.
- Version: preview (same fields in alpha)

### `VmExtensionPoliciesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `VmExtensionPolicy`

- Represents a VM extension policy.
- Version: v1 (same fields in preview, beta, alpha)

### `VmExtensionPolicyAggregatedListResponse`

- Response for the aggregated list of VM extension policies.
- Version: v1 (same fields in preview, beta, alpha)

### `VmExtensionPolicyExtensionPolicy`

- Configuration for a specific VM extension.
- Version: v1 (same fields in preview, beta)

### `VmExtensionPolicyExtensionPolicy` (alpha)

- Configuration for a specific VM extension.
- Version: alpha

### `VmExtensionPolicyInstalledSoftwareSelector`

- Defines the software requirements for a VM extension policy.
- Version: alpha

### `VmExtensionPolicyInstalledSoftwareSelectorSelectorSet`

- Version: alpha

### `VmExtensionPolicyInstanceSelector`

- Defines how to select VMs to apply a zone VM extension policy.
- Version: v1 (same fields in preview, beta, alpha)

### `VmExtensionPolicyLabelSelector`

- A LabelSelector is applied to a VM only if it matches all the specified labels.
- Version: v1 (same fields in preview, beta, alpha)

### `VmExtensionPolicyList`

- Version: v1 (same fields in preview, beta, alpha)

### `VmExtensionState`

- State of an extension on an instance.
- Version: beta (same fields in alpha)

### `VpnGateway`

- Represents a HA VPN gateway. HA VPN is a high-availability (HA) Cloud VPN solution that lets you securely connect your on-premises network to your Google Cloud Virtual Private Cloud network through an IPsec VPN connection in a single region. For more information about Cloud HA VPN solutions, see Cloud VPN topologies .
- Version: v1 (same fields in preview, beta, alpha)

### `VpnGatewayAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `VpnGatewayList`

- Contains a list of VpnGateway resources.
- Version: v1 (same fields in preview, beta, alpha)

### `VpnGatewayParams`

- Version: v1 (same fields in preview, beta, alpha)

### `VpnGatewayStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `VpnGatewayStatusHighAvailabilityRequirementState`

- Describes the high availability requirement state for the VPN connection between this Cloud VPN gateway and a peer gateway.
- Version: v1 (same fields in preview, beta, alpha)

### `VpnGatewayStatusTunnel`

- Contains some information about a VPN tunnel.
- Version: v1 (same fields in preview, beta, alpha)

### `VpnGatewayStatusVpnConnection`

- A VPN connection contains all VPN tunnels connected from this VpnGateway to the same peer gateway. The peer gateway could either be an external VPN gateway or a Google Cloud VPN gateway.
- Version: v1 (same fields in preview, beta, alpha)

### `VpnGatewayVpnGatewayInterface`

- A VPN gateway interface.
- Version: v1 (same fields in preview, beta, alpha)

### `VpnGatewaysGetStatusResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `VpnGatewaysScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `VpnTunnel`

- Represents a Cloud VPN Tunnel resource. For more information about VPN, read the the Cloud VPN Overview.
- Version: v1

### `VpnTunnel` (alpha)

- Represents a Cloud VPN Tunnel resource. For more information about VPN, read the the Cloud VPN Overview.
- Version: alpha

### `VpnTunnel` (beta)

- Represents a Cloud VPN Tunnel resource. For more information about VPN, read the the Cloud VPN Overview.
- Version: beta

### Shape of `TargetHttpsProxiesSetQuicOverrideRequest`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "quicOverride": "string enum"
}
```

### Example `TargetHttpsProxiesSetQuicOverrideRequest` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "quicOverride": "DISABLE"
}
```

## Options / Props

### `TargetHttpsProxiesSetQuicOverrideRequest` fields

| Field | Type | Description |
|---|---|---|
| `quicOverride` | string enum | QUIC policy for the TargetHttpsProxy resource. Values: `DISABLE`, `ENABLE`, `NONE`. |

### `TargetHttpsProxiesSetSslCertificatesRequest` fields

| Field | Type | Description |
|---|---|---|
| `sslCertificates` | `array<string>` | New set of SslCertificate resources to associate with this TargetHttpsProxy resource. At least one SSL certificate must be specified. Currently, you may specify up to 15 SSL certificates. |

### `TargetHttpsProxy` fields

| Field | Type | Description |
|---|---|---|
| `authorizationPolicy` | string | Optional. A URL referring to a networksecurity.AuthorizationPolicy resource that describes how the proxy should authorize inbound traffic. If left blank, access will not be restricted by an authorization policy. Refer to the AuthorizationPolicy resource for additional details. authorizationPolicy only applies to a globalTargetHttpsProxy attached toglobalForwardingRules with theloadBalancingScheme set to INTERNAL_SELF_MANAGED. Note: This field currently has no impact. |
| `certificateMap` | string | URL of a certificate map that identifies a certificate map associated with the given target proxy. This field can only be set for Global external Application Load Balancer or Classic Application Load Balancer. For other products use Certificate Manager Certificates instead. If set, sslCertificates will be ignored. Accepted format is//certificatemanager.googleapis.com/projects/{project}/locations/{location}/certificateMaps/{resourceName}. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a TargetHttpsProxy. An up-to-date fingerprint must be provided in order to patch the TargetHttpsProxy; otherwise, the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the TargetHttpsProxy. |
| `httpKeepAliveTimeoutSec` | integer (int32) | Specifies how long to keep a connection open, after completing a response, while there is no matching traffic (in seconds). If an HTTP keep-alive is not specified, a default value (610 seconds) will be used. For global external Application Load Balancers, the minimum allowed value is 5 seconds and the maximum allowed value is 1200 seconds. For classic Application Load Balancers, this option is not supported. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#targetHttpsProxy for target HTTPS proxies. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `proxyBind` | boolean | This field only applies when the forwarding rule that references this target proxy has a loadBalancingScheme set toINTERNAL_SELF_MANAGED. When this field is set to true, Envoy proxies set up inbound traffic interception and bind to the IP address and port specified in the forwarding rule. This is generally useful when using Traffic Director to configure Envoy as a gateway or middle proxy (in other words, not a sidecar proxy). The Envoy proxy listens for inbound requests and handles requests when it receives them. The default is false. |
| `quicOverride` | string enum | Specifies the QUIC override policy for this TargetHttpsProxy resource. This setting determines whether the load balancer attempts to negotiate QUIC with clients. You can specify NONE, ENABLE, orDISABLE. - When quic-override is set to NONE, Google manages whether QUIC is used. - When quic-override is set to ENABLE, the load balancer uses QUIC when possible. - When quic-override is set to DISABLE, the load balancer doesn't use QUIC. - If the quic-override flag is not specified,NONE is implied. Values: `DISABLE`, `ENABLE`, `NONE`. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional TargetHttpsProxy resides. This field is not applicable to global TargetHttpsProxies. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `serverTlsPolicy` | string | Optional. A URL referring to a networksecurity.ServerTlsPolicy resource that describes how the proxy should authenticate inbound traffic. serverTlsPolicy only applies to a globalTargetHttpsProxy attached toglobalForwardingRules with theloadBalancingScheme set to INTERNAL_SELF_MANAGED or EXTERNAL orEXTERNAL_MANAGED or INTERNAL_MANAGED. It also applies to a regional TargetHttpsProxy attached to regional forwardingRules with theloadBalancingScheme set to EXTERNAL_MANAGED orINTERNAL_MANAGED. For details whichServerTlsPolicy resources are accepted withINTERNAL_SELF_MANAGED and which with EXTERNAL,INTERNAL_MANAGED, EXTERNAL_MANAGEDloadBalancingScheme consult ServerTlsPolicy documentation. If left blank, communications are not encrypted. |
| `sslCertificates` | `array<string>` | URLs to SslCertificate resources that are used to authenticate connections between users and the load balancer. At least one SSL certificate must be specified. SslCertificates do not apply when the load balancing scheme is set to INTERNAL_SELF_MANAGED. The URLs should refer to a SSL Certificate resource or Certificate Manager Certificate resource. Mixing Classic Certificates and Certificate Manager Certificates is not allowed. Certificate Manager Certificates must include the certificatemanager API namespace. Using Certificate Manager Certificates in this field is not supported by Global external Application Load Balancer or Classic Application Load Balancer, use certificate_map instead. Currently, you may specify up to 15 Classic SSL Certificates or up to 100 Certificate Manager Certificates. Certificate Manager Certificates accepted formats are: - `//certificatemanager.googleapis.com/projects/{project}/locations/{location}/certificates/{resourceName}`. - `https://certificatemanager.{universeDomain}/v1alpha1/projects/{project}/locations/{location}/certificates/{resourceName}`. |
| `sslPolicy` | string | URL of SslPolicy resource that will be associated with the TargetHttpsProxy resource. If not set, the TargetHttpsProxy resource has no SSL policy configured. |
| `tlsEarlyData` | string enum | Specifies whether TLS 1.3 0-RTT Data ("Early Data") should be accepted for this service. Early Data allows a TLS resumption handshake to include the initial application payload (a HTTP request) alongside the handshake, reducing the effective round trips to "zero". This applies to TLS 1.3 connections over TCP (HTTP/2) as well as over UDP (QUIC/h3). This can improve application performance, especially on networks where interruptions may be common, such as on mobile. Requests with Early Data will have the "Early-Data" HTTP header set on the request, with a value of "1", to allow the backend to determine whether Early Data was included. Note: TLS Early Data may allow requests to be replayed, as the data is sent to the backend before the handshake has fully completed. Applications that allow idempotent HTTP methods to make non-idempotent changes, such as a GET request updating a database, should not accept Early Data on those requests, and reject requests with the "Early-Data: 1" HTTP header by returning a HTTP 425 (Too Early) status code, in order to remain RFC compliant. The default value is DISABLED. Values: `DISABLED`, `PERMISSIVE`, `STRICT`, `UNRESTRICTED`. |
| `urlMap` | string | A fully-qualified or valid partial URL to the UrlMap resource that defines the mapping from URL to the BackendService. For example, the following are all valid URLs for specifying a URL map: - https://www.googleapis.compute/v1/projects/project/global/urlMaps/url-map - projects/project/global/urlMaps/url-map - global/urlMaps/url-map |

### `TargetHttpsProxy` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `authentication` | string | \[Deprecated\] Use serverTlsPolicy instead. |
| `authorization` | string | \[Deprecated\] Use authorizationPolicy instead. |
| `authorizationPolicy` | string | Optional. A URL referring to a networksecurity.AuthorizationPolicy resource that describes how the proxy should authorize inbound traffic. If left blank, access will not be restricted by an authorization policy. Refer to the AuthorizationPolicy resource for additional details. authorizationPolicy only applies to a globalTargetHttpsProxy attached toglobalForwardingRules with theloadBalancingScheme set to INTERNAL_SELF_MANAGED. Note: This field currently has no impact. |
| `certificateMap` | string | URL of a certificate map that identifies a certificate map associated with the given target proxy. This field can only be set for Global external Application Load Balancer or Classic Application Load Balancer. For other products use Certificate Manager Certificates instead. If set, sslCertificates will be ignored. Accepted format is//certificatemanager.googleapis.com/projects/{project}/locations/{location}/certificateMaps/{resourceName}. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a TargetHttpsProxy. An up-to-date fingerprint must be provided in order to patch the TargetHttpsProxy; otherwise, the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the TargetHttpsProxy. |
| `httpFilters` | `array<string>` | URLs to networkservices.HttpFilter resources enabled for xDS clients using this configuration. For example,https://networkservices.googleapis.com/beta/projects/project/locations/location/httpFilters/httpFilter Only filters that handle outbound connection and stream events may be specified. These filters work in conjunction with a default set of HTTP filters that may already be configured by Traffic Director. Traffic Director will determine the final location of these filters within xDS configuration based on the name of the HTTP filter. If Traffic Director positions multiple filters at the same location, those filters will be in the same order as specified in this list. httpFilters only applies for loadbalancers withloadBalancingScheme set to INTERNAL_SELF_MANAGED. See ForwardingRule for more details. |
| `httpKeepAliveTimeoutSec` | integer (int32) | Specifies how long to keep a connection open, after completing a response, while there is no matching traffic (in seconds). If an HTTP keep-alive is not specified, a default value (610 seconds) will be used. For global external Application Load Balancers, the minimum allowed value is 5 seconds and the maximum allowed value is 1200 seconds. For classic Application Load Balancers, this option is not supported. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#targetHttpsProxy for target HTTPS proxies. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `proxyBind` | boolean | This field only applies when the forwarding rule that references this target proxy has a loadBalancingScheme set toINTERNAL_SELF_MANAGED. When this field is set to true, Envoy proxies set up inbound traffic interception and bind to the IP address and port specified in the forwarding rule. This is generally useful when using Traffic Director to configure Envoy as a gateway or middle proxy (in other words, not a sidecar proxy). The Envoy proxy listens for inbound requests and handles requests when it receives them. The default is false. |
| `quicOverride` | string enum | Specifies the QUIC override policy for this TargetHttpsProxy resource. This setting determines whether the load balancer attempts to negotiate QUIC with clients. You can specify NONE, ENABLE, orDISABLE. - When quic-override is set to NONE, Google manages whether QUIC is used. - When quic-override is set to ENABLE, the load balancer uses QUIC when possible. - When quic-override is set to DISABLE, the load balancer doesn't use QUIC. - If the quic-override flag is not specified,NONE is implied. Values: `DISABLE`, `ENABLE`, `NONE`. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional TargetHttpsProxy resides. This field is not applicable to global TargetHttpsProxies. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `serverTlsPolicy` | string | Optional. A URL referring to a networksecurity.ServerTlsPolicy resource that describes how the proxy should authenticate inbound traffic. serverTlsPolicy only applies to a globalTargetHttpsProxy attached toglobalForwardingRules with theloadBalancingScheme set to INTERNAL_SELF_MANAGED or EXTERNAL orEXTERNAL_MANAGED or INTERNAL_MANAGED. It also applies to a regional TargetHttpsProxy attached to regional forwardingRules with theloadBalancingScheme set to EXTERNAL_MANAGED orINTERNAL_MANAGED. For details whichServerTlsPolicy resources are accepted withINTERNAL_SELF_MANAGED and which with EXTERNAL,INTERNAL_MANAGED, EXTERNAL_MANAGEDloadBalancingScheme consult ServerTlsPolicy documentation. If left blank, communications are not encrypted. |
| `sslCertificates` | `array<string>` | URLs to SslCertificate resources that are used to authenticate connections between users and the load balancer. At least one SSL certificate must be specified. SslCertificates do not apply when the load balancing scheme is set to INTERNAL_SELF_MANAGED. The URLs should refer to a SSL Certificate resource or Certificate Manager Certificate resource. Mixing Classic Certificates and Certificate Manager Certificates is not allowed. Certificate Manager Certificates must include the certificatemanager API namespace. Using Certificate Manager Certificates in this field is not supported by Global external Application Load Balancer or Classic Application Load Balancer, use certificate_map instead. Currently, you may specify up to 15 Classic SSL Certificates or up to 100 Certificate Manager Certificates. Certificate Manager Certificates accepted formats are: - `//certificatemanager.googleapis.com/projects/{project}/locations/{location}/certificates/{resourceName}`. - `https://certificatemanager.{universeDomain}/v1alpha1/projects/{project}/locations/{location}/certificates/{resourceName}`. |
| `sslPolicy` | string | URL of SslPolicy resource that will be associated with the TargetHttpsProxy resource. If not set, the TargetHttpsProxy resource has no SSL policy configured. |
| `tlsEarlyData` | string enum | Specifies whether TLS 1.3 0-RTT Data ("Early Data") should be accepted for this service. Early Data allows a TLS resumption handshake to include the initial application payload (a HTTP request) alongside the handshake, reducing the effective round trips to "zero". This applies to TLS 1.3 connections over TCP (HTTP/2) as well as over UDP (QUIC/h3). This can improve application performance, especially on networks where interruptions may be common, such as on mobile. Requests with Early Data will have the "Early-Data" HTTP header set on the request, with a value of "1", to allow the backend to determine whether Early Data was included. Note: TLS Early Data may allow requests to be replayed, as the data is sent to the backend before the handshake has fully completed. Applications that allow idempotent HTTP methods to make non-idempotent changes, such as a GET request updating a database, should not accept Early Data on those requests, and reject requests with the "Early-Data: 1" HTTP header by returning a HTTP 425 (Too Early) status code, in order to remain RFC compliant. The default value is DISABLED. Values: `DISABLED`, `PERMISSIVE`, `STRICT`, `UNRESTRICTED`. |
| `urlMap` | string | A fully-qualified or valid partial URL to the UrlMap resource that defines the mapping from URL to the BackendService. For example, the following are all valid URLs for specifying a URL map: - https://www.googleapis.compute/v1/projects/project/global/urlMaps/url-map - projects/project/global/urlMaps/url-map - global/urlMaps/url-map |

### `TargetHttpsProxy` (beta) fields

| Field | Type | Description |
|---|---|---|
| `authentication` | string | \[Deprecated\] Use serverTlsPolicy instead. |
| `authorization` | string | \[Deprecated\] Use authorizationPolicy instead. |
| `authorizationPolicy` | string | Optional. A URL referring to a networksecurity.AuthorizationPolicy resource that describes how the proxy should authorize inbound traffic. If left blank, access will not be restricted by an authorization policy. Refer to the AuthorizationPolicy resource for additional details. authorizationPolicy only applies to a globalTargetHttpsProxy attached toglobalForwardingRules with theloadBalancingScheme set to INTERNAL_SELF_MANAGED. Note: This field currently has no impact. |
| `certificateMap` | string | URL of a certificate map that identifies a certificate map associated with the given target proxy. This field can only be set for Global external Application Load Balancer or Classic Application Load Balancer. For other products use Certificate Manager Certificates instead. If set, sslCertificates will be ignored. Accepted format is//certificatemanager.googleapis.com/projects/{project}/locations/{location}/certificateMaps/{resourceName}. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a TargetHttpsProxy. An up-to-date fingerprint must be provided in order to patch the TargetHttpsProxy; otherwise, the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the TargetHttpsProxy. |
| `httpFilters` | `array<string>` | URLs to networkservices.HttpFilter resources enabled for xDS clients using this configuration. For example,https://networkservices.googleapis.com/beta/projects/project/locations/location/httpFilters/httpFilter Only filters that handle outbound connection and stream events may be specified. These filters work in conjunction with a default set of HTTP filters that may already be configured by Traffic Director. Traffic Director will determine the final location of these filters within xDS configuration based on the name of the HTTP filter. If Traffic Director positions multiple filters at the same location, those filters will be in the same order as specified in this list. httpFilters only applies for loadbalancers withloadBalancingScheme set to INTERNAL_SELF_MANAGED. See ForwardingRule for more details. |
| `httpKeepAliveTimeoutSec` | integer (int32) | Specifies how long to keep a connection open, after completing a response, while there is no matching traffic (in seconds). If an HTTP keep-alive is not specified, a default value (610 seconds) will be used. For global external Application Load Balancers, the minimum allowed value is 5 seconds and the maximum allowed value is 1200 seconds. For classic Application Load Balancers, this option is not supported. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#targetHttpsProxy for target HTTPS proxies. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `proxyBind` | boolean | This field only applies when the forwarding rule that references this target proxy has a loadBalancingScheme set toINTERNAL_SELF_MANAGED. When this field is set to true, Envoy proxies set up inbound traffic interception and bind to the IP address and port specified in the forwarding rule. This is generally useful when using Traffic Director to configure Envoy as a gateway or middle proxy (in other words, not a sidecar proxy). The Envoy proxy listens for inbound requests and handles requests when it receives them. The default is false. |
| `quicOverride` | string enum | Specifies the QUIC override policy for this TargetHttpsProxy resource. This setting determines whether the load balancer attempts to negotiate QUIC with clients. You can specify NONE, ENABLE, orDISABLE. - When quic-override is set to NONE, Google manages whether QUIC is used. - When quic-override is set to ENABLE, the load balancer uses QUIC when possible. - When quic-override is set to DISABLE, the load balancer doesn't use QUIC. - If the quic-override flag is not specified,NONE is implied. Values: `DISABLE`, `ENABLE`, `NONE`. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional TargetHttpsProxy resides. This field is not applicable to global TargetHttpsProxies. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `serverTlsPolicy` | string | Optional. A URL referring to a networksecurity.ServerTlsPolicy resource that describes how the proxy should authenticate inbound traffic. serverTlsPolicy only applies to a globalTargetHttpsProxy attached toglobalForwardingRules with theloadBalancingScheme set to INTERNAL_SELF_MANAGED or EXTERNAL orEXTERNAL_MANAGED or INTERNAL_MANAGED. It also applies to a regional TargetHttpsProxy attached to regional forwardingRules with theloadBalancingScheme set to EXTERNAL_MANAGED orINTERNAL_MANAGED. For details whichServerTlsPolicy resources are accepted withINTERNAL_SELF_MANAGED and which with EXTERNAL,INTERNAL_MANAGED, EXTERNAL_MANAGEDloadBalancingScheme consult ServerTlsPolicy documentation. If left blank, communications are not encrypted. |
| `sslCertificates` | `array<string>` | URLs to SslCertificate resources that are used to authenticate connections between users and the load balancer. At least one SSL certificate must be specified. SslCertificates do not apply when the load balancing scheme is set to INTERNAL_SELF_MANAGED. The URLs should refer to a SSL Certificate resource or Certificate Manager Certificate resource. Mixing Classic Certificates and Certificate Manager Certificates is not allowed. Certificate Manager Certificates must include the certificatemanager API namespace. Using Certificate Manager Certificates in this field is not supported by Global external Application Load Balancer or Classic Application Load Balancer, use certificate_map instead. Currently, you may specify up to 15 Classic SSL Certificates or up to 100 Certificate Manager Certificates. Certificate Manager Certificates accepted formats are: - `//certificatemanager.googleapis.com/projects/{project}/locations/{location}/certificates/{resourceName}`. - `https://certificatemanager.{universeDomain}/v1alpha1/projects/{project}/locations/{location}/certificates/{resourceName}`. |
| `sslPolicy` | string | URL of SslPolicy resource that will be associated with the TargetHttpsProxy resource. If not set, the TargetHttpsProxy resource has no SSL policy configured. |
| `tlsEarlyData` | string enum | Specifies whether TLS 1.3 0-RTT Data ("Early Data") should be accepted for this service. Early Data allows a TLS resumption handshake to include the initial application payload (a HTTP request) alongside the handshake, reducing the effective round trips to "zero". This applies to TLS 1.3 connections over TCP (HTTP/2) as well as over UDP (QUIC/h3). This can improve application performance, especially on networks where interruptions may be common, such as on mobile. Requests with Early Data will have the "Early-Data" HTTP header set on the request, with a value of "1", to allow the backend to determine whether Early Data was included. Note: TLS Early Data may allow requests to be replayed, as the data is sent to the backend before the handshake has fully completed. Applications that allow idempotent HTTP methods to make non-idempotent changes, such as a GET request updating a database, should not accept Early Data on those requests, and reject requests with the "Early-Data: 1" HTTP header by returning a HTTP 425 (Too Early) status code, in order to remain RFC compliant. The default value is DISABLED. Values: `DISABLED`, `PERMISSIVE`, `STRICT`, `UNRESTRICTED`. |
| `urlMap` | string | A fully-qualified or valid partial URL to the UrlMap resource that defines the mapping from URL to the BackendService. For example, the following are all valid URLs for specifying a URL map: - https://www.googleapis.compute/v1/projects/project/global/urlMaps/url-map - projects/project/global/urlMaps/url-map - global/urlMaps/url-map |

### `TargetHttpsProxyAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, TargetHttpsProxiesScopedList>` | A list of TargetHttpsProxiesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#targetHttpsProxyAggregatedList for lists of Target HTTP Proxies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetHttpsProxyList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<TargetHttpsProxy>` (definitions by version: [`TargetHttpsProxy` (v1, preview)](#targethttpsproxy), [`TargetHttpsProxy` (beta)](#targethttpsproxy-beta), [`TargetHttpsProxy` (alpha)](#targethttpsproxy-alpha)) | A list of TargetHttpsProxy resources. |
| `kind` | string | Output only. Type of resource. Always compute#targetHttpsProxyList for lists of target HTTPS proxies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetInstance` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `instance` | string | A URL to the virtual machine instance that handles traffic for this target instance. When creating a target instance, you can provide the fully-qualified URL or a valid partial URL to the desired virtual machine. For example, the following are all valid URLs: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/instances/instance - projects/project/zones/zone/instances/instance - zones/zone/instances/instance |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#targetInstance for target instances. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `natPolicy` | string enum | Must have a value of NO_NAT. Protocol forwarding delivers packets while preserving the destination IP address of the forwarding rule referencing the target instance. Values: `NO_NAT`. |
| `network` | string | The URL of the network this target instance uses to forward traffic. If not specified, the traffic will be forwarded to the network that the default network interface belongs to. |
| `securityPolicy` | string | \[Output Only\] The resource URL for the security policy associated with this target instance. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `zone` | string | Output only. \[Output Only\] URL of the zone where the target instance resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `TargetInstance` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `instance` | string | A URL to the virtual machine instance that handles traffic for this target instance. When creating a target instance, you can provide the fully-qualified URL or a valid partial URL to the desired virtual machine. For example, the following are all valid URLs: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/instances/instance - projects/project/zones/zone/instances/instance - zones/zone/instances/instance |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#targetInstance for target instances. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `natPolicy` | string enum | Must have a value of NO_NAT. Protocol forwarding delivers packets while preserving the destination IP address of the forwarding rule referencing the target instance. Values: `NO_NAT`. |
| `network` | string | The URL of the network this target instance uses to forward traffic. If not specified, the traffic will be forwarded to the network that the default network interface belongs to. |
| `securityPolicy` | string | \[Output Only\] The resource URL for the security policy associated with this target instance. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `zone` | string | Output only. \[Output Only\] URL of the zone where the target instance resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `TargetInstance` (preview) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `instance` | string | A URL to the virtual machine instance that handles traffic for this target instance. When creating a target instance, you can provide the fully-qualified URL or a valid partial URL to the desired virtual machine. For example, the following are all valid URLs: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/instances/instance - projects/project/zones/zone/instances/instance - zones/zone/instances/instance |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#targetInstance for target instances. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `natPolicy` | string enum | Must have a value of NO_NAT. Protocol forwarding delivers packets while preserving the destination IP address of the forwarding rule referencing the target instance. Values: `NO_NAT`. |
| `network` | string | The URL of the network this target instance uses to forward traffic. If not specified, the traffic will be forwarded to the network that the default network interface belongs to. |
| `params` | TargetInstanceParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `securityPolicy` | string | \[Output Only\] The resource URL for the security policy associated with this target instance. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `zone` | string | Output only. \[Output Only\] URL of the zone where the target instance resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `TargetInstanceAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, TargetInstancesScopedList>` | A list of TargetInstance resources. |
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

### `TargetInstanceList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<TargetInstance>` (definitions by version: [`TargetInstance` (v1, beta)](#targetinstance), [`TargetInstance` (preview)](#targetinstance-preview), [`TargetInstance` (alpha)](#targetinstance-alpha)) | A list of TargetInstance resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetInstanceParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Tag keys/values directly bound to this resource. Tag keys and values have the same definition as resource manager tags. The field is allowed for INSERT only. The keys/values to set on the resource should be specified in either ID { : } or Namespaced format { : }. For example the following are valid inputs: \* {"tagKeys/333" : "tagValues/444", "tagKeys/123" : "tagValues/456"} \* {"123/environment" : "production", "345/abc" : "xyz"} Note: \* Invalid combinations of ID & namespaced format are not supported. For instance: {"123/environment" : "tagValues/444"} is invalid. \* Inconsistent format is not supported. For instance: {"tagKeys/333" : "tagValues/444", "123/env" : "prod"} is invalid. |

### `TargetInstancesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `targetInstances` | `array<TargetInstance>` (definitions by version: [`TargetInstance` (v1, beta)](#targetinstance), [`TargetInstance` (preview)](#targetinstance-preview), [`TargetInstance` (alpha)](#targetinstance-alpha)) | A list of target instances contained in this scope. |
| `warning` | object | Informational warning which replaces the list of addresses when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetPool` fields

| Field | Type | Description |
|---|---|---|
| `backupPool` | string | The server-defined URL for the resource. This field is applicable only when the containing target pool is serving a forwarding rule as the primary pool, and its failoverRatio field is properly set to a value between \[0, 1\]. backupPool and failoverRatio together define the fallback behavior of the primary target pool: if the ratio of the healthy instances in the primary pool is at or belowfailoverRatio, traffic arriving at the load-balanced IP will be directed to the backup pool. In case where failoverRatio and backupPool are not set, or all the instances in the backup pool are unhealthy, the traffic will be directed back to the primary pool in the "force" mode, where traffic will be spread to the healthy instances with the best effort, or to all instances when no instance is healthy. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `failoverRatio` | number (float) | This field is applicable only when the containing target pool is serving a forwarding rule as the primary pool (i.e., not as a backup pool to some other target pool). The value of the field must be in \[0, 1\]. If set, backupPool must also be set. They together define the fallback behavior of the primary target pool: if the ratio of the healthy instances in the primary pool is at or below this number, traffic arriving at the load-balanced IP will be directed to the backup pool. In case where failoverRatio is not set or all the instances in the backup pool are unhealthy, the traffic will be directed back to the primary pool in the "force" mode, where traffic will be spread to the healthy instances with the best effort, or to all instances when no instance is healthy. |
| `healthChecks` | `array<string>` | The URL of the HttpHealthCheck resource. A member instance in this pool is considered healthy if and only if the health checks pass. Only legacy HttpHealthChecks are supported. Only one health check may be specified. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `instances` | `array<string>` | A list of resource URLs to the virtual machine instances serving this pool. They must live in zones contained in the same region as this pool. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#targetPool for target pools. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `region` | string | Output only. \[Output Only\] URL of the region where the target pool resides. |
| `securityPolicy` | string | \[Output Only\] The resource URL for the security policy associated with this target pool. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `sessionAffinity` | string enum | Session affinity option, must be one of the following values: NONE: Connections from the same client IP may go to any instance in the pool. CLIENT_IP: Connections from the same client IP will go to the same instance in the pool while that instance remains healthy. CLIENT_IP_PROTO: Connections from the same client IP with the same IP protocol will go to the same instance in the pool while that instance remains healthy. Values: `CLIENT_IP`, `CLIENT_IP_NO_DESTINATION`, `CLIENT_IP_PORT_PROTO`, `CLIENT_IP_PROTO`, `GENERATED_COOKIE`, `HEADER_FIELD`, `HTTP_COOKIE`, `NONE`, `STRONG_COOKIE_AFFINITY`. |

### `TargetPool` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `backupPool` | string | The server-defined URL for the resource. This field is applicable only when the containing target pool is serving a forwarding rule as the primary pool, and its failoverRatio field is properly set to a value between \[0, 1\]. backupPool and failoverRatio together define the fallback behavior of the primary target pool: if the ratio of the healthy instances in the primary pool is at or belowfailoverRatio, traffic arriving at the load-balanced IP will be directed to the backup pool. In case where failoverRatio and backupPool are not set, or all the instances in the backup pool are unhealthy, the traffic will be directed back to the primary pool in the "force" mode, where traffic will be spread to the healthy instances with the best effort, or to all instances when no instance is healthy. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `failoverRatio` | number (float) | This field is applicable only when the containing target pool is serving a forwarding rule as the primary pool (i.e., not as a backup pool to some other target pool). The value of the field must be in \[0, 1\]. If set, backupPool must also be set. They together define the fallback behavior of the primary target pool: if the ratio of the healthy instances in the primary pool is at or below this number, traffic arriving at the load-balanced IP will be directed to the backup pool. In case where failoverRatio is not set or all the instances in the backup pool are unhealthy, the traffic will be directed back to the primary pool in the "force" mode, where traffic will be spread to the healthy instances with the best effort, or to all instances when no instance is healthy. |
| `healthChecks` | `array<string>` | The URL of the HttpHealthCheck resource. A member instance in this pool is considered healthy if and only if the health checks pass. Only legacy HttpHealthChecks are supported. Only one health check may be specified. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `instances` | `array<string>` | A list of resource URLs to the virtual machine instances serving this pool. They must live in zones contained in the same region as this pool. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#targetPool for target pools. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `region` | string | Output only. \[Output Only\] URL of the region where the target pool resides. |
| `securityPolicy` | string | \[Output Only\] The resource URL for the security policy associated with this target pool. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `sessionAffinity` | string enum | Session affinity option, must be one of the following values: NONE: Connections from the same client IP may go to any instance in the pool. CLIENT_IP: Connections from the same client IP will go to the same instance in the pool while that instance remains healthy. CLIENT_IP_PROTO: Connections from the same client IP with the same IP protocol will go to the same instance in the pool while that instance remains healthy. Values: `CLIENT_IP`, `CLIENT_IP_NO_DESTINATION`, `CLIENT_IP_PORT_PROTO`, `CLIENT_IP_PROTO`, `GENERATED_COOKIE`, `HEADER_FIELD`, `HTTP_COOKIE`, `NONE`, `STRONG_COOKIE_AFFINITY`. |

### `TargetPool` (preview) fields

| Field | Type | Description |
|---|---|---|
| `backupPool` | string | The server-defined URL for the resource. This field is applicable only when the containing target pool is serving a forwarding rule as the primary pool, and its failoverRatio field is properly set to a value between \[0, 1\]. backupPool and failoverRatio together define the fallback behavior of the primary target pool: if the ratio of the healthy instances in the primary pool is at or belowfailoverRatio, traffic arriving at the load-balanced IP will be directed to the backup pool. In case where failoverRatio and backupPool are not set, or all the instances in the backup pool are unhealthy, the traffic will be directed back to the primary pool in the "force" mode, where traffic will be spread to the healthy instances with the best effort, or to all instances when no instance is healthy. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `failoverRatio` | number (float) | This field is applicable only when the containing target pool is serving a forwarding rule as the primary pool (i.e., not as a backup pool to some other target pool). The value of the field must be in \[0, 1\]. If set, backupPool must also be set. They together define the fallback behavior of the primary target pool: if the ratio of the healthy instances in the primary pool is at or below this number, traffic arriving at the load-balanced IP will be directed to the backup pool. In case where failoverRatio is not set or all the instances in the backup pool are unhealthy, the traffic will be directed back to the primary pool in the "force" mode, where traffic will be spread to the healthy instances with the best effort, or to all instances when no instance is healthy. |
| `healthChecks` | `array<string>` | The URL of the HttpHealthCheck resource. A member instance in this pool is considered healthy if and only if the health checks pass. Only legacy HttpHealthChecks are supported. Only one health check may be specified. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `instances` | `array<string>` | A list of resource URLs to the virtual machine instances serving this pool. They must live in zones contained in the same region as this pool. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#targetPool for target pools. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | TargetPoolParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `region` | string | Output only. \[Output Only\] URL of the region where the target pool resides. |
| `securityPolicy` | string | \[Output Only\] The resource URL for the security policy associated with this target pool. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `sessionAffinity` | string enum | Session affinity option, must be one of the following values: NONE: Connections from the same client IP may go to any instance in the pool. CLIENT_IP: Connections from the same client IP will go to the same instance in the pool while that instance remains healthy. CLIENT_IP_PROTO: Connections from the same client IP with the same IP protocol will go to the same instance in the pool while that instance remains healthy. Values: `CLIENT_IP`, `CLIENT_IP_NO_DESTINATION`, `CLIENT_IP_PORT_PROTO`, `CLIENT_IP_PROTO`, `GENERATED_COOKIE`, `HEADER_FIELD`, `HTTP_COOKIE`, `NONE`, `STRONG_COOKIE_AFFINITY`. |

### `TargetPoolAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, TargetPoolsScopedList>` | A list of TargetPool resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#targetPoolAggregatedList for aggregated lists of target pools. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetPoolInstanceHealth` fields

| Field | Type | Description |
|---|---|---|
| `healthStatus` | `array<HealthStatus>` | — |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#targetPoolInstanceHealth when checking the health of an instance. |

### `TargetPoolList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<TargetPool>` (definitions by version: [`TargetPool` (v1, beta)](#targetpool), [`TargetPool` (preview)](#targetpool-preview), [`TargetPool` (alpha)](#targetpool-alpha)) | A list of TargetPool resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#targetPoolList for lists of target pools. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetPoolParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Tag keys/values directly bound to this resource. Tag keys and values have the same definition as resource manager tags. The field is allowed for INSERT only. The keys/values to set on the resource should be specified in either ID { : } or Namespaced format { : }. For example the following are valid inputs: \* {"tagKeys/333" : "tagValues/444", "tagKeys/123" : "tagValues/456"} \* {"123/environment" : "production", "345/abc" : "xyz"} Note: \* Invalid combinations of ID & namespaced format are not supported. For instance: {"123/environment" : "tagValues/444"} is invalid. \* Inconsistent format is not supported. For instance: {"tagKeys/333" : "tagValues/444", "123/env" : "prod"} is invalid. |

### `TargetPoolsAddHealthCheckRequest` fields

| Field | Type | Description |
|---|---|---|
| `healthChecks` | `array<HealthCheckReference>` | The HttpHealthCheck to add to the target pool. |

### `TargetPoolsAddInstanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<InstanceReference>` | A full or partial URL to an instance to add to this target pool. This can be a full or partial URL. For example, the following are valid URLs: - https://www.googleapis.com/compute/v1/projects/project-id/zones/zone/instances/instance-name - projects/project-id/zones/zone/instances/instance-name - zones/zone/instances/instance-name |

### `TargetPoolsRemoveHealthCheckRequest` fields

| Field | Type | Description |
|---|---|---|
| `healthChecks` | `array<HealthCheckReference>` | Health check URL to be removed. This can be a full or valid partial URL. For example, the following are valid URLs: - https://www.googleapis.com/compute/beta/projects/project/global/httpHealthChecks/health-check - projects/project/global/httpHealthChecks/health-check - global/httpHealthChecks/health-check |

### `TargetPoolsRemoveInstanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<InstanceReference>` | URLs of the instances to be removed from target pool. |

### `TargetPoolsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `targetPools` | `array<TargetPool>` (definitions by version: [`TargetPool` (v1, beta)](#targetpool), [`TargetPool` (preview)](#targetpool-preview), [`TargetPool` (alpha)](#targetpool-alpha)) | A list of target pools contained in this scope. |
| `warning` | object | Informational warning which replaces the list of addresses when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetReference` fields

| Field | Type | Description |
|---|---|---|
| `target` | string | — |

### `TargetSslProxiesSetBackendServiceRequest` fields

| Field | Type | Description |
|---|---|---|
| `service` | string | The URL of the new BackendService resource for the targetSslProxy. |

### `TargetSslProxiesSetCertificateMapRequest` fields

| Field | Type | Description |
|---|---|---|
| `certificateMap` | string | URL of the Certificate Map to associate with this TargetSslProxy. Accepted format is//certificatemanager.googleapis.com/projects/{project}/locations/{location}/certificateMaps/{resourceName}. |

### `TargetSslProxiesSetProxyHeaderRequest` fields

| Field | Type | Description |
|---|---|---|
| `proxyHeader` | string enum | The new type of proxy header to append before sending data to the backend. NONE or PROXY_V1 are allowed. Values: `NONE`, `PROXY_V1`. |

### `TargetSslProxiesSetSslCertificatesRequest` fields

| Field | Type | Description |
|---|---|---|
| `sslCertificates` | `array<string>` | New set of URLs to SslCertificate resources to associate with this TargetSslProxy. At least one SSL certificate must be specified. Currently, you may specify up to 15 SSL certificates. |

### `TargetSslProxy` fields

| Field | Type | Description |
|---|---|---|
| `certificateMap` | string | URL of a certificate map that identifies a certificate map associated with the given target proxy. This field can only be set for global target proxies. If set, sslCertificates will be ignored. Accepted format is//certificatemanager.googleapis.com/projects/{project}/locations/{location}/certificateMaps/{resourceName}. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#targetSslProxy for target SSL proxies. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `proxyHeader` | string enum | Specifies the type of proxy header to append before sending data to the backend, either NONE or PROXY_V1. The default is NONE. Values: `NONE`, `PROXY_V1`. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `service` | string | URL to the BackendService resource. |
| `sslCertificates` | `array<string>` | URLs to SslCertificate resources that are used to authenticate connections to Backends. At least one SSL certificate must be specified. Currently, you may specify up to 15 SSL certificates. sslCertificates do not apply when the load balancing scheme is set to INTERNAL_SELF_MANAGED. |
| `sslPolicy` | string | URL of SslPolicy resource that will be associated with the TargetSslProxy resource. If not set, the TargetSslProxy resource will not have any SSL policy configured. |

### `TargetSslProxyList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<TargetSslProxy>` | A list of TargetSslProxy resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetTcpProxiesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `targetTcpProxies` | `array<TargetTcpProxy>` | A list of TargetTcpProxies contained in this scope. |
| `warning` | object | Informational warning which replaces the list of backend services when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetTcpProxiesSetBackendServiceRequest` fields

| Field | Type | Description |
|---|---|---|
| `service` | string | The URL of the new BackendService resource for the targetTcpProxy. |

### `TargetTcpProxiesSetProxyHeaderRequest` fields

| Field | Type | Description |
|---|---|---|
| `proxyHeader` | string enum | The new type of proxy header to append before sending data to the backend. NONE or PROXY_V1 are allowed. Values: `NONE`, `PROXY_V1`. |

### `TargetTcpProxy` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#targetTcpProxy for target TCP proxies. |
| `loadBalancingScheme` | string enum | Specifies the type of load balancing scheme used by this target proxy. Values: `EXTERNAL`, `EXTERNAL_MANAGED`, `INTERNAL_MANAGED`, `LOAD_BALANCING_SCHEME_UNSPECIFIED`. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `proxyBind` | boolean | This field only applies when the forwarding rule that references this target proxy has a loadBalancingScheme set toINTERNAL_SELF_MANAGED. When this field is set to true, Envoy proxies set up inbound traffic interception and bind to the IP address and port specified in the forwarding rule. This is generally useful when using Traffic Director to configure Envoy as a gateway or middle proxy (in other words, not a sidecar proxy). The Envoy proxy listens for inbound requests and handles requests when it receives them. The default is false. |
| `proxyHeader` | string enum | Specifies the type of proxy header to append before sending data to the backend, either NONE or PROXY_V1. The default is NONE. Values: `NONE`, `PROXY_V1`. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional TCP proxy resides. This field is not applicable to global TCP proxy. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `service` | string | URL to the BackendService resource. |

### `TargetTcpProxyAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, TargetTcpProxiesScopedList>` | A list of TargetTcpProxiesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#targetTcpProxyAggregatedList for lists of Target TCP Proxies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetTcpProxyList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<TargetTcpProxy>` | A list of TargetTcpProxy resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetVpnGateway` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `forwardingRules` | `array<string>` | \[Output Only\] A list of URLs to the ForwardingRule resources. ForwardingRules are created usingcompute.forwardingRules.insert and associated with a VPN gateway. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#targetVpnGateway for target VPN gateways. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this TargetVpnGateway, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a TargetVpnGateway. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `network` | string | URL of the network to which this VPN gateway is attached. Provided by the client when the VPN gateway is created. |
| `params` | TargetVpnGatewayParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `region` | string | \[Output Only\] URL of the region where the target VPN gateway resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `status` | string enum | \[Output Only\] The status of the VPN gateway, which can be one of the following: CREATING, READY, FAILED, or DELETING. Values: `CREATING`, `DELETING`, `FAILED`, `READY`. |
| `tunnels` | `array<string>` | \[Output Only\] A list of URLs to VpnTunnel resources. VpnTunnels are created using the compute.vpntunnels.insert method and associated with a VPN gateway. |

### `TargetVpnGatewayAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, TargetVpnGatewaysScopedList>` | A list of TargetVpnGateway resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#targetVpnGateway for target VPN gateways. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetVpnGatewayList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<TargetVpnGateway>` | A list of TargetVpnGateway resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#targetVpnGateway for target VPN gateways. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetVpnGatewayParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Tag keys/values directly bound to this resource. Tag keys and values have the same definition as resource manager tags. The field is allowed for INSERT only. The keys/values to set on the resource should be specified in either ID { : } or Namespaced format { : }. For example the following are valid inputs: \* {"tagKeys/333" : "tagValues/444", "tagKeys/123" : "tagValues/456"} \* {"123/environment" : "production", "345/abc" : "xyz"} Note: \* Invalid combinations of ID & namespaced format is not supported. For instance: {"123/environment" : "tagValues/444"} is invalid. \* Inconsistent format is not supported. For instance: {"tagKeys/333" : "tagValues/444", "123/env" : "prod"} is invalid. |

### `TargetVpnGatewaysScopedList` fields

| Field | Type | Description |
|---|---|---|
| `targetVpnGateways` | `array<TargetVpnGateway>` | \[Output Only\] A list of target VPN gateways contained in this scope. |
| `warning` | object | \[Output Only\] Informational warning which replaces the list of addresses when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TestFailure` fields

| Field | Type | Description |
|---|---|---|
| `actualOutputUrl` | string | The actual output URL evaluated by a load balancer containing the scheme, host, path and query parameters. |
| `actualRedirectResponseCode` | integer (int32) | Actual HTTP status code for rule with `urlRedirect` calculated by load balancer |
| `actualService` | string | BackendService or BackendBucket returned by load balancer. |
| `expectedOutputUrl` | string | The expected output URL evaluated by a load balancer containing the scheme, host, path and query parameters. |
| `expectedRedirectResponseCode` | integer (int32) | Expected HTTP status code for rule with `urlRedirect` calculated by load balancer |
| `expectedService` | string | Expected BackendService or BackendBucket resource the given URL should be mapped to. |
| `headers` | `array<UrlMapTestHeader>` | HTTP headers of the request. |
| `host` | string | Host portion of the URL. |
| `path` | string | Path portion including query parameters in the URL. |

### `TestPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the 'resource'. Permissions with wildcards (such as '\*' or 'storage.\*') are not allowed. |

### `TestPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of `TestPermissionsRequest.permissions` that the caller is allowed. |

### `TimeZone` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | IANA Time Zone Database time zone. For example "America/New_York". |
| `version` | string | Optional. IANA Time Zone Database version number. For example "2019a". |

### `TlsCertificateContext` fields

| Field | Type | Description |
|---|---|---|
| `certificatePaths` | TlsCertificatePaths | Specifies the certificate and private key paths. This field is applicable only if tlsCertificateSource is set to USE_PATH. |
| `certificateSource` | string enum | Defines how TLS certificates are obtained. Values: `INVALID`, `USE_PATH`, `USE_SDS`. |
| `sdsConfig` | SdsConfig | Specifies the config to retrieve certificates through SDS. This field is applicable only if tlsCertificateSource is set to USE_SDS. |

### `TlsCertificatePaths` fields

| Field | Type | Description |
|---|---|---|
| `certificatePath` | string | The path to the file holding the client or server TLS certificate to use. |
| `privateKeyPath` | string | The path to the file holding the client or server private key. |

### `TlsContext` fields

| Field | Type | Description |
|---|---|---|
| `certificateContext` | TlsCertificateContext | Defines the mechanism to obtain the client or server certificate. |
| `validationContext` | TlsValidationContext | Defines the mechanism to obtain the Certificate Authority certificate to validate the client/server certificate. If omitted, the proxy will not validate the server or client certificate. |

### `TlsValidationContext` fields

| Field | Type | Description |
|---|---|---|
| `certificatePath` | string | The path to the file holding the CA certificate to validate the client or server certificate. |
| `sdsConfig` | SdsConfig | Specifies the config to retrieve certificates through SDS. This field is applicable only if tlsCertificateSource is set to USE_SDS. |
| `validationSource` | string enum | Defines how TLS certificates are obtained. Values: `INVALID`, `USE_PATH`, `USE_SDS`. |

### `UDPHealthCheck` fields

| Field | Type | Description |
|---|---|---|
| `port` | integer (int32) | The UDP port number to which the health check prober sends packets. Valid values are 1 through 65535. |
| `portName` | string | Not supported. |
| `request` | string | Raw data of request to send in payload of UDP packet. It is an error if this is empty. The request data can only be ASCII. |
| `response` | string | The bytes to match against the beginning of the response data. It is an error if this is empty. The response data can only be ASCII. |

### `Uint128` fields

| Field | Type | Description |
|---|---|---|
| `high` | string (uint64) | — |
| `low` | string (uint64) | — |

### `UpcomingMaintenance` fields

| Field | Type | Description |
|---|---|---|
| `canReschedule` | boolean | Indicates if the maintenance can be customer triggered. |
| `latestWindowStartTime` | string | The latest time for the planned maintenance window to start. This timestamp value is in RFC3339 text format. |
| `maintenanceOnShutdown` | boolean | Indicates whether the UpcomingMaintenance will be triggered on VM shutdown. |
| `maintenanceReasons` | `array<string enum>` | The reasons for the maintenance. Only valid for vms. Values: `FAILURE_CUSTOMER_REPORTED`, `FAILURE_DISK`, `FAILURE_GPU`, `FAILURE_GPU_MULTIPLE_FAULTY_HOSTS_CUSTOMER_REPORTED`, `FAILURE_GPU_NVLINK_SWITCH_CUSTOMER_REPORTED`, `FAILURE_GPU_TEMPERATURE`, `FAILURE_GPU_XID`, `FAILURE_INFRA`, `FAILURE_INTERFACE`, `FAILURE_MEMORY`, `FAILURE_NETWORK`, `FAILURE_NVLINK`, `FAILURE_REDUNDANT_HARDWARE_FAULT`, `FAILURE_TPU`, `INFRASTRUCTURE_RELOCATION`, `MAINTENANCE_REASON_UNKNOWN`, `PLANNED_NETWORK_UPDATE`, `PLANNED_UPDATE`. |
| `maintenanceStatus` | string enum | — Values: `ONGOING`, `PENDING`, `UNKNOWN`. |
| `type` | string enum | Defines the type of maintenance. Values: `MULTIPLE`, `SCHEDULED`, `UNKNOWN_TYPE`, `UNSCHEDULED`. |
| `windowEndTime` | string | The time by which the maintenance disruption will be completed. This timestamp value is in RFC3339 text format. |
| `windowStartTime` | string | The current start time of the maintenance window. This timestamp value is in RFC3339 text format. |

### `UpcomingMaintenance` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `canReschedule` | boolean | Indicates if the maintenance can be customer triggered. |
| `date` | string | \[Output Only\] The date when the maintenance will take place. This value is inRFC3339 text format. DEPRECATED: Use window_start_time instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `windowStartTime` (`window_start_time` in the description). |
| `latestWindowStartTime` | string | The latest time for the planned maintenance window to start. This timestamp value is in RFC3339 text format. |
| `maintenanceMethod` | string enum | Output only. Maintenance method for the upcoming maintenance. Values: `LIVE_UPDATE`, `MAINTENANCE_METHOD_UNSPECIFIED`, `TERMINATION`. |
| `maintenanceOnShutdown` | boolean | Indicates whether the UpcomingMaintenance will be triggered on VM shutdown. |
| `maintenanceReasons` | `array<string enum>` | The reasons for the maintenance. Only valid for vms. Values: `FAILURE_DISK`, `FAILURE_GPU`, `FAILURE_GPU_MULTIPLE_FAULTY_HOSTS_CUSTOMER_REPORTED`, `FAILURE_GPU_NVLINK_SWITCH_CUSTOMER_REPORTED`, `FAILURE_GPU_TEMPERATURE`, `FAILURE_GPU_XID`, `FAILURE_INFRA`, `FAILURE_INTERFACE`, `FAILURE_MEMORY`, `FAILURE_NETWORK`, `FAILURE_NVLINK`, `FAILURE_REDUNDANT_HARDWARE_FAULT`, `FAILURE_TPU`, `INFRASTRUCTURE_RELOCATION`, `MAINTENANCE_REASON_UNKNOWN`, `PLANNED_NETWORK_UPDATE`, `PLANNED_UPDATE`. |
| `maintenanceStatus` | string enum | — Values: `ONGOING`, `PENDING`, `UNKNOWN`. |
| `startTimeWindow` | UpcomingMaintenanceTimeWindow | \[Output Only\] The start time window of the maintenance disruption. DEPRECATED: Use window_start_time instead. TimeWindow is a container for two strings that represent timestamps in "yyyy-MM-dd'T'HH:mm:ssZ" text format. REST JSON field name of the replacement (a separate field with its own type; see its row): `windowStartTime` (`window_start_time` in the description). |
| `time` | string | \[Output Only\] The time when the maintenance will take place. This value is inRFC3339 text format. DEPRECATED: Use window_start_time instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `windowStartTime` (`window_start_time` in the description). |
| `type` | string enum | Defines the type of maintenance. Values: `MULTIPLE`, `SCHEDULED`, `UNKNOWN_TYPE`, `UNSCHEDULED`. |
| `windowEndTime` | string | The time by which the maintenance disruption will be completed. This timestamp value is in RFC3339 text format. |
| `windowStartTime` | string | The current start time of the maintenance window. This timestamp value is in RFC3339 text format. |

### `UpcomingMaintenance` (beta) fields

| Field | Type | Description |
|---|---|---|
| `canReschedule` | boolean | Indicates if the maintenance can be customer triggered. |
| `latestWindowStartTime` | string | The latest time for the planned maintenance window to start. This timestamp value is in RFC3339 text format. |
| `maintenanceOnShutdown` | boolean | Indicates whether the UpcomingMaintenance will be triggered on VM shutdown. |
| `maintenanceReasons` | `array<string enum>` | The reasons for the maintenance. Only valid for vms. Values: `FAILURE_DISK`, `FAILURE_GPU`, `FAILURE_GPU_MULTIPLE_FAULTY_HOSTS_CUSTOMER_REPORTED`, `FAILURE_GPU_NVLINK_SWITCH_CUSTOMER_REPORTED`, `FAILURE_GPU_TEMPERATURE`, `FAILURE_GPU_XID`, `FAILURE_INFRA`, `FAILURE_INTERFACE`, `FAILURE_MEMORY`, `FAILURE_NETWORK`, `FAILURE_NVLINK`, `FAILURE_REDUNDANT_HARDWARE_FAULT`, `FAILURE_TPU`, `INFRASTRUCTURE_RELOCATION`, `MAINTENANCE_REASON_UNKNOWN`, `PLANNED_NETWORK_UPDATE`, `PLANNED_UPDATE`. |
| `maintenanceStatus` | string enum | — Values: `ONGOING`, `PENDING`, `UNKNOWN`. |
| `type` | string enum | Defines the type of maintenance. Values: `MULTIPLE`, `SCHEDULED`, `UNKNOWN_TYPE`, `UNSCHEDULED`. |
| `windowEndTime` | string | The time by which the maintenance disruption will be completed. This timestamp value is in RFC3339 text format. |
| `windowStartTime` | string | The current start time of the maintenance window. This timestamp value is in RFC3339 text format. |

### `UpcomingMaintenanceTimeWindow` fields

| Field | Type | Description |
|---|---|---|
| `earliest` | string | — |
| `latest` | string | — |

### `UrlMap` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `defaultCustomErrorResponsePolicy` | CustomErrorResponsePolicy | defaultCustomErrorResponsePolicy specifies how the Load Balancer returns error responses when BackendServiceorBackendBucket responds with an error. This policy takes effect at the load balancer level and applies only when no policy has been defined for the error code at lower levels like PathMatcher, RouteRule and PathRule within this UrlMap. For example, consider a UrlMap with the following configuration: - defaultCustomErrorResponsePolicy containing policies for responding to 5xx and 4xx errors - A PathMatcher configured for \*.example.com has defaultCustomErrorResponsePolicy for 4xx. If a request for http://www.example.com/ encounters a404, the policy inpathMatcher.defaultCustomErrorResponsePolicy will be enforced. When the request for http://www.example.com/ encounters a502, the policy inUrlMap.defaultCustomErrorResponsePolicy will be enforced. When a request that does not match any host in \*.example.com such as http://www.myotherexample.com/, encounters a404, UrlMap.defaultCustomErrorResponsePolicy takes effect. When used in conjunction withdefaultRouteAction.retryPolicy, retries take precedence. Only once all retries are exhausted, thedefaultCustomErrorResponsePolicy is applied. While attempting a retry, if load balancer is successful in reaching the service, the defaultCustomErrorResponsePolicy is ignored and the response from the service is returned to the client. defaultCustomErrorResponsePolicy is supported only for global external Application Load Balancers. |
| `defaultRouteAction` | HttpRouteAction (definition for this version: [`HttpRouteAction` (v1, beta, alpha)](./compute-5.md#httprouteaction)) | defaultRouteAction takes effect when none of the hostRules match. The load balancer performs advanced routing actions, such as URL rewrites and header transformations, before forwarding the request to the selected backend. Only one of defaultUrlRedirect, defaultService or defaultRouteAction.weightedBackendService can be set. URL maps for classic Application Load Balancers only support the urlRewrite action within defaultRouteAction. defaultRouteAction has no effect when the URL map is bound to a target gRPC proxy that has the validateForProxyless field set to true. |
| `defaultService` | string | The full or partial URL of the defaultService resource to which traffic is directed if none of the hostRules match. If defaultRouteAction is also specified, advanced routing actions, such as URL rewrites, take effect before sending the request to the backend. Only one of defaultUrlRedirect, defaultService or defaultRouteAction.weightedBackendService can be set. defaultService has no effect when the URL map is bound to a target gRPC proxy that has the validateForProxyless field set to true. |
| `defaultUrlRedirect` | HttpRedirectAction | When none of the specified hostRules match, the request is redirected to a URL specified by defaultUrlRedirect. Only one of defaultUrlRedirect, defaultService or defaultRouteAction.weightedBackendService can be set. Not supported when the URL map is bound to a target gRPC proxy. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field is ignored when inserting a UrlMap. An up-to-date fingerprint must be provided in order to update the UrlMap, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a UrlMap. |
| `headerAction` | HttpHeaderAction | Specifies changes to request and response headers that need to take effect for the selected backendService. The headerAction specified here take effect afterheaderAction specified under pathMatcher. headerAction is not supported for load balancers that have their loadBalancingScheme set to EXTERNAL. Not supported when the URL map is bound to a target gRPC proxy that has validateForProxyless field set to true. |
| `hostRules` | `array<HostRule>` | The list of host rules to use against the URL. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#urlMaps for url maps. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `pathMatchers` | `array<PathMatcher>` | The list of named PathMatchers to use against the URL. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional URL map resides. This field is not applicable to global URL maps. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `status` | UrlMapStatus | Output only. \[Output Only\] The status of the URL map. |
| `tests` | `array<UrlMapTest>` (definitions by version: [`UrlMapTest` (v1, preview, beta)](#urlmaptest), [`UrlMapTest` (alpha)](#urlmaptest-alpha)) | The list of expected URL mapping tests. Request to update theUrlMap succeeds only if all test cases pass. You can specify a maximum of 100 tests per UrlMap. Not supported when the URL map is bound to a target gRPC proxy that has validateForProxyless field set to true. |

### `UrlMap` (preview) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `defaultCustomErrorResponsePolicy` | CustomErrorResponsePolicy | defaultCustomErrorResponsePolicy specifies how the Load Balancer returns error responses when BackendServiceorBackendBucket responds with an error. This policy takes effect at the load balancer level and applies only when no policy has been defined for the error code at lower levels like PathMatcher, RouteRule and PathRule within this UrlMap. For example, consider a UrlMap with the following configuration: - defaultCustomErrorResponsePolicy containing policies for responding to 5xx and 4xx errors - A PathMatcher configured for \*.example.com has defaultCustomErrorResponsePolicy for 4xx. If a request for http://www.example.com/ encounters a404, the policy inpathMatcher.defaultCustomErrorResponsePolicy will be enforced. When the request for http://www.example.com/ encounters a502, the policy inUrlMap.defaultCustomErrorResponsePolicy will be enforced. When a request that does not match any host in \*.example.com such as http://www.myotherexample.com/, encounters a404, UrlMap.defaultCustomErrorResponsePolicy takes effect. When used in conjunction withdefaultRouteAction.retryPolicy, retries take precedence. Only once all retries are exhausted, thedefaultCustomErrorResponsePolicy is applied. While attempting a retry, if load balancer is successful in reaching the service, the defaultCustomErrorResponsePolicy is ignored and the response from the service is returned to the client. defaultCustomErrorResponsePolicy is supported only for global external Application Load Balancers. |
| `defaultRouteAction` | HttpRouteAction (definition for this version: [`HttpRouteAction` (preview)](./compute-5.md#httprouteaction-preview)) | defaultRouteAction takes effect when none of the hostRules match. The load balancer performs advanced routing actions, such as URL rewrites and header transformations, before forwarding the request to the selected backend. Only one of defaultUrlRedirect, defaultService or defaultRouteAction.weightedBackendService can be set. URL maps for classic Application Load Balancers only support the urlRewrite action within defaultRouteAction. defaultRouteAction has no effect when the URL map is bound to a target gRPC proxy that has the validateForProxyless field set to true. |
| `defaultService` | string | The full or partial URL of the defaultService resource to which traffic is directed if none of the hostRules match. If defaultRouteAction is also specified, advanced routing actions, such as URL rewrites, take effect before sending the request to the backend. Only one of defaultUrlRedirect, defaultService or defaultRouteAction.weightedBackendService can be set. defaultService has no effect when the URL map is bound to a target gRPC proxy that has the validateForProxyless field set to true. |
| `defaultUrlRedirect` | HttpRedirectAction | When none of the specified hostRules match, the request is redirected to a URL specified by defaultUrlRedirect. Only one of defaultUrlRedirect, defaultService or defaultRouteAction.weightedBackendService can be set. Not supported when the URL map is bound to a target gRPC proxy. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field is ignored when inserting a UrlMap. An up-to-date fingerprint must be provided in order to update the UrlMap, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a UrlMap. |
| `headerAction` | HttpHeaderAction | Specifies changes to request and response headers that need to take effect for the selected backendService. The headerAction specified here take effect afterheaderAction specified under pathMatcher. headerAction is not supported for load balancers that have their loadBalancingScheme set to EXTERNAL. Not supported when the URL map is bound to a target gRPC proxy that has validateForProxyless field set to true. |
| `hostRules` | `array<HostRule>` | The list of host rules to use against the URL. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#urlMaps for url maps. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `pathMatchers` | `array<PathMatcher>` | The list of named PathMatchers to use against the URL. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional URL map resides. This field is not applicable to global URL maps. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `tests` | `array<UrlMapTest>` (definition for this version: [`UrlMapTest` (v1, preview, beta)](#urlmaptest)) | The list of expected URL mapping tests. Request to update theUrlMap succeeds only if all test cases pass. You can specify a maximum of 100 tests per UrlMap. Not supported when the URL map is bound to a target gRPC proxy that has validateForProxyless field set to true. |

### `UrlMapList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<UrlMap>` (definitions by version: [`UrlMap` (v1, beta, alpha)](#urlmap), [`UrlMap` (preview)](#urlmap-preview)) | A list of UrlMap resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `UrlMapQuotaUsage` fields

| Field | Type | Description |
|---|---|---|
| `forwardingRules` | integer (int32) | Output only. The number of forwarding rules that uses this UrlMap. |
| `units` | string (int64) | Output only. The number of quota units calculated for this UrlMap. |

### `UrlMapReference` fields

| Field | Type | Description |
|---|---|---|
| `urlMap` | string | — |

### `UrlMapStatus` fields

| Field | Type | Description |
|---|---|---|
| `quotaUsage` | UrlMapQuotaUsage | Output only. Summary of quota usage for given UrlMap. |

### `UrlMapTest` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of this test case. |
| `expectedOutputUrl` | string | The expected output URL evaluated by the load balancer containing the scheme, host, path and query parameters. For rules that forward requests to backends, the test passes only whenexpectedOutputUrl matches the request forwarded by the load balancer to backends. For rules with urlRewrite, the test verifies that the forwarded request matcheshostRewrite and pathPrefixRewrite in theurlRewrite action. When service is specified,expectedOutputUrl\`s scheme is ignored. For rules with urlRedirect, the test passes only ifexpectedOutputUrl matches the URL in the load balancer's redirect response. If urlRedirect specifieshttps_redirect, the test passes only if the scheme inexpectedOutputUrl is also set to HTTPS. If urlRedirect specifies strip_query, the test passes only if expectedOutputUrl does not contain any query parameters. expectedOutputUrl is optional whenservice is specified. |
| `expectedRedirectResponseCode` | integer (int32) | For rules with urlRedirect, the test passes only ifexpectedRedirectResponseCode matches the HTTP status code in load balancer's redirect response. expectedRedirectResponseCode cannot be set whenservice is set. |
| `headers` | `array<UrlMapTestHeader>` | HTTP headers for this request. If headers contains a host header, then host must also match the header value. |
| `host` | string | Host portion of the URL. If headers contains a host header, then host must also match the header value. |
| `path` | string | Path portion of the URL. |
| `service` | string | Expected BackendService or BackendBucket resource the given URL should be mapped to. The service field cannot be set if expectedRedirectResponseCode is set. |

### `UrlMapTest` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `backendServiceWeight` | integer (uint32) | The weight to use for the supplied host and path when using advanced routing rules that involve traffic splitting. |
| `description` | string | Description of this test case. |
| `expectedOutputUrl` | string | The expected output URL evaluated by the load balancer containing the scheme, host, path and query parameters. For rules that forward requests to backends, the test passes only whenexpectedOutputUrl matches the request forwarded by the load balancer to backends. For rules with urlRewrite, the test verifies that the forwarded request matcheshostRewrite and pathPrefixRewrite in theurlRewrite action. When service is specified,expectedOutputUrl\`s scheme is ignored. For rules with urlRedirect, the test passes only ifexpectedOutputUrl matches the URL in the load balancer's redirect response. If urlRedirect specifieshttps_redirect, the test passes only if the scheme inexpectedOutputUrl is also set to HTTPS. If urlRedirect specifies strip_query, the test passes only if expectedOutputUrl does not contain any query parameters. expectedOutputUrl is optional whenservice is specified. |
| `expectedRedirectResponseCode` | integer (int32) | For rules with urlRedirect, the test passes only ifexpectedRedirectResponseCode matches the HTTP status code in load balancer's redirect response. expectedRedirectResponseCode cannot be set whenservice is set. |
| `expectedUrlRedirect` | string | The expected URL that should be redirected to for the host and path being tested. \[Deprecated\] This field is deprecated. Use expected_output_url instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `expectedOutputUrl` (`expected_output_url` in the description). |
| `headers` | `array<UrlMapTestHeader>` | HTTP headers for this request. If headers contains a host header, then host must also match the header value. |
| `host` | string | Host portion of the URL. If headers contains a host header, then host must also match the header value. |
| `path` | string | Path portion of the URL. |
| `service` | string | Expected BackendService or BackendBucket resource the given URL should be mapped to. The service field cannot be set if expectedRedirectResponseCode is set. |

### `UrlMapTestHeader` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Header name. |
| `value` | string | Header value. |

### `UrlMapValidationResult` fields

| Field | Type | Description |
|---|---|---|
| `loadErrors` | `array<string>` | — |
| `loadSucceeded` | boolean | Whether the given UrlMap can be successfully loaded. If false, 'loadErrors' indicates the reasons. |
| `quotaUsage` | UrlMapQuotaUsage | Output only. Summary of quota usage for given UrlMap. |
| `testFailures` | `array<TestFailure>` | — |
| `testPassed` | boolean | If successfully loaded, this field indicates whether the test passed. If false, 'testFailures's indicate the reason of failure. |

### `UrlMapValidationResult` (preview) fields

| Field | Type | Description |
|---|---|---|
| `loadErrors` | `array<string>` | — |
| `loadSucceeded` | boolean | Whether the given UrlMap can be successfully loaded. If false, 'loadErrors' indicates the reasons. |
| `testFailures` | `array<TestFailure>` | — |
| `testPassed` | boolean | If successfully loaded, this field indicates whether the test passed. If false, 'testFailures's indicate the reason of failure. |

### `UrlMapsAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, UrlMapsScopedList>` | A list of UrlMapsScopedList resources. |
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

### `UrlMapsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `urlMaps` | `array<UrlMap>` (definitions by version: [`UrlMap` (v1, beta, alpha)](./compute-14.md#urlmap), [`UrlMap` (preview)](./compute-14.md#urlmap-preview)) | A list of UrlMaps contained in this scope. |
| `warning` | object | Informational warning which replaces the list of backend services when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `UrlMapsValidateRequest` fields

| Field | Type | Description |
|---|---|---|
| `loadBalancingSchemes` | `array<string enum>` | Specifies the load balancer type(s) this validation request is for. UseEXTERNAL_MANAGED for global external Application Load Balancers and regional external Application Load Balancers. Use EXTERNAL for classic Application Load Balancers. Use INTERNAL_MANAGED for internal Application Load Balancers. For more information, refer to Choosing a load balancer. If unspecified, the load balancing scheme will be inferred from the backend service resources this URL map references. If that can not be inferred (for example, this URL map only references backend buckets, or this Url map is for rewrites and redirects only and doesn't reference any backends),EXTERNAL will be used as the default type. If specified, the scheme(s) must not conflict with the load balancing scheme of the backend service resources this Url map references. Values: `EXTERNAL`, `EXTERNAL_MANAGED`, `LOAD_BALANCING_SCHEME_UNSPECIFIED`. |
| `resource` | UrlMap (definitions by version: [`UrlMap` (v1, beta, alpha)](./compute-14.md#urlmap), [`UrlMap` (preview)](./compute-14.md#urlmap-preview)) | Content of the UrlMap to be validated. |

### `UrlMapsValidateResponse` fields

| Field | Type | Description |
|---|---|---|
| `result` | UrlMapValidationResult (definitions by version: [`UrlMapValidationResult` (v1, beta, alpha)](./compute-14.md#urlmapvalidationresult), [`UrlMapValidationResult` (preview)](./compute-14.md#urlmapvalidationresult-preview)) | — |

### `UrlRewrite` fields

| Field | Type | Description |
|---|---|---|
| `hostRewrite` | string | Before forwarding the request to the selected service, the request's host header is replaced with contents of hostRewrite. The value must be from 1 to 255 characters. |
| `pathPrefixRewrite` | string | Before forwarding the request to the selected backend service, the matching portion of the request's path is replaced bypathPrefixRewrite. The value must be from 1 to 1024 characters. |
| `pathTemplateRewrite` | string | If specified, the pattern rewrites the URL path (based on the :path header) using the HTTP template syntax. A corresponding path_template_match must be specified. Any template variables must exist in the path_template_match field. - -At least one variable must be specified in the path_template_match field - You can omit variables from the rewritten URL - The \* and \*\* operators cannot be matched unless they have a corresponding variable name - e.g. {format=\*} or {var=\*\*}. For example, a path_template_match of /static/{format=\*\*} could be rewritten as /static/content/{format} to prefix/content to the URL. Variables can also be re-ordered in a rewrite, so that /{country}/{format}/{suffix=\*\*} can be rewritten as /content/{format}/{country}/{suffix}. At least one non-empty routeRules\[\].matchRules\[\].path_template_match is required. Only one of path_prefix_rewrite orpath_template_rewrite may be specified. |
| `regexRewrite` | RegexRewrite | The regex rewrite to be applied to the URL. Only one ofpathPrefixRewrite, pathTemplateRewrite, orregexRewrite may be specified. |

### `UsableSubnetwork` fields

| Field | Type | Description |
|---|---|---|
| `externalIpv6Prefix` | string | Output only. \[Output Only\] The external IPv6 address range that is assigned to this subnetwork. |
| `internalIpv6Prefix` | string | Output only. \[Output Only\] The internal IPv6 address range that is assigned to this subnetwork. |
| `ipCidrRange` | string | The range of internal addresses that are owned by this subnetwork. |
| `ipv6AccessType` | string enum | The access type of IPv6 address this subnet holds. It's immutable and can only be specified during creation or the first time the subnet is updated into IPV4_IPV6 dual stack. Values: `EXTERNAL`, `INTERNAL`. |
| `network` | string | Network URL. |
| `purpose` | string enum | — Values: `GLOBAL_MANAGED_PROXY`, `INTERNAL_HTTPS_LOAD_BALANCER`, `PEER_MIGRATION`, `PRIVATE`, `PRIVATE_NAT`, `PRIVATE_RFC_1918`, `PRIVATE_SERVICE_CONNECT`, `REGIONAL_MANAGED_PROXY`. |
| `role` | string enum | The role of subnetwork. Currently, this field is only used when purpose is set to GLOBAL_MANAGED_PROXY orREGIONAL_MANAGED_PROXY. The value can be set toACTIVE or BACKUP. An ACTIVE subnetwork is one that is currently being used for Envoy-based load balancers in a region. A BACKUP subnetwork is one that is ready to be promoted to ACTIVE or is currently draining. This field can be updated with a patch request. Values: `ACTIVE`, `BACKUP`. |
| `secondaryIpRanges` | `array<UsableSubnetworkSecondaryRange>` | Secondary IP ranges. |
| `stackType` | string enum | The stack type for the subnet. If set to IPV4_ONLY, new VMs in the subnet are assigned IPv4 addresses only. If set toIPV4_IPV6, new VMs in the subnet can be assigned both IPv4 and IPv6 addresses. If not specified, IPV4_ONLY is used. This field can be both set at resource creation time and updated usingpatch. Values: `IPV4_IPV6`, `IPV4_ONLY`, `IPV6_ONLY`. |
| `subnetwork` | string | Subnetwork URL. |

### `UsableSubnetwork` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `externalIpv6Prefix` | string | Output only. \[Output Only\] The external IPv6 address range that is assigned to this subnetwork. |
| `internalIpv6Prefix` | string | Output only. \[Output Only\] The internal IPv6 address range that is assigned to this subnetwork. |
| `ipCidrRange` | string | The range of internal addresses that are owned by this subnetwork. |
| `ipv6AccessType` | string enum | The access type of IPv6 address this subnet holds. It's immutable and can only be specified during creation or the first time the subnet is updated into IPV4_IPV6 dual stack. Values: `EXTERNAL`, `INTERNAL`. |
| `network` | string | Network URL. |
| `purpose` | string enum | — Values: `AGGREGATE`, `CLOUD_EXTENSION`, `CUSTOM_HARDWARE_LINK`, `GLOBAL_MANAGED_PROXY`, `INTERNAL_HTTPS_LOAD_BALANCER`, `PEER_MIGRATION`, `PRIVATE`, `PRIVATE_NAT`, `PRIVATE_RFC_1918`, `PRIVATE_SERVICE_CONNECT`, `REGIONAL_MANAGED_PROXY`. |
| `role` | string enum | The role of subnetwork. Currently, this field is only used when purpose is set to GLOBAL_MANAGED_PROXY orREGIONAL_MANAGED_PROXY. The value can be set toACTIVE or BACKUP. An ACTIVE subnetwork is one that is currently being used for Envoy-based load balancers in a region. A BACKUP subnetwork is one that is ready to be promoted to ACTIVE or is currently draining. This field can be updated with a patch request. Values: `ACTIVE`, `BACKUP`. |
| `secondaryIpRanges` | `array<UsableSubnetworkSecondaryRange>` | Secondary IP ranges. |
| `stackType` | string enum | The stack type for the subnet. If set to IPV4_ONLY, new VMs in the subnet are assigned IPv4 addresses only. If set toIPV4_IPV6, new VMs in the subnet can be assigned both IPv4 and IPv6 addresses. If not specified, IPV4_ONLY is used. This field can be both set at resource creation time and updated usingpatch. Values: `IPV4_IPV6`, `IPV4_ONLY`, `IPV6_ONLY`. |
| `subnetwork` | string | Subnetwork URL. |

### `UsableSubnetwork` (beta) fields

| Field | Type | Description |
|---|---|---|
| `externalIpv6Prefix` | string | Output only. \[Output Only\] The external IPv6 address range that is assigned to this subnetwork. |
| `internalIpv6Prefix` | string | Output only. \[Output Only\] The internal IPv6 address range that is assigned to this subnetwork. |
| `ipCidrRange` | string | The range of internal addresses that are owned by this subnetwork. |
| `ipv6AccessType` | string enum | The access type of IPv6 address this subnet holds. It's immutable and can only be specified during creation or the first time the subnet is updated into IPV4_IPV6 dual stack. Values: `EXTERNAL`, `INTERNAL`. |
| `network` | string | Network URL. |
| `purpose` | string enum | — Values: `CUSTOM_HARDWARE_LINK`, `GLOBAL_MANAGED_PROXY`, `INTERNAL_HTTPS_LOAD_BALANCER`, `PEER_MIGRATION`, `PRIVATE`, `PRIVATE_NAT`, `PRIVATE_RFC_1918`, `PRIVATE_SERVICE_CONNECT`, `REGIONAL_MANAGED_PROXY`. |
| `role` | string enum | The role of subnetwork. Currently, this field is only used when purpose is set to GLOBAL_MANAGED_PROXY orREGIONAL_MANAGED_PROXY. The value can be set toACTIVE or BACKUP. An ACTIVE subnetwork is one that is currently being used for Envoy-based load balancers in a region. A BACKUP subnetwork is one that is ready to be promoted to ACTIVE or is currently draining. This field can be updated with a patch request. Values: `ACTIVE`, `BACKUP`. |
| `secondaryIpRanges` | `array<UsableSubnetworkSecondaryRange>` | Secondary IP ranges. |
| `stackType` | string enum | The stack type for the subnet. If set to IPV4_ONLY, new VMs in the subnet are assigned IPv4 addresses only. If set toIPV4_IPV6, new VMs in the subnet can be assigned both IPv4 and IPv6 addresses. If not specified, IPV4_ONLY is used. This field can be both set at resource creation time and updated usingpatch. Values: `IPV4_IPV6`, `IPV4_ONLY`, `IPV6_ONLY`. |
| `subnetwork` | string | Subnetwork URL. |

### `UsableSubnetworkSecondaryRange` fields

| Field | Type | Description |
|---|---|---|
| `ipCidrRange` | string | The range of IP addresses belonging to this subnetwork secondary range. Can be Ipv4 or Ipv6 range. |
| `rangeName` | string | The name associated with this subnetwork secondary range, used when adding an alias IP range to a VM instance. The name must be 1-63 characters long, and comply withRFC1035. The name must be unique within the subnetwork. |

### `UsableSubnetworksAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `items` | `array<UsableSubnetwork>` (definitions by version: [`UsableSubnetwork` (v1, preview)](#usablesubnetwork), [`UsableSubnetwork` (beta)](#usablesubnetwork-beta), [`UsableSubnetwork` (alpha)](#usablesubnetwork-alpha)) | \[Output\] A list of usable subnetwork URLs. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#usableSubnetworksAggregatedList for aggregated lists of usable subnetworks. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. In special cases listUsable may return 0 subnetworks andnextPageToken which still should be used to get the next page of results. |
| `scopedWarnings` | `array<SubnetworksScopedWarning>` | Output only. \[Output Only\] Informational warning messages for failures encountered from scopes. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `UsageExportLocation` fields

| Field | Type | Description |
|---|---|---|
| `bucketName` | string | The name of an existing bucket in Cloud Storage where the usage report object is stored. The Google Service Account is granted write access to this bucket. This can either be the bucket name by itself, such asexample-bucket, or the bucket name with gs:// or https://storage.googleapis.com/ in front of it, such as gs://example-bucket. |
| `reportNamePrefix` | string | An optional prefix for the name of the usage report object stored inbucketName. If not supplied, defaults tousage_gce. The report is stored as a CSV file namedreport_name_prefix_gce_YYYYMMDD.csv whereYYYYMMDD is the day of the usage according to Pacific Time. If you supply a prefix, it should conform to Cloud Storageobject naming conventions. |

### `UtilizationRange` fields

| Field | Type | Description |
|---|---|---|
| `maxUtilization` | number (double) | Required. The upper bound of the utilization range. Must be greater or equal to min_utilization. This value is required when using range-based scaling. Scaling out is triggered if the utilization exceeds this value. |
| `minUtilization` | number (double) | Required. The lower bound of the utilization range. Must be smaller or equal to max_utilization. This value is required when using range-based scaling. Scaling in is considered only if the utilization drops below this value. |
| `utilizationTarget` | number (double) | The target utilization that the autoscaler aims to achieve when scaling is triggered. This value must be within the range \[min_utilization, max_utilization\]. If not specified, this will default to the average of max_utilization and min_utilization. |

### `VmEndpointNatMappings` fields

| Field | Type | Description |
|---|---|---|
| `instanceName` | string | Output only. Name of the VM instance which the endpoint belongs to |
| `interfaceNatMappings` | `array<VmEndpointNatMappingsInterfaceNatMappings>` | Output only. |

### `VmEndpointNatMappingsInterfaceNatMappings` fields

| Field | Type | Description |
|---|---|---|
| `drainNatIpPortRanges` | `array<string>` | Output only. List of all drain IP:port-range mappings assigned to this interface. These ranges are inclusive, that is, both the first and the last ports can be used for NAT. Example: \["2.2.2.2:12345-12355", "1.1.1.1:2234-2234"\]. |
| `natIpPortRanges` | `array<string>` | Output only. A list of all IP:port-range mappings assigned to this interface. These ranges are inclusive, that is, both the first and the last ports can be used for NAT. Example: \["2.2.2.2:12345-12355", "1.1.1.1:2234-2234"\]. |
| `numTotalDrainNatPorts` | integer (int32) | Output only. Total number of drain ports across all NAT IPs allocated to this interface. It equals to the aggregated port number in the field drain_nat_ip_port_ranges. |
| `numTotalNatPorts` | integer (int32) | Output only. Total number of ports across all NAT IPs allocated to this interface. It equals to the aggregated port number in the field nat_ip_port_ranges. |
| `ruleMappings` | `array<VmEndpointNatMappingsInterfaceNatMappingsNatRuleMappings>` | Output only. Information about mappings provided by rules in this NAT. |
| `sourceAliasIpRange` | string | Output only. Alias IP range for this interface endpoint. It will be a private (RFC 1918) IP range. Examples: "10.33.4.55/32", or "192.168.5.0/24". |
| `sourceVirtualIp` | string | Output only. Primary IP of the VM for this NIC. |

### `VmEndpointNatMappingsInterfaceNatMappingsNatRuleMappings` fields

| Field | Type | Description |
|---|---|---|
| `drainNatIpPortRanges` | `array<string>` | Output only. List of all drain IP:port-range mappings assigned to this interface by this rule. These ranges are inclusive, that is, both the first and the last ports can be used for NAT. Example: \["2.2.2.2:12345-12355", "1.1.1.1:2234-2234"\]. |
| `natIpPortRanges` | `array<string>` | Output only. A list of all IP:port-range mappings assigned to this interface by this rule. These ranges are inclusive, that is, both the first and the last ports can be used for NAT. Example: \["2.2.2.2:12345-12355", "1.1.1.1:2234-2234"\]. |
| `numTotalDrainNatPorts` | integer (int32) | Output only. Total number of drain ports across all NAT IPs allocated to this interface by this rule. It equals the aggregated port number in the field drain_nat_ip_port_ranges. |
| `numTotalNatPorts` | integer (int32) | Output only. Total number of ports across all NAT IPs allocated to this interface by this rule. It equals the aggregated port number in the field nat_ip_port_ranges. |
| `ruleNumber` | integer (int32) | Output only. Rule number of the NAT Rule. |

### `VmEndpointNatMappingsList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#vmEndpointNatMappingsList for lists of Nat mappings of VM endpoints. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `result` | `array<VmEndpointNatMappings>` | \[Output Only\] A list of Nat mapping information of VM endpoints. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `VmExtension` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The name of the vm extension. |
| `versions` | `array<string>` | The latest 10 versions of the vm extension. |

### `VmExtensionPoliciesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `vmExtensionPolicies` | `array<VmExtensionPolicy>` | List of VmExtensionPolicy resources contained in this scope. |
| `warning` | object | Informational warning which replaces the list of backend services when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `VmExtensionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. |
| `extensionPolicies` | `map<string, VmExtensionPolicyExtensionPolicy>` (definitions by version: [`VmExtensionPolicyExtensionPolicy` (v1, preview, beta)](#vmextensionpolicyextensionpolicy), [`VmExtensionPolicyExtensionPolicy` (alpha)](#vmextensionpolicyextensionpolicy-alpha)) | Required. A map of extension names (for example, "ops-agent") to their corresponding policy configurations. |
| `globalResourceLink` | string | Optional. Output only. \[Output Only\] Link to the global policy that manages this zone policy, if applicable. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `instanceSelectors` | `array<VmExtensionPolicyInstanceSelector>` | Optional. Selectors to target VMs for this policy. VMs are selected if they match \*any\* of the provided selectors (logical OR). If this list is empty, the policy applies to all VMs. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#vmExtensionPolicy. |
| `managedByGlobal` | boolean | Optional. Output only. \[Output Only\] Indicates if this policy is managed by a global policy. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `priority` | integer (int32) | Optional. Priority of this policy. Used to resolve conflicts when multiple policies apply to the same extension. The policy priority is an integer from 0 to 65535, inclusive. Lower integers indicate higher priorities. If you do not specify a priority when creating a rule, it is assigned a priority of 1000. If priorities are equal, the policy with the most recent creation timestamp takes precedence. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `state` | string enum | Optional. Output only. \[Output Only\] Current state of the policy: ACTIVE or DELETING. Values: `ACTIVE`, `DELETING`, `STATE_UNSPECIFIED`. |
| `updateTimestamp` | string | Output only. \[Output Only\] Update timestamp inRFC3339 text format. |

### `VmExtensionPolicyAggregatedListResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, VmExtensionPoliciesScopedList>` | A list of VmExtensionPoliciesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#VmExtensionPolicyAggregatedList for lists of VmExtensionPolicies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `VmExtensionPolicyExtensionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `pinnedVersion` | string | Optional. The specific version of the extension to install. If not set, the latest version is used. |
| `stringConfig` | string | Optional. String-based configuration data for the extension. |

### `VmExtensionPolicyExtensionPolicy` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `installedSoftwareSelector` | VmExtensionPolicyInstalledSoftwareSelector | Optional. Only deploy this extension if the specified software is detected on the VM. For a live list of valid software values, see: https://cloud.google.com/compute/docs/vm-extensions/supported-software |
| `pinnedVersion` | string | Optional. The specific version of the extension to install. If not set, the latest version is used. |
| `stringConfig` | string | Optional. String-based configuration data for the extension. |

### `VmExtensionPolicyInstalledSoftwareSelector` fields

| Field | Type | Description |
|---|---|---|
| `anyOfSelectors` | `map<string, VmExtensionPolicyInstalledSoftwareSelectorSelectorSet>` | Optional. If any of these SelectorSets are satisfied, the condition is met (OR logic). The key is a user-provided name for this set. |

### `VmExtensionPolicyInstalledSoftwareSelectorSelectorSet` fields

| Field | Type | Description |
|---|---|---|
| `allOfSelectors` | `array<string>` | Optional. All software in this list must be detected (AND logic). Valid software names (e.g. "Apache Web Server"). |

### `VmExtensionPolicyInstanceSelector` fields

| Field | Type | Description |
|---|---|---|
| `labelSelector` | VmExtensionPolicyLabelSelector | Optional. LabelSelector selects VMs based on their labels. |

### `VmExtensionPolicyLabelSelector` fields

| Field | Type | Description |
|---|---|---|
| `inclusionLabels` | `map<string, string>` | Optional. A map of key-value pairs representing VM labels. VMs must have all of the labels specified in this map to be selected (logical AND). e.g. If the `inclusion_labels` are {("key1", "value1"), ("key2", "value2")}, the VM labels must contain both ("key1", "value1") and ("key2", "value2") to be selected. If the VM labels are ("key1", "value1") and ("something", "else"), it will not be selected. If the map is empty, it's considered a match. |

### `VmExtensionPolicyList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | Output only. \[Output Only\] Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a VmExtensionPolicy. An up-to-date fingerprint must be provided in order to update the VmExtensionPolicy. To see the latest value of the fingerprint, make a get() request to retrieve a VmExtensionPolicy. |
| `id` | string | Output only. \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<VmExtensionPolicy>` | Output only. \[Output Only\] A list of VM extension policy resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | Output only. \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | Output only. \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `VmExtensionState` fields

| Field | Type | Description |
|---|---|---|
| `enforcementMsg` | string | The status message of the extension if the extension fails to enforce. |
| `enforcementState` | string enum | The enforcement state of the extension. If the extension is not enforced yet, then the health status will not be specified. Values: `APPLYING_CONFIG`, `ENFORCEMENT_STATE_UNSPECIFIED`, `INCOMPATIBLE`, `INSTALLED`, `INSTALLING`, `INSTALL_FAILED`, `REMOVING`, `ROLLBACK_FAILED`, `ROLLED_BACK`, `ROLLING_BACK`, `SERVICE_DISABLED`. |
| `healthMsg` | string | The health status message of the extension. |
| `healthStatus` | string enum | The health status of the extension. Values: `CRASHED`, `HEALTH_STATUS_UNSPECIFIED`, `RUNNING`, `STARTING`, `STOPPED`, `STOPPING`. |
| `name` | string | The name of the extension. |
| `policyId` | string | The id of the policy that is enforced on the extension. |
| `version` | string | The version of the extension. |

### `VpnGateway` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `gatewayIpVersion` | string enum | The IP family of the gateway IPs for the HA-VPN gateway interfaces. If not specified, IPV4 will be used. Values: `IPV4`, `IPV6`. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#vpnGateway for VPN gateways. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this VpnGateway, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a VpnGateway. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `network` | string | URL of the network to which this VPN gateway is attached. Provided by the client when the VPN gateway is created. |
| `params` | VpnGatewayParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `region` | string | Output only. \[Output Only\] URL of the region where the VPN gateway resides. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `stackType` | string enum | The stack type for this VPN gateway to identify the IP protocols that are enabled. Possible values are: IPV4_ONLY,IPV4_IPV6, IPV6_ONLY. If not specified,IPV4_ONLY is used if the gateway IP version isIPV4, or IPV4_IPV6 if the gateway IP version isIPV6. Values: `IPV4_IPV6`, `IPV4_ONLY`, `IPV6_ONLY`. |
| `vpnInterfaces` | `array<VpnGatewayVpnGatewayInterface>` | The list of VPN interfaces associated with this VPN gateway. |

### `VpnGatewayAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, VpnGatewaysScopedList>` | A list of VpnGateway resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#vpnGateway for VPN gateways. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `VpnGatewayList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<VpnGateway>` | A list of VpnGateway resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#vpnGateway for VPN gateways. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `VpnGatewayParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Tag keys/values directly bound to this resource. Tag keys and values have the same definition as resource manager tags. The field is allowed for INSERT only. The keys/values to set on the resource should be specified in either ID { : } or Namespaced format { : }. For example the following are valid inputs: \* {"tagKeys/333" : "tagValues/444", "tagKeys/123" : "tagValues/456"} \* {"123/environment" : "production", "345/abc" : "xyz"} Note: \* Invalid combinations of ID & namespaced format is not supported. For instance: {"123/environment" : "tagValues/444"} is invalid. \* Inconsistent format is not supported. For instance: {"tagKeys/333" : "tagValues/444", "123/env" : "prod"} is invalid. |

### `VpnGatewayStatus` fields

| Field | Type | Description |
|---|---|---|
| `vpnConnections` | `array<VpnGatewayStatusVpnConnection>` | Output only. List of VPN connection for this VpnGateway. |

### `VpnGatewayStatusHighAvailabilityRequirementState` fields

| Field | Type | Description |
|---|---|---|
| `state` | string enum | Indicates the high availability requirement state for the VPN connection. Valid values are CONNECTION_REDUNDANCY_MET,CONNECTION_REDUNDANCY_NOT_MET. Values: `CONNECTION_REDUNDANCY_MET`, `CONNECTION_REDUNDANCY_NOT_MET`. |
| `unsatisfiedReason` | string enum | Indicates the reason why the VPN connection does not meet the high availability redundancy criteria/requirement. Valid values is INCOMPLETE_TUNNELS_COVERAGE. Values: `INCOMPLETE_TUNNELS_COVERAGE`. |

### `VpnGatewayStatusTunnel` fields

| Field | Type | Description |
|---|---|---|
| `localGatewayInterface` | integer (uint32) | Output only. The VPN gateway interface this VPN tunnel is associated with. |
| `peerGatewayInterface` | integer (uint32) | Output only. The peer gateway interface this VPN tunnel is connected to, the peer gateway could either be an external VPN gateway or a Google Cloud VPN gateway. |
| `tunnelUrl` | string | Output only. URL reference to the VPN tunnel. |

### `VpnGatewayStatusVpnConnection` fields

| Field | Type | Description |
|---|---|---|
| `peerExternalGateway` | string | Output only. URL reference to the peer external VPN gateways to which the VPN tunnels in this VPN connection are connected. This field is mutually exclusive with peer_gcp_gateway. |
| `peerGcpGateway` | string | Output only. URL reference to the peer side VPN gateways to which the VPN tunnels in this VPN connection are connected. This field is mutually exclusive with peer_gcp_gateway. |
| `state` | VpnGatewayStatusHighAvailabilityRequirementState | HighAvailabilityRequirementState for the VPN connection. |
| `tunnels` | `array<VpnGatewayStatusTunnel>` | List of VPN tunnels that are in this VPN connection. |

### `VpnGatewayVpnGatewayInterface` fields

| Field | Type | Description |
|---|---|---|
| `id` | integer (uint32) | Output only. \[Output Only\] Numeric identifier for this VPN interface associated with the VPN gateway. |
| `interconnectAttachment` | string | URL of the VLAN attachment (interconnectAttachment) resource for this VPN gateway interface. When the value of this field is present, the VPN gateway is used for HA VPN over Cloud Interconnect; all egress or ingress traffic for this VPN gateway interface goes through the specified VLAN attachment resource. |
| `ipAddress` | string | Output only. \[Output Only\] IP address for this VPN interface associated with the VPN gateway. The IP address could be either a regional external IP address or a regional internal IP address. The two IP addresses for a VPN gateway must be all regional external or regional internal IP addresses. There cannot be a mix of regional external IP addresses and regional internal IP addresses. For HA VPN over Cloud Interconnect, the IP addresses for both interfaces could either be regional internal IP addresses or regional external IP addresses. For regular (non HA VPN over Cloud Interconnect) HA VPN tunnels, the IP address must be a regional external IP address. |
| `ipv6Address` | string | Output only. \[Output Only\] IPv6 address for this VPN interface associated with the VPN gateway. The IPv6 address must be a regional external IPv6 address. The format is RFC 5952 format (e.g. 2001:db8::2d9:51:0:0). |

### `VpnGatewaysGetStatusResponse` fields

| Field | Type | Description |
|---|---|---|
| `result` | VpnGatewayStatus | — |

### `VpnGatewaysScopedList` fields

| Field | Type | Description |
|---|---|---|
| `vpnGateways` | `array<VpnGateway>` | \[Output Only\] A list of VPN gateways contained in this scope. |
| `warning` | object | \[Output Only\] Informational warning which replaces the list of addresses when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `VpnTunnel` fields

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

### `VpnTunnel` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `capacityTier` | string enum | Capacity tier of the VPN tunnel. This is used for IPsec over Interconnect tunnels to indicate different bandwidth limits. Values: `DEFAULT`, `HIGH`. |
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

### `VpnTunnel` (beta) fields

| Field | Type | Description |
|---|---|---|
| `capacityTier` | string enum | Capacity tier of the VPN tunnel. This is used for IPsec over Interconnect tunnels to indicate different bandwidth limits. Values: `DEFAULT`, `HIGH`. |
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

## Notes

- Generated from the Discovery document(s) v1, preview, beta, alpha of `compute` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/compute.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.v1.json, preview (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.preview.json, beta (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.beta.json, alpha (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Fields of an inline object (a field whose Discovery definition has its own `properties`) are listed as `parent.child` rows below the parent row; `[]` marks the elements of an array, for example `access[].role`.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `TargetHttpsProxy.certificateMap`, `TargetSslProxiesSetCertificateMapRequest.certificateMap`, `TargetSslProxy.certificateMap`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `TargetHttpsProxy.authentication` (alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "\[Deprecated\] Use serverTlsPolicy instead."
- Deprecated: `TargetHttpsProxy.authorization` (alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "\[Deprecated\] Use authorizationPolicy instead."
- Deprecated: `TargetHttpsProxy.authentication` (beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "\[Deprecated\] Use serverTlsPolicy instead."
- Deprecated: `TargetHttpsProxy.authorization` (beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "\[Deprecated\] Use authorizationPolicy instead."
- Deprecated: `TlsCertificateContext` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `TlsCertificatePaths` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `TlsContext` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `TlsValidationContext` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `UpcomingMaintenance.date` (alpha) (its Discovery description). Replacement or status stated in the description: "DEPRECATED: Use window_start_time instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `windowStartTime` (`window_start_time` in the description).
- Deprecated: `UpcomingMaintenance.startTimeWindow` (alpha) (its Discovery description). Replacement or status stated in the description: "DEPRECATED: Use window_start_time instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `windowStartTime` (`window_start_time` in the description).
- Deprecated: `UpcomingMaintenance.time` (alpha) (its Discovery description). Replacement or status stated in the description: "DEPRECATED: Use window_start_time instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `windowStartTime` (`window_start_time` in the description).
- Deprecated: `UrlMapTest.expectedUrlRedirect` (alpha) (its Discovery description). Replacement or status stated in the description: "Use expected_output_url instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `expectedOutputUrl` (`expected_output_url` in the description).
- Source: https://compute.googleapis.com/$discovery/rest?version=v1, https://compute.googleapis.com/$discovery/rest?version=preview, https://compute.googleapis.com/$discovery/rest?version=beta, https://compute.googleapis.com/$discovery/rest?version=alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
