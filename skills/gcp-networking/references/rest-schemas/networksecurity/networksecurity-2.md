---
source:
  - https://networksecurity.googleapis.com/$discovery/rest?version=v1
  - https://networksecurity.googleapis.com/$discovery/rest?version=v1beta1
---

# Network Security API message schemas (networksecurity) (part 2/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/networksecurity/`.

### `RemoveAddressGroupItemsRequest`

- Request used by the RemoveAddressGroupItems method.
- Version: v1 (same fields in v1beta1)

### `Rule`

- Specification of rules.
- Version: v1 (same fields in v1beta1)

### `SACAttachment`

- Represents a Secure Access Connect (SAC) attachment resource. A Secure Access Connect attachment enables NCC Gateway to process traffic with an SSE product.
- Version: v1

### `SACAttachment` (v1beta1)

- Represents a Secure Access Connect (SAC) attachment resource. A Secure Access Connect attachment enables NCC Gateway to process traffic with an SSE product.
- Version: v1beta1

### `SACAttachmentSACAttachmentSymantecOptions`

- Fields specific to attachments associated with Symantec Cloud SWG.
- Version: v1beta1

### `SACRealm`

- Represents a Secure Access Connect (SAC) realm resource. A Secure Access Connect realm establishes a connection between your Google Cloud project and an SSE service.
- Version: v1

### `SACRealm` (v1beta1)

- Represents a Secure Access Connect (SAC) realm resource. A Secure Access Connect realm establishes a connection between your Google Cloud project and an SSE service.
- Version: v1beta1

### `SACRealmPairingKey`

- Key to be shared with SSE service provider to establish global handshake.
- Version: v1 (same fields in v1beta1)

### `SACRealmSACRealmSymantecOptions`

- Fields specific to realms using Symantec Cloud SWG.
- Version: v1beta1

### `SecurityProfile`

- A resource that defines the behavior for one of many `ProfileType` values.
- Version: v1 (same fields in v1beta1)

### `SecurityProfileGroup`

- A resource that defines the behavior for various `ProfileType` values.
- Version: v1 (same fields in v1beta1)

### `ServerTlsPolicy`

- ServerTlsPolicy is a resource that specifies how a server should authenticate incoming requests. This resource itself does not affect configuration unless it is attached to a target HTTPS proxy or endpoint config selector resource. ServerTlsPolicy in the form accepted by Application Load Balancers can be attached only to TargetHttpsProxy with an `EXTERNAL`, `EXTERNAL_MANAGED` or `INTERNAL_MANAGED` load balancing scheme. Traffic Director compatible ServerTlsPolicies can be attached to EndpointPolicy and TargetHttpsProxy with Traffic Director `INTERNAL_SELF_MANAGED` load balancing scheme.
- Version: v1

### `ServerTlsPolicy` (v1beta1)

- ServerTlsPolicy is a resource that specifies how a server should authenticate incoming requests. This resource itself does not affect configuration unless it is attached to a target HTTPS proxy or endpoint config selector resource. ServerTlsPolicy in the form accepted by Application Load Balancers can be attached only to TargetHttpsProxy with an `EXTERNAL`, `EXTERNAL_MANAGED` or `INTERNAL_MANAGED` load balancing scheme. Traffic Director compatible ServerTlsPolicies can be attached to EndpointPolicy and TargetHttpsProxy with Traffic Director `INTERNAL_SELF_MANAGED` load balancing scheme.
- Version: v1beta1

### `SeverityOverride`

- Defines what action to take for a specific severity match.
- Version: v1 (same fields in v1beta1)

### `Source`

- Specification of traffic source attributes.
- Version: v1 (same fields in v1beta1)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta1)

### `ThreatOverride`

- Defines what action to take for a specific threat_id match.
- Version: v1 (same fields in v1beta1)

### `ThreatPreventionProfile`

- ThreatPreventionProfile defines an action for specific threat signatures or severity levels.
- Version: v1 (same fields in v1beta1)

### `TlsInspectionPolicy`

- The TlsInspectionPolicy resource contains references to CA pools in Certificate Authority Service and associated metadata.
- Version: v1 (same fields in v1beta1)

### `UrlFilter`

- A URL filter defines an action to take for some URL match.
- Version: v1 (same fields in v1beta1)

### `UrlFilteringProfile`

- UrlFilteringProfile defines filters based on URL.
- Version: v1 (same fields in v1beta1)

### `UrlList`

- UrlList proto helps users to set reusable, independently manageable lists of hosts, host patterns, URLs, URL patterns.
- Version: v1 (same fields in v1beta1)

### `ValidationCA`

- Specification of ValidationCA. Defines the mechanism to obtain the Certificate Authority certificate to validate the peer certificate.
- Version: v1

### `ValidationCA` (v1beta1)

- Specification of ValidationCA. Defines the mechanism to obtain the Certificate Authority certificate to validate the peer certificate.
- Version: v1beta1

