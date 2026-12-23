---
source: https://apigee.googleapis.com/$discovery/rest?version=v1
---

# Apigee API message schemas (apigee) (part 1/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/apigee/`.

### `EdgeConfigstoreBundleBadBundle`

- Describes why a bundle is invalid. Intended for use in error details.
- Version: v1

### `EdgeConfigstoreBundleBadBundleViolation`

- A message type used to describe a single bundle validation error.
- Version: v1

### `GoogleApiHttpBody`

- Message that represents an arbitrary HTTP body. It should only be used for payload formats that can't be represented as JSON, such as raw binary or an HTML page. This message can be used both in streaming and non-streaming API methods in the request as well as the response. It can be used as a top-level request field, which is convenient if one wants to extract parameters from either the URL or HTTP template into the request fields and also want access to the raw HTTP body. Example: message GetResourceRequest { // A unique request id. string request_id = 1; // The raw HTTP body is bound to this field. google.api.HttpBody http_body = 2; } service ResourceService { rpc GetResource(GetResourceRequest) returns (google.api.HttpBody); rpc UpdateResource(google.api.HttpBody) returns (google.protobuf.Empty); } Example with streaming methods: service CaldavService { rpc GetCalendar(stream google.api.HttpBody) returns (stream google.api.HttpBody); rpc UpdateCalendar(stream google.api.HttpBody) returns (stream google.api.HttpBody); } Use of this type only changes how the request and response bodies are handled, all other features will continue to work unchanged.
- Version: v1

### `GoogleCloudApigeeV1APIProductAssociation`

- APIProductAssociation has the API product and its administrative state association.
- Version: v1

### `GoogleCloudApigeeV1Access`

- Version: v1

### `GoogleCloudApigeeV1AccessGet`

- Get action. For example, "Get" : { "name" : "target.name", "value" : "default" }
- Version: v1

### `GoogleCloudApigeeV1AccessLoggingConfig`

- Access logging configuration enables customers to ship the access logs from the tenant projects to their own project's cloud logging. The feature is at the instance level ad disabled by default. It can be enabled during CreateInstance or UpdateInstance.
- Version: v1

### `GoogleCloudApigeeV1AccessRemove`

- Remove action. For example, "Remove" : { "name" : "target.name", "success" : true }
- Version: v1

### `GoogleCloudApigeeV1AccessSet`

- Set action. For example, "Set" : { "name" : "target.name", "success" : true, "value" : "default" }
- Version: v1

### `GoogleCloudApigeeV1ActivateNatAddressRequest`

- Request for ActivateNatAddressRequest. Activate the nat address request.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudApigeeV1AddonsConfig`

- Add-on configurations for the Apigee organization.
- Version: v1

### `GoogleCloudApigeeV1AdjustAppGroupBalanceRequest`

- Request for AdjustAppGroupBalance.
- Version: v1

### `GoogleCloudApigeeV1AdjustDeveloperBalanceRequest`

- Request for AdjustDeveloperBalance.
- Version: v1

### `GoogleCloudApigeeV1AdvancedApiOpsConfig`

- Configuration for the Advanced API Ops add-on.
- Version: v1

### `GoogleCloudApigeeV1Alias`

- Reference to a certificate or key/certificate pair.
- Version: v1

### `GoogleCloudApigeeV1AliasRevisionConfig`

- Version: v1

### `GoogleCloudApigeeV1AnalyticsConfig`

- Configuration for the Analytics add-on.
- Version: v1

### `GoogleCloudApigeeV1ApiCategory`

- `ApiCategory` represents an API category. Catalog items can be tagged with API categories; users viewing the API catalog in the portal will have the option to browse the catalog by category.
- Version: v1

### `GoogleCloudApigeeV1ApiCategoryResponse`

- The API category resource wrapped with response status, error_code, etc.
- Version: v1

### `GoogleCloudApigeeV1ApiDebugSession`

- Session carries the debug session id and its creation time.
- Version: v1

### `GoogleCloudApigeeV1ApiDoc`

- `ApiDoc` represents an API catalog item. Catalog items are used in two ways in a portal: - Users can browse and interact with a visual representation of the API documentation - The `api_product_name` field provides a link to a backing \[API product\] (/apigee/docs/reference/apis/apigee/rest/v1/organizations.apiproducts). Through this link, portal users can create and manage developer apps linked to one or more API products.
- Version: v1

### `GoogleCloudApigeeV1ApiDocDocumentation`

- The documentation for a catalog item.
- Version: v1

### `GoogleCloudApigeeV1ApiDocDocumentationResponse`

- The catalog item documentation wrapped with response status, error_code, etc.
- Version: v1

### `GoogleCloudApigeeV1ApiDocResponse`

- The catalog item resource wrapped with response status, error_code, etc.
- Version: v1

### `GoogleCloudApigeeV1ApiProduct`

- Version: v1

### `GoogleCloudApigeeV1ApiProductRef`

- Version: v1

### `GoogleCloudApigeeV1ApiProxy`

- Metadata describing the API proxy
- Version: v1

### `GoogleCloudApigeeV1ApiProxyRevision`

- API proxy revision.
- Version: v1

### `GoogleCloudApigeeV1ApiSecurityConfig`

- Configurations of the API Security add-on.
- Version: v1

### `GoogleCloudApigeeV1ApiSecurityRuntimeConfig`

- Response for GetApiSecurityRuntimeConfig\[EnvironmentService.GetApiSecurityRuntimeConfig\].
- Version: v1

### `GoogleCloudApigeeV1ApimServiceExtension`

- APIM Service Extension is a resource under an Apigee Organization that is used to create APIM Service Extension to route traffic to existing X instances.
- Version: v1

### `GoogleCloudApigeeV1ApimServiceExtensionExtension`

- Extension configuration for Apigee extension processor service extension.
- Version: v1

### `GoogleCloudApigeeV1ApimServiceExtensionNetworkConfig`

- Network configuration for the APIM service extension.
- Version: v1

### `GoogleCloudApigeeV1App`

- Version: v1

### `GoogleCloudApigeeV1AppGroup`

- AppGroup contains the request/response fields representing the logical grouping of apps. Note that appgroup_id, create_time and update_time cannot be changed by the user, and gets updated by the system. The name and the organization once provided cannot be edited subsequently.
- Version: v1

### `GoogleCloudApigeeV1AppGroupApp`

- Response for \[GetAppGroupApp\].\[AppGroupApps.GetAppGroupApp\], \[CreateAppGroupAppRequest\].\[AppGroupApp.CreateAppGroupAppRequest\] and \[DeleteAppGroupApp\].\[AppGroupApp.DeleteAppGroupApp\]
- Version: v1

### `GoogleCloudApigeeV1AppGroupAppKey`

- AppGroupAppKey contains all the information associated with the credentials.
- Version: v1

### `GoogleCloudApigeeV1AppGroupBalance`

- AppGroupBalance for the AppGroup.
- Version: v1

### `GoogleCloudApigeeV1AppGroupBalanceWallet`

- Wallet used to manage an account balance for a particular currency.
- Version: v1

### `GoogleCloudApigeeV1AppGroupMonetizationConfig`

- Monetization configuration for the AppGroup.
- Version: v1

### `GoogleCloudApigeeV1AppGroupSubscription`

- AppGroup Subscription details.
- Version: v1

### `GoogleCloudApigeeV1ArchiveDeployment`

- Archive Deployment information.
- Version: v1

### `GoogleCloudApigeeV1AsyncApiDocumentation`

- AsyncAPI Specification documentation for a catalog item.
- Version: v1

### `GoogleCloudApigeeV1AsyncQuery`

- Version: v1

### `GoogleCloudApigeeV1AsyncQueryResult`

- Version: v1

### `GoogleCloudApigeeV1AsyncQueryResultView`

- Version: v1

### `GoogleCloudApigeeV1Attribute`

- Key-value pair to store extra metadata.
- Version: v1

### `GoogleCloudApigeeV1Attributes`

- Version: v1

### `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequest`

- Request for BatchComputeSecurityAssessmentResults.
- Version: v1

### `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestApiHubApiArray`

- Message for the array of API Hub APIs.
- Version: v1

### `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestApiHubGatewayArray`

- Message for the array of API Hub Gateways.
- Version: v1

### `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestIncludeAll`

- Message for include_all_resources option.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestResourceArray`

- Message for the array of resources. For Apigee, the proxies are resources.
- Version: v1

### `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestResourceArrayResource`

- Resource for which we are computing security assessment.
- Version: v1

### `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsResponse`

- Response for BatchComputeSecurityAssessmentResults.
- Version: v1

### `GoogleCloudApigeeV1BatchUpdateSecurityIncidentsRequest`

- Request for BatchUpdateSecurityIncident.
- Version: v1

### `GoogleCloudApigeeV1BatchUpdateSecurityIncidentsResponse`

- Response for BatchUpdateSecurityIncident.
- Version: v1

### `GoogleCloudApigeeV1CanaryEvaluation`

- CanaryEvaluation represents the canary analysis between two versions of the runtime that is serving requests.
- Version: v1

### `GoogleCloudApigeeV1CanaryEvaluationMetricLabels`

- Labels that can be used to filter Apigee metrics.
- Version: v1

### `GoogleCloudApigeeV1CertInfo`

- X.509 certificate as defined in RFC 5280.
- Version: v1

### `GoogleCloudApigeeV1Certificate`

- Version: v1

### `GoogleCloudApigeeV1CommonNameConfig`

- Version: v1

### `GoogleCloudApigeeV1ComputeEnvironmentScoresRequest`

- Request for ComputeEnvironmentScores.
- Version: v1

### `GoogleCloudApigeeV1ComputeEnvironmentScoresRequestFilter`

- Filter scores by component path. Used custom filter instead of AIP-160 as the use cases are highly constrained and predictable.
- Version: v1

### `GoogleCloudApigeeV1ComputeEnvironmentScoresResponse`

- Response for ComputeEnvironmentScores.
- Version: v1

### `GoogleCloudApigeeV1ConfigVersion`

- Version of the API proxy configuration schema. Currently, only 4.0 is supported.
- Version: v1

### `GoogleCloudApigeeV1ConnectorsPlatformConfig`

- Configuration for the Connectors Platform add-on.
- Version: v1

### `GoogleCloudApigeeV1ControlPlaneAccess`

- ControlPlaneAccess is the request body and response body of UpdateControlPlaneAccess. and the response body of GetControlPlaneAccess. The input identities contains an array of service accounts to grant access to the respective control plane resource, with each service account specified using the following format: `serviceAccount:`\*\*\*service-account-name\*\*\*. The \*\*\*service-account-name\*\*\* is formatted like an email address. For example: `my-control-plane-service_account@my_project_id.iam.gserviceaccount.com` You might specify multiple service accounts, for example, if you have multiple environments and wish to assign a unique service account to each one.
- Version: v1

### `GoogleCloudApigeeV1Credential`

- Version: v1

### `GoogleCloudApigeeV1CreditAppGroupBalanceRequest`

- Request for CreditAppGroupBalance.
- Version: v1

### `GoogleCloudApigeeV1CreditDeveloperBalanceRequest`

- Request for CreditDeveloperBalance.
- Version: v1

### `GoogleCloudApigeeV1CustomReport`

- Version: v1

### `GoogleCloudApigeeV1CustomReportMetric`

- This encapsulates a metric property of the form sum(message_count) where name is message_count and function is sum
- Version: v1

### `GoogleCloudApigeeV1DataCollector`

- Data collector configuration.
- Version: v1

### `GoogleCloudApigeeV1DataCollectorConfig`

- Data collector and its configuration.
- Version: v1

### `GoogleCloudApigeeV1Datastore`

- The data store defines the connection to export data repository (Cloud Storage, BigQuery), including the credentials used to access the data repository.
- Version: v1

### `GoogleCloudApigeeV1DatastoreConfig`

- Configuration detail for datastore
- Version: v1

### `GoogleCloudApigeeV1DateRange`

- Date range of the data to export.
- Version: v1

### `GoogleCloudApigeeV1DebugMask`

- Version: v1

### `GoogleCloudApigeeV1DebugSession`

- Version: v1

### `GoogleCloudApigeeV1DebugSessionTransaction`

- A transaction contains all of the debug information of the entire message flow of an API call processed by the runtime plane. The information is collected and recorded at critical points of the message flow in the runtime apiproxy.
- Version: v1

### `GoogleCloudApigeeV1DeleteCustomReportResponse`

- Version: v1

### `GoogleCloudApigeeV1DeleteResponse`

- Response for certain delete operations.
- Version: v1

### `GoogleCloudApigeeV1Deployment`

- Deployment represents a deployment of an API proxy or shared flow.
- Version: v1

### `GoogleCloudApigeeV1DeploymentChangeReport`

- Response for GenerateDeployChangeReport and GenerateUndeployChangeReport. This report contains any validation failures that would cause the deployment to be rejected, as well changes and conflicts in routing that may occur due to the new deployment. The existence of a routing warning does not necessarily imply that the deployment request is bad, if the desired state of the deployment request is to effect a routing change. The primary purposes of the routing messages are: 1) To inform users of routing changes that may have an effect on traffic currently being routed to other existing deployments. 2) To warn users if some base path in the proxy will not receive traffic due to an existing deployment having already claimed that base path. The presence of routing conflicts/changes will not cause non-dry-run DeployApiProxy/UndeployApiProxy requests to be rejected.
- Version: v1

### `GoogleCloudApigeeV1DeploymentChangeReportRoutingChange`

- Describes a potential routing change that may occur as a result of some deployment operation.
- Version: v1

### `GoogleCloudApigeeV1DeploymentChangeReportRoutingConflict`

- Describes a routing conflict that may cause a deployment not to receive traffic at some base path.
- Version: v1

### `GoogleCloudApigeeV1DeploymentChangeReportRoutingDeployment`

- Tuple representing a base path and the deployment containing it.
- Version: v1

### `GoogleCloudApigeeV1DeploymentConfig`

- NEXT ID: 11
- Version: v1

### `GoogleCloudApigeeV1DeploymentGroupConfig`

- DeploymentGroupConfig represents a deployment group that should be present in a particular environment.
- Version: v1

### `GoogleCloudApigeeV1Developer`

- Version: v1

### `GoogleCloudApigeeV1DeveloperApp`

- Version: v1

### `GoogleCloudApigeeV1DeveloperAppKey`

- Version: v1

### `GoogleCloudApigeeV1DeveloperBalance`

- Account balance for the developer.
- Version: v1

### `GoogleCloudApigeeV1DeveloperBalanceWallet`