### `WildfireAnalysisProfile`

- `WildfireAnalysisProfile` defines Palo Alto Networks WildFire behavior.
- Version: v1 (same fields in v1beta1)

### `WildfireInlineCloudAnalysisRule`

- The list of file type configurations to be scanned by Advanced malware sandbox inline cloud analysis.
- Version: v1 (same fields in v1beta1)

### `WildfireInlineCloudAnalysisRuleCustomFileTypes`

- The options to submit a custom list of file types for scanning.
- Version: v1 (same fields in v1beta1)

### `WildfireInlineMlFileException`

- Defines the file to exclude from Advanced malware sandbox inline ML analysis.
- Version: v1 (same fields in v1beta1)

### `WildfireInlineMlOverride`

- Defines what action to take for Advanced malware sandbox inline ML threats per protocol.
- Version: v1 (same fields in v1beta1)

### `WildfireInlineMlSettings`

- Defines the settings for Advanced malware sandbox inline ML analysis.
- Version: v1 (same fields in v1beta1)

### `WildfireInlineMlSettingsInlineMlConfig`

- Configuration for Advanced malware sandbox inline ML analysis per file type.
- Version: v1 (same fields in v1beta1)

### `WildfireOverride`

- Defines what action to take for Advanced malware sandbox threats per protocol.
- Version: v1 (same fields in v1beta1)

### `WildfireSubmissionRule`

- Defines the file types to be submitted for Advanced malware sandbox analysis and the direction of the traffic.
- Version: v1 (same fields in v1beta1)

### `WildfireSubmissionRuleCustomFileTypes`

- The options to submit a custom list of file types for scanning.
- Version: v1 (same fields in v1beta1)

### `WildfireThreatOverride`

- Defines what action to take for a specific Advanced malware sandbox `threat_id` match.
- Version: v1 (same fields in v1beta1)

### `WildfireVerdictChangeRequest`

- Message for an Advanced malware sandbox verdict change request (`WildfireVerdictChangeRequest`).
- Version: v1 (same fields in v1beta1)

### Shape of `RemoveAddressGroupItemsRequest`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "items": "array<string>",
  "requestId": "string"
}
```

### Example `RemoveAddressGroupItemsRequest` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "items": [],
  "requestId": ""
}
```

## Options / Props

### `RemoveAddressGroupItemsRequest` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<string>` | Required. List of items to remove. |
| `requestId` | string | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `Rule` fields

| Field | Type | Description |
|---|---|---|
| `destinations` | `array<Destination>` | Optional. List of attributes for the traffic destination. All of the destinations must match. A destination is a match if a request matches all the specified hosts, ports, methods and headers. If not set, the action specified in the 'action' field will be applied without any rule checks for the destination. |
| `sources` | `array<Source>` | Optional. List of attributes for the traffic source. All of the sources must match. A source is a match if both principals and ip_blocks match. If not set, the action specified in the 'action' field will be applied without any rule checks for the source. |

### `SACAttachment` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the attachment was created. |
| `labels` | `map<string, string>` | Optional. Optional list of labels applied to the resource. |
| `name` | string | Identifier. Resource name, in the form `projects/{project}/locations/{location}/sacAttachments/{sac_attachment}`. |
| `nccGateway` | string | Required. NCC Gateway associated with the attachment. This can be input as an ID or a full resource name. The output always has the form `projects/{project_number}/locations/{location}/spokes/{ncc_gateway}`. |
| `sacRealm` | string | Required. SAC Realm which owns the attachment. This can be input as an ID or a full resource name. The output always has the form `projects/{project_number}/locations/{location}/sacRealms/{sac_realm}`. |
| `state` | string enum | Output only. State of the attachment. Values: `STATE_UNSPECIFIED`, `PENDING_PARTNER_ATTACHMENT`, `PARTNER_ATTACHED`, `PARTNER_DETACHED`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the attachment was last updated. |

### `SACAttachment` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `country` | string | Optional. Case-insensitive ISO-3166 alpha-2 country code used for localization. Only valid for Symantec attachments. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the attachment was created. |
| `labels` | `map<string, string>` | Optional. Optional list of labels applied to the resource. |
| `name` | string | Identifier. Resource name, in the form `projects/{project}/locations/{location}/sacAttachments/{sac_attachment}`. |
| `nccGateway` | string | Required. NCC Gateway associated with the attachment. This can be input as an ID or a full resource name. The output always has the form `projects/{project_number}/locations/{location}/spokes/{ncc_gateway}`. |
| `sacRealm` | string | Required. SAC Realm which owns the attachment. This can be input as an ID or a full resource name. The output always has the form `projects/{project_number}/locations/{location}/sacRealms/{sac_realm}`. |
| `state` | string enum | Output only. State of the attachment. Values: `STATE_UNSPECIFIED`, `PENDING_PARTNER_ATTACHMENT`, `PARTNER_ATTACHED`, `PARTNER_DETACHED`. |
| `symantecOptions` | SACAttachmentSACAttachmentSymantecOptions | Optional. Configuration required for Symantec attachments. |
| `timeZone` | string | Optional. Case-sensitive tzinfo identifier used for localization. Only valid for Symantec attachments. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the attachment was last updated. |