- Wallet used to manage an account balance for a particular currency.
- Version: v1

### `GoogleCloudApigeeV1DeveloperMonetizationConfig`

- Monetization configuration for the developer.
- Version: v1

### `GoogleCloudApigeeV1DeveloperSubscription`

- Structure of a DeveloperSubscription.
- Version: v1

### `GoogleCloudApigeeV1DimensionMetric`

- Encapsulates a metric grouped by dimension.
- Version: v1

### `GoogleCloudApigeeV1DisableSecurityActionRequest`

- Message to disable an enabled SecurityAction.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudApigeeV1DnsZone`

- A DNS zone is a resource under an Apigee organization that is used to create a DNS peering with Apigee's network. DNS peering will let Apigee instances resolve the hostnames created in a peered network.
- Version: v1

### `GoogleCloudApigeeV1DnsZonePeeringConfig`

- Fields for DNS PEERING zone.
- Version: v1

### `GoogleCloudApigeeV1DocumentationFile`

- Documentation file contents for a catalog item.
- Version: v1

### `GoogleCloudApigeeV1EnableSecurityActionRequest`

- Message to enable a disabled SecurityAction.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudApigeeV1EndpointAttachment`

- Apigee endpoint attachment. For more information, see Southbound networking patterns (https://cloud.google.com/apigee/docs/api-platform/architecture/southbound-networking-patterns-endpoints).
- Version: v1

### `GoogleCloudApigeeV1EndpointChainingRule`

- EndpointChainingRule specifies the proxies contained in a particular deployment group, so that other deployment groups can find them in chaining calls.
- Version: v1

### `GoogleCloudApigeeV1EntityMetadata`

- Metadata common to many entities in this API.
- Version: v1

### `GoogleCloudApigeeV1Environment`

- Version: v1

### `GoogleCloudApigeeV1EnvironmentClientIPResolutionConfig`

- Configuration for resolving the client ip.
- Version: v1

### `GoogleCloudApigeeV1EnvironmentClientIPResolutionConfigHeaderIndexAlgorithm`

- Resolves the client ip based on a custom header.
- Version: v1

### `GoogleCloudApigeeV1EnvironmentConfig`

- Version: v1

### `GoogleCloudApigeeV1EnvironmentConfigClientIPResolutionConfig`

- Configuration for resolving the client ip.
- Version: v1

### `GoogleCloudApigeeV1EnvironmentConfigClientIPResolutionConfigHeaderIndexAlgorithm`

- Resolves the client ip based on a custom header.
- Version: v1

### `GoogleCloudApigeeV1EnvironmentGroup`

- EnvironmentGroup configuration. An environment group is used to group one or more Apigee environments under a single host name.
- Version: v1

### `GoogleCloudApigeeV1EnvironmentGroupAttachment`

- EnvironmentGroupAttachment is a resource which defines an attachment of an environment to an environment group.
- Version: v1

### `GoogleCloudApigeeV1EnvironmentGroupConfig`

- EnvironmentGroupConfig is a revisioned snapshot of an EnvironmentGroup and its associated routing rules.
- Version: v1

### `GoogleCloudApigeeV1ExpireAppGroupSubscriptionRequest`

- Request for ExpireAppGroupSubscription.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudApigeeV1ExpireDeveloperSubscriptionRequest`

- Request for ExpireDeveloperSubscription.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudApigeeV1Export`

- Details of an export job.
- Version: v1

### `GoogleCloudApigeeV1ExportRequest`

- Request body for \[CreateExportRequest\]
- Version: v1

### `GoogleCloudApigeeV1FlowHook`

- Version: v1

### `GoogleCloudApigeeV1FlowHookConfig`

- Version: v1

### `GoogleCloudApigeeV1GenerateDownloadUrlRequest`

- Request for GenerateDownloadUrl method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudApigeeV1GenerateDownloadUrlResponse`

- Response for GenerateDownloadUrl method.
- Version: v1

### `GoogleCloudApigeeV1GenerateUploadUrlRequest`

- Request for GenerateUploadUrl method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudApigeeV1GenerateUploadUrlResponse`

- Response for GenerateUploadUrl method.
- Version: v1

### `GoogleCloudApigeeV1GetAsyncQueryResultUrlResponse`

- The response for GetAsyncQueryResultUrl
- Version: v1

### `GoogleCloudApigeeV1GetAsyncQueryResultUrlResponseURLInfo`

- A Signed URL and the relevant metadata associated with it.
- Version: v1

### `GoogleCloudApigeeV1GetSyncAuthorizationRequest`

- Request for GetSyncAuthorization.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudApigeeV1GraphQLOperation`

- Represents the pairing of GraphQL operation types and the GraphQL operation name.
- Version: v1

### `GoogleCloudApigeeV1GraphQLOperationConfig`

- Binds the resources in a proxy or remote service with the GraphQL operation and its associated quota enforcement.
- Version: v1

### `GoogleCloudApigeeV1GraphQLOperationGroup`

- List of graphQL operation configuration details associated with Apigee API proxies or remote services. Remote services are non-Apigee proxies, such as Istio-Envoy.
- Version: v1

### `GoogleCloudApigeeV1GraphqlDocumentation`

- GraphQL documentation for a catalog item.
- Version: v1

### `GoogleCloudApigeeV1GrpcOperationConfig`

- Binds the resources in a proxy or remote service with the gRPC operation and its associated quota enforcement.
- Version: v1

### Shape of `EdgeConfigstoreBundleBadBundle`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "violations": "array<EdgeConfigstoreBundleBadBundleViolation>"
}
```

### Example `EdgeConfigstoreBundleBadBundle` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "violations": []
}
```

## Options / Props

### `EdgeConfigstoreBundleBadBundle` fields

| Field | Type | Description |
|---|---|---|
| `violations` | `array<EdgeConfigstoreBundleBadBundleViolation>` | Describes all precondition violations. |

### `EdgeConfigstoreBundleBadBundleViolation` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | A description of why the bundle is invalid and how to fix it. |
| `filename` | string | The filename (including relative path from the bundle root) in which the error occurred. |

### `GoogleApiHttpBody` fields

| Field | Type | Description |
|---|---|---|
| `contentType` | string | The HTTP Content-Type header value specifying the content type of the body. |
| `data` | string (byte) | The HTTP request/response body as raw binary. |
| `extensions` | `array<map<string, any>>` | Application specific response metadata. Must be set in the first response for streaming APIs. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `GoogleCloudApigeeV1APIProductAssociation` fields

| Field | Type | Description |
|---|---|---|
| `apiproduct` | string | API product to be associated with the credential. |
| `status` | string | The API product credential associated status. Valid values are `approved` or `revoked`. |

### `GoogleCloudApigeeV1Access` fields

| Field | Type | Description |
|---|---|---|
| `Get` | GoogleCloudApigeeV1AccessGet | — |
| `Remove` | GoogleCloudApigeeV1AccessRemove | — |
| `Set` | GoogleCloudApigeeV1AccessSet | — |

### `GoogleCloudApigeeV1AccessGet` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | — |
| `value` | string | — |

### `GoogleCloudApigeeV1AccessLoggingConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Optional. Boolean flag that specifies whether the customer access log feature is enabled. |
| `filter` | string | Optional. Ship the access log entries that match the status_code defined in the filter. The status_code is the only expected/supported filter field. (Ex: status_code) The filter will parse it to the Common Expression Language semantics for expression evaluation to build the filter condition. (Ex: "filter": status_code >= 200 && status_code < 300 ) |

### `GoogleCloudApigeeV1AccessRemove` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | — |
| `success` | boolean | — |

### `GoogleCloudApigeeV1AccessSet` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | — |
| `success` | boolean | — |
| `value` | string | — |

### `GoogleCloudApigeeV1AddonsConfig` fields

| Field | Type | Description |
|---|---|---|
| `advancedApiOpsConfig` | GoogleCloudApigeeV1AdvancedApiOpsConfig | Configuration for the Advanced API Ops add-on. |
| `analyticsConfig` | GoogleCloudApigeeV1AnalyticsConfig | Configuration for the Analytics add-on. Only used in organizations.environments.addonsConfig. |
| `apiSecurityConfig` | GoogleCloudApigeeV1ApiSecurityConfig | Configuration for the API Security add-on. |
| `connectorsPlatformConfig` | GoogleCloudApigeeV1ConnectorsPlatformConfig | Configuration for the Connectors Platform add-on. |
| `integrationConfig` | GoogleCloudApigeeV1IntegrationConfig | Configuration for the Integration add-on. |
| `monetizationConfig` | GoogleCloudApigeeV1MonetizationConfig | Configuration for the Monetization add-on. |

### `GoogleCloudApigeeV1AdjustAppGroupBalanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `adjustment` | GoogleTypeMoney | Required. \* A positive value of `adjustment` means that that the API provider wants to adjust the balance for an under-charged AppGroup i.e. the balance of the AppGroup will decrease. \* A negative value of `adjustment` is not supported. Use credit balance API instead. |

### `GoogleCloudApigeeV1AdjustDeveloperBalanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `adjustment` | GoogleTypeMoney | \* A positive value of `adjustment` means that that the API provider wants to adjust the balance for an under-charged developer i.e. the balance of the developer will decrease. \* A negative value of `adjustment` means that that the API provider wants to adjust the balance for an over-charged developer i.e. the balance of the developer will increase. NOTE: An adjustment cannot increase the balance of the developer beyond the balance as of the most recent credit. For example, if a developer's balance is updated to be $100, and they spend $10, a negative adjustment can only increase the balance of the developer to $100. |

### `GoogleCloudApigeeV1AdvancedApiOpsConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Flag that specifies whether the Advanced API Ops add-on is enabled. |

### `GoogleCloudApigeeV1Alias` fields

| Field | Type | Description |
|---|---|---|
| `alias` | string | Resource ID for this alias. Values must match the regular expression `[^/]{1,255}`. |
| `certsInfo` | GoogleCloudApigeeV1Certificate | Chain of certificates under this alias. |
| `type` | string enum | Type of alias. Values: `ALIAS_TYPE_UNSPECIFIED`, `CERT`, `KEY_CERT`. |

### `GoogleCloudApigeeV1AliasRevisionConfig` fields

| Field | Type | Description |
|---|---|---|
| `location` | string | Location of the alias file. For example, a Google Cloud Storage URI. |
| `name` | string | Name of the alias revision included in the keystore in the following format: `organizations/{org}/environments/{env}/keystores/{keystore}/aliases/{alias}/revisions/{rev}` |
| `type` | string enum | — Values: `ALIAS_TYPE_UNSPECIFIED`, `CERT`, `KEY_CERT`. |

### `GoogleCloudApigeeV1AnalyticsConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Whether the Analytics add-on is enabled. |
| `expireTimeMillis` | string (int64) | Output only. Time at which the Analytics add-on expires in milliseconds since epoch. If unspecified, the add-on will never expire. |
| `state` | string enum | Output only. The state of the Analytics add-on. Values: `ADDON_STATE_UNSPECIFIED`, `ENABLING`, `ENABLED`, `DISABLING`, `DISABLED`. |
| `updateTime` | string (google-datetime) | Output only. The latest update time. |

### `GoogleCloudApigeeV1ApiCategory` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | ID of the category (a UUID). |
| `name` | string | Name of the category. |
| `siteId` | string | Name of the portal. |
| `updateTime` | string (int64) | Time the category was last modified in milliseconds since epoch. |

### `GoogleCloudApigeeV1ApiCategoryResponse` fields

| Field | Type | Description |
|---|---|---|
| `data` | GoogleCloudApigeeV1ApiCategory | The API category resource. |
| `errorCode` | string | Unique error code for the request, if any. |
| `message` | string | Description of the operation. |
| `requestId` | string | Unique ID of the request. |
| `status` | string | Status of the operation. |

### `GoogleCloudApigeeV1ApiDebugSession` fields

| Field | Type | Description |
|---|---|---|
| `apiProxyRevisionId` | string | The revision ID of the deployed API proxy. |
| `createTime` | string (google-datetime) | The first transaction creation timestamp in millisecond, recorded by UAP. |
| `environmentId` | string | The environment ID of the deployed API proxy. |
| `id` | string | The debug session ID. |

### `GoogleCloudApigeeV1ApiDoc` fields