### `SACAttachmentSACAttachmentSymantecOptions` fields

| Field | Type | Description |
|---|---|---|
| `symantecLocationName` | string | Immutable. Name to be used when creating a location on the customer's behalf in Symantec's Location API. Not to be confused with Google Cloud locations. |
| `symantecSite` | string | Immutable. Symantec data center identifier that this attachment will connect to. |

### `SACRealm` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the realm was created. |
| `labels` | `map<string, string>` | Optional. Optional list of labels applied to the resource. |
| `name` | string | Identifier. Resource name, in the form `projects/{project}/locations/global/sacRealms/{sacRealm}`. |
| `pairingKey` | SACRealmPairingKey | Output only. Key to be shared with SSE service provider during pairing. |
| `securityService` | string enum | Immutable. SSE service provider associated with the realm. Values: `SECURITY_SERVICE_UNSPECIFIED`, `PALO_ALTO_PRISMA_ACCESS`. |
| `state` | string enum | Output only. State of the realm. Values: `STATE_UNSPECIFIED`, `PENDING_PARTNER_ATTACHMENT`, `PARTNER_ATTACHED`, `PARTNER_DETACHED`, `KEY_EXPIRED`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the realm was last updated. |

### `SACRealm` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the realm was created. |
| `labels` | `map<string, string>` | Optional. Optional list of labels applied to the resource. |
| `name` | string | Identifier. Resource name, in the form `projects/{project}/locations/global/sacRealms/{sacRealm}`. |
| `pairingKey` | SACRealmPairingKey | Output only. Key to be shared with SSE service provider during pairing. |
| `securityService` | string enum | Immutable. SSE service provider associated with the realm. Values: `SECURITY_SERVICE_UNSPECIFIED`, `PALO_ALTO_PRISMA_ACCESS`, `SYMANTEC_CLOUD_SWG`. |
| `state` | string enum | Output only. State of the realm. Values: `STATE_UNSPECIFIED`, `PENDING_PARTNER_ATTACHMENT`, `PARTNER_ATTACHED`, `PARTNER_DETACHED`, `KEY_EXPIRED`. |
| `symantecOptions` | SACRealmSACRealmSymantecOptions | Optional. Configuration required for Symantec realms. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the realm was last updated. |

### `SACRealmPairingKey` fields

| Field | Type | Description |
|---|---|---|
| `expireTime` | string (google-datetime) | Output only. Timestamp in UTC of when this resource is considered expired. It expires 7 days after creation. |
| `key` | string | Output only. Key value. |

### `SACRealmSACRealmSymantecOptions` fields

| Field | Type | Description |
|---|---|---|
| `availableSymantecSites` | `array<string>` | Output only. Symantec site IDs which the user can choose to connect to. |
| `secretPath` | string | Optional. API Key used to call Symantec APIs on the user's behalf. Required if using Symantec Cloud SWG. P4SA account needs permissions granted to read this secret. A secret ID, secret name, or secret URI can be specified, but it will be parsed and stored as a secret URI in the form `projects/{project_number}/secrets/my-secret`. |
| `symantecConnectionState` | string enum | Output only. Connection status to Symantec API. Values: `SYMANTEC_CONNECTION_STATE_UNSPECIFIED`, `SUCCEEDED`, `READ_SECRET_FAILED`, `REQUEST_TO_SYMANTEC_FAILED`, `UNAVAILABLE_FOR_HISTORICAL_REQUESTS`. |

### `SecurityProfile` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Resource creation timestamp. |
| `customInterceptProfile` | CustomInterceptProfile | The custom network security in-band integration configuration for the `SecurityProfile`. |
| `customMirroringProfile` | CustomMirroringProfile | The custom network security out-of-band integration configuration for the `SecurityProfile`. |
| `description` | string | Optional. An optional description of the profile. The maximum length is 512 characters. |
| `etag` | string | Output only. This checksum is computed by the server based on the value of other fields, and may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding. |
| `labels` | `map<string, string>` | Optional. Labels as key-value pairs. |
| `name` | string | Immutable. Identifier. Name of the `SecurityProfile` resource. Format: `organizations/{organization}/locations/{location}/securityProfiles/{security_profile}` or `projects/{project}/locations/{location}/securityProfiles/{security_profile}`. |
| `threatPreventionProfile` | ThreatPreventionProfile | The threat prevention configuration for the `SecurityProfile`. |
| `type` | string enum | Immutable. The single `ProfileType` that the `SecurityProfile` resource configures. Values: `PROFILE_TYPE_UNSPECIFIED`, `THREAT_PREVENTION`, `CUSTOM_MIRRORING`, `CUSTOM_INTERCEPT`, `URL_FILTERING`, `WILDFIRE_ANALYSIS`. |
| `updateTime` | string (google-datetime) | Output only. Last resource update timestamp. |
| `urlFilteringProfile` | UrlFilteringProfile | The URL filtering configuration for the `SecurityProfile`. |
| `wildfireAnalysisProfile` | WildfireAnalysisProfile | The Advanced malware sandbox analysis configuration for the `SecurityProfile`. |