| Field | Type | Description |
|---|---|---|
| `anonAllowed` | boolean | Optional. Boolean flag that manages user access to the catalog item. When true, the catalog item has public visibility and can be viewed anonymously; otherwise, only registered users may view it. Note: when the parent portal is enrolled in the audience management feature (https://cloud.google.com/apigee/docs/api-platform/publish/portal/portal-audience#enrolling_in_the_beta_release_of_the_audience_management_feature), and this flag is set to false, visibility is set to an indeterminate state and must be explicitly specified in the management UI (see Manage the visibility of an API in your portal (https://cloud.google.com/apigee/docs/api-platform/publish/portal/publish-apis#visibility)). Additionally, when enrolled in the audience management feature, updates to this flag will be ignored as visibility permissions must be updated in the management UI. |
| `apiProductName` | string | Required. Immutable. The `name` field of the associated API product. A portal may have only one catalog item associated with a given API product. |
| `categoryIds` | `array<string>` | Optional. The IDs of the API categories to which this catalog item belongs. |
| `description` | string | Optional. Description of the catalog item. Max length is 10,000 characters. |
| `edgeAPIProductName` | string | Optional. Immutable. DEPRECATED: use the `apiProductName` field instead |
| `graphqlEndpointUrl` | string | Optional. DEPRECATED: manage documentation through the `getDocumentation` and `updateDocumentation` methods |
| `graphqlSchema` | string | Optional. DEPRECATED: manage documentation through the `getDocumentation` and `updateDocumentation` methods |
| `graphqlSchemaDisplayName` | string | Optional. DEPRECATED: manage documentation through the `getDocumentation` and `updateDocumentation` methods |
| `id` | string (int64) | Output only. The ID of the catalog item. |
| `imageUrl` | string | Optional. Location of the image used for the catalog item in the catalog. This can be either an image with an external URL or a file path for image files stored in the portal, for example, `/files/book-tree.jpg`. When specifying the URL of an external image, the image won't be uploaded to your assets; additionally, loading the image in the integrated portal will be subject to its availability, which may be blocked or restricted by content security policies. Max length of file path is 2,083 characters. |
| `modified` | string (int64) | Output only. Time the catalog item was last modified in milliseconds since epoch. |
| `published` | boolean | Optional. Denotes whether the catalog item is published to the portal or is in a draft state. When the parent portal is enrolled in the audience management feature (https://cloud.google.com/apigee/docs/api-platform/publish/portal/portal-audience#enrolling_in_the_beta_release_of_the_audience_management_feature), the visibility can be set to public on creation by setting the anonAllowed flag to true or further managed in the management UI (see Manage the visibility of an API in your portal (https://cloud.google.com/apigee/docs/api-platform/publish/portal/publish-apis#visibility)) before it can be visible to any users. If not enrolled in the audience management feature, the visibility is managed by the `anonAllowed` flag. |
| `requireCallbackUrl` | boolean | Optional. Whether a callback URL is required when this catalog item's API product is enabled in a developer app. When true, a portal user will be required to input a URL when managing the app (this is typically used for the app's OAuth flow). |
| `siteId` | string | Output only. The ID of the parent portal. |
| `specId` | string | Optional. DEPRECATED: DO NOT USE |
| `title` | string | Required. The user-facing name of the catalog item. `title` must be a non-empty string with a max length of 255 characters. |
| `visibility` | boolean | Optional. DEPRECATED: use the `published` field instead |

### `GoogleCloudApigeeV1ApiDocDocumentation` fields

| Field | Type | Description |
|---|---|---|
| `asyncApiDocumentation` | GoogleCloudApigeeV1AsyncApiDocumentation | Optional. AsyncAPI Specification documentation. |
| `graphqlDocumentation` | GoogleCloudApigeeV1GraphqlDocumentation | Optional. GraphQL documentation. |
| `oasDocumentation` | GoogleCloudApigeeV1OASDocumentation | Optional. OpenAPI Specification documentation. |

### `GoogleCloudApigeeV1ApiDocDocumentationResponse` fields

| Field | Type | Description |
|---|---|---|
| `data` | GoogleCloudApigeeV1ApiDocDocumentation | Output only. The documentation resource. |
| `errorCode` | string | Output only. Unique error code for the request, if any. |
| `message` | string | Output only. Description of the operation. |
| `requestId` | string | Output only. Unique ID of the request. |
| `status` | string | Output only. Status of the operation. |

### `GoogleCloudApigeeV1ApiDocResponse` fields

| Field | Type | Description |
|---|---|---|
| `data` | GoogleCloudApigeeV1ApiDoc | The catalog item resource. |
| `errorCode` | string | Unique error code for the request, if any. |
| `message` | string | Description of the operation. |
| `requestId` | string | Unique ID of the request. |
| `status` | string | Status of the operation. |

### `GoogleCloudApigeeV1ApiProduct` fields

| Field | Type | Description |
|---|---|---|
| `apiResources` | `array<string>` | Comma-separated list of API resources to be bundled in the API product. By default, the resource paths are mapped from the `proxy.pathsuffix` variable. The proxy path suffix is defined as the URI fragment following the ProxyEndpoint base path. For example, if the `apiResources` element is defined to be `/forecastrss` and the base path defined for the API proxy is `/weather`, then only requests to `/weather/forecastrss` are permitted by the API product. You can select a specific path, or you can select all subpaths with the following wildcard: - `/**`: Indicates that all sub-URIs are included. - `/*` : Indicates that only URIs one level down are included. By default, / supports the same resources as /\*\* as well as the base path defined by the API proxy. For example, if the base path of the API proxy is `/v1/weatherapikey`, then the API product supports requests to `/v1/weatherapikey` and to any sub-URIs, such as `/v1/weatherapikey/forecastrss`, `/v1/weatherapikey/region/CA`, and so on. For more information, see Managing API products. |
| `approvalType` | string | Flag that specifies how API keys are approved to access the APIs defined by the API product. If set to `manual`, the consumer key is generated and returned in "pending" state. In this case, the API keys won't work until they have been explicitly approved. If set to `auto`, the consumer key is generated and returned in "approved" state and can be used immediately. \*\*Note:\*\* Typically, `auto` is used to provide access to free or trial API products that provide limited quota or capabilities. |
| `attributes` | `array<GoogleCloudApigeeV1Attribute>` | Array of attributes that may be used to extend the default API product profile with customer-specific metadata. You can specify a maximum of 18 attributes. Use this property to specify the access level of the API product as either `public`, `private`, or `internal`. Only products marked `public` are available to developers in the Apigee developer portal. For example, you can set a product to `internal` while it is in development and then change access to `public` when it is ready to release on the portal. API products marked as `private` do not appear on the portal, but can be accessed by external developers. |
| `createdAt` | string (int64) | Response only. Creation time of this environment as milliseconds since epoch. |
| `description` | string | Description of the API product. Include key information about the API product that is not captured by other fields. |
| `displayName` | string | Name displayed in the UI or developer portal to developers registering for API access. |
| `environments` | `array<string>` | Comma-separated list of environment names to which the API product is bound. Requests to environments that are not listed are rejected. By specifying one or more environments, you can bind the resources listed in the API product to a specific environment, preventing developers from accessing those resources through API proxies deployed in another environment. This setting is used, for example, to prevent resources associated with API proxies in `prod` from being accessed by API proxies deployed in `test`. |
| `graphqlOperationGroup` | GoogleCloudApigeeV1GraphQLOperationGroup | Configuration used to group Apigee proxies or remote services with graphQL operation name, graphQL operation type and quotas. This grouping allows us to precisely set quota for a particular combination of graphQL name and operation type for a particular proxy request. If graphQL name is not set, this would imply quota will be applied on all graphQL requests matching the operation type. |
| `grpcOperationGroup` | GoogleCloudApigeeV1GrpcOperationGroup | Optional. Configuration used to group Apigee proxies with gRPC services and method names. This grouping allows us to set quota for a particular proxy with the gRPC service name and method. If a method name is not set, this implies quota and authorization are applied to all gRPC methods implemented by that proxy for that particular gRPC service. |
| `lastModifiedAt` | string (int64) | Response only. Modified time of this environment as milliseconds since epoch. |
| `llmOperationGroup` | GoogleCloudApigeeV1LlmOperationGroup | Optional. Configuration used to group Apigee proxies with resources, method types, LLM model and quotas. The resource refers to the resource URI (excluding the base path). With this grouping, the API product creator is able to fine-tune and give precise control over which REST methods have access to specific resources, specific LLM model and how many calls can be made (using the `quota` setting). \*\*Note:\*\* The `api_resources` setting cannot be specified for both the API product and llm operation group; otherwise the call will fail. |
| `llmQuota` | string | Optional. Number of LLM tokens permitted per app by this API product for the specified `llm_quota_interval` and `llm_quota_time_unit`. For example, an `llm_quota` of 50,000, for an `llm_quota_interval` of 12 and an `llm_quota_time_unit` of hours means 50,000 llm tokens are allowed to be used every 12 hours. |
| `llmQuotaInterval` | string | Optional. Time interval over which the number of tokens from LLM responses is calculated. |
| `llmQuotaTimeUnit` | string | Optional. Time unit defined for the `llm_quota_interval`. Valid values include `minute`, `hour`, `day`, or `month`. |
| `name` | string | Internal name of the API product. Characters you can use in the name are restricted to: `A-Z0-9._\-$ %`. \*\*Note:\*\* The internal name cannot be edited when updating the API product. |
| `operationGroup` | GoogleCloudApigeeV1OperationGroup | Configuration used to group Apigee proxies or remote services with resources, method types, and quotas. The resource refers to the resource URI (excluding the base path). With this grouping, the API product creator is able to fine-tune and give precise control over which REST methods have access to specific resources and how many calls can be made (using the `quota` setting). \*\*Note:\*\* The `api_resources` setting cannot be specified for both the API product and operation group; otherwise the call will fail. |
| `payloadOperationGroup` | GoogleCloudApigeeV1PayloadOperationGroup | Optional. Configuration used to group Apigee proxies with payload-based operations and quotas. Unlike `operation_group`, which matches on the URL path, this grouping matches on operation identifiers extracted from the request payload (for example, JSON-RPC method and tool names). This enables fine-grained authorization and quota enforcement for protocols such as MCP where multiple operations share a single endpoint. \*\*Note:\*\* The `proxies` and `api_resources` settings cannot be specified for both the API product and payload operation group; otherwise the call will fail. |
| `proxies` | `array<string>` | Comma-separated list of API proxy names to which this API product is bound. By specifying API proxies, you can associate resources in the API product with specific API proxies, preventing developers from accessing those resources through other API proxies. Apigee rejects requests to API proxies that are not listed. \*\*Note:\*\* The API proxy names must already exist in the specified environment as they will be validated upon creation. |
| `quota` | string | Number of request messages permitted per app by this API product for the specified `quotaInterval` and `quotaTimeUnit`. For example, a `quota` of 50, for a `quotaInterval` of 12 and a `quotaTimeUnit` of hours means 50 requests are allowed every 12 hours. |
| `quotaCounterScope` | string enum | Scope of the quota decides how the quota counter gets applied and evaluate for quota violation. If the Scope is set as PROXY, then all the operations defined for the APIproduct that are associated with the same proxy will share the same quota counter set at the APIproduct level, making it a global counter at a proxy level. If the Scope is set as OPERATION, then each operations get the counter set at the API product dedicated, making it a local counter. Note that, the QuotaCounterScope applies only when an operation does not have dedicated quota set for itself. Values: `QUOTA_COUNTER_SCOPE_UNSPECIFIED`, `PROXY`, `OPERATION`, `PRODUCT`. |
| `quotaInterval` | string | Time interval over which the number of request messages is calculated. |
| `quotaTimeUnit` | string | Time unit defined for the `quotaInterval`. Valid values include `minute`, `hour`, `day`, or `month`. |
| `scopes` | `array<string>` | Comma-separated list of OAuth scopes that are validated at runtime. Apigee validates that the scopes in any access token presented match the scopes defined in the OAuth policy associated with the API product. |
| `space` | string | Optional. The resource ID of the parent Space. If not set, the parent resource will be the Organization. To learn how Spaces can be used to manage resources, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). |

### `GoogleCloudApigeeV1ApiProductRef` fields

| Field | Type | Description |
|---|---|---|
| `apiproduct` | string | Name of the API product. |
| `status` | string | Status of the API product. Valid values are `approved` or `revoked`. |

### `GoogleCloudApigeeV1ApiProxy` fields

| Field | Type | Description |
|---|---|---|
| `apiProxyType` | string enum | Output only. The type of the API proxy. Values: `API_PROXY_TYPE_UNSPECIFIED`, `PROGRAMMABLE`, `CONFIGURABLE`. |
| `labels` | `map<string, string>` | User labels applied to this API Proxy. |
| `latestRevisionId` | string | Output only. The id of the most recently created revision for this api proxy. |
| `metaData` | GoogleCloudApigeeV1EntityMetadata | Output only. Metadata describing the API proxy. |
| `name` | string | Output only. Name of the API proxy. |
| `readOnly` | boolean | Output only. Whether this proxy is read-only. A read-only proxy cannot have new revisions created through calls to CreateApiProxyRevision. A proxy is read-only if it was generated by an archive. |
| `revision` | `array<string>` | Output only. List of revisions defined for the API proxy. |
| `space` | string | Optional. The id of the space this proxy is associated with. Any IAM policies applied to the space will control access to this proxy. To learn how Spaces can be used to manage resources, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). |

### `GoogleCloudApigeeV1ApiProxyRevision` fields

| Field | Type | Description |
|---|---|---|
| `archive` | string | Output only. The archive that generated this proxy revision. This field is only present on proxy revisions that were generated by an archive. Proxies generated by archives cannot be updated, deleted, or deployed to other environments. Format: `organizations/*/environments/*/archiveDeployments/*` |
| `basepaths` | `array<string>` | Base URL of the API proxy. |
| `configurationVersion` | GoogleCloudApigeeV1ConfigVersion | Version of the API proxy configuration schema to which the API proxy conforms. Currently, the only supported value is 4.0 (`majorVersion.minorVersion`). This setting may be used in the future to track the evolution of the API proxy format. |
| `contextInfo` | string | Revision number, app name, and organization for the API proxy. |
| `createdAt` | string (int64) | Time that the API proxy revision was created in milliseconds since epoch. |
| `description` | string | Description of the API proxy revision. |
| `displayName` | string | Human-readable name of the API proxy. |
| `entityMetaDataAsProperties` | `map<string, string>` | Metadata describing the API proxy revision as a key-value map. |
| `hasExtensiblePolicy` | boolean | Output only. This field will be marked as true if revision contains any policies marked as extensible. |
| `integrationEndpoints` | `array<string>` | List of IntegrationEndpoints in the '/integration-endpoints' directory of the API proxy. This is a 'manifest' setting designed to provide visibility into the contents of the API proxy. |
| `lastModifiedAt` | string (int64) | Time that the API proxy revision was last modified in milliseconds since epoch. |
| `mcp` | boolean | Output only. Whether this proxy revision is detected as an MCP (Model Context Protocol) proxy. A proxy revision is identified as MCP if it has a proxy endpoint with the `/mcp` base path that routes to the MCP target URL. |
| `name` | string | Name of the API proxy. |
| `policies` | `array<string>` | List of policy names included in the API proxy revision.. |
| `proxies` | `array<string>` | List of proxy names included in the API proxy revision. |
| `proxyEndpoints` | `array<string>` | List of ProxyEndpoints in the `/proxies` directory of the API proxy. Typically, this element is included only when the API proxy was created using the Edge UI. This is a 'manifest' setting designed to provide visibility into the contents of the API proxy. |
| `resourceFiles` | GoogleCloudApigeeV1ResourceFiles | List of resource files included in the API proxy revision. |
| `resources` | `array<string>` | List of the resources included in the API proxy revision formatted as "{type}://{name}". |
| `revision` | string | API proxy revision. |
| `sharedFlows` | `array<string>` | List of the shared flows included in the API proxy revision. |
| `spec` | string | OpenAPI Specification that is associated with the API proxy. The value is set to a URL or to a path in the specification store. |
| `targetEndpoints` | `array<string>` | List of TargetEndpoints in the `/targets` directory of the API proxy. Typically, this element is included only when the API proxy was created using the Edge UI. This is a 'manifest' setting designed to provide visibility into the contents of the API proxy. |
| `targetServers` | `array<string>` | List of TargetServers referenced in any TargetEndpoint in the API proxy. Typically, you will see this element only when the API proxy was created using the Edge UI. This is a 'manifest' setting designed to provide visibility into the contents of the API proxy. |
| `targets` | `array<string>` | List of the targets included in the API proxy revision. |
| `teams` | `array<string>` | List of the teams included in the API proxy revision. |
| `type` | string | Type. Set to `Application`. Maintained for compatibility with the Apigee Edge API. |

### `GoogleCloudApigeeV1ApiSecurityConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Flag that specifies whether the API security add-on is enabled. |
| `expiresAt` | string (int64) | Output only. Time at which the API Security add-on expires in milliseconds since epoch. If unspecified, the add-on will never expire. |

### `GoogleCloudApigeeV1ApiSecurityRuntimeConfig` fields

| Field | Type | Description |
|---|---|---|
| `location` | `array<string>` | A list of up to 5 Cloud Storage Blobs that contain SecurityActions. |
| `name` | string | Name of the environment API Security Runtime configuration resource. Format: `organizations/{org}/environments/{env}/apiSecurityRuntimeConfig` |
| `revisionId` | string (int64) | Revision ID of the API Security Runtime configuration. The higher the value, the more recently the configuration was deployed. |
| `uid` | string | Unique ID for the API Security Runtime configuration. The ID will only change if the environment is deleted and recreated. |
| `updateTime` | string (google-datetime) | Time that the API Security Runtime configuration was updated. |

### `GoogleCloudApigeeV1ApimServiceExtension` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time that this resource was created on the server. |
| `extensionProcessor` | string | Required. Name of the proxy deployed in the Apigee X instance. |
| `extensions` | `array<GoogleCloudApigeeV1ApimServiceExtensionExtension>` | Optional. List of extensions that are part of the service extension. Refer to https://cloud.google.com/service-extensions/docs/quotas#limits for any limits. |
| `lbForwardingRule` | string | Required. Name of the Google Cloud LB forwarding rule. Format: projects/{project}/regions/{region}/forwardingRules/{forwarding_rule} projects/{project}/global/forwardingRules/{forwarding_rule} |
| `name` | string | Identifier. unique name of the APIM service extension. The name must conform with RFC-1034, is restricted to lower-cased letters, numbers and hyphens, and can have a maximum length of 63 characters. Additionally, the first character must be a letter and the last a letter or a number. |
| `network` | string | Required. The network where the forwarding rule is created. Format: projects/{project}/global/networks/{network} |
| `networkConfigs` | `array<GoogleCloudApigeeV1ApimServiceExtensionNetworkConfig>` | Required. List of network configurations for the APIM service extension. |
| `state` | string enum | Output only. State of the APIM service extension. Values other than `ACTIVE` mean the resource is not ready to use. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `DELETING`, `UPDATING`. |
| `updateTime` | string (google-datetime) | Output only. The time that this resource was updated on the server. |

### `GoogleCloudApigeeV1ApimServiceExtensionExtension` fields

| Field | Type | Description |
|---|---|---|
| `failOpen` | boolean | Optional. Whether this request should fail open. |
| `hostname` | string | Required. One of the hostnames of Apigee EnvGroup where the proxy is deployed. This hostname (i.e FDQN) will be used to route traffic from the specified forwarding rule to the environment in Apigee X instance where the proxy is deployed for handling extension traffic. Format: ^(\[a-zA-Z0-9. \_-\])+$ |
| `matchCondition` | string | Optional. Match Condition for CEL expression. Refer to https://cloud.google.com/service-extensions/docs/cel-matcher-language-reference for more details. |
| `name` | string | Required. Name of the `LbTrafficExtension` resource. The name must conform with RFC-1034, is restricted to lower-cased letters, numbers and hyphens, and can have a maximum length of 63 characters. Additionally, the first character must be a letter and the last a letter or a number. |
| `supportedEvents` | `array<string enum>` | Optional. Supported events for the Service Extension. If not specified, all events are supported. Values: `SUPPORTED_EVENT_UNSPECIFIED`, `REQUEST_HEADERS`, `REQUEST_BODY`, `RESPONSE_HEADERS`, `RESPONSE_BODY`, `REQUEST_TRAILERS`, `RESPONSE_TRAILERS`. |

### `GoogleCloudApigeeV1ApimServiceExtensionNetworkConfig` fields

| Field | Type | Description |
|---|---|---|
| `region` | string | Required. The region for the PSC NEG. |
| `subnet` | string | Required. The subnet for the PSC NEG. Format: projects/{project}/regions/{region}/subnetworks/{subnet} |

### `GoogleCloudApigeeV1App` fields

| Field | Type | Description |
|---|---|---|
| `apiProducts` | `array<GoogleCloudApigeeV1ApiProductRef>` | List of API products associated with the app. |
| `appGroup` | string | Name of the AppGroup |
| `appId` | string | ID of the app. |
| `attributes` | `array<GoogleCloudApigeeV1Attribute>` | List of attributes. |
| `callbackUrl` | string | Callback URL used by OAuth 2.0 authorization servers to communicate authorization codes back to apps. |
| `companyName` | string | Name of the company that owns the app. |
| `createdAt` | string (int64) | Output only. Unix time when the app was created. |
| `credentials` | `array<GoogleCloudApigeeV1Credential>` | Output only. Set of credentials for the app. Credentials are API key/secret pairs associated with API products. |
| `developerEmail` | string | Email of the developer. |
| `developerId` | string | ID of the developer. |
| `keyExpiresIn` | string (int64) | Duration, in milliseconds, of the consumer key that will be generated for the app. The default value, -1, indicates an infinite validity period. Once set, the expiration can't be updated. json key: keyExpiresIn |
| `lastModifiedAt` | string (int64) | Output only. Last modified time as milliseconds since epoch. |
| `name` | string | Name of the app. |
| `scopes` | `array<string>` | Scopes to apply to the app. The specified scope names must already exist on the API product that you associate with the app. |
| `status` | string | Status of the credential. |

### `GoogleCloudApigeeV1AppGroup` fields

| Field | Type | Description |
|---|---|---|
| `appGroupId` | string | Output only. Internal identifier that cannot be edited |
| `attributes` | `array<GoogleCloudApigeeV1Attribute>` | A list of attributes |
| `channelId` | string | channel identifier identifies the owner maintaing this grouping. |
| `channelUri` | string | A reference to the associated storefront/marketplace. |
| `createdAt` | string (int64) | Output only. Created time as milliseconds since epoch. |
| `displayName` | string | app group name displayed in the UI |
| `email` | string | Optional. Email of the AppGroup. |
| `lastModifiedAt` | string (int64) | Output only. Modified time as milliseconds since epoch. |
| `name` | string | Immutable. Name of the AppGroup. Characters you can use in the name are restricted to: A-Z0-9.\_\\-$ %. |
| `organization` | string | Immutable. the org the app group is created |
| `status` | string | Valid values are `active` or `inactive`. Note that the status of the AppGroup should be updated via UpdateAppGroupRequest by setting the action as `active` or `inactive`. |

### `GoogleCloudApigeeV1AppGroupApp` fields

| Field | Type | Description |
|---|---|---|
| `apiProducts` | `array<string>` | List of API products associated with the AppGroup app. |
| `appGroup` | string | Immutable. Name of the parent AppGroup whose resource name format is of syntax (organizations/\*/appgroups/\*). |
| `appId` | string | Immutable. ID of the AppGroup app. |
| `attributes` | `array<GoogleCloudApigeeV1Attribute>` | List of attributes for the AppGroup app. |
| `callbackUrl` | string | Callback URL used by OAuth 2.0 authorization servers to communicate authorization codes back to AppGroup apps. |
| `createdAt` | string (int64) | Output only. Time the AppGroup app was created in milliseconds since epoch. |
| `credentials` | `array<GoogleCloudApigeeV1Credential>` | Output only. Set of credentials for the AppGroup app consisting of the consumer key/secret pairs associated with the API products. |
| `keyExpiresIn` | string (int64) | Immutable. Expiration time, in seconds, for the consumer key that is generated for the AppGroup app. If not set or left to the default value of `-1`, the API key never expires. The expiration time can't be updated after it is set. |
| `lastModifiedAt` | string (int64) | Output only. Time the AppGroup app was modified in milliseconds since epoch. |
| `name` | string | Immutable. Name of the AppGroup app whose resource name format is of syntax (organizations/\*/appgroups/\*/apps/\*). |
| `scopes` | `array<string>` | Scopes to apply to the AppGroup app. The specified scopes must already exist for the API product that you associate with the AppGroup app. |
| `status` | string | Status of the App. Valid values include `approved` or `revoked`. |

### `GoogleCloudApigeeV1AppGroupAppKey` fields

| Field | Type | Description |
|---|---|---|
| `apiProducts` | `array<GoogleCloudApigeeV1APIProductAssociation>` | Output only. List of API products and its status for which the credential can be used. \*\*Note\*\*: Use UpdateAppGroupAppKeyApiProductRequest API to make the association after the consumer key and secret are created. |
| `attributes` | `array<GoogleCloudApigeeV1Attribute>` | List of attributes associated with the credential. |
| `consumerKey` | string | Immutable. Consumer key. |
| `consumerSecret` | string | Secret key. |
| `expiresAt` | string (int64) | Output only. Time the AppGroup app expires in milliseconds since epoch. |
| `expiresInSeconds` | string (int64) | Immutable. Expiration time, in seconds, for the consumer key. If not set or left to the default value of `-1`, the API key never expires. The expiration time can't be updated after it is set. |
| `issuedAt` | string (int64) | Output only. Time the AppGroup app was created in milliseconds since epoch. |
| `scopes` | `array<string>` | Scopes to apply to the app. The specified scope names must already be defined for the API product that you associate with the app. |
| `status` | string | Status of the credential. Valid values include `approved` or `revoked`. |

### `GoogleCloudApigeeV1AppGroupBalance` fields

| Field | Type | Description |
|---|---|---|
| `wallets` | `array<GoogleCloudApigeeV1AppGroupBalanceWallet>` | Output only. List of all wallets. Each individual wallet stores the account balance for a particular currency. |

### `GoogleCloudApigeeV1AppGroupBalanceWallet` fields

| Field | Type | Description |
|---|---|---|
| `balance` | GoogleTypeMoney | Current remaining balance of the AppGroup for a particular currency. |
| `lastCreditTime` | string (int64) | Output only. Time at which the AppGroup last added credit to the account in milliseconds since epoch. |

### `GoogleCloudApigeeV1AppGroupMonetizationConfig` fields

| Field | Type | Description |
|---|---|---|
| `billingType` | string enum | Required. Billing type. Values: `BILLING_TYPE_UNSPECIFIED`, `PREPAID`, `POSTPAID`. |

### `GoogleCloudApigeeV1AppGroupSubscription` fields

| Field | Type | Description |
|---|---|---|
| `apiproduct` | string | Required. Name of the API product for which the appgroup is purchasing a subscription. |
| `createdAt` | string (int64) | Output only. Time when the API product subscription was created in milliseconds since epoch. |
| `endTime` | string (int64) | Output only. Time when the API product subscription ends in milliseconds since epoch. |
| `lastModifiedAt` | string (int64) | Output only. Time when the API product subscription was last modified in milliseconds since epoch. |
| `name` | string | Output only. Name of the API product subscription. |
| `startTime` | string (int64) | Output only. Time when the API product subscription starts in milliseconds since epoch. |

### `GoogleCloudApigeeV1ArchiveDeployment` fields

| Field | Type | Description |
|---|---|---|
| `createdAt` | string (int64) | Output only. The time at which the Archive Deployment was created in milliseconds since the epoch. |
| `gcsUri` | string | Input only. The Google Cloud Storage signed URL returned from GenerateUploadUrl and used to upload the Archive zip file. |
| `labels` | `map<string, string>` | User-supplied key-value pairs used to organize ArchiveDeployments. Label keys must be between 1 and 63 characters long, have a UTF-8 encoding of maximum 128 bytes, and must conform to the following PCRE regular expression: \p{Ll}\p{Lo}{0,62} Label values must be between 1 and 63 characters long, have a UTF-8 encoding of maximum 128 bytes, and must conform to the following PCRE regular expression: \[\p{Ll}\p{Lo}\p{N}\_-\]{0,63} No more than 64 labels can be associated with a given store. |
| `name` | string | Name of the Archive Deployment in the following format: `organizations/{org}/environments/{env}/archiveDeployments/{id}`. |
| `operation` | string | Output only. A reference to the LRO that created this Archive Deployment in the following format: `organizations/{org}/operations/{id}` |
| `updatedAt` | string (int64) | Output only. The time at which the Archive Deployment was updated in milliseconds since the epoch. |

### `GoogleCloudApigeeV1AsyncApiDocumentation` fields

| Field | Type | Description |
|---|---|---|
| `spec` | GoogleCloudApigeeV1DocumentationFile | Required. The documentation file contents for the AsyncAPI Specification. JSON and YAML file formats are supported. |

### `GoogleCloudApigeeV1AsyncQuery` fields

| Field | Type | Description |
|---|---|---|
| `created` | string | Creation time of the query. |
| `envgroupHostname` | string | Hostname is available only when query is executed at host level. |
| `error` | string | Error is set when query fails. |
| `executionTime` | string | ExecutionTime is available only after the query is completed. |
| `name` | string | Asynchronous Query Name. |
| `queryParams` | GoogleCloudApigeeV1QueryMetadata | Contains information like metrics, dimenstions etc of the AsyncQuery. |
| `reportDefinitionId` | string | Asynchronous Report ID. |
| `result` | GoogleCloudApigeeV1AsyncQueryResult | Result is available only after the query is completed. |
| `resultFileSize` | string | ResultFileSize is available only after the query is completed. |
| `resultRows` | string (int64) | ResultRows is available only after the query is completed. |
| `self` | string | Self link of the query. Example: `/organizations/myorg/environments/myenv/queries/9cfc0d85-0f30-46d6-ae6f-318d0cb961bd` or following format if query is running at host level: `/organizations/myorg/hostQueries/9cfc0d85-0f30-46d6-ae6f-318d0cb961bd` |
| `state` | string | Query state could be "enqueued", "running", "completed", "failed". |
| `updated` | string | Last updated timestamp for the query. |

### `GoogleCloudApigeeV1AsyncQueryResult` fields

| Field | Type | Description |
|---|---|---|
| `expires` | string | Query result will be unaccessable after this time. |
| `self` | string | Self link of the query results. Example: `/organizations/myorg/environments/myenv/queries/9cfc0d85-0f30-46d6-ae6f-318d0cb961bd/result` or following format if query is running at host level: `/organizations/myorg/hostQueries/9cfc0d85-0f30-46d6-ae6f-318d0cb961bd/result` |