### `SecurityProfileGroup` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Resource creation timestamp. |
| `customInterceptProfile` | string | Optional. Reference to a `SecurityProfile` with the custom intercept configuration. |
| `customMirroringProfile` | string | Optional. Reference to a `SecurityProfile` with the custom mirroring configuration. |
| `dataPathId` | string (uint64) | Output only. Identifier used by the data path. Unique within `{container, location}`. |
| `description` | string | Optional. An optional description of the profile group. The maximum length is 2048 characters. |
| `etag` | string | Output only. This checksum is computed by the server based on the value of other fields, and may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding. |
| `labels` | `map<string, string>` | Optional. Labels as key-value pairs. |
| `name` | string | Immutable. Identifier. Name of the `SecurityProfileGroup` resource. Format: `organizations/{organization}/locations/{location}/securityProfileGroups/{security_profile_group}` or `projects/{project}/locations/{location}/securityProfileGroups/{security_profile_group}`. |
| `threatPreventionProfile` | string | Optional. Reference to a `SecurityProfile` with the threat prevention configuration. |
| `updateTime` | string (google-datetime) | Output only. Last resource update timestamp. |
| `urlFilteringProfile` | string | Optional. Reference to a `SecurityProfile` with the URL filtering configuration. |
| `wildfireAnalysisProfile` | string | Optional. Reference to a `SecurityProfile` with the Advanced malware sandbox (WildFire) configuration. |

### `ServerTlsPolicy` fields

| Field | Type | Description |
|---|---|---|
| `allowOpen` | boolean | This field applies only for Traffic Director policies. It is must be set to false for Application Load Balancer policies. Determines if server allows plaintext connections. If set to true, server allows plain text connections. By default, it is set to false. This setting is not exclusive of other encryption modes. For example, if `allow_open` and `mtls_policy` are set, server allows both plain text and mTLS connections. See documentation of other encryption modes to confirm compatibility. Consider using it if you wish to upgrade in place your deployment to TLS while having mixed TLS and non-TLS traffic reaching port :80. |
| `createTime` | string (google-datetime) | Output only. The timestamp when the resource was created. |
| `description` | string | Free-text description of the resource. |
| `labels` | `map<string, string>` | Set of label tags associated with the resource. |
| `mtlsPolicy` | MTLSPolicy | This field is required if the policy is used with Application Load Balancers. This field can be empty for Traffic Director. Defines a mechanism to provision peer validation certificates for peer to peer authentication (Mutual TLS - mTLS). If not specified, client certificate will not be requested. The connection is treated as TLS and not mTLS. If `allow_open` and `mtls_policy` are set, server allows both plain text and mTLS connections. |
| `name` | string | Required. Name of the ServerTlsPolicy resource. It matches the pattern `projects/*/locations/{location}/serverTlsPolicies/{server_tls_policy}` |
| `serverCertificate` | GoogleCloudNetworksecurityV1CertificateProvider | Optional if policy is to be used with Traffic Director. For Application Load Balancers must be empty. Defines a mechanism to provision server identity (public and private keys). Cannot be combined with `allow_open` as a permissive mode that allows both plain text and TLS is not supported. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the resource was updated. |

### `ServerTlsPolicy` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `allowOpen` | boolean | This field applies only for Traffic Director policies. It is must be set to false for Application Load Balancer policies. Determines if server allows plaintext connections. If set to true, server allows plain text connections. By default, it is set to false. This setting is not exclusive of other encryption modes. For example, if `allow_open` and `mtls_policy` are set, server allows both plain text and mTLS connections. See documentation of other encryption modes to confirm compatibility. Consider using it if you wish to upgrade in place your deployment to TLS while having mixed TLS and non-TLS traffic reaching port :80. |
| `createTime` | string (google-datetime) | Output only. The timestamp when the resource was created. |
| `description` | string | Free-text description of the resource. |
| `labels` | `map<string, string>` | Set of label tags associated with the resource. |
| `mtlsPolicy` | MTLSPolicy | This field is required if the policy is used with Application Load Balancers. This field can be empty for Traffic Director. Defines a mechanism to provision peer validation certificates for peer to peer authentication (Mutual TLS - mTLS). If not specified, client certificate will not be requested. The connection is treated as TLS and not mTLS. If `allow_open` and `mtls_policy` are set, server allows both plain text and mTLS connections. |
| `name` | string | Required. Name of the ServerTlsPolicy resource. It matches the pattern `projects/*/locations/{location}/serverTlsPolicies/{server_tls_policy}` |
| `serverCertificate` | GoogleCloudNetworksecurityV1beta1CertificateProvider | Optional if policy is to be used with Traffic Director. For Application Load Balancers must be empty. Defines a mechanism to provision server identity (public and private keys). Cannot be combined with `allow_open` as a permissive mode that allows both plain text and TLS is not supported. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the resource was updated. |