### `GoogleCloudApigeeV1AsyncQueryResultView` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | Error code when there is a failure. |
| `error` | string | Error message when there is a failure. |
| `metadata` | GoogleCloudApigeeV1QueryMetadata | Metadata contains information like metrics, dimenstions etc of the AsyncQuery. |
| `rows` | `array<any>` | Rows of query result. Each row is a JSON object. Example: {sum(message_count): 1, developer_app: "(not set)",…} |
| `state` | string | State of retrieving ResultView. |

### `GoogleCloudApigeeV1Attribute` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | API key of the attribute. |
| `value` | string | Value of the attribute. |

### `GoogleCloudApigeeV1Attributes` fields

| Field | Type | Description |
|---|---|---|
| `attribute` | `array<GoogleCloudApigeeV1Attribute>` | List of attributes. |

### `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequest` fields

| Field | Type | Description |
|---|---|---|
| `apiHubApis` | GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestApiHubApiArray | An array of API Hub APIs to assess. A maximum of 1 API can be assessed. |
| `apiHubGateways` | GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestApiHubGatewayArray | An array of API Hub Gateways to assess. A maximum of 3 gateways can be assessed. |
| `include` | GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestResourceArray | Include only these resources. |
| `includeAllResources` | GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestIncludeAll | Include all resources under the scope. |
| `pageSize` | integer (int32) | Optional. The maximum number of results to return. The service may return fewer than this value. If unspecified, at most 50 results will be returned. |
| `pageToken` | string | Optional. A page token, received from a previous `BatchComputeSecurityAssessmentResults` call. Provide this to retrieve the subsequent page. |
| `profile` | string | Required. Name of the profile that is used for computation. |
| `scope` | string | Optional. Scope of the resources for the computation. When computing scores for Apigee proxies, the scope should be set to the environment of the resources. When computing scores for API Hub deployments, api_hub_scope should be set instead. |

### `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestApiHubApiArray` fields

| Field | Type | Description |
|---|---|---|
| `apis` | `array<string>` | Required. The array of API Hub API IDs. Format: `projects/{project}/locations/{location}/apis/{api}` |

### `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestApiHubGatewayArray` fields

| Field | Type | Description |
|---|---|---|
| `gateways` | `array<string>` | Required. The array of API Hub Gateway IDs. Format: `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}` |

### `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestResourceArray` fields

| Field | Type | Description |
|---|---|---|
| `resources` | `array<GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestResourceArrayResource>` | Required. The array of resources. For Apigee, the proxies are resources. |

### `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestResourceArrayResource` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Name of this resource. For an Apigee API Proxy, this should be the id of the API proxy. For an API Hub Deployment, this should be the id of the deployment. |
| `type` | string enum | Required. Type of this resource. Values: `RESOURCE_TYPE_UNSPECIFIED`, `API_PROXY`, `API_HUB_DEPLOYMENT`. |

### `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsResponse` fields

| Field | Type | Description |
|---|---|---|
| `assessmentTime` | string (google-datetime) | The time of the assessment api call. |
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is blank, there are no subsequent pages. In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name). |
| `securityAssessmentResults` | `array<GoogleCloudApigeeV1SecurityAssessmentResult>` | Default sort order is by resource name in alphabetic order. |

### `GoogleCloudApigeeV1BatchUpdateSecurityIncidentsRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudApigeeV1UpdateSecurityIncidentRequest>` | Optional. Required. The request message specifying the resources to update. A maximum of 1000 can be modified in a batch. |

### `GoogleCloudApigeeV1BatchUpdateSecurityIncidentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `securityIncidents` | `array<GoogleCloudApigeeV1SecurityIncident>` | Output only. Updated security incidents |

### `GoogleCloudApigeeV1CanaryEvaluation` fields

| Field | Type | Description |
|---|---|---|
| `control` | string | Required. The stable version that is serving requests. |
| `createTime` | string (google-datetime) | Output only. Create time of the canary evaluation. |
| `endTime` | string (google-datetime) | Required. End time for the evaluation's analysis. |
| `metricLabels` | GoogleCloudApigeeV1CanaryEvaluationMetricLabels | Required. Labels used to filter the metrics used for a canary evaluation. |
| `name` | string | Output only. Name of the canary evalution. |
| `startTime` | string (google-datetime) | Required. Start time for the canary evaluation's analysis. |
| `state` | string enum | Output only. The current state of the canary evaluation. Values: `STATE_UNSPECIFIED`, `RUNNING`, `SUCCEEDED`. |
| `treatment` | string | Required. The newer version that is serving requests. |
| `verdict` | string enum | Output only. The resulting verdict of the canary evaluations: NONE, PASS, or FAIL. Values: `VERDICT_UNSPECIFIED`, `NONE`, `FAIL`, `PASS`. |

### `GoogleCloudApigeeV1CanaryEvaluationMetricLabels` fields

| Field | Type | Description |
|---|---|---|
| `env` | string | The environment ID associated with the metrics. |
| `instance_id` | string | Required. The instance ID associated with the metrics. In Apigee Hybrid, the value is configured during installation. |
| `location` | string | Required. The location associated with the metrics. |

### `GoogleCloudApigeeV1CertInfo` fields

| Field | Type | Description |
|---|---|---|
| `basicConstraints` | string | X.509 basic constraints extension. |
| `expiryDate` | string (int64) | X.509 `notAfter` validity period in milliseconds since epoch. |
| `isValid` | string | Flag that specifies whether the certificate is valid. Flag is set to `Yes` if the certificate is valid, `No` if expired, or `Not yet` if not yet valid. |
| `issuer` | string | X.509 issuer. |
| `publicKey` | string | Public key component of the X.509 subject public key info. |
| `serialNumber` | string | X.509 serial number. |
| `sigAlgName` | string | X.509 signatureAlgorithm. |
| `subject` | string | X.509 subject. |
| `subjectAlternativeNames` | `array<string>` | X.509 subject alternative names (SANs) extension. |
| `validFrom` | string (int64) | X.509 `notBefore` validity period in milliseconds since epoch. |
| `version` | integer (int32) | X.509 version. |

### `GoogleCloudApigeeV1Certificate` fields

| Field | Type | Description |
|---|---|---|
| `certInfo` | `array<GoogleCloudApigeeV1CertInfo>` | Chain of certificates under this name. |

### `GoogleCloudApigeeV1CommonNameConfig` fields

| Field | Type | Description |
|---|---|---|
| `matchWildCards` | boolean | — |
| `name` | string | — |

### `GoogleCloudApigeeV1ComputeEnvironmentScoresRequest` fields

| Field | Type | Description |
|---|---|---|
| `filters` | `array<GoogleCloudApigeeV1ComputeEnvironmentScoresRequestFilter>` | Optional. Filters are used to filter scored components. Return all the components if no filter is mentioned. Example: \[{ "scorePath": "/org@myorg/envgroup@myenvgroup/env@myenv/proxies/proxy@myproxy/source" }, { "scorePath": "/org@myorg/envgroup@myenvgroup/env@myenv/proxies/proxy@myproxy/target", }\] This will return components with path: "/org@myorg/envgroup@myenvgroup/env@myenv/proxies/proxy@myproxy/source" OR "/org@myorg/envgroup@myenvgroup/env@myenv/proxies/proxy@myproxy/target" |
| `pageSize` | integer (int32) | Optional. The maximum number of subcomponents to be returned in a single page. The service may return fewer than this value. If unspecified, at most 100 subcomponents will be returned in a single page. |
| `pageToken` | string | Optional. A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST JSON, `page_token` in the description is this `pageToken` field; set it to the `nextPageToken` of the previous response. |
| `timeRange` | GoogleTypeInterval | Required. Time range for score calculation. At most 14 days of scores will be returned, and both the start and end dates must be within the last 90 days. |

### `GoogleCloudApigeeV1ComputeEnvironmentScoresRequestFilter` fields

| Field | Type | Description |
|---|---|---|
| `scorePath` | string | Optional. Return scores for this component. Example: "/org@myorg/envgroup@myenvgroup/env@myenv/proxies/proxy@myproxy/source" |

### `GoogleCloudApigeeV1ComputeEnvironmentScoresResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A page token, received from a previous `ComputeScore` call. Provide this to retrieve the subsequent page. |
| `scores` | `array<GoogleCloudApigeeV1Score>` | List of scores. One score per day. |

### `GoogleCloudApigeeV1ConfigVersion` fields

| Field | Type | Description |
|---|---|---|
| `majorVersion` | integer (int32) | Major version of the API proxy configuration schema. |
| `minorVersion` | integer (int32) | Minor version of the API proxy configuration schema. |

### `GoogleCloudApigeeV1ConnectorsPlatformConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Flag that specifies whether the Connectors Platform add-on is enabled. |
| `expiresAt` | string (int64) | Output only. Time at which the Connectors Platform add-on expires in milliseconds since epoch. If unspecified, the add-on will never expire. |

### `GoogleCloudApigeeV1ControlPlaneAccess` fields