### `SeverityOverride` fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | Required. Threat action override. Values: `THREAT_ACTION_UNSPECIFIED`, `DEFAULT_ACTION`, `ALLOW`, `ALERT`, `DENY`. |
| `severity` | string enum | Required. Severity level to match. Values: `SEVERITY_UNSPECIFIED`, `INFORMATIONAL`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`. |

### `Source` fields

| Field | Type | Description |
|---|---|---|
| `ipBlocks` | `array<string>` | Optional. List of CIDR ranges to match based on source IP address. At least one IP block should match. Single IP (e.g., "1.2.3.4") and CIDR (e.g., "1.2.3.0/24") are supported. Authorization based on source IP alone should be avoided. The IP addresses of any load balancers or proxies should be considered untrusted. |
| `principals` | `array<string>` | Optional. List of peer identities to match for authorization. At least one principal should match. Each peer can be an exact match, or a prefix match (example, "namespace/\*") or a suffix match (example, "\*/service-account") or a presence match "\*". Authorization based on the principal name without certificate validation (configured by ServerTlsPolicy resource) is considered insecure. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `ThreatOverride` fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | Required. Threat action override. For some threat types, only a subset of actions applies. Values: `THREAT_ACTION_UNSPECIFIED`, `DEFAULT_ACTION`, `ALLOW`, `ALERT`, `DENY`. |
| `threatId` | string | Required. Vendor-specific ID of a threat to override. |
| `type` | string enum | Output only. Type of the threat (read only). Values: `THREAT_TYPE_UNSPECIFIED`, `UNKNOWN`, `VULNERABILITY`, `ANTIVIRUS`, `SPYWARE`, `DNS`. |

### `ThreatPreventionProfile` fields

| Field | Type | Description |
|---|---|---|
| `antivirusOverrides` | `array<AntivirusOverride>` | Optional. Configuration for overriding antivirus actions per protocol. |
| `severityOverrides` | `array<SeverityOverride>` | Optional. Configuration for overriding threats actions by severity match. |
| `threatOverrides` | `array<ThreatOverride>` | Optional. Configuration for overriding threats actions by threat_id match. If a threat is matched both by configuration provided in severity_overrides and threat_overrides, the threat_overrides action is applied. |

### `TlsInspectionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `caPool` | string | Required. A CA pool resource used to issue interception certificates. The CA pool string has a relative resource path following the form "projects/{project}/locations/{location}/caPools/{ca_pool}". |
| `certificateIssuanceMode` | string enum | Optional. The mode used to issue certificates (local CA signing vs direct leaf). Values: `CERTIFICATE_ISSUANCE_MODE_UNSPECIFIED`, `DIRECT_LEAF_PROVISIONING`, `LOCAL_INTERMEDIATE_CA_SIGNING`. |
| `createTime` | string (google-datetime) | Output only. The timestamp when the resource was created. |
| `customTlsFeatures` | `array<string>` | Optional. List of custom TLS cipher suites selected. This field is valid only if the selected tls_feature_profile is CUSTOM. The compute.SslPoliciesService.ListAvailableFeatures method returns the set of features that can be specified in this list. Note that Secure Web Proxy does not yet honor this field. |
| `description` | string | Optional. Free-text description of the resource. |
| `excludePublicCaSet` | boolean | Optional. If FALSE (the default), use our default set of public CAs in addition to any CAs specified in trust_config. These public CAs are currently based on the Mozilla Root Program and are subject to change over time. If TRUE, do not accept our default set of public CAs. Only CAs specified in trust_config will be accepted. This defaults to FALSE (use public CAs in addition to trust_config) for backwards compatibility, but trusting public root CAs is \*not recommended\* unless the traffic in question is outbound to public web servers. When possible, prefer setting this to "false" and explicitly specifying trusted CAs and certificates in a TrustConfig. Note that Secure Web Proxy does not yet honor this field. |
| `minTlsVersion` | string enum | Optional. Minimum TLS version that the firewall should use when negotiating connections with both clients and servers. If this is not set, then the default value is to allow the broadest set of clients and servers (TLS 1.0 or higher). Setting this to more restrictive values may improve security, but may also prevent the firewall from connecting to some clients or servers. Note that Secure Web Proxy does not yet honor this field. Values: `TLS_VERSION_UNSPECIFIED`, `TLS_1_0`, `TLS_1_1`, `TLS_1_2`, `TLS_1_3`. |
| `name` | string | Required. Name of the resource. Name is of the form projects/{project}/locations/{location}/tlsInspectionPolicies/{tls_inspection_policy} tls_inspection_policy should match the pattern:(^\[a-z\](\[a-z0-9-\]{0,61}\[a-z0-9\])?$). |
| `tlsFeatureProfile` | string enum | Optional. The selected Profile. If this is not set, then the default value is to allow the broadest set of clients and servers ("PROFILE_COMPATIBLE"). Setting this to more restrictive values may improve security, but may also prevent the TLS inspection proxy from connecting to some clients or servers. Note that Secure Web Proxy does not yet honor this field. Values: `PROFILE_UNSPECIFIED`, `PROFILE_COMPATIBLE`, `PROFILE_MODERN`, `PROFILE_RESTRICTED`, `PROFILE_CUSTOM`. |
| `trustConfig` | string | Optional. A TrustConfig resource used when making a connection to the TLS server. This is a relative resource path following the form "projects/{project}/locations/{location}/trustConfigs/{trust_config}". This is necessary to intercept TLS connections to servers with certificates signed by a private CA or self-signed certificates. Note that Secure Web Proxy does not yet honor this field. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the resource was updated. |

### `UrlFilter` fields

| Field | Type | Description |
|---|---|---|
| `filteringAction` | string enum | Required. The action taken when this filter is applied. Values: `URL_FILTERING_ACTION_UNSPECIFIED`, `ALLOW`, `DENY`. |
| `priority` | integer (int32) | Required. The priority of this filter within the URL Filtering Profile. Lower integers indicate higher priorities. The priority of a filter must be unique within a URL Filtering Profile. |
| `urls` | `array<string>` | Required. The list of strings that a URL must match with for this filter to be applied. |

### `UrlFilteringProfile` fields

| Field | Type | Description |
|---|---|---|
| `urlFilters` | `array<UrlFilter>` | Optional. The list of filtering configs in which each config defines an action to take for some URL match. |

### `UrlList` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time when the security policy was created. |
| `description` | string | Optional. Free-text description of the resource. |
| `name` | string | Required. Name of the resource provided by the user. Name is of the form projects/{project}/locations/{location}/urlLists/{url_list} url_list should match the pattern:(^\[a-z\](\[a-z0-9-\]{0,61}\[a-z0-9\])?$). |
| `updateTime` | string (google-datetime) | Output only. Time when the security policy was updated. |
| `values` | `array<string>` | Required. FQDNs and URLs. |

### `ValidationCA` fields

| Field | Type | Description |
|---|---|---|
| `certificateProviderInstance` | CertificateProviderInstance | The certificate provider instance specification that will be passed to the data plane, which will be used to load necessary credential information. |
| `grpcEndpoint` | GoogleCloudNetworksecurityV1GrpcEndpoint | gRPC specific configuration to access the gRPC server to obtain the CA certificate. |

### `ValidationCA` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `certificateProviderInstance` | CertificateProviderInstance | The certificate provider instance specification that will be passed to the data plane, which will be used to load necessary credential information. |
| `grpcEndpoint` | GoogleCloudNetworksecurityV1beta1GrpcEndpoint | gRPC specific configuration to access the gRPC server to obtain the CA certificate. |

### `WildfireAnalysisProfile` fields

| Field | Type | Description |
|---|---|---|
| `wildfireInlineCloudAnalysisRules` | `array<WildfireInlineCloudAnalysisRule>` | Optional. Configuration for Advanced malware sandbox inline cloud analysis. |
| `wildfireInlineMlOverrides` | `array<WildfireInlineMlOverride>` | Optional. Configuration for overriding inline ML Advanced malware sandbox actions per protocol. |
| `wildfireInlineMlSetting` | WildfireInlineMlSettings | Optional. Settings for Advanced malware sandbox inline ML analysis. |
| `wildfireInlineMlSettings` | `array<WildfireInlineMlSettings>` | Optional. Deprecated: Use `wildfire_inline_ml_setting` instead. Settings for Advanced malware sandbox inline ML analysis. REST JSON field name of the replacement (a separate field with its own type; see its row): `wildfireInlineMlSetting` (`wildfire_inline_ml_setting` in the description). |
| `wildfireOverrides` | `array<WildfireOverride>` | Optional. Configuration for overriding Advanced malware sandbox actions per protocol. |
| `wildfireRealtimeLookup` | boolean | Optional. Whether to hold the transfer of a file while the Advanced malware sandbox real-time signature cloud performs a signature lookup. The default value is `false`. |
| `wildfireSubmissionRules` | `array<WildfireSubmissionRule>` | Optional. Configurations for Advanced malware sandbox (WildFire) file submissions. |
| `wildfireThreatOverrides` | `array<WildfireThreatOverride>` | Optional. Configuration for overriding the Advanced malware sandbox threat action by `threat_id` match. |