| Field | Type | Description |
|---|---|---|
| `analyticsPublisherIdentities` | `array<string>` | Optional. Array of service accounts authorized to publish analytics data to the control plane (for the Message Processor component). |
| `name` | string | Identifier. The resource name of the ControlPlaneAccess. Format: "organizations/{org}/controlPlaneAccess" |
| `synchronizerIdentities` | `array<string>` | Optional. Array of service accounts to grant access to control plane resources (for the Synchronizer component). The service accounts must have \*\*Apigee Synchronizer Manager\*\* role. See also Create service accounts (https://cloud.google.com/apigee/docs/hybrid/latest/sa-about#create-the-service-accounts). |
| `watcherIdentities` | `array<string>` | Optional. Service accounts granted access to control plane resources for the apigee-watcher component. |

### `GoogleCloudApigeeV1Credential` fields

| Field | Type | Description |
|---|---|---|
| `apiProducts` | `array<GoogleCloudApigeeV1ApiProductRef>` | List of API products this credential can be used for. |
| `attributes` | `array<GoogleCloudApigeeV1Attribute>` | List of attributes associated with this credential. |
| `consumerKey` | string | Consumer key. |
| `consumerSecret` | string | Secret key. |
| `expiresAt` | string (int64) | Time the credential will expire in milliseconds since epoch. |
| `issuedAt` | string (int64) | Time the credential was issued in milliseconds since epoch. |
| `scopes` | `array<string>` | List of scopes to apply to the app. Specified scopes must already exist on the API product that you associate with the app. |
| `status` | string | Status of the credential. Valid values include `approved` or `revoked`. |

### `GoogleCloudApigeeV1CreditAppGroupBalanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `transactionAmount` | GoogleTypeMoney | Required. The amount of money to be credited. The wallet corresponding to the currency specified within `transaction_amount` will be updated. For example, if you specified `currency_code` within `transaction_amount` as "USD", then the amount would be added to the wallet which has the "USD" currency or if no such wallet exists, a new wallet will be created with the "USD" currency. |
| `transactionId` | string | Required. Each transaction_id uniquely identifies a credit balance request. If multiple requests are received with the same transaction_id, only one of them will be considered. |

### `GoogleCloudApigeeV1CreditDeveloperBalanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `transactionAmount` | GoogleTypeMoney | The amount of money to be credited. The wallet corresponding to the currency specified within `transaction_amount` will be updated. For example, if you specified `currency_code` within `transaction_amount` as "USD", then the amount would be added to the wallet which has the "USD" currency or if no such wallet exists, a new wallet will be created with the "USD" currency. |
| `transactionId` | string | Each transaction_id uniquely identifies a credit balance request. If multiple requests are received with the same transaction_id, only one of them will be considered. |

### `GoogleCloudApigeeV1CustomReport` fields

| Field | Type | Description |
|---|---|---|
| `chartType` | string | This field contains the chart type for the report |
| `comments` | `array<string>` | Legacy field: not used. This field contains a list of comments associated with custom report |
| `createdAt` | string (int64) | Output only. Unix time when the app was created json key: createdAt |
| `dimensions` | `array<string>` | This contains the list of dimensions for the report |
| `displayName` | string | This is the display name for the report |
| `environment` | string | Output only. Environment name |
| `filter` | string | This field contains the filter expression |
| `fromTime` | string | Legacy field: not used. Contains the from time for the report |
| `lastModifiedAt` | string (int64) | Output only. Modified time of this entity as milliseconds since epoch. json key: lastModifiedAt |
| `lastViewedAt` | string (int64) | Output only. Last viewed time of this entity as milliseconds since epoch |
| `limit` | string | Legacy field: not used This field contains the limit for the result retrieved |
| `metrics` | `array<GoogleCloudApigeeV1CustomReportMetric>` | Required. This contains the list of metrics |
| `name` | string | Required. Unique identifier for the report T his is a legacy field used to encode custom report unique id |
| `offset` | string | Legacy field: not used. This field contains the offset for the data |
| `organization` | string | Output only. Organization name |
| `properties` | `array<GoogleCloudApigeeV1ReportProperty>` | This field contains report properties such as ui metadata etc. |
| `sortByCols` | `array<string>` | Legacy field: not used much. Contains the list of sort by columns |
| `sortOrder` | string | Legacy field: not used much. Contains the sort order for the sort columns |
| `tags` | `array<string>` | Legacy field: not used. This field contains a list of tags associated with custom report |
| `timeUnit` | string | This field contains the time unit of aggregation for the report |
| `toTime` | string | Legacy field: not used. Contains the end time for the report |
| `topk` | string | Legacy field: not used. This field contains the top k parameter value for restricting the result |

### `GoogleCloudApigeeV1CustomReportMetric` fields

| Field | Type | Description |
|---|---|---|
| `function` | string | aggregate function |
| `name` | string | name of the metric |

### `GoogleCloudApigeeV1DataCollector` fields

| Field | Type | Description |
|---|---|---|
| `createdAt` | string (int64) | Output only. The time at which the data collector was created in milliseconds since the epoch. |
| `description` | string | A description of the data collector. |
| `lastModifiedAt` | string (int64) | Output only. The time at which the Data Collector was last updated in milliseconds since the epoch. |
| `name` | string | ID of the data collector. Must begin with `dc_`. |
| `type` | string enum | Immutable. The type of data this data collector will collect. Values: `TYPE_UNSPECIFIED`, `INTEGER`, `FLOAT`, `STRING`, `BOOLEAN`, `DATETIME`. |

### `GoogleCloudApigeeV1DataCollectorConfig` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the data collector in the following format: `organizations/{org}/datacollectors/{datacollector}` |
| `type` | string enum | Data type accepted by the data collector. Values: `TYPE_UNSPECIFIED`, `INTEGER`, `FLOAT`, `STRING`, `BOOLEAN`, `DATETIME`. |

### `GoogleCloudApigeeV1Datastore` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (int64) | Output only. Datastore create time, in milliseconds since the epoch of 1970-01-01T00:00:00Z |
| `datastoreConfig` | GoogleCloudApigeeV1DatastoreConfig | Datastore Configurations. |
| `displayName` | string | Required. Display name in UI |
| `lastUpdateTime` | string (int64) | Output only. Datastore last update time, in milliseconds since the epoch of 1970-01-01T00:00:00Z |
| `org` | string | Output only. Organization that the datastore belongs to |
| `self` | string | Output only. Resource link of Datastore. Example: `/organizations/{org}/analytics/datastores/{uuid}` |
| `targetType` | string | Destination storage type. Supported types `gcs` or `bigquery`. |

### `GoogleCloudApigeeV1DatastoreConfig` fields

| Field | Type | Description |
|---|---|---|
| `bucketName` | string | Name of the Cloud Storage bucket. Required for `gcs` target_type. |
| `datasetName` | string | BigQuery dataset name Required for `bigquery` target_type. |
| `path` | string | Path of Cloud Storage bucket Required for `gcs` target_type. |
| `projectId` | string | Required. Google Cloud project in which the datastore exists |
| `tablePrefix` | string | Prefix of BigQuery table Required for `bigquery` target_type. |

### `GoogleCloudApigeeV1DateRange` fields

| Field | Type | Description |
|---|---|---|
| `end` | string | Required. End date (exclusive) of the data to export in the format `yyyy-mm-dd`. The date range ends at 00:00:00 UTC on the end date- which will not be in the output. |
| `start` | string | Required. Start date of the data to export in the format `yyyy-mm-dd`. The date range begins at 00:00:00 UTC on the start date. |

### `GoogleCloudApigeeV1DebugMask` fields

| Field | Type | Description |
|---|---|---|
| `faultJSONPaths` | `array<string>` | List of JSON paths that specify the JSON elements to be filtered from JSON payloads in error flows. |
| `faultXPaths` | `array<string>` | List of XPaths that specify the XML elements to be filtered from XML payloads in error flows. |
| `name` | string | Name of the debug mask. |
| `namespaces` | `map<string, string>` | Map of namespaces to URIs. |
| `requestJSONPaths` | `array<string>` | List of JSON paths that specify the JSON elements to be filtered from JSON request message payloads. |
| `requestXPaths` | `array<string>` | List of XPaths that specify the XML elements to be filtered from XML request message payloads. |
| `responseJSONPaths` | `array<string>` | List of JSON paths that specify the JSON elements to be filtered from JSON response message payloads. |
| `responseXPaths` | `array<string>` | List of XPaths that specify the XML elements to be filtered from XML response message payloads. |
| `variables` | `array<string>` | List of variables that should be masked from the debug output. |

### `GoogleCloudApigeeV1DebugSession` fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | Optional. The number of request to be traced. Min = 1, Max = 15, Default = 10. |
| `createTime` | string (google-datetime) | Output only. The first transaction creation timestamp, recorded by UAP. |
| `filter` | string | Optional. A conditional statement which is evaluated against the request message to determine if it should be traced. Syntax matches that of on API Proxy bundle flow Condition. |
| `name` | string | A unique ID for this DebugSession. |
| `timeout` | string (int64) | Optional. The time in seconds after which this DebugSession should end. This value will override the value in query param, if both are provided. |
| `tracesize` | integer (int32) | Optional. The maximum number of bytes captured from the response payload. Min = 0, Max = 5120, Default = 5120. |
| `validity` | integer (int32) | Optional. The length of time, in seconds, that this debug session is valid, starting from when it's received in the control plane. Min = 1, Max = 15, Default = 10. |

### `GoogleCloudApigeeV1DebugSessionTransaction` fields

| Field | Type | Description |
|---|---|---|
| `completed` | boolean | Flag indicating whether a transaction is completed or not |
| `point` | `array<GoogleCloudApigeeV1Point>` | List of debug data collected by runtime plane at various defined points in the flow. |

### `GoogleCloudApigeeV1DeleteCustomReportResponse` fields

| Field | Type | Description |
|---|---|---|
| `message` | string | The response contains only a message field. |

### `GoogleCloudApigeeV1DeleteResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorCode` | string | Unique error code for the request, if any. |
| `gcpResource` | string | Google Cloud name of deleted resource. |
| `message` | string | Description of the operation. |
| `requestId` | string | Unique ID of the request. |
| `status` | string | Status of the operation. |

### `GoogleCloudApigeeV1Deployment` fields

| Field | Type | Description |
|---|---|---|
| `apiProxy` | string | API proxy. |
| `deployStartTime` | string (int64) | Time the API proxy was marked `deployed` in the control plane in millisconds since epoch. |
| `environment` | string | Environment. |
| `errors` | `array<GoogleRpcStatus>` | Errors reported for this deployment. Populated only when state == ERROR. \*\*Note\*\*: This field is displayed only when viewing deployment status. |
| `instances` | `array<GoogleCloudApigeeV1InstanceDeploymentStatus>` | Status reported by each runtime instance. \*\*Note\*\*: This field is displayed only when viewing deployment status. |
| `pods` | `array<GoogleCloudApigeeV1PodStatus>` | Status reported by runtime pods. \*\*Note\*\*: \*\*This field is deprecated\*\*. Runtime versions 1.3 and above report instance level status rather than pod status. |
| `proxyDeploymentType` | string enum | Output only. The type of the deployment (standard or extensible) Deployed proxy revision will be marked as extensible in following 2 cases. 1. The deployed proxy revision uses extensible policies. 2. If a environment supports flowhooks and flow hook is configured. Values: `PROXY_DEPLOYMENT_TYPE_UNSPECIFIED`, `STANDARD`, `EXTENSIBLE`. |
| `revision` | string | API proxy revision. |
| `routeConflicts` | `array<GoogleCloudApigeeV1DeploymentChangeReportRoutingConflict>` | Conflicts in the desired state routing configuration. The presence of conflicts does not cause the state to be `ERROR`, but it will mean that some of the deployment's base paths are not routed to its environment. If the conflicts change, the state will transition to `PROGRESSING` until the latest configuration is rolled out to all instances. \*\*Note\*\*: This field is displayed only when viewing deployment status. |
| `serviceAccount` | string | The full resource name of Cloud IAM Service Account that this deployment is using, eg, `projects/-/serviceAccounts/{email}`. |
| `state` | string enum | Current state of the deployment. \*\*Note\*\*: This field is displayed only when viewing deployment status. Values: `RUNTIME_STATE_UNSPECIFIED`, `READY`, `PROGRESSING`, `ERROR`. |

### `GoogleCloudApigeeV1DeploymentChangeReport` fields

| Field | Type | Description |
|---|---|---|
| `routingChanges` | `array<GoogleCloudApigeeV1DeploymentChangeReportRoutingChange>` | All routing changes that may result from a deployment request. |
| `routingConflicts` | `array<GoogleCloudApigeeV1DeploymentChangeReportRoutingConflict>` | All base path conflicts detected for a deployment request. |
| `validationErrors` | GoogleRpcPreconditionFailure | Validation errors that would cause the deployment change request to be rejected. |

### `GoogleCloudApigeeV1DeploymentChangeReportRoutingChange` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Human-readable description of this routing change. |
| `environmentGroup` | string | Name of the environment group affected by this routing change. |
| `fromDeployment` | GoogleCloudApigeeV1DeploymentChangeReportRoutingDeployment | Base path/deployment that may stop receiving some traffic. |
| `shouldSequenceRollout` | boolean | Set to `true` if using sequenced rollout would make this routing change safer. \*\*Note\*\*: This does not necessarily imply that automated sequenced rollout mode is supported for the operation. |
| `toDeployment` | GoogleCloudApigeeV1DeploymentChangeReportRoutingDeployment | Base path/deployment that may start receiving that traffic. May be null if no deployment is able to receive the traffic. |

### `GoogleCloudApigeeV1DeploymentChangeReportRoutingConflict` fields

| Field | Type | Description |
|---|---|---|
| `conflictingDeployment` | GoogleCloudApigeeV1DeploymentChangeReportRoutingDeployment | Existing base path/deployment causing the conflict. |
| `description` | string | Human-readable description of this conflict. |
| `environmentGroup` | string | Name of the environment group in which this conflict exists. |

### `GoogleCloudApigeeV1DeploymentChangeReportRoutingDeployment` fields

| Field | Type | Description |
|---|---|---|
| `apiProxy` | string | Name of the deployed API proxy revision containing the base path. |
| `basepath` | string | Base path receiving traffic. |
| `environment` | string | Name of the environment in which the proxy is deployed. |
| `revision` | string | Name of the deployed API proxy revision containing the base path. |

### `GoogleCloudApigeeV1DeploymentConfig` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, string>` | Additional key-value metadata for the deployment. |
| `basePath` | string | Base path where the application will be hosted. Defaults to "/". |
| `deploymentGroups` | `array<string>` | The list of deployment groups in which this proxy should be deployed. Not currently populated for shared flows. |
| `endpoints` | `map<string, string>` | A mapping from basepaths to proxy endpoint names in this proxy. Not populated for shared flows. |
| `location` | string | Location of the API proxy bundle as a URI. |
| `name` | string | Name of the API or shared flow revision to be deployed in the following format: `organizations/{org}/apis/{api}/revisions/{rev}` or `organizations/{org}/sharedflows/{sharedflow}/revisions/{rev}` |
| `proxyUid` | string | Unique ID of the API proxy revision. |
| `serviceAccount` | string | The service account identity associated with this deployment. If non-empty, will be in the following format: `projects/-/serviceAccounts/{account_email}` |
| `uid` | string | Unique ID. The ID will only change if the deployment is deleted and recreated. |

### `GoogleCloudApigeeV1DeploymentGroupConfig` fields

| Field | Type | Description |
|---|---|---|
| `deploymentGroupType` | string enum | Type of the deployment group, which will be either Standard or Extensible. Values: `DEPLOYMENT_GROUP_TYPE_UNSPECIFIED`, `STANDARD`, `EXTENSIBLE`. |
| `name` | string | Name of the deployment group in the following format: `organizations/{org}/environments/{env}/deploymentGroups/{group}`. |
| `revisionId` | string (int64) | Revision number which can be used by the runtime to detect if the deployment group has changed between two versions. |
| `uid` | string | Unique ID. The ID will only change if the deployment group is deleted and recreated. |

### `GoogleCloudApigeeV1Developer` fields

| Field | Type | Description |
|---|---|---|
| `accessType` | string | Access type. |
| `appFamily` | string | Developer app family. |
| `apps` | `array<string>` | List of apps associated with the developer. |
| `attributes` | `array<GoogleCloudApigeeV1Attribute>` | Optional. Developer attributes (name/value pairs). The custom attribute limit is 18. |
| `companies` | `array<string>` | List of companies associated with the developer. |
| `createdAt` | string (int64) | Output only. Time at which the developer was created in milliseconds since epoch. |
| `developerId` | string | ID of the developer. \*\*Note\*\*: IDs are generated internally by Apigee and are not guaranteed to stay the same over time. |
| `email` | string | Required. Email address of the developer. This value is used to uniquely identify the developer in Apigee hybrid. Note that the email address has to be in lowercase only. |
| `firstName` | string | Required. First name of the developer. |
| `lastModifiedAt` | string (int64) | Output only. Time at which the developer was last modified in milliseconds since epoch. |
| `lastName` | string | Required. Last name of the developer. |
| `organizationName` | string | Output only. Name of the Apigee organization in which the developer resides. |
| `status` | string | Output only. Status of the developer. Valid values are `active` and `inactive`. |
| `userName` | string | Required. User name of the developer. Not used by Apigee hybrid. |

### `GoogleCloudApigeeV1DeveloperApp` fields

| Field | Type | Description |
|---|---|---|
| `apiProducts` | `array<string>` | List of API products associated with the developer app. |
| `appFamily` | string | Developer app family. |
| `appId` | string | ID of the developer app. This ID is not user specified but is automatically generated on app creation. appId is a UUID. |
| `attributes` | `array<GoogleCloudApigeeV1Attribute>` | List of attributes for the developer app. |
| `callbackUrl` | string | Callback URL used by OAuth 2.0 authorization servers to communicate authorization codes back to developer apps. |
| `createdAt` | string (int64) | Output only. Time the developer app was created in milliseconds since epoch. |
| `credentials` | `array<GoogleCloudApigeeV1Credential>` | Output only. Set of credentials for the developer app consisting of the consumer key/secret pairs associated with the API products. |
| `developerId` | string | ID of the developer. |
| `keyExpiresIn` | string (int64) | Expiration time, in milliseconds, for the consumer key that is generated for the developer app. If not set or left to the default value of `-1`, the API key never expires. The expiration time can't be updated after it is set. |
| `lastModifiedAt` | string (int64) | Output only. Time the developer app was modified in milliseconds since epoch. |
| `name` | string | Name of the developer app. |
| `scopes` | `array<string>` | Scopes to apply to the developer app. The specified scopes must already exist for the API product that you associate with the developer app. |
| `status` | string | Status of the credential. Valid values include `approved` or `revoked`. |

### `GoogleCloudApigeeV1DeveloperAppKey` fields

| Field | Type | Description |
|---|---|---|
| `apiProducts` | `array<any>` | List of API products for which the credential can be used. \*\*Note\*\*: Do not specify the list of API products when creating a consumer key and secret for a developer app. Instead, use the UpdateDeveloperAppKey API to make the association after the consumer key and secret are created. |
| `attributes` | `array<GoogleCloudApigeeV1Attribute>` | List of attributes associated with the credential. |
| `consumerKey` | string | Consumer key. |
| `consumerSecret` | string | Secret key. |
| `expiresAt` | string (int64) | Time the developer app expires in milliseconds since epoch. |
| `expiresInSeconds` | string (int64) | Input only. Expiration time, in seconds, for the consumer key. If not set or left to the default value of `-1`, the API key never expires. The expiration time can't be updated after it is set. |
| `issuedAt` | string (int64) | Time the developer app was created in milliseconds since epoch. |
| `scopes` | `array<string>` | Scopes to apply to the app. The specified scope names must already be defined for the API product that you associate with the app. |
| `status` | string | Status of the credential. Valid values include `approved` or `revoked`. |

### `GoogleCloudApigeeV1DeveloperBalance` fields

| Field | Type | Description |
|---|---|---|
| `wallets` | `array<GoogleCloudApigeeV1DeveloperBalanceWallet>` | Output only. List of all wallets. Each individual wallet stores the account balance for a particular currency. |

### `GoogleCloudApigeeV1DeveloperBalanceWallet` fields

| Field | Type | Description |
|---|---|---|
| `balance` | GoogleTypeMoney | Current remaining balance of the developer for a particular currency. |
| `lastCreditTime` | string (int64) | Output only. Time at which the developer last added credit to the account in milliseconds since epoch. |

### `GoogleCloudApigeeV1DeveloperMonetizationConfig` fields

| Field | Type | Description |
|---|---|---|
| `billingType` | string enum | Billing type. Values: `BILLING_TYPE_UNSPECIFIED`, `PREPAID`, `POSTPAID`. |

### `GoogleCloudApigeeV1DeveloperSubscription` fields

| Field | Type | Description |
|---|---|---|
| `apiproduct` | string | Name of the API product for which the developer is purchasing a subscription. |
| `createdAt` | string (int64) | Output only. Time when the API product subscription was created in milliseconds since epoch. |
| `endTime` | string (int64) | Time when the API product subscription ends in milliseconds since epoch. |
| `lastModifiedAt` | string (int64) | Output only. Time when the API product subscription was last modified in milliseconds since epoch. |
| `name` | string | Output only. Name of the API product subscription. |
| `startTime` | string (int64) | Time when the API product subscription starts in milliseconds since epoch. |

### `GoogleCloudApigeeV1DimensionMetric` fields

| Field | Type | Description |
|---|---|---|
| `individualNames` | `array<string>` | Individual dimension names. E.g. \["dim1_name", "dim2_name"\]. |
| `metrics` | `array<GoogleCloudApigeeV1Metric>` | List of metrics. |
| `name` | string | Comma joined dimension names. E.g. "dim1_name,dim2_name". Deprecated. If name already has comma before join, we may get wrong splits. Please use individual_names. REST JSON field name of the replacement (a separate field with its own type; see its row): `individualNames` (`individual_names` in the description). |

### `GoogleCloudApigeeV1DnsZone` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time that this resource was created on the server. |
| `description` | string | Required. Description of the resource. String of at most 1024 characters associated with this resource for the user's convenience. |
| `domain` | string | Required. The domain name for hosts in this private zone, for instance "example.com.". |
| `name` | string | Identifier. Unique name for the resource. Defined by the server Format: "organizations/{organization}/dnsZones/{dns_zone}". |
| `peeringConfig` | GoogleCloudApigeeV1DnsZonePeeringConfig | DNS PEERING zone configuration. |
| `state` | string enum | Output only. State of the DNS Peering. Values other than `ACTIVE` mean the resource is not ready to use. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `DELETING`, `UPDATING`. |
| `updateTime` | string (google-datetime) | Output only. The time that this resource was updated on the server. |

### `GoogleCloudApigeeV1DnsZonePeeringConfig` fields

| Field | Type | Description |
|---|---|---|
| `targetNetworkId` | string | Required. The VPC network where the records for that private DNS zone's namespace are available. Apigee will be performing DNS peering with this VPC network. |
| `targetProjectId` | string | Required. The ID of the project that contains the producer VPC network. |

### `GoogleCloudApigeeV1DocumentationFile` fields

| Field | Type | Description |
|---|---|---|
| `contents` | string (byte) | Required. The file contents. The max size is 4 MB. |
| `displayName` | string | Required. A display name for the file, shown in the management UI. Max length is 255 characters. |

### `GoogleCloudApigeeV1EndpointAttachment` fields

| Field | Type | Description |
|---|---|---|
| `connectionState` | string enum | Output only. State of the endpoint attachment connection to the service attachment. Values: `CONNECTION_STATE_UNSPECIFIED`, `UNAVAILABLE`, `PENDING`, `ACCEPTED`, `REJECTED`, `CLOSED`, `FROZEN`, `NEEDS_ATTENTION`, `ACCEPTED_LIMITED_CAPACITY`. |
| `host` | string | Output only. Host that can be used in either the HTTP target endpoint directly or as the host in target server. |
| `location` | string | Required. Location of the endpoint attachment. |
| `name` | string | Name of the endpoint attachment. Use the following structure in your request: `organizations/{org}/endpointAttachments/{endpoint_attachment}` |
| `serviceAttachment` | string | Format: projects/\*/regions/\*/serviceAttachments/\* |
| `state` | string enum | Output only. State of the endpoint attachment. Values other than `ACTIVE` mean the resource is not ready to use. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `DELETING`, `UPDATING`. |

### `GoogleCloudApigeeV1EndpointChainingRule` fields

| Field | Type | Description |
|---|---|---|
| `deploymentGroup` | string | The deployment group to target for cross-shard chaining calls to these proxies. |
| `proxyIds` | `array<string>` | List of proxy ids which may be found in the given deployment group. |

### `GoogleCloudApigeeV1EntityMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createdAt` | string (int64) | Time at which the API proxy was created, in milliseconds since epoch. |
| `lastModifiedAt` | string (int64) | Time at which the API proxy was most recently modified, in milliseconds since epoch. |
| `subType` | string | The type of entity described |

### `GoogleCloudApigeeV1Environment` fields

| Field | Type | Description |
|---|---|---|
| `apiProxyType` | string enum | Optional. API Proxy type supported by the environment. The type can be set when creating the Environment and cannot be changed. Values: `API_PROXY_TYPE_UNSPECIFIED`, `PROGRAMMABLE`, `CONFIGURABLE`. |
| `clientIpResolutionConfig` | GoogleCloudApigeeV1EnvironmentClientIPResolutionConfig | Optional. The algorithm to resolve IP. This will affect Analytics, API Security, and other features that use the client ip. To remove a client ip resolution config, update the field to an empty value. Example: '{ "clientIpResolutionConfig" = {} }' For more information, see: https://cloud.google.com/apigee/docs/api-platform/system-administration/client-ip-resolution. |
| `createdAt` | string (int64) | Output only. Creation time of this environment as milliseconds since epoch. |
| `deploymentType` | string enum | Optional. Deployment type supported by the environment. The deployment type can be set when creating the environment and cannot be changed. When you enable archive deployment, you will be \*\*prevented from performing\*\* a subset of actions within the environment, including: \* Managing the deployment of API proxy or shared flow revisions \* Creating, updating, or deleting resource files \* Creating, updating, or deleting target servers Values: `DEPLOYMENT_TYPE_UNSPECIFIED`, `PROXY`, `ARCHIVE`. |
| `description` | string | Optional. Description of the environment. |
| `displayName` | string | Optional. Display name for this environment. |
| `forwardProxyUri` | string | Optional. URI of the forward proxy to be applied to the runtime instances in this environment. Must be in the format of {scheme}://{hostname}:{port}. Note that the only supported scheme is "http". The port must be supplied. To remove a forward proxy setting, update the field to an empty value. Note: At this time, PUT operations to add forwardProxyUri to an existing environment fail if the environment has nodeConfig set up. To successfully add the forwardProxyUri setting in this case, include the NodeConfig details with the request. |
| `hasAttachedFlowHooks` | boolean | — |
| `lastModifiedAt` | string (int64) | Output only. Last modification time of this environment as milliseconds since epoch. |
| `name` | string | Required. Name of the environment. Values must match the regular expression `^[.\\p{Alnum}-_]{1,255}$` |
| `nodeConfig` | GoogleCloudApigeeV1NodeConfig | Optional. NodeConfig of the environment. |
| `properties` | GoogleCloudApigeeV1Properties | Optional. Key-value pairs that may be used for customizing the environment. |
| `state` | string enum | Output only. State of the environment. Values other than ACTIVE means the resource is not ready to use. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `DELETING`, `UPDATING`. |
| `type` | string enum | Optional. EnvironmentType selected for the environment. Values: `ENVIRONMENT_TYPE_UNSPECIFIED`, `BASE`, `INTERMEDIATE`, `COMPREHENSIVE`. |

### `GoogleCloudApigeeV1EnvironmentClientIPResolutionConfig` fields

| Field | Type | Description |
|---|---|---|
| `headerIndexAlgorithm` | GoogleCloudApigeeV1EnvironmentClientIPResolutionConfigHeaderIndexAlgorithm | Resolves the client ip based on a custom header. |

### `GoogleCloudApigeeV1EnvironmentClientIPResolutionConfigHeaderIndexAlgorithm` fields

| Field | Type | Description |
|---|---|---|
| `ipHeaderIndex` | integer (int32) | Required. The index of the ip in the header. Positive indices 0, 1, 2, 3 chooses indices from the left (first ips) Negative indices -1, -2, -3 chooses indices from the right (last ips) |
| `ipHeaderName` | string | Required. The name of the header to extract the client ip from. |

### `GoogleCloudApigeeV1EnvironmentConfig` fields

| Field | Type | Description |
|---|---|---|
| `addonsConfig` | GoogleCloudApigeeV1RuntimeAddonsConfig | The latest runtime configurations for add-ons. |
| `arcConfigLocation` | string | The location for the config blob of API Runtime Control, aka Envoy Adapter, for op-based authentication as a URI, e.g. a Cloud Storage URI. This is only used by Envoy-based gateways. |
| `clientIpResolutionConfig` | GoogleCloudApigeeV1EnvironmentConfigClientIPResolutionConfig | The algorithm to resolve IP. |
| `createTime` | string (google-datetime) | Time that the environment configuration was created. |
| `dataCollectors` | `array<GoogleCloudApigeeV1DataCollectorConfig>` | List of data collectors used by the deployments in the environment. |
| `debugMask` | GoogleCloudApigeeV1DebugMask | Debug mask that applies to all deployments in the environment. |
| `deploymentGroups` | `array<GoogleCloudApigeeV1DeploymentGroupConfig>` | List of deployment groups in the environment. |
| `deployments` | `array<GoogleCloudApigeeV1DeploymentConfig>` | List of deployments in the environment. |
| `envScopedRevisionId` | string (int64) | Revision ID for environment-scoped resources (e.g. target servers, keystores) in this config. This ID will increment any time a resource not scoped to a deployment group changes. |
| `featureFlags` | `map<string, string>` | Feature flags inherited from the organization and environment. |
| `flowhooks` | `array<GoogleCloudApigeeV1FlowHookConfig>` | List of flow hooks in the environment. |
| `forwardProxyUri` | string | The forward proxy's url to be used by the runtime. When set, runtime will send requests to the target via the given forward proxy. This is only used by programmable gateways. |
| `gatewayConfigLocation` | string | The location for the gateway config blob as a URI, e.g. a Cloud Storage URI. This is only used by Envoy-based gateways. |
| `keystores` | `array<GoogleCloudApigeeV1KeystoreConfig>` | List of keystores in the environment. |
| `name` | string | Name of the environment configuration in the following format: `organizations/{org}/environments/{env}/configs/{config}` |
| `provider` | string | Used by the Control plane to add context information to help detect the source of the document during diagnostics and debugging. |
| `pubsubTopic` | string | Name of the PubSub topic for the environment. |
| `resourceReferences` | `array<GoogleCloudApigeeV1ReferenceConfig>` | List of resource references in the environment. |
| `resources` | `array<GoogleCloudApigeeV1ResourceConfig>` | List of resource versions in the environment. |
| `revisionId` | string (int64) | Revision ID of the environment configuration. The higher the value, the more recently the configuration was deployed. |
| `sequenceNumber` | string (int64) | DEPRECATED: Use revision_id. REST JSON field name of the replacement (a separate field with its own type; see its row): `revisionId` (`revision_id` in the description). |
| `targets` | `array<GoogleCloudApigeeV1TargetServerConfig>` | List of target servers in the environment. Disabled target servers are not displayed. |
| `traceConfig` | GoogleCloudApigeeV1RuntimeTraceConfig | Trace configurations. Contains config for the environment and config overrides for specific API proxies. |
| `uid` | string | Unique ID for the environment configuration. The ID will only change if the environment is deleted and recreated. |

### `GoogleCloudApigeeV1EnvironmentConfigClientIPResolutionConfig` fields

| Field | Type | Description |
|---|---|---|
| `headerIndexAlgorithm` | GoogleCloudApigeeV1EnvironmentConfigClientIPResolutionConfigHeaderIndexAlgorithm | Resolves the client ip based on a custom header. |

### `GoogleCloudApigeeV1EnvironmentConfigClientIPResolutionConfigHeaderIndexAlgorithm` fields

| Field | Type | Description |
|---|---|---|
| `ipHeaderIndex` | integer (int32) | The index of the ip in the header. (By default, value is 0 if missing) |
| `ipHeaderName` | string | The name of the header to extract the client ip from. |

### `GoogleCloudApigeeV1EnvironmentGroup` fields

| Field | Type | Description |
|---|---|---|
| `createdAt` | string (int64) | Output only. The time at which the environment group was created as milliseconds since epoch. |
| `hostnames` | `array<string>` | Required. Host names for this environment group. |
| `lastModifiedAt` | string (int64) | Output only. The time at which the environment group was last updated as milliseconds since epoch. |
| `name` | string | ID of the environment group. |
| `state` | string enum | Output only. State of the environment group. Values other than ACTIVE means the resource is not ready to use. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `DELETING`, `UPDATING`. |

### `GoogleCloudApigeeV1EnvironmentGroupAttachment` fields

| Field | Type | Description |
|---|---|---|
| `createdAt` | string (int64) | Output only. The time at which the environment group attachment was created as milliseconds since epoch. |
| `environment` | string | Required. ID of the attached environment. |
| `environmentGroupId` | string | Output only. ID of the environment group. |
| `name` | string | ID of the environment group attachment. |

### `GoogleCloudApigeeV1EnvironmentGroupConfig` fields

| Field | Type | Description |
|---|---|---|
| `endpointChainingRules` | `array<GoogleCloudApigeeV1EndpointChainingRule>` | A list of proxies in each deployment group for proxy chaining calls. |
| `hostnames` | `array<string>` | Host names for the environment group. |
| `location` | string | When this message appears in the top-level IngressConfig, this field will be populated in lieu of the inlined routing_rules and hostnames fields. Some URL for downloading the full EnvironmentGroupConfig for this group. |
| `name` | string | Name of the environment group in the following format: `organizations/{org}/envgroups/{envgroup}`. |
| `revisionId` | string (int64) | Revision id that defines the ordering of the EnvironmentGroupConfig resource. The higher the revision, the more recently the configuration was deployed. |
| `routingRules` | `array<GoogleCloudApigeeV1RoutingRule>` | Ordered list of routing rules defining how traffic to this environment group's hostnames should be routed to different environments. |
| `uid` | string | A unique id for the environment group config that will only change if the environment group is deleted and recreated. |

### `GoogleCloudApigeeV1Export` fields

| Field | Type | Description |
|---|---|---|
| `created` | string | Output only. Time the export job was created. |
| `datastoreName` | string | Name of the datastore that is the destination of the export job \[datastore\] |
| `description` | string | Description of the export job. |
| `error` | string | Output only. Error is set when export fails |
| `executionTime` | string | Output only. Execution time for this export job. If the job is still in progress, it will be set to the amount of time that has elapsed since`created`, in seconds. Else, it will set to (`updated` - `created`), in seconds. |
| `name` | string | Display name of the export job. |
| `self` | string | Output only. Self link of the export job. A URI that can be used to retrieve the status of an export job. Example: `/organizations/myorg/environments/myenv/analytics/exports/9cfc0d85-0f30-46d6-ae6f-318d0cb961bd` |
| `state` | string | Output only. Status of the export job. Valid values include `enqueued`, `running`, `completed`, and `failed`. |
| `updated` | string | Output only. Time the export job was last updated. |

### `GoogleCloudApigeeV1ExportRequest` fields

| Field | Type | Description |
|---|---|---|
| `csvDelimiter` | string | Optional. Delimiter used in the CSV file, if `outputFormat` is set to `csv`. Defaults to the `,` (comma) character. Supported delimiter characters include comma (`,`), pipe (`\|`), and tab (`\t`). |
| `datastoreName` | string | Required. Name of the preconfigured datastore. |
| `dateRange` | GoogleCloudApigeeV1DateRange | Required. Date range of the data to export. |
| `description` | string | Optional. Description of the export job. |
| `name` | string | Required. Display name of the export job. |
| `outputFormat` | string | Optional. Output format of the export. Valid values include: `csv` or `json`. Defaults to `json`. Note: Configure the delimiter for CSV output using the `csvDelimiter` property. |

### `GoogleCloudApigeeV1FlowHook` fields

| Field | Type | Description |
|---|---|---|
| `continueOnError` | boolean | Optional. Flag that specifies whether execution should continue if the flow hook throws an exception. Set to `true` to continue execution. Set to `false` to stop execution if the flow hook throws an exception. Defaults to `true`. |
| `description` | string | Description of the flow hook. |
| `flowHookPoint` | string | Output only. Where in the API call flow the flow hook is invoked. Must be one of `PreProxyFlowHook`, `PostProxyFlowHook`, `PreTargetFlowHook`, or `PostTargetFlowHook`. |
| `sharedFlow` | string | Shared flow attached to this flow hook, or empty if there is none attached. |

### `GoogleCloudApigeeV1FlowHookConfig` fields

| Field | Type | Description |
|---|---|---|
| `continueOnError` | boolean | Flag that specifies whether the flow should abort after an error in the flow hook. Defaults to `true` (continue on error). |
| `name` | string | Name of the flow hook in the following format: `organizations/{org}/environments/{env}/flowhooks/{point}`. Valid `point` values include: `PreProxyFlowHook`, `PostProxyFlowHook`, `PreTargetFlowHook`, and `PostTargetFlowHook` |
| `sharedFlowName` | string | Name of the shared flow to invoke in the following format: `organizations/{org}/sharedflows/{sharedflow}` |

### `GoogleCloudApigeeV1GenerateDownloadUrlResponse` fields

| Field | Type | Description |
|---|---|---|
| `downloadUri` | string | The Google Cloud Storage signed URL that can be used to download the Archive zip file. |

### `GoogleCloudApigeeV1GenerateUploadUrlResponse` fields

| Field | Type | Description |
|---|---|---|
| `uploadUri` | string | The Google Cloud Storage signed URL that can be used to upload a new Archive zip file. |

### `GoogleCloudApigeeV1GetAsyncQueryResultUrlResponse` fields

| Field | Type | Description |
|---|---|---|
| `urls` | `array<GoogleCloudApigeeV1GetAsyncQueryResultUrlResponseURLInfo>` | The list of Signed URLs generated by the CreateAsyncQuery request |

### `GoogleCloudApigeeV1GetAsyncQueryResultUrlResponseURLInfo` fields

| Field | Type | Description |
|---|---|---|
| `md5` | string | The MD5 Hash of the JSON data |
| `sizeBytes` | string (int64) | The size of the returned file in bytes |
| `uri` | string | The signed URL of the JSON data. Will be of the form `https://storage.googleapis.com/example-bucket/cat.jpeg?X-Goog-Algorithm= GOOG4-RSA-SHA256&X-Goog-Credential=example%40example-project.iam.gserviceaccount .com%2F20181026%2Fus-central1%2Fstorage%2Fgoog4_request&X-Goog-Date=20181026T18 1309Z&X-Goog-Expires=900&X-Goog-SignedHeaders=host&X-Goog-Signature=247a2aa45f16 9edf4d187d54e7cc46e4731b1e6273242c4f4c39a1d2507a0e58706e25e3a85a7dbb891d62afa849 6def8e260c1db863d9ace85ff0a184b894b117fe46d1225c82f2aa19efd52cf21d3e2022b3b868dc c1aca2741951ed5bf3bb25a34f5e9316a2841e8ff4c530b22ceaa1c5ce09c7cbb5732631510c2058 0e61723f5594de3aea497f195456a2ff2bdd0d13bad47289d8611b6f9cfeef0c46c91a455b94e90a 66924f722292d21e24d31dcfb38ce0c0f353ffa5a9756fc2a9f2b40bc2113206a81e324fc4fd6823 a29163fa845c8ae7eca1fcf6e5bb48b3200983c56c5ca81fffb151cca7402beddfc4a76b13344703 2ea7abedc098d2eb14a7` |

### `GoogleCloudApigeeV1GraphQLOperation` fields

| Field | Type | Description |
|---|---|---|
| `operation` | string | GraphQL operation name. The name and operation type will be used to apply quotas. If no name is specified, the quota will be applied to all GraphQL operations irrespective of their operation names in the payload. |
| `operationTypes` | `array<string>` | Required. GraphQL operation types. Valid values include `query` or `mutation`. \*\*Note\*\*: Apigee does not currently support `subscription` types. |

### `GoogleCloudApigeeV1GraphQLOperationConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiSource` | string | Required. Name of the API proxy endpoint or remote service with which the GraphQL operation and quota are associated. |
| `attributes` | `array<GoogleCloudApigeeV1Attribute>` | Custom attributes associated with the operation. |
| `operations` | `array<GoogleCloudApigeeV1GraphQLOperation>` | Required. List of GraphQL name/operation type pairs for the proxy or remote service to which quota will be applied. If only operation types are specified, the quota will be applied to all GraphQL requests irrespective of the GraphQL name. \*\*Note\*\*: Currently, you can specify only a single GraphQLOperation. Specifying more than one will cause the operation to fail. |
| `quota` | GoogleCloudApigeeV1Quota | Quota parameters to be enforced for the resources, methods, and API source combination. If none are specified, quota enforcement will not be done. |

### `GoogleCloudApigeeV1GraphQLOperationGroup` fields

| Field | Type | Description |
|---|---|---|
| `operationConfigType` | string | Flag that specifies whether the configuration is for Apigee API proxy or a remote service. Valid values include `proxy` or `remoteservice`. Defaults to `proxy`. Set to `proxy` when Apigee API proxies are associated with the API product. Set to `remoteservice` when non-Apigee proxies like Istio-Envoy are associated with the API product. |
| `operationConfigs` | `array<GoogleCloudApigeeV1GraphQLOperationConfig>` | Required. List of operation configurations for either Apigee API proxies or other remote services that are associated with this API product. |

### `GoogleCloudApigeeV1GraphqlDocumentation` fields

| Field | Type | Description |
|---|---|---|
| `endpointUri` | string | Required. The GraphQL endpoint URI to be queried by API consumers. Max length is 2,083 characters. |
| `schema` | GoogleCloudApigeeV1DocumentationFile | Required. The documentation file contents for the GraphQL schema. |

### `GoogleCloudApigeeV1GrpcOperationConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiSource` | string | Required. Name of the API proxy with which the gRPC operation and quota are associated. |
| `attributes` | `array<GoogleCloudApigeeV1Attribute>` | Custom attributes associated with the operation. |
| `methods` | `array<string>` | List of unqualified gRPC method names for the proxy to which quota will be applied. If this field is empty, the Quota will apply to all operations on the gRPC service defined on the proxy. Example: Given a proxy that is configured to serve com.petstore.PetService, the methods com.petstore.PetService.ListPets and com.petstore.PetService.GetPet would be specified here as simply \["ListPets", "GetPet"\]. |
| `quota` | GoogleCloudApigeeV1Quota | Quota parameters to be enforced for the methods and API source combination. If none are specified, quota enforcement will not be done. |
| `service` | string | Required. gRPC Service name associated to be associated with the API proxy, on which quota rules can be applied upon. |

## Notes

- Generated from the Discovery document(s) v1 of `apigee` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/apigee.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/apigee.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsResponse` ends with "In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name)."; the Discovery description does not say this. It restates the `pageToken` field that the request body type of the method returning this type defines in the same Discovery document.
- Added to the Discovery description: the `GoogleCloudApigeeV1DimensionMetric.name` and `GoogleCloudApigeeV1EnvironmentConfig.sequenceNumber` rows end with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Caution (the Discovery text above is verbatim): the access level in the `attributes` of `GoogleCloudApigeeV1ApiProduct` (`public`, `private` or `internal`) does not block API calls. The API product documentation (https://docs.cloud.google.com/apigee/docs/api-platform/publish/what-api-product, retrieved 2026-11-30) says "There is no functional difference between `Private` and `Internal only` access levels." and "API key enforcement doesn't happen automatically." ... "If you do not include a credential enforcement policy in your API Proxy, any caller can invoke your APIs." Restrict callers with a VerifyAPIKey policy or the `VerifyAccessToken` operation of the OAuthV2 policy in the API proxies of the product; see [what-api-product.md](../../apigee-publish-products-portal/what-api-product.md).
- Caution (the Discovery text above is verbatim): a quota on an API product (`quota`, `quotaInterval` and `quotaTimeUnit` of `GoogleCloudApigeeV1ApiProduct`, and the `quota` of the operation configs) only stores the limit; it is not enforced by itself. The API product documentation (https://docs.cloud.google.com/apigee/docs/api-platform/publish/what-api-product, retrieved 2026-11-30) says "Setting quota limits on an API product does not automatically enforce quotas. It's simply a default limit that can be referenced in quota policies.", and https://docs.cloud.google.com/apigee/docs/api-platform/monetization/enforce-monetization-limits (retrieved 2026-11-30) says "You must also add Quota policies to the API proxies that are referenced by the API product to ensure the quota value defined at the API product-level is enforced." Add a Quota policy with the `<UseQuotaConfigInAPIProduct>` element to those API proxies; see [what-api-product.md](../../apigee-publish-products-portal/what-api-product.md) and [quota-policy.md](../../apigee-policies-quota-spike-arrest/quota-policy.md).
- Caution (the Discovery text above is verbatim): Discovery dropped bracket expressions from the label key regular expression of `ArchiveDeployment.labels` (shown as `\p{Ll}\p{Lo}{0,62}`; the label value expression in the same sentence keeps its brackets, `[\p{Ll}\p{Lo}\p{N}_-]{0,63}`); as written it matches one lowercase letter followed by 0 to 62 letters of the Unicode category `Lo` (letters without case), so it does not match keys such as `env-1`; there is no Apigee API (`apigee.googleapis.com`) proto in googleapis (no `google/cloud/apigee` at commit `97f6460`, checked 2026-11-30), so the original is not known; do not use the expression as written to validate keys.
- Source inconsistency (the Discovery text above is verbatim): the page-token descriptions of `apigee.organizations.securityProfiles.environments.computeEnvironmentScores` read as swapped. The response field `GoogleCloudApigeeV1ComputeEnvironmentScoresResponse.nextPageToken` says "A page token, received from a previous `ComputeScore` call. Provide this to retrieve the subsequent page." (the Discovery document has no method named `ComputeScore`; the method is `computeEnvironmentScores`), and the request field `GoogleCloudApigeeV1ComputeEnvironmentScoresRequest.pageToken` says "A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages." Per the Discovery structure, `nextPageToken` is returned in the response, and its value goes in the `pageToken` field of the next request body to the same method (the method has no `pageToken` query parameter); there is no Apigee API (`apigee.googleapis.com`) proto in googleapis (no `google/cloud/apigee` at commit `97f6460`, checked 2026-11-30).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `GoogleCloudApigeeV1DeploymentConfig.basePath`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudApigeeV1ApiDoc.edgeAPIProductName` (its Discovery description). Replacement or status stated in the description: "DEPRECATED: use the `apiProductName` field instead"
- Deprecated: `GoogleCloudApigeeV1ApiDoc.graphqlEndpointUrl` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED: manage documentation through the `getDocumentation` and `updateDocumentation` methods"
- Deprecated: `GoogleCloudApigeeV1ApiDoc.graphqlSchema` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED: manage documentation through the `getDocumentation` and `updateDocumentation` methods"
- Deprecated: `GoogleCloudApigeeV1ApiDoc.graphqlSchemaDisplayName` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED: manage documentation through the `getDocumentation` and `updateDocumentation` methods"
- Deprecated: `GoogleCloudApigeeV1ApiDoc.specId` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED: DO NOT USE"
- Deprecated: `GoogleCloudApigeeV1ApiDoc.visibility` (its Discovery description). Replacement or status stated in the description: "DEPRECATED: use the `published` field instead"
- Deprecated: `GoogleCloudApigeeV1Deployment.pods` (its Discovery description). Replacement or status stated in the description: "Runtime versions 1.3 and above report instance level status rather than pod status."
- Deprecated: `GoogleCloudApigeeV1DimensionMetric.name` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Please use individual_names." REST JSON field name of the replacement (a separate field with its own type; see its row): `individualNames` (`individual_names` in the description).
- Deprecated: `GoogleCloudApigeeV1EnvironmentConfig.sequenceNumber` (its Discovery description). Replacement or status stated in the description: "DEPRECATED: Use revision_id." REST JSON field name of the replacement (a separate field with its own type; see its row): `revisionId` (`revision_id` in the description).
- Source: https://apigee.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