### `WildfireInlineCloudAnalysisRule` fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | Required. Action to take when a threat is detected using Advanced malware sandbox inline cloud analysis. The default value is `DENY`. Values: `WILDFIRE_INLINE_CLOUD_ANALYSIS_ACTION_UNSPECIFIED`, `ALLOW`, `DENY`, `ALERT`. |
| `customFileTypes` | WildfireInlineCloudAnalysisRuleCustomFileTypes | Submit a custom list of file types for Advanced malware sandbox inline cloud analysis. |
| `direction` | string enum | Required. Direction for the files to be analyzed by Advanced malware sandbox inline cloud analysis. Values: `DIRECTION_UNSPECIFIED`, `UPLOAD`, `DOWNLOAD`, `BOTH`. |
| `fileSelectionMode` | string enum | Required. File selection mode for Advanced malware sandbox inline cloud analysis. Values: `FILE_SELECTION_MODE_UNSPECIFIED`, `ALL_FILE_TYPES`, `CUSTOM_FILE_TYPES`. |

### `WildfireInlineCloudAnalysisRuleCustomFileTypes` fields

| Field | Type | Description |
|---|---|---|
| `fileTypes` | `array<string enum>` | Required. File types to be submitted for Advanced malware sandbox inline cloud analysis. Values: `FILE_TYPE_UNSPECIFIED`, `PE`. |

### `WildfireInlineMlFileException` fields

| Field | Type | Description |
|---|---|---|
| `filename` | string | Optional. Name of the file to exclude from Advanced malware sandbox inline ML analysis. |
| `partialHash` | string | Required. Machine learning partial hash of the file to exclude from Advanced malware sandbox inline ML analysis. |

### `WildfireInlineMlOverride` fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | Required. The action to take for Advanced malware sandbox inline ML override. Values: `WILDFIRE_THREAT_ACTION_UNSPECIFIED`, `WILDFIRE_DEFAULT_ACTION`, `WILDFIRE_ALLOW`, `WILDFIRE_ALERT`, `WILDFIRE_DENY`. |
| `protocol` | string enum | Required. Protocol to match for Advanced malware sandbox inline ML override. Values: `WILDFIRE_PROTOCOL_UNSPECIFIED`, `WILDFIRE_SMTP`, `WILDFIRE_SMB`, `WILDFIRE_POP3`, `WILDFIRE_IMAP`, `WILDFIRE_HTTP2`, `WILDFIRE_HTTP`, `WILDFIRE_FTP`. |

### `WildfireInlineMlSettings` fields

| Field | Type | Description |
|---|---|---|
| `fileExceptions` | `array<WildfireInlineMlFileException>` | Optional. List of files to exclude from Advanced malware sandbox inline ML analysis. |
| `inlineMlConfigs` | `array<WildfireInlineMlSettingsInlineMlConfig>` | Optional. List of inline ML configurations to enable in Advanced malware sandbox inline ML analysis. |

### `WildfireInlineMlSettingsInlineMlConfig` fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | Required. Action to take when a threat is detected using inline ML. Values: `INLINE_ML_ACTION_UNSPECIFIED`, `DISABLE`, `ALERT`, `ENABLE`. |
| `fileType` | string enum | Required. File type to configure inline ML for. Values: `INLINE_ML_CONFIG_UNSPECIFIED`, `WINDOWS_EXECUTABLE`, `POWERSHELL_SCRIPT1`, `POWERSHELL_SCRIPT2`, `ELF`, `MS_OFFICE`, `SHELL`, `OOXML`, `MACHO`. |

### `WildfireOverride` fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | Required. Threat action override. For some threat types, only a subset of actions applies. Values: `WILDFIRE_THREAT_ACTION_UNSPECIFIED`, `WILDFIRE_DEFAULT_ACTION`, `WILDFIRE_ALLOW`, `WILDFIRE_ALERT`, `WILDFIRE_DENY`. |
| `protocol` | string enum | Required. Protocol to match. Values: `WILDFIRE_PROTOCOL_UNSPECIFIED`, `WILDFIRE_SMTP`, `WILDFIRE_SMB`, `WILDFIRE_POP3`, `WILDFIRE_IMAP`, `WILDFIRE_HTTP2`, `WILDFIRE_HTTP`, `WILDFIRE_FTP`. |

### `WildfireSubmissionRule` fields

| Field | Type | Description |
|---|---|---|
| `customFileTypes` | WildfireSubmissionRuleCustomFileTypes | Submit a custom list of file types for Advanced malware sandbox analysis. |
| `direction` | string enum | Required. Direction for the files to be analyzed by Advanced malware sandbox. Values: `DIRECTION_UNSPECIFIED`, `UPLOAD`, `DOWNLOAD`, `BOTH`. |
| `fileSelectionMode` | string enum | Required. File selection mode for Advanced malware sandbox analysis. Values: `FILE_SELECTION_MODE_UNSPECIFIED`, `ALL_FILE_TYPES`, `CUSTOM_FILE_TYPES`. |

### `WildfireSubmissionRuleCustomFileTypes` fields

| Field | Type | Description |
|---|---|---|
| `fileTypes` | `array<string enum>` | Required. File types to be submitted for Advanced malware sandbox analysis. Values: `FILE_TYPE_UNSPECIFIED`, `APK`, `ARCHIVE`, `EMAIL_LINK`, `FLASH`, `JAR`, `LINUX`, `MS_OFFICE`, `PDF`, `PE`, `SCRIPT`. |

### `WildfireThreatOverride` fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | Required. Threat action override. Values: `WILDFIRE_THREAT_ACTION_UNSPECIFIED`, `WILDFIRE_DEFAULT_ACTION`, `WILDFIRE_ALLOW`, `WILDFIRE_ALERT`, `WILDFIRE_DENY`. |
| `threatId` | string | Required. Threat ID to match. |

### `WildfireVerdictChangeRequest` fields

| Field | Type | Description |
|---|---|---|
| `comment` | string | Required. The justification for the verdict change request. The maximum length is 2048 characters. |
| `createTime` | string (google-datetime) | Output only. The timestamp when the `WildfireVerdictChangeRequest` was created. |
| `fileName` | string | Output only. The file name of the malware sample. |
| `fileType` | string | Output only. The file type of the malware sample. |
| `finalVerdict` | string enum | Output only. The final verdict of the malware sample. Values: `WILDFIRE_SAMPLE_VERDICT_UNKNOWN`, `BENIGN`, `MALWARE`, `GRAYWARE`, `PHISHING`. |
| `name` | string | Output only. Identifier. The relative name of the `WildfireVerdictChangeRequest`. This is a unique identifier generated by the third-party API. Format: `organizations/{organization}/locations/{location}/firewallEndpoints/{firewall_endpoint}/wildfireVerdictChangeRequests/{wildfire_verdict_change_request_id}` or `projects/{project}/locations/{location}/firewallEndpoints/{firewall_endpoint}/wildfireVerdictChangeRequests/{wildfire_verdict_change_request_id}`. Where `{wildfire_verdict_change_request_id}` is an ID in the format `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$`. |
| `newVerdict` | string enum | Required. The suggested verdict to apply to the malware sample. Values: `WILDFIRE_SAMPLE_VERDICT_UNKNOWN`, `BENIGN`, `MALWARE`, `GRAYWARE`, `PHISHING`. |
| `oldVerdict` | string enum | Output only. The original verdict of the malware sample. Values: `WILDFIRE_SAMPLE_VERDICT_UNKNOWN`, `BENIGN`, `MALWARE`, `GRAYWARE`, `PHISHING`. |
| `resolutionTime` | string (google-datetime) | Output only. The timestamp when the `WildfireVerdictChangeRequest` was resolved. |
| `sha256` | string | Required. The SHA256 hash (FIPS 180-4 (https://csrc.nist.gov/publications/detail/fips/180/4/final)) of the malware sample that requires a verdict change. |
| `sourceRegion` | string | Output only. The region of the file associated with the malware sample. |
| `state` | string enum | Output only. The review state of the `WildfireVerdictChangeRequest`. Values: `VERDICT_CHANGE_REQUEST_STATE_UNSPECIFIED`, `OPEN`, `CLOSED`, `PENDING`. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when the `WildfireVerdictChangeRequest` was last updated. |
| `wildfireVerdictChangeRequestId` | string | Output only. The ID of the `WildfireVerdictChangeRequest`. This is a unique identifier generated by the third-party API. Format: `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `networksecurity` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/networksecurity.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/networksecurity.v1.json, v1beta1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/networksecurity.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Corrected from the official docs (the Discovery text above is verbatim): the `TlsInspectionPolicy.excludePublicCaSet` description says "If TRUE, do not accept our default set of public CAs. Only CAs specified in trust_config will be accepted" and that trusting public root CAs is not recommended, but then says "prefer setting this to \"false\" and explicitly specifying trusted CAs and certificates in a TrustConfig". By the same description, `false` keeps the public CAs trusted in addition to the TrustConfig; to accept only the CAs in the TrustConfig, set `excludePublicCaSet` to `true`.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Deprecated: `WildfireAnalysisProfile.wildfireInlineMlSettings` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `wildfire_inline_ml_setting` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `wildfireInlineMlSetting` (`wildfire_inline_ml_setting` in the description).
- Added to the Discovery description: the `WildfireAnalysisProfile.wildfireInlineMlSettings` row ends with the sentence "REST JSON field name of the replacement (a separate field with its own type; see its row): `wildfireInlineMlSetting` (`wildfire_inline_ml_setting` in the description)."; the Discovery description is only "Optional. Deprecated: Use `wildfire_inline_ml_setting` instead. Settings for Advanced malware sandbox inline ML analysis." and the added sentence names the REST JSON field of the replacement.
- Source: https://networksecurity.googleapis.com/$discovery/rest?version=v1, https://networksecurity.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
