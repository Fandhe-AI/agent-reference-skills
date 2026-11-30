---
source: https://apihub.googleapis.com/$discovery/rest?version=v1
---

# API hub API message schemas (apihub) (part 1/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/apihub/`.

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudApihubV1APIMetadata`

- The API metadata.
- Version: v1

### `GoogleCloudApihubV1ActionExecutionDetail`

- The details for the action to execute.
- Version: v1

### `GoogleCloudApihubV1AdditionalSpecContent`

- The additional spec content for the spec. This contains the metadata and the last update time for the additional spec content.
- Version: v1

### `GoogleCloudApihubV1Addon`

- Addon resource.
- Version: v1

### `GoogleCloudApihubV1AddonConfig`

- Configuration for the addon.
- Version: v1

### `GoogleCloudApihubV1AgentRegistrySyncConfig`

- The configuration for Agent Registry sync.
- Version: v1

### `GoogleCloudApihubV1AllDataAddonConfig`

- Configuration for addons which act on all data in the API hub. This is used to specify if the addon is enabled for all data in the API hub.
- Version: v1

### `GoogleCloudApihubV1AllowedValue`

- The value that can be assigned to the attribute when the data type is enum.
- Version: v1

### `GoogleCloudApihubV1Api`

- An API resource in the API Hub.
- Version: v1

### `GoogleCloudApihubV1ApiData`

- The API data to be collected.
- Version: v1

### `GoogleCloudApihubV1ApiHubInstance`

- An ApiHubInstance represents the instance resources of the API Hub. Currently, only one ApiHub instance is allowed for each project.
- Version: v1

### `GoogleCloudApihubV1ApiHubResource`

- ApiHubResource is one of the resources such as Api, Operation, Deployment, Definition, Spec and Version resources stored in API-Hub.
- Version: v1

### `GoogleCloudApihubV1ApiKeyConfig`

- Config for authentication with API key.
- Version: v1

### `GoogleCloudApihubV1ApiMetadataList`

- The message to hold repeated API metadata.
- Version: v1

### `GoogleCloudApihubV1ApiOperation`

- Represents an operation contained in an API version in the API Hub. An operation is added/updated/deleted in an API version when a new spec is added or an existing spec is updated/deleted in a version. Currently, an operation will be created only corresponding to OpenAPI spec as parsing is supported for OpenAPI spec. Alternatively operations can be managed via create,update and delete APIs, creation of apiOperation can be possible only for version with no parsed operations and update/delete can be possible only for operations created via create API.
- Version: v1

### `GoogleCloudApihubV1ApiView`

- The view of an API.
- Version: v1

### `GoogleCloudApihubV1ApigeeEdgeConfig`

- Configuration for Apigee Edge gateways. Applicability of a filter is determined by the filter being provided. If none of the filters are provided the addon will be enabled for all data brought in by the gateway plugin instance.
- Version: v1

### `GoogleCloudApihubV1ApigeeOPDKConfig`

- Configuration for Apigee OPDK gateways. Applicability of a filter is determined by the filter being provided. If none of the filters are provided the addon will be enabled for all data brought in by the gateway plugin instance.
- Version: v1

### `GoogleCloudApihubV1ApigeeXHybridConfig`

- Configuration for Apigee X and Apigee Hybrid gateways. Applicability of a filter is determined by the filter being provided. If none of the filters are provided the addon will be enabled for all data brought in by the gateway plugin instance.
- Version: v1

### `GoogleCloudApihubV1ApigeeXTargetDetails`

- The target configuration for Apigee X. Note: If this API is called while an earlier deployment is still in progress, the earlier deployment will be aborted and a new deployment will be triggered.
- Version: v1

### `GoogleCloudApihubV1ApplicationIntegrationEndpointDetails`

- The details of the Application Integration endpoint to be triggered for curation.
- Version: v1

### `GoogleCloudApihubV1Attribute`

- An attribute in the API Hub. An attribute is a name value pair which can be attached to different resources in the API hub based on the scope of the attribute. Attributes can either be pre-defined by the API Hub or created by users.
- Version: v1

### `GoogleCloudApihubV1AttributeValues`

- The attribute values associated with resource.
- Version: v1

### `GoogleCloudApihubV1AuthConfig`

- AuthConfig represents the authentication information.
- Version: v1

### `GoogleCloudApihubV1AuthConfigTemplate`

- AuthConfigTemplate represents the authentication template for a plugin.
- Version: v1

### `GoogleCloudApihubV1CollectApiDataRequest`

- The CollectApiData method's request.
- Version: v1

### `GoogleCloudApihubV1Config`

- Available configurations to provision an ApiHub Instance.
- Version: v1

### `GoogleCloudApihubV1ConfigTemplate`

- ConfigTemplate represents the configuration template for a plugin.
- Version: v1

### `GoogleCloudApihubV1ConfigValueOption`

- ConfigValueOption represents an option for a config variable of type enum or multi select.
- Version: v1

### `GoogleCloudApihubV1ConfigVariable`

- ConfigVariable represents a additional configuration variable present in a PluginInstance Config or AuthConfig, based on a ConfigVariableTemplate.
- Version: v1

### `GoogleCloudApihubV1ConfigVariableTemplate`

- ConfigVariableTemplate represents a configuration variable template present in a Plugin Config.
- Version: v1

### `GoogleCloudApihubV1ConfigureAndDeployServerRequest`

- Request message for ApiHub.ConfigureAndDeployServer.
- Version: v1

### `GoogleCloudApihubV1Curation`

- A curation resource in the API Hub.
- Version: v1

### `GoogleCloudApihubV1CurationConfig`

- The curation information for this plugin instance.
- Version: v1

### `GoogleCloudApihubV1CustomCuration`

- Custom curation information for this plugin instance.
- Version: v1

### `GoogleCloudApihubV1Definition`

- Represents a definition for example schema, request, response definitions contained in an API version. A definition is added/updated/deleted in an API version when a new spec is added or an existing spec is updated/deleted in a version. Currently, definition will be created only corresponding to OpenAPI spec as parsing is supported for OpenAPI spec. Also, within OpenAPI spec, only `schema` object is supported.
- Version: v1

### `GoogleCloudApihubV1Dependency`

- A dependency resource defined in the API hub describes a dependency directed from a consumer to a supplier entity. A dependency can be defined between two Operations or between an Operation and External API.
- Version: v1

### `GoogleCloudApihubV1DependencyEntityReference`

- Reference to an entity participating in a dependency.
- Version: v1

### `GoogleCloudApihubV1DependencyErrorDetail`

- Details describing error condition of a dependency.
- Version: v1

### `GoogleCloudApihubV1Deployment`

- Details of the deployment where APIs are hosted. A deployment could represent an Apigee proxy, API gateway, other Google Cloud services or non-Google Cloud services as well. A deployment entity is a root level entity in the API hub and exists independent of any API.
- Version: v1

### `GoogleCloudApihubV1DeploymentMetadata`

- The metadata associated with a deployment.
- Version: v1

### `GoogleCloudApihubV1DisablePluginInstanceActionRequest`

- The DisablePluginInstanceAction method's request.
- Version: v1

### `GoogleCloudApihubV1DisablePluginRequest`

- The DisablePlugin method's request.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudApihubV1DiscoveredApiObservation`

- Respresents an API Observation observed in one of the sources.
- Version: v1

### `GoogleCloudApihubV1DiscoveredApiOperation`

- DiscoveredApiOperation represents an API Operation observed in one of the sources.
- Version: v1

### `GoogleCloudApihubV1Documentation`

- Documentation details.
- Version: v1

### `GoogleCloudApihubV1EnablePluginInstanceActionRequest`

- The EnablePluginInstanceAction method's request.
- Version: v1

### `GoogleCloudApihubV1EnablePluginRequest`

- The EnablePlugin method's request.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudApihubV1Endpoint`

- The endpoint to be triggered for curation. The endpoint will be invoked with a request payload containing ApiMetadata. Response should contain curated data in the form of ApiMetadata.
- Version: v1

### `GoogleCloudApihubV1EnumAttributeValues`

- The attribute values of data type enum.
- Version: v1

### `GoogleCloudApihubV1EnvironmentFilter`

- Filter for environments.
- Version: v1

### `GoogleCloudApihubV1ExecutePluginInstanceActionRequest`

- The ExecutePluginInstanceAction method's request.
- Version: v1

### `GoogleCloudApihubV1ExecutionStatus`

- The execution status for the plugin instance.
- Version: v1

### `GoogleCloudApihubV1ExternalApi`

- An external API represents an API being provided by external sources. This can be used to model third-party APIs and can be used to define dependencies.
- Version: v1

### `GoogleCloudApihubV1FetchAdditionalSpecContentResponse`

- The FetchAdditionalSpecContent method's response.
- Version: v1

### `GoogleCloudApihubV1FlattenedApiVersionDeploymentView`

- A flattened view of an API, its version and one of the linked deployments.
- Version: v1

### `GoogleCloudApihubV1FlattenedApiVersionOperationDeploymentView`

- A flattened view of an API, its version, one of its operations and one of the linked deployments. If there are no deployments linked to the operation then the result will be empty.
- Version: v1

### `GoogleCloudApihubV1GatewayPluginAddonConfig`

- Configuration for gateway plugin addons. This is used to specify the list of gateway plugin configs for which the addon is enabled.
- Version: v1

### `GoogleCloudApihubV1GatewayPluginConfig`

- Configuration for a gateway plugin. This is used to specify configs for different gateways.
- Version: v1

### `GoogleCloudApihubV1GenerateSpecRequest`

- Request for GenerateSpec.
- Version: v1

### `GoogleCloudApihubV1GenerateSpecResponse`

- Response for GenerateSpec.
- Version: v1

### `GoogleCloudApihubV1GeneratedSpecApi`

- An API the pipeline is tracking for spec generation.
- Version: v1

### `GoogleCloudApihubV1GeneratedSpecApiSource`

- User-facing collapse of the source-side identity tuple.
- Version: v1

### `GoogleCloudApihubV1GoogleServiceAccountConfig`

- Config for Google service account authentication.
- Version: v1

### `GoogleCloudApihubV1Header`

- An aggregation of HTTP header occurrences.
- Version: v1

### `GoogleCloudApihubV1HostProjectRegistration`

- Host project registration refers to the registration of a Google cloud project with Api Hub as a host project. This is the project where Api Hub is provisioned. It acts as the consumer project for the Api Hub instance provisioned. Multiple runtime projects can be attached to the host project and these attachments define the scope of Api Hub.
- Version: v1

### `GoogleCloudApihubV1HostingService`

- The information related to the service implemented by the plugin developer, used to invoke the plugin's functionality.
- Version: v1

### `GoogleCloudApihubV1HttpOperation`

- The HTTP Operation.
- Version: v1

### `GoogleCloudApihubV1HttpOperationConfig`

- Identifies a single API Hub operation by spec resource name + HTTP path + HTTP method.
- Version: v1

### `GoogleCloudApihubV1HttpOperationDetails`

- An HTTP-based API Operation, sometimes called a "REST" Operation.
- Version: v1

### `GoogleCloudApihubV1HttpRequest`

- An aggregation of HTTP requests.
- Version: v1

### `GoogleCloudApihubV1HttpResponse`

- An aggregation of HTTP responses.
- Version: v1

### `GoogleCloudApihubV1Issue`

- Issue contains the details of a single issue found by the linter.
- Version: v1

### `GoogleCloudApihubV1LastExecution`

- The result of the last execution of the plugin instance.
- Version: v1

### `GoogleCloudApihubV1LintResponse`

- LintResponse contains the response from the linter.
- Version: v1

### `GoogleCloudApihubV1LintSpecRequest`

- The LintSpec method's request.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudApihubV1ListAddonsResponse`

- The ListAddons method's response.
- Version: v1

### `GoogleCloudApihubV1ListApiOperationsResponse`

- The ListApiOperations method's response.
- Version: v1

### `GoogleCloudApihubV1ListApisResponse`

- The ListApis method's response.
- Version: v1

### `GoogleCloudApihubV1ListAttributesResponse`

- The ListAttributes method's response.
- Version: v1

### `GoogleCloudApihubV1ListCurationsResponse`

- The ListCurations method's response.
- Version: v1

### `GoogleCloudApihubV1ListDependenciesResponse`

- The ListDependencies method's response.
- Version: v1

### `GoogleCloudApihubV1ListDeploymentsResponse`

- The ListDeployments method's response.
- Version: v1

### `GoogleCloudApihubV1ListDiscoveredApiObservationsResponse`

- Message for response to listing DiscoveredApiObservations
- Version: v1

### `GoogleCloudApihubV1ListDiscoveredApiOperationsResponse`

- Message for response to listing DiscoveredApiOperations
- Version: v1

### `GoogleCloudApihubV1ListExternalApisResponse`

- The ListExternalApis method's response.
- Version: v1

### `GoogleCloudApihubV1ListGeneratedSpecApisResponse`

- Response for ListGeneratedSpecApis.
- Version: v1

### `GoogleCloudApihubV1ListHostProjectRegistrationsResponse`

- The ListHostProjectRegistrations method's response.
- Version: v1

### `GoogleCloudApihubV1ListPluginInstancesResponse`

- The ListPluginInstances method's response.
- Version: v1

### `GoogleCloudApihubV1ListPluginsResponse`

- The ListPlugins method's response.
- Version: v1

### `GoogleCloudApihubV1ListRuntimeProjectAttachmentsResponse`

- The ListRuntimeProjectAttachments method's response.
- Version: v1

### `GoogleCloudApihubV1ListSpecsResponse`

- The ListSpecs method's response.
- Version: v1

### `GoogleCloudApihubV1ListVersionsResponse`

- The ListVersions method's response.
- Version: v1

### `GoogleCloudApihubV1LookupApiHubInstanceResponse`

- The LookupApiHubInstance method's response.
- Version: v1

### `GoogleCloudApihubV1LookupRuntimeProjectAttachmentResponse`

- The ListRuntimeProjectAttachments method's response.
- Version: v1

### `GoogleCloudApihubV1ManageAddonConfigRequest`

- The ManageAddonConfig method's request.
- Version: v1

### `GoogleCloudApihubV1ManagePluginInstanceSourceDataRequest`

- The ManagePluginInstanceSourceData method's request.
- Version: v1

### `GoogleCloudApihubV1ManagePluginInstanceSourceDataResponse`

- The ManagePluginInstanceSourceData method's response.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudApihubV1MatchResult`

- MatchResult represents the result of matching a discovered API operation with a catalog API operation.
- Version: v1

### `GoogleCloudApihubV1McpServerConfig`

- MCP-specific server configuration.
- Version: v1

### `GoogleCloudApihubV1McpTool`

- Details describing an MCP Tool.
- Version: v1

### `GoogleCloudApihubV1McpToolConfig`

- A tool exposed by the MCP server. Each tool wraps exactly one API Hub operation under a caller-supplied identifier.
- Version: v1

### `GoogleCloudApihubV1MetaData`

- Metadata for the server configuration in Apigee X.
- Version: v1

### `GoogleCloudApihubV1MultiIntValues`

- The config variable value of data type multi int.
- Version: v1

### `GoogleCloudApihubV1MultiSelectValues`

- The config variable value of data type multi select.
- Version: v1

### `GoogleCloudApihubV1MultiStringValues`

- The config variable value of data type multi string.
- Version: v1

### `GoogleCloudApihubV1Oauth2ClientCredentialsConfig`

- Parameters to support Oauth 2.0 client credentials grant authentication. See https://tools.ietf.org/html/rfc6749#section-1.3.4 for more details.
- Version: v1

### `GoogleCloudApihubV1OpenApiSpecDetails`

- OpenApiSpecDetails contains the details parsed from an OpenAPI spec in addition to the fields mentioned in SpecDetails.
- Version: v1

### `GoogleCloudApihubV1OperationConfig`

- API hub Operation config.
- Version: v1

### `GoogleCloudApihubV1OperationDetails`

- The operation details parsed from the spec.
- Version: v1

### `GoogleCloudApihubV1OperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1

### `GoogleCloudApihubV1OperationSchema`

- The operation schema needed for an operation.
- Version: v1

### `GoogleCloudApihubV1Owner`

- Owner details.
- Version: v1

### `GoogleCloudApihubV1Path`

- The path details derived from the spec.
- Version: v1

### `GoogleCloudApihubV1PathParam`

- HTTP Path parameter.
- Version: v1

### `GoogleCloudApihubV1Plugin`

- A plugin resource in the API Hub.
- Version: v1

### `GoogleCloudApihubV1PluginActionConfig`

- PluginActionConfig represents the configuration of an action supported by a plugin.
- Version: v1

### `GoogleCloudApihubV1PluginInstance`

- Represents a plugin instance resource in the API Hub. A PluginInstance is a specific instance of a hub plugin with its own configuration, state, and execution details.
- Version: v1

### `GoogleCloudApihubV1PluginInstanceAction`

- PluginInstanceAction represents an action which can be executed in the plugin instance.
- Version: v1

### `GoogleCloudApihubV1PluginInstanceActionID`

- The plugin instance and associated action that is using the curation.
- Version: v1

### `GoogleCloudApihubV1PluginInstanceActionSource`

- PluginInstanceActionSource represents the plugin instance action source.
- Version: v1

### `GoogleCloudApihubV1Point`

- Point within the file (line and character).
- Version: v1

### `GoogleCloudApihubV1QueryParam`

- An aggregation of HTTP query parameter occurrences.
- Version: v1

### `GoogleCloudApihubV1Range`

- Object describing where in the file the issue was found.
- Version: v1

### `GoogleCloudApihubV1ResourceConfig`

- The configuration of resources created for a given plugin instance action.
- Version: v1

### `GoogleCloudApihubV1RetrieveApiViewsResponse`

- The RetrieveApiViews method's response.
- Version: v1

### `GoogleCloudApihubV1RuntimeProjectAttachment`

- Runtime project attachment represents an attachment from the runtime project to the host project. Api Hub looks for deployments in the attached runtime projects and creates corresponding resources in Api Hub for the discovered deployments.
- Version: v1

### `GoogleCloudApihubV1Schema`

- The schema details derived from the spec. Currently, this entity is supported for OpenAPI spec only. For OpenAPI spec, this maps to the schema defined in the `definitions` section for OpenAPI 2.0 version and in `components.schemas` section for OpenAPI 3.0 and 3.1 version.
- Version: v1

### `GoogleCloudApihubV1SearchResourcesRequest`

- The SearchResources method's request.
- Version: v1

### `GoogleCloudApihubV1SearchResourcesResponse`

- Response for the SearchResources method.
- Version: v1

### `GoogleCloudApihubV1SearchResult`

- Represents the search results.
- Version: v1

### `GoogleCloudApihubV1Secret`

- Secret provides a reference to entries in Secret Manager.
- Version: v1

### `GoogleCloudApihubV1SourceEnvironment`

- Message representing the source environment details.
- Version: v1

### `GoogleCloudApihubV1SourceMetadata`

- SourceMetadata represents the metadata for a resource at the source.
- Version: v1

### `GoogleCloudApihubV1Spec`

- Represents a spec associated with an API version in the API Hub. Note that specs of various types can be uploaded, however parsing of details is supported for OpenAPI spec currently.
- Version: v1

### `GoogleCloudApihubV1SpecContents`

- The spec contents.
- Version: v1

### `GoogleCloudApihubV1SpecDetails`

- SpecDetails contains the details parsed from supported spec types.
- Version: v1

### `GoogleCloudApihubV1SpecMetadata`

- The metadata associated with a spec of the API version.
- Version: v1

### `GoogleCloudApihubV1StringAttributeValues`

- The attribute values of data type string or JSON.
- Version: v1

### `GoogleCloudApihubV1StyleGuide`

- Represents a singleton style guide resource to be used for linting Open API specs.
- Version: v1

### `GoogleCloudApihubV1StyleGuideContents`

- The style guide contents.
- Version: v1

### `GoogleCloudApihubV1SummaryEntry`

- Count of issues with a given severity.
- Version: v1

### Shape of `GoogleCloudApihubV1APIMetadata`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "api": "GoogleCloudApihubV1Api",
  "originalCreateTime": "string (google-datetime)",
  "originalId": "string",
  "originalUpdateTime": "string (google-datetime)",
  "versions": "array<GoogleCloudApihubV1VersionMetadata>"
}
```

### Example `GoogleCloudApihubV1APIMetadata` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "api": {},
  "originalCreateTime": "2026-01-01T00:00:00Z",
  "originalId": "",
  "originalUpdateTime": "2026-01-01T00:00:00Z",
  "versions": []
}
```

## Options / Props

### `GoogleCloudApihubV1APIMetadata` fields

| Field | Type | Description |
|---|---|---|
| `api` | GoogleCloudApihubV1Api | Required. The API resource to be pushed to Hub's collect layer. The ID of the API resource will be generated by Hub to ensure uniqueness across all APIs across systems. |
| `originalCreateTime` | string (google-datetime) | Optional. Timestamp indicating when the API was created at the source. |
| `originalId` | string | Optional. The unique identifier of the API in the system where it was originally created. |
| `originalUpdateTime` | string (google-datetime) | Required. Timestamp indicating when the API was last updated at the source. |
| `versions` | `array<GoogleCloudApihubV1VersionMetadata>` | Optional. The list of versions present in an API resource. |

### `GoogleCloudApihubV1ActionExecutionDetail` fields

| Field | Type | Description |
|---|---|---|
| `actionId` | string | Required. The action id of the plugin to execute. |

### `GoogleCloudApihubV1AdditionalSpecContent` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which the spec content was created. |
| `labels` | `map<string, string>` | Optional. The labels of the spec content e.g. specboost addon version. |
| `specContentType` | string enum | Required. The type of the spec content. Values: `SPEC_CONTENT_TYPE_UNSPECIFIED`, `BOOSTED_SPEC_CONTENT`, `GATEWAY_OPEN_API_SPEC`. |
| `specContents` | GoogleCloudApihubV1SpecContents | Optional. The additional spec contents. |
| `updateTime` | string (google-datetime) | Output only. The time at which the spec content was last updated. |

### `GoogleCloudApihubV1Addon` fields

| Field | Type | Description |
|---|---|---|
| `boostSpecGeminiRegionId` | string | Output only. The Vertex AI region where the BoostSpec Gemini model calls run for this API Hub instance. Populated only for the SpecGen addon (`system-spec-generation`); other addons leave this field empty. `gemini-2.5-flash` is not available in every API Hub region, so the effective region may differ from the API Hub instance's own region. The value follows these semantics: - `""`: BoostSpec is disabled in this region (the addon is not SpecGen, or the API Hub instance region has no configured Gemini endpoint or fallback). - Equal to the API Hub instance region: BoostSpec calls run in-region. - Differs from the API Hub instance region: BoostSpec calls run in the specified fallback region. Callers rendering this field can derive the three display states from this single field combined with the API Hub instance region. |
| `config` | GoogleCloudApihubV1AddonConfig | Required. The configuration of the addon. |
| `createTime` | string (google-datetime) | Output only. The time at which the addon was created. |
| `dataSource` | string enum | Required. The data source on which the addon operates. This determines which field in the `config` oneof is used. Values: `DATA_SOURCE_UNSPECIFIED`, `PLUGIN_INSTANCE`, `ALL_DATA`. |
| `description` | string | Optional. The description of the addon. |
| `displayName` | string | Required. The display name of the addon. |
| `name` | string | Identifier. The name of the addon to enable. Format: `projects/{project}/locations/{location}/addons/{addon}`. |
| `state` | string enum | Output only. The state of the addon. Values: `ADDON_STATE_UNSPECIFIED`, `ACTIVE`, `UPDATING`, `ERROR`, `INACTIVE`. |
| `updateTime` | string (google-datetime) | Output only. The time at which the addon was last updated. |

### `GoogleCloudApihubV1AddonConfig` fields

| Field | Type | Description |
|---|---|---|
| `allDataAddonConfig` | GoogleCloudApihubV1AllDataAddonConfig | Configuration for addons which act on all data in the API hub. |
| `gatewayPluginAddonConfig` | GoogleCloudApihubV1GatewayPluginAddonConfig | Configuration for gateway plugin addons. |

### `GoogleCloudApihubV1AgentRegistrySyncConfig` fields

| Field | Type | Description |
|---|---|---|
| `disabled` | boolean | Optional. If true, the MCP data sync to the Agent Registry will be disabled. The default value is false. |

### `GoogleCloudApihubV1AllDataAddonConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Required. If true, the addon is enabled for all data in the API hub. |

### `GoogleCloudApihubV1AllowedValue` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. The detailed description of the allowed value. |
| `displayName` | string | Required. The display name of the allowed value. |
| `id` | string | Required. The ID of the allowed value. \* If provided, the same will be used. The service will throw an error if the specified id is already used by another allowed value in the same attribute resource. \* If not provided, a system generated id derived from the display name will be used. In this case, the service will handle conflict resolution by adding a system generated suffix in case of duplicates. This value should be 3-500 characters, and valid characters are /a-z\[0-9\]-\_/. |
| `immutable` | boolean | Optional. When set to true, the allowed value cannot be updated or deleted by the user. It can only be true for System defined attributes. |

### `GoogleCloudApihubV1Api` fields

| Field | Type | Description |
|---|---|---|
| `apiFunctionalRequirements` | GoogleCloudApihubV1AttributeValues | Optional. The api functional requirements associated with the API resource. Cardinality is 1 for this attribute. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-api-functional-requirements` attribute. The value of the attribute should be a proper URI, and in case of Cloud Storage URI, it should point to a Cloud Storage object, not a directory. |
| `apiRequirements` | GoogleCloudApihubV1AttributeValues | Optional. The api requirement doc associated with the API resource. Cardinality is 1 for this attribute. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-api-requirements` attribute. The value of the attribute should be a proper URI, and in case of Cloud Storage URI, it should point to a Cloud Storage object, not a directory. |
| `apiStyle` | GoogleCloudApihubV1AttributeValues | Optional. The style of the API. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-api-style` attribute. The number of values for this attribute will be based on the cardinality of the attribute. The same can be retrieved via GetAttribute API. All values should be from the list of allowed values defined for the attribute. |
| `apiTechnicalRequirements` | GoogleCloudApihubV1AttributeValues | Optional. The api technical requirements associated with the API resource. Cardinality is 1 for this attribute. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-api-technical-requirements` attribute. The value of the attribute should be a proper URI, and in case of Cloud Storage URI, it should point to a Cloud Storage object, not a directory. |
| `attributes` | `map<string, GoogleCloudApihubV1AttributeValues>` | Optional. The list of user defined attributes associated with the API resource. The key is the attribute name. It will be of the format: `projects/{project}/locations/{location}/attributes/{attribute}`. The value is the attribute values associated with the resource. |
| `businessUnit` | GoogleCloudApihubV1AttributeValues | Optional. The business unit owning the API. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-business-unit` attribute. The number of values for this attribute will be based on the cardinality of the attribute. The same can be retrieved via GetAttribute API. All values should be from the list of allowed values defined for the attribute. |
| `createTime` | string (google-datetime) | Output only. The time at which the API resource was created. |
| `description` | string | Optional. The description of the API resource. |
| `displayName` | string | Required. The display name of the API resource. |
| `documentation` | GoogleCloudApihubV1Documentation | Optional. The documentation for the API resource. |
| `fingerprint` | string | Optional. Fingerprint of the API resource. This must be unique for each API resource. It can neither be unset nor be updated to an existing fingerprint of another API resource. |
| `maturityLevel` | GoogleCloudApihubV1AttributeValues | Optional. The maturity level of the API. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-maturity-level` attribute. The number of values for this attribute will be based on the cardinality of the attribute. The same can be retrieved via GetAttribute API. All values should be from the list of allowed values defined for the attribute. |
| `name` | string | Identifier. The name of the API resource in the API Hub. Format: `projects/{project}/locations/{location}/apis/{api}` |
| `owner` | GoogleCloudApihubV1Owner | Optional. Owner details for the API resource. |
| `selectedVersion` | string | Optional. The selected version for an API resource. This can be used when special handling is needed on client side for particular version of the API. Format is `projects/{project}/locations/{location}/apis/{api}/versions/{version}` |
| `serviceType` | GoogleCloudApihubV1AttributeValues | Optional. The type of the service. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-service-type` attribute. The cardinality of this attribute is 1. All values should be from the list of allowed values defined for the attribute. |
| `sourceMetadata` | `array<GoogleCloudApihubV1SourceMetadata>` | Output only. The list of sources and metadata from the sources of the API resource. |
| `targetUser` | GoogleCloudApihubV1AttributeValues | Optional. The target users for the API. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-target-user` attribute. The number of values for this attribute will be based on the cardinality of the attribute. The same can be retrieved via GetAttribute API. All values should be from the list of allowed values defined for the attribute. |
| `team` | GoogleCloudApihubV1AttributeValues | Optional. The team owning the API. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-team` attribute. The number of values for this attribute will be based on the cardinality of the attribute. The same can be retrieved via GetAttribute API. All values should be from the list of allowed values defined for the attribute. |
| `updateTime` | string (google-datetime) | Output only. The time at which the API resource was last updated. |
| `versions` | `array<string>` | Output only. The list of versions present in an API resource. Note: An API resource can be associated with more than 1 version. Format is `projects/{project}/locations/{location}/apis/{api}/versions/{version}` |

### `GoogleCloudApihubV1ApiData` fields

| Field | Type | Description |
|---|---|---|
| `apiMetadataList` | GoogleCloudApihubV1ApiMetadataList | Optional. The list of API metadata. |

### `GoogleCloudApihubV1ApiHubInstance` fields

| Field | Type | Description |
|---|---|---|
| `config` | GoogleCloudApihubV1Config | Required. Config of the ApiHub instance. |
| `createTime` | string (google-datetime) | Output only. Creation timestamp. |
| `description` | string | Optional. Description of the ApiHub instance. |
| `labels` | `map<string, string>` | Optional. Instance labels to represent user-provided metadata. Refer to cloud documentation on labels for more details. https://cloud.google.com/compute/docs/labeling-resources |
| `name` | string | Identifier. Format: `projects/{project}/locations/{location}/apiHubInstances/{apiHubInstance}`. |
| `state` | string enum | Output only. The current state of the ApiHub instance. Values: `STATE_UNSPECIFIED`, `INACTIVE`, `CREATING`, `ACTIVE`, `UPDATING`, `DELETING`, `FAILED`. |
| `stateMessage` | string | Output only. Extra information about ApiHub instance state. Currently the message would be populated when state is `FAILED`. |
| `updateTime` | string (google-datetime) | Output only. Last update timestamp. |

### `GoogleCloudApihubV1ApiHubResource` fields

| Field | Type | Description |
|---|---|---|
| `api` | GoogleCloudApihubV1Api | This represents Api resource in search results. Only name, display_name, description and owner fields are populated in search results. |
| `definition` | GoogleCloudApihubV1Definition | This represents Definition resource in search results. Only name field is populated in search results. |
| `deployment` | GoogleCloudApihubV1Deployment | This represents Deployment resource in search results. Only name, display_name, description, deployment_type and api_versions fields are populated in search results. |
| `operation` | GoogleCloudApihubV1ApiOperation | This represents ApiOperation resource in search results. Only name, description, spec and details fields are populated in search results. |
| `spec` | GoogleCloudApihubV1Spec | This represents Spec resource in search results. Only name, display_name, description, spec_type and documentation fields are populated in search results. |
| `version` | GoogleCloudApihubV1Version | This represents Version resource in search results. Only name, display_name, description, lifecycle, compliance and accreditation fields are populated in search results. |

### `GoogleCloudApihubV1ApiKeyConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiKey` | GoogleCloudApihubV1Secret | Required. The name of the SecretManager secret version resource storing the API key. Format: `projects/{project}/secrets/{secrete}/versions/{version}`. The `secretmanager.versions.access` permission should be granted to the service account accessing the secret. |
| `httpElementLocation` | string enum | Required. The location of the API key. The default value is QUERY. Values: `HTTP_ELEMENT_LOCATION_UNSPECIFIED`, `QUERY`, `HEADER`, `PATH`, `BODY`, `COOKIE`. |
| `name` | string | Required. The parameter name of the API key. E.g. If the API request is "https://example.com/act?api_key=", "api_key" would be the parameter name. |

### `GoogleCloudApihubV1ApiMetadataList` fields

| Field | Type | Description |
|---|---|---|
| `apiMetadata` | `array<GoogleCloudApihubV1APIMetadata>` | Required. The list of API metadata. |

### `GoogleCloudApihubV1ApiOperation` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, GoogleCloudApihubV1AttributeValues>` | Optional. The list of user defined attributes associated with the API operation resource. The key is the attribute name. It will be of the format: `projects/{project}/locations/{location}/attributes/{attribute}`. The value is the attribute values associated with the resource. |
| `createTime` | string (google-datetime) | Output only. The time at which the operation was created. |
| `deployments` | `array<string>` | Optional. The deployments linked directly to this API operation. For operations parsed from a spec, `UpdateApiOperation` returns `FAILED_PRECONDITION`; link the parent spec to the deployment via `Spec.deployments` instead. Format is `projects/{project}/locations/{location}/deployments/{deployment}` |
| `details` | GoogleCloudApihubV1OperationDetails | Optional. Operation details. Note: Even though this field is optional, it is required for CreateApiOperation API and we will fail the request if not provided. |
| `name` | string | Identifier. The name of the operation. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}` |
| `sourceMetadata` | `array<GoogleCloudApihubV1SourceMetadata>` | Output only. The list of sources and metadata from the sources of the API operation. |
| `spec` | string | Output only. The name of the spec will be of the format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}` Note:The name of the spec will be empty if the operation is created via CreateApiOperation API. |
| `updateTime` | string (google-datetime) | Output only. The time at which the operation was last updated. |

### `GoogleCloudApihubV1ApiView` fields

| Field | Type | Description |
|---|---|---|
| `mcpServerView` | GoogleCloudApihubV1FlattenedApiVersionDeploymentView | MCP server view. |
| `mcpToolView` | GoogleCloudApihubV1FlattenedApiVersionOperationDeploymentView | MCP tools view. |

### `GoogleCloudApihubV1ApigeeEdgeConfig` fields

| Field | Type | Description |
|---|---|---|
| `environmentFilter` | GoogleCloudApihubV1EnvironmentFilter | Optional. The filter to apply on the resources managed by the gateway plugin instance. If provided this filter applies environment specific filtering. |

### `GoogleCloudApihubV1ApigeeOPDKConfig` fields

| Field | Type | Description |
|---|---|---|
| `environmentFilter` | GoogleCloudApihubV1EnvironmentFilter | Optional. The filter to apply on the resources managed by the gateway plugin instance. If provided this filter applies environment specific filtering. |

### `GoogleCloudApihubV1ApigeeXHybridConfig` fields

| Field | Type | Description |
|---|---|---|
| `environmentFilter` | GoogleCloudApihubV1EnvironmentFilter | Optional. The filter to apply on the resources managed by the gateway plugin instance. If provided this filter applies environment specific filtering. |

### `GoogleCloudApihubV1ApigeeXTargetDetails` fields

| Field | Type | Description |
|---|---|---|
| `deployedRevision` | string | Output only. The revision number of the Apigee proxy that was deployed. |
| `environment` | string | Required. The specific Apigee environment where the server will be deployed. |
| `metadata` | GoogleCloudApihubV1MetaData | Optional. Metadata for the proxy configuration in Apigee X. |
| `proxy` | string | Required. This name identifies the proxy resource in Apigee. It typically follows a standard alphanumeric format (e.g., "mcp-discovery-server"). |
| `targetProject` | string | Required. The runtime project that hosts the Apigee X organization. This must be one of the runtime projects attached to the API Hub host project. |

### `GoogleCloudApihubV1ApplicationIntegrationEndpointDetails` fields

| Field | Type | Description |
|---|---|---|
| `triggerId` | string | Required. The API trigger ID of the Application Integration workflow. |
| `uri` | string | Required. The endpoint URI should be a valid REST URI for triggering an Application Integration. Format: `https://integrations.googleapis.com/v1/{name=projects/*/locations/*/integrations/*}:execute` or `https://{location}-integrations.googleapis.com/v1/{name=projects/*/locations/*/integrations/*}:execute` |

### `GoogleCloudApihubV1Attribute` fields

| Field | Type | Description |
|---|---|---|
| `allowedValues` | `array<GoogleCloudApihubV1AllowedValue>` | Optional. The list of allowed values when the attribute value is of type enum. This is required when the data_type of the attribute is ENUM. The maximum number of allowed values of an attribute will be 1000. |
| `cardinality` | integer (int32) | Optional. The maximum number of values that the attribute can have when associated with an API Hub resource. Cardinality 1 would represent a single-valued attribute. It must not be less than 1 or greater than 20. If not specified, the cardinality would be set to 1 by default and represent a single-valued attribute. |
| `createTime` | string (google-datetime) | Output only. The time at which the attribute was created. |
| `dataType` | string enum | Required. The type of the data of the attribute. Values: `DATA_TYPE_UNSPECIFIED`, `ENUM`, `JSON`, `STRING`, `URI`. |
| `definitionType` | string enum | Output only. The definition type of the attribute. Values: `DEFINITION_TYPE_UNSPECIFIED`, `SYSTEM_DEFINED`, `USER_DEFINED`. |
| `description` | string | Optional. The description of the attribute. |
| `displayName` | string | Required. The display name of the attribute. |
| `mandatory` | boolean | Output only. When mandatory is true, the attribute is mandatory for the resource specified in the scope. Only System defined attributes can be mandatory. |
| `name` | string | Identifier. The name of the attribute in the API Hub. Format: `projects/{project}/locations/{location}/attributes/{attribute}` |
| `scope` | string enum | Required. The scope of the attribute. It represents the resource in the API Hub to which the attribute can be linked. Values: `SCOPE_UNSPECIFIED`, `API`, `VERSION`, `SPEC`, `API_OPERATION`, `DEPLOYMENT`, `DEPENDENCY`, `DEFINITION`, `EXTERNAL_API`, `PLUGIN`. |
| `updateTime` | string (google-datetime) | Output only. The time at which the attribute was last updated. |

### `GoogleCloudApihubV1AttributeValues` fields

| Field | Type | Description |
|---|---|---|
| `attribute` | string | Output only. The name of the attribute. Format: projects/{project}/locations/{location}/attributes/{attribute} |
| `enumValues` | GoogleCloudApihubV1EnumAttributeValues | The attribute values associated with a resource in case attribute data type is enum. |
| `jsonValues` | GoogleCloudApihubV1StringAttributeValues | The attribute values associated with a resource in case attribute data type is JSON. |
| `stringValues` | GoogleCloudApihubV1StringAttributeValues | The attribute values associated with a resource in case attribute data type is string. |
| `uriValues` | GoogleCloudApihubV1StringAttributeValues | The attribute values associated with a resource in case attribute data type is URL, URI or IP, like gs://bucket-name/object-name. |

### `GoogleCloudApihubV1AuthConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiKeyConfig` | GoogleCloudApihubV1ApiKeyConfig | Api Key Config. |
| `authType` | string enum | Required. The authentication type. Values: `AUTH_TYPE_UNSPECIFIED`, `NO_AUTH`, `GOOGLE_SERVICE_ACCOUNT`, `USER_PASSWORD`, `API_KEY`, `OAUTH2_CLIENT_CREDENTIALS`. |
| `googleServiceAccountConfig` | GoogleCloudApihubV1GoogleServiceAccountConfig | Google Service Account. |
| `oauth2ClientCredentialsConfig` | GoogleCloudApihubV1Oauth2ClientCredentialsConfig | Oauth2.0 Client Credentials. |
| `userPasswordConfig` | GoogleCloudApihubV1UserPasswordConfig | User Password. |

### `GoogleCloudApihubV1AuthConfigTemplate` fields

| Field | Type | Description |
|---|---|---|
| `serviceAccount` | GoogleCloudApihubV1GoogleServiceAccountConfig | Optional. The service account of the plugin hosting service. This service account should be granted the required permissions on the Auth Config parameters provided while creating the plugin instances corresponding to this plugin. For example, if the plugin instance auth config requires a secret manager secret, the service account should be granted the secretmanager.versions.access permission on the corresponding secret, if the plugin instance auth config contains a service account, the service account should be granted the iam.serviceAccounts.getAccessToken permission on the corresponding service account. |
| `supportedAuthTypes` | `array<string enum>` | Required. The list of authentication types supported by the plugin. Values: `AUTH_TYPE_UNSPECIFIED`, `NO_AUTH`, `GOOGLE_SERVICE_ACCOUNT`, `USER_PASSWORD`, `API_KEY`, `OAUTH2_CLIENT_CREDENTIALS`. |

### `GoogleCloudApihubV1CollectApiDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `actionId` | string | Required. The action ID to be used for collecting the API data. This should map to one of the action IDs specified in action configs in the plugin. |
| `apiData` | GoogleCloudApihubV1ApiData | Required. The API data to be collected. |
| `collectionType` | string enum | Required. The type of collection. Applies to all entries in api_data. Values: `COLLECTION_TYPE_UNSPECIFIED`, `COLLECTION_TYPE_UPSERT`, `COLLECTION_TYPE_DELETE`. |
| `pluginInstance` | string | Required. The plugin instance collecting the API data. Format: `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}`. |

### `GoogleCloudApihubV1Config` fields

| Field | Type | Description |
|---|---|---|
| `agentRegistrySyncConfig` | GoogleCloudApihubV1AgentRegistrySyncConfig | Optional. The configuration for syncing MCP data in the API Hub instance to the Agent Registry. |
| `cmekKeyName` | string | Optional. The Customer Managed Encryption Key (CMEK) used for data encryption. The CMEK name should follow the format of `projects/([^/]+)/locations/([^/]+)/keyRings/([^/]+)/cryptoKeys/([^/]+)`, where the location must match the instance location. If the CMEK is not provided, a GMEK will be created for the instance. |
| `disableSearch` | boolean | Optional. If true, the search will be disabled for the instance. The default value is false. |
| `encryptionType` | string enum | Optional. Encryption type for the region. If the encryption type is CMEK, the cmek_key_name must be provided. If no encryption type is provided, GMEK will be used. Values: `ENCRYPTION_TYPE_UNSPECIFIED`, `GMEK`, `CMEK`. |
| `vertexLocation` | string | Optional. The name of the Vertex AI location where the data store is stored. |

### `GoogleCloudApihubV1ConfigTemplate` fields

| Field | Type | Description |
|---|---|---|
| `additionalConfigTemplate` | `array<GoogleCloudApihubV1ConfigVariableTemplate>` | Optional. The list of additional configuration variables for the plugin's configuration. |
| `authConfigTemplate` | GoogleCloudApihubV1AuthConfigTemplate | Optional. The authentication template for the plugin. |

### `GoogleCloudApihubV1ConfigValueOption` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the option. |
| `displayName` | string | Required. Display name of the option. |
| `id` | string | Required. Id of the option. |

### `GoogleCloudApihubV1ConfigVariable` fields

| Field | Type | Description |
|---|---|---|
| `boolValue` | boolean | Optional. The config variable value in case of config variable of type boolean. |
| `enumValue` | GoogleCloudApihubV1ConfigValueOption | Optional. The config variable value in case of config variable of type enum. |
| `intValue` | string (int64) | Optional. The config variable value in case of config variable of type integer. |
| `key` | string | Output only. Key will be the id to uniquely identify the config variable. |
| `multiIntValues` | GoogleCloudApihubV1MultiIntValues | Optional. The config variable value in case of config variable of type multi integer. |
| `multiSelectValues` | GoogleCloudApihubV1MultiSelectValues | Optional. The config variable value in case of config variable of type multi select. |
| `multiStringValues` | GoogleCloudApihubV1MultiStringValues | Optional. The config variable value in case of config variable of type multi string. |
| `secretValue` | GoogleCloudApihubV1Secret | Optional. The config variable value in case of config variable of type secret. |
| `stringValue` | string | Optional. The config variable value in case of config variable of type string. |

### `GoogleCloudApihubV1ConfigVariableTemplate` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description. |
| `enumOptions` | `array<GoogleCloudApihubV1ConfigValueOption>` | Optional. Enum options. To be populated if `ValueType` is `ENUM`. |
| `id` | string | Required. ID of the config variable. Must be unique within the configuration. |
| `multiSelectOptions` | `array<GoogleCloudApihubV1ConfigValueOption>` | Optional. Multi select options. To be populated if `ValueType` is `MULTI_SELECT`. |
| `required` | boolean | Optional. Flag represents that this `ConfigVariable` must be provided for a PluginInstance. |
| `validationRegex` | string | Optional. Regular expression in RE2 syntax used for validating the `value` of a `ConfigVariable`. |
| `valueType` | string enum | Required. Type of the parameter: string, int, bool etc. Values: `VALUE_TYPE_UNSPECIFIED`, `STRING`, `INT`, `BOOL`, `SECRET`, `ENUM`, `MULTI_SELECT`, `MULTI_STRING`, `MULTI_INT`. |

### `GoogleCloudApihubV1ConfigureAndDeployServerRequest` fields

| Field | Type | Description |
|---|---|---|
| `mcpServerConfig` | GoogleCloudApihubV1McpServerConfig | MCP (Model Context Protocol) server configuration. |

### `GoogleCloudApihubV1Curation` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which the curation was created. |
| `description` | string | Optional. The description of the curation. |
| `displayName` | string | Required. The display name of the curation. |
| `endpoint` | GoogleCloudApihubV1Endpoint | Required. The endpoint to be triggered for curation. |
| `lastExecutionErrorCode` | string enum | Output only. The error code of the last execution of the curation. The error code is populated only when the last execution state is failed. Values: `ERROR_CODE_UNSPECIFIED`, `INTERNAL_ERROR`, `UNAUTHORIZED`. |
| `lastExecutionErrorMessage` | string | Output only. Error message describing the failure, if any, during the last execution of the curation. |
| `lastExecutionState` | string enum | Output only. The last execution state of the curation. Values: `LAST_EXECUTION_STATE_UNSPECIFIED`, `SUCCEEDED`, `FAILED`. |
| `name` | string | Identifier. The name of the curation. Format: `projects/{project}/locations/{location}/curations/{curation}` |
| `pluginInstanceActions` | `array<GoogleCloudApihubV1PluginInstanceActionID>` | Output only. The plugin instances and associated actions that are using the curation. Note: A particular curation could be used by multiple plugin instances or multiple actions in a plugin instance. |
| `updateTime` | string (google-datetime) | Output only. The time at which the curation was last updated. |

### `GoogleCloudApihubV1CurationConfig` fields

| Field | Type | Description |
|---|---|---|
| `curationType` | string enum | Required. The curation type for this plugin instance. Values: `CURATION_TYPE_UNSPECIFIED`, `DEFAULT_CURATION_FOR_API_METADATA`, `CUSTOM_CURATION_FOR_API_METADATA`. |
| `customCuration` | GoogleCloudApihubV1CustomCuration | Optional. Custom curation information for this plugin instance. |

### `GoogleCloudApihubV1CustomCuration` fields

| Field | Type | Description |
|---|---|---|
| `curation` | string | Required. The unique name of the curation resource. This will be the name of the curation resource in the format: `projects/{project}/locations/{location}/curations/{curation}` |

### `GoogleCloudApihubV1Definition` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, GoogleCloudApihubV1AttributeValues>` | Optional. The list of user defined attributes associated with the definition resource. The key is the attribute name. It will be of the format: `projects/{project}/locations/{location}/attributes/{attribute}`. The value is the attribute values associated with the resource. |
| `createTime` | string (google-datetime) | Output only. The time at which the definition was created. |
| `name` | string | Identifier. The name of the definition. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/definitions/{definition}` |
| `schema` | GoogleCloudApihubV1Schema | Output only. The value of a schema definition. |
| `spec` | string | Output only. The name of the spec from where the definition was parsed. Format is `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}` |
| `type` | string enum | Output only. The type of the definition. Values: `TYPE_UNSPECIFIED`, `SCHEMA`. |
| `updateTime` | string (google-datetime) | Output only. The time at which the definition was last updated. |

### `GoogleCloudApihubV1Dependency` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, GoogleCloudApihubV1AttributeValues>` | Optional. The list of user defined attributes associated with the dependency resource. The key is the attribute name. It will be of the format: `projects/{project}/locations/{location}/attributes/{attribute}`. The value is the attribute values associated with the resource. |
| `consumer` | GoogleCloudApihubV1DependencyEntityReference | Required. Immutable. The entity acting as the consumer in the dependency. |
| `createTime` | string (google-datetime) | Output only. The time at which the dependency was created. |
| `description` | string | Optional. Human readable description corresponding of the dependency. |
| `discoveryMode` | string enum | Output only. Discovery mode of the dependency. Values: `DISCOVERY_MODE_UNSPECIFIED`, `MANUAL`. |
| `errorDetail` | GoogleCloudApihubV1DependencyErrorDetail | Output only. Error details of a dependency if the system has detected it internally. |
| `name` | string | Identifier. The name of the dependency in the API Hub. Format: `projects/{project}/locations/{location}/dependencies/{dependency}` |
| `state` | string enum | Output only. State of the dependency. Values: `STATE_UNSPECIFIED`, `PROPOSED`, `VALIDATED`. |
| `supplier` | GoogleCloudApihubV1DependencyEntityReference | Required. Immutable. The entity acting as the supplier in the dependency. |
| `updateTime` | string (google-datetime) | Output only. The time at which the dependency was last updated. |

### `GoogleCloudApihubV1DependencyEntityReference` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Output only. Display name of the entity. |
| `externalApiResourceName` | string | The resource name of an external API in the API Hub. Format: `projects/{project}/locations/{location}/externalApis/{external_api}` |
| `operationResourceName` | string | The resource name of an operation in the API Hub. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}` |

### `GoogleCloudApihubV1DependencyErrorDetail` fields

| Field | Type | Description |
|---|---|---|
| `error` | string enum | Optional. Error in the dependency. Values: `ERROR_UNSPECIFIED`, `SUPPLIER_NOT_FOUND`, `SUPPLIER_RECREATED`. |
| `errorTime` | string (google-datetime) | Optional. Timestamp at which the error was found. |

### `GoogleCloudApihubV1Deployment` fields

| Field | Type | Description |
|---|---|---|
| `apiOperations` | `array<string>` | Output only. The API operations linked directly to this deployment. |
| `apiVersions` | `array<string>` | Output only. The API versions linked to this deployment. Note: A particular deployment could be linked to multiple different API versions (of same or different APIs). |
| `attributes` | `map<string, GoogleCloudApihubV1AttributeValues>` | Optional. The list of user defined attributes associated with the deployment resource. The key is the attribute name. It will be of the format: `projects/{project}/locations/{location}/attributes/{attribute}`. The value is the attribute values associated with the resource. |
| `createTime` | string (google-datetime) | Output only. The time at which the deployment was created. |
| `deploymentType` | GoogleCloudApihubV1AttributeValues | Required. The type of deployment. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-deployment-type` attribute. The number of values for this attribute will be based on the cardinality of the attribute. The same can be retrieved via GetAttribute API. All values should be from the list of allowed values defined for the attribute. |
| `description` | string | Optional. The description of the deployment. |
| `displayName` | string | Required. The display name of the deployment. |
| `documentation` | GoogleCloudApihubV1Documentation | Optional. The documentation of the deployment. |
| `endpoints` | `array<string>` | Required. The endpoints at which this deployment resource is listening for API requests. This could be a list of complete URIs, hostnames or an IP addresses. |
| `environment` | GoogleCloudApihubV1AttributeValues | Optional. The environment mapping to this deployment. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-environment` attribute. The number of values for this attribute will be based on the cardinality of the attribute. The same can be retrieved via GetAttribute API. All values should be from the list of allowed values defined for the attribute. |
| `managementUrl` | GoogleCloudApihubV1AttributeValues | Optional. The uri where users can navigate to for the management of the deployment. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-management-url` The number of values for this attribute will be based on the cardinality of the attribute. The same can be retrieved via GetAttribute API. The value of the attribute should be a valid URL. |
| `name` | string | Identifier. The name of the deployment. Format: `projects/{project}/locations/{location}/deployments/{deployment}` |
| `resourceUri` | string | Required. The resource URI identifies the deployment within its gateway. For Apigee gateways, its recommended to use the format: organizations/{org}/environments/{env}/apis/{api}. For ex: if a proxy with name `orders` is deployed in `staging` environment of `cymbal` organization, the resource URI would be: `organizations/cymbal/environments/staging/apis/orders`. |
| `slo` | GoogleCloudApihubV1AttributeValues | Optional. The SLO for this deployment. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-slo` attribute. The number of values for this attribute will be based on the cardinality of the attribute. The same can be retrieved via GetAttribute API. All values should be from the list of allowed values defined for the attribute. |
| `sourceEnvironment` | string | Optional. The environment at source for the deployment. For example: prod, dev, staging, etc. |
| `sourceMetadata` | `array<GoogleCloudApihubV1SourceMetadata>` | Output only. The list of sources and metadata from the sources of the deployment. |
| `sourceProject` | string | Optional. The project to which the deployment belongs. For Google Cloud gateways, this will refer to the project identifier. For others like Edge/OPDK, this will refer to the org identifier. |
| `sourceRevision` | string | Optional. A revision identifier for the underlying gateway configuration that this deployment serves. For Apigee gateway variants, this is typically the proxy revision number populated automatically when the deployment is discovered. |
| `sourceUri` | GoogleCloudApihubV1AttributeValues | Optional. The uri where additional source specific information for this deployment can be found. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-source-uri` The number of values for this attribute will be based on the cardinality of the attribute. The same can be retrieved via GetAttribute API. The value of the attribute should be a valid URI, and in case of Cloud Storage URI, it should point to a Cloud Storage object, not a directory. |
| `specs` | `array<string>` | Output only. The specs linked directly to this deployment. Note: a deployment could serve multiple specs (e.g., across different revisions of the same underlying gateway configuration). |
| `updateTime` | string (google-datetime) | Output only. The time at which the deployment was last updated. |

### `GoogleCloudApihubV1DeploymentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `deployment` | GoogleCloudApihubV1Deployment | Required. The deployment resource to be pushed to Hub's collect layer. The ID of the deployment will be generated by Hub. |
| `originalCreateTime` | string (google-datetime) | Optional. Timestamp indicating when the deployment was created at the source. |
| `originalId` | string | Optional. The unique identifier of the deployment in the system where it was originally created. |
| `originalUpdateTime` | string (google-datetime) | Required. Timestamp indicating when the deployment was last updated at the source. |

### `GoogleCloudApihubV1DisablePluginInstanceActionRequest` fields

| Field | Type | Description |
|---|---|---|
| `actionId` | string | Required. The action id to disable. |

### `GoogleCloudApihubV1DiscoveredApiObservation` fields

| Field | Type | Description |
|---|---|---|
| `apiOperationCount` | string (int64) | Optional. The number of observed API Operations. |
| `createTime` | string (google-datetime) | Output only. Create time stamp of the observation in API Hub. |
| `hostname` | string | Optional. The hostname of requests processed for this Observation. |
| `knownOperationsCount` | string (int64) | Output only. The number of known API Operations. |
| `lastEventDetectedTime` | string (google-datetime) | Optional. Last event detected time stamp |
| `name` | string | Identifier. The name of the discovered API Observation. Format: `projects/{project}/locations/{location}/discoveredApiObservations/{discovered_api_observation}` |
| `origin` | string | Optional. For an observation pushed from a Google Cloud resource, this would be the Google Cloud project id. |
| `serverIps` | `array<string>` | Optional. The IP address (IPv4 or IPv6) of the origin server that the request was sent to. This field can include port information. Examples: `"192.168.1.1"`, `"10.0.0.1:80"`, `"FE80::0202:B3FF:FE1E:8329"`. |
| `sourceLocations` | `array<string>` | Optional. The location of the observation source. |
| `sourceMetadata` | GoogleCloudApihubV1SourceMetadata | Output only. The metadata of the source from which the observation was collected. |
| `sourceTypes` | `array<string enum>` | Optional. The type of the source from which the observation was collected. Values: `SOURCE_TYPE_UNSPECIFIED`, `GCP_XLB`, `GCP_ILB`. |
| `style` | string enum | Optional. Style of ApiObservation Values: `STYLE_UNSPECIFIED`, `REST`, `GRPC`, `GRAPHQL`. |
| `unknownOperationsCount` | string (int64) | Output only. The number of unknown API Operations. |
| `updateTime` | string (google-datetime) | Output only. Update time stamp of the observation in API Hub. |

### `GoogleCloudApihubV1DiscoveredApiOperation` fields

| Field | Type | Description |
|---|---|---|
| `classification` | string enum | Output only. The classification of the discovered API operation. Values: `CLASSIFICATION_UNSPECIFIED`, `KNOWN`, `UNKNOWN`. |
| `count` | string (int64) | Optional. The number of occurrences of this API Operation. |
| `createTime` | string (google-datetime) | Output only. Create time stamp of the discovered API operation in API Hub. |
| `firstSeenTime` | string (google-datetime) | Optional. First seen time stamp |
| `httpOperation` | GoogleCloudApihubV1HttpOperationDetails | Optional. An HTTP Operation. |
| `lastSeenTime` | string (google-datetime) | Optional. Last seen time stamp |
| `matchResults` | `array<GoogleCloudApihubV1MatchResult>` | Output only. The list of matched results for the discovered API operation. This will be populated only if the classification is known. The current usecase is for a single match. Keeping it repeated to support multiple matches in future. |
| `name` | string | Identifier. The name of the discovered API Operation. Format: `projects/{project}/locations/{location}/discoveredApiObservations/{discovered_api_observation}/discoveredApiOperations/{discovered_api_operation}` |
| `sourceMetadata` | GoogleCloudApihubV1SourceMetadata | Output only. The metadata of the source from which the api operation was collected. |
| `updateTime` | string (google-datetime) | Output only. Update time stamp of the discovered API operation in API Hub. |

### `GoogleCloudApihubV1Documentation` fields

| Field | Type | Description |
|---|---|---|
| `externalUri` | string | Optional. The uri of the externally hosted documentation. |

### `GoogleCloudApihubV1EnablePluginInstanceActionRequest` fields

| Field | Type | Description |
|---|---|---|
| `actionId` | string | Required. The action id to enable. |

### `GoogleCloudApihubV1Endpoint` fields

| Field | Type | Description |
|---|---|---|
| `applicationIntegrationEndpointDetails` | GoogleCloudApihubV1ApplicationIntegrationEndpointDetails | Required. The details of the Application Integration endpoint to be triggered for curation. |

### `GoogleCloudApihubV1EnumAttributeValues` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<GoogleCloudApihubV1AllowedValue>` | Required. The attribute values in case attribute data type is enum. |

### `GoogleCloudApihubV1EnvironmentFilter` fields

| Field | Type | Description |
|---|---|---|
| `allEnvironments` | boolean | Optional. Indicates if this filter should match all environments or only a subset of environments. If set to true, all environments are matched. |
| `environments` | `array<string>` | Optional. If provided, only environments in this list are matched. This field is ignored if `all_environments` is true. |

### `GoogleCloudApihubV1ExecutePluginInstanceActionRequest` fields

| Field | Type | Description |
|---|---|---|
| `actionExecutionDetail` | GoogleCloudApihubV1ActionExecutionDetail | Required. The execution details for the action to execute. |

### `GoogleCloudApihubV1ExecutionStatus` fields

| Field | Type | Description |
|---|---|---|
| `currentExecutionState` | string enum | Output only. The current state of the execution. Values: `CURRENT_EXECUTION_STATE_UNSPECIFIED`, `RUNNING`, `NOT_RUNNING`. |
| `lastExecution` | GoogleCloudApihubV1LastExecution | Output only. The last execution of the plugin instance. |

### `GoogleCloudApihubV1ExternalApi` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, GoogleCloudApihubV1AttributeValues>` | Optional. The list of user defined attributes associated with the Version resource. The key is the attribute name. It will be of the format: `projects/{project}/locations/{location}/attributes/{attribute}`. The value is the attribute values associated with the resource. |
| `createTime` | string (google-datetime) | Output only. Creation timestamp. |
| `description` | string | Optional. Description of the external API. Max length is 500000 characters (Unicode Code Points). |
| `displayName` | string | Required. Display name of the external API. Max length is 500 characters (Unicode Code Points). |
| `documentation` | GoogleCloudApihubV1Documentation | Optional. Documentation of the external API. |
| `endpoints` | `array<string>` | Optional. List of endpoints on which this API is accessible. |
| `name` | string | Identifier. Format: `projects/{project}/locations/{location}/externalApi/{externalApi}`. |
| `paths` | `array<string>` | Optional. List of paths served by this API. |
| `updateTime` | string (google-datetime) | Output only. Last update timestamp. |

### `GoogleCloudApihubV1FetchAdditionalSpecContentResponse` fields

| Field | Type | Description |
|---|---|---|
| `additionalSpecContent` | GoogleCloudApihubV1AdditionalSpecContent | The additional spec content. |

### `GoogleCloudApihubV1FlattenedApiVersionDeploymentView` fields

| Field | Type | Description |
|---|---|---|
| `api` | GoogleCloudApihubV1Api | Optional. The API. |
| `deployment` | GoogleCloudApihubV1Deployment | Optional. The deployment. |
| `version` | GoogleCloudApihubV1Version | Optional. The version. |

### `GoogleCloudApihubV1FlattenedApiVersionOperationDeploymentView` fields

| Field | Type | Description |
|---|---|---|
| `api` | GoogleCloudApihubV1Api | Optional. The API. |
| `apiOperation` | GoogleCloudApihubV1ApiOperation | Optional. The API operation. |
| `deployment` | GoogleCloudApihubV1Deployment | Optional. The deployment. |
| `version` | GoogleCloudApihubV1Version | Optional. The version. |

### `GoogleCloudApihubV1GatewayPluginAddonConfig` fields

| Field | Type | Description |
|---|---|---|
| `gatewayPluginConfigs` | `array<GoogleCloudApihubV1GatewayPluginConfig>` | Required. The list of gateway plugin configs for which the addon is enabled. Each gateway plugin config should have a unique plugin instance. |

### `GoogleCloudApihubV1GatewayPluginConfig` fields

| Field | Type | Description |
|---|---|---|
| `apigeeEdgeConfig` | GoogleCloudApihubV1ApigeeEdgeConfig | Configuration for Apigee Edge gateways. |
| `apigeeOpdkConfig` | GoogleCloudApihubV1ApigeeOPDKConfig | Configuration for Apigee OPDK gateways. |
| `apigeeXHybridConfig` | GoogleCloudApihubV1ApigeeXHybridConfig | Configuration for Apigee X and Apigee Hybrid gateways. |
| `pluginInstance` | string | Required. The name of the gateway plugin instance for which the config is to be specified. Format: projects/{project}/locations/{location}/plugins/{plugin}/pluginInstances/{plugin_instance} |

### `GoogleCloudApihubV1GenerateSpecRequest` fields

| Field | Type | Description |
|---|---|---|
| `observationWindow` | GoogleTypeInterval | Required. The observation window. The server quantizes to day boundaries and caps the span at 90 days. |

### `GoogleCloudApihubV1GenerateSpecResponse` fields

| Field | Type | Description |
|---|---|---|
| `generatedSpec` | GoogleCloudApihubV1SpecContents | The merged OpenAPI document for the requested window. |

### `GoogleCloudApihubV1GeneratedSpecApi` fields

| Field | Type | Description |
|---|---|---|
| `api` | string | Output only. The full resource name of the associated catalog API. Format: `projects/{project}/locations/{location}/apis/{api}` |
| `createTime` | string (google-datetime) | Output only. The time at which the resource was created. |
| `deployment` | string | Output only. The full resource name of the associated catalog Deployment. Format: `projects/{project}/locations/{location}/deployments/{deployment}` |
| `displayName` | string | Output only. Human-readable display name; server-derived. |
| `lastSpecGeneratedTime` | string (google-datetime) | Output only. The time at which the most recent spec was generated. Unset while `state == SPEC_API_REGISTERED`. |
| `name` | string | Identifier. The full resource name. The trailing segment is the pipeline-generated identifier. Format: `projects/{project}/locations/{location}/generatedSpecApis/{generated_spec_api}` |
| `source` | GoogleCloudApihubV1GeneratedSpecApiSource | Output only. Where the pipeline observed this API. |
| `spec` | string | Output only. The full resource name of the associated catalog Spec; populated only when `state == SPEC_ASSOCIATED`. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}` |
| `state` | string enum | Output only. The current lifecycle state. Values: `STATE_UNSPECIFIED`, `SPEC_API_REGISTERED`, `SPEC_GENERATED`, `SPEC_ASSOCIATED`. |
| `updateTime` | string (google-datetime) | Output only. The time at which the resource was last updated. |
| `version` | string | Output only. The full resource name of the associated catalog Version. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}` |

### `GoogleCloudApihubV1GeneratedSpecApiSource` fields

| Field | Type | Description |
|---|---|---|
| `sourceDisplayName` | string | Output only. Per-source instance label (e.g. "/" for Apigee X). |
| `type` | string enum | Output only. The source type. Values: `TYPE_UNSPECIFIED`, `APIGEE_X`. |
| `typeDisplayName` | string | Output only. Server-supplied label (e.g. "Apigee X"). |

### `GoogleCloudApihubV1GoogleServiceAccountConfig` fields

| Field | Type | Description |
|---|---|---|
| `serviceAccount` | string | Required. The service account to be used for authenticating request. The `iam.serviceAccounts.getAccessToken` permission should be granted on this service account to the impersonator service account. |

### `GoogleCloudApihubV1Header` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | The number of occurrences of this Header across transactions. |
| `dataType` | string enum | Data type of header Values: `DATA_TYPE_UNSPECIFIED`, `BOOL`, `INTEGER`, `FLOAT`, `STRING`, `UUID`. |
| `name` | string | Header name. |

### `GoogleCloudApihubV1HostProjectRegistration` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which the host project registration was created. |
| `gcpProject` | string | Required. Immutable. Google cloud project name in the format: "projects/abc" or "projects/123". As input, project name with either project id or number are accepted. As output, this field will contain project number. |
| `name` | string | Identifier. The name of the host project registration. Format: "projects/{project}/locations/{location}/hostProjectRegistrations/{host_project_registration}". |

### `GoogleCloudApihubV1HostingService` fields

| Field | Type | Description |
|---|---|---|
| `serviceUri` | string | Optional. The URI of the service implemented by the plugin developer, used to invoke the plugin's functionality. This information is only required for user defined plugins. |

### `GoogleCloudApihubV1HttpOperation` fields

| Field | Type | Description |
|---|---|---|
| `method` | string enum | Optional. Operation method Note: Even though this field is optional, it is required for CreateApiOperation API and we will fail the request if not provided. Values: `METHOD_UNSPECIFIED`, `GET`, `PUT`, `POST`, `DELETE`, `OPTIONS`, `HEAD`, `PATCH`, `TRACE`. |
| `path` | GoogleCloudApihubV1Path | Optional. The path details for the Operation. Note: Even though this field is optional, it is required for CreateApiOperation API and we will fail the request if not provided. |

### `GoogleCloudApihubV1HttpOperationConfig` fields

| Field | Type | Description |
|---|---|---|
| `method` | string enum | Required. HTTP method of the operation within the referenced spec. (GET / PUT / POST / DELETE / OPTIONS / HEAD / PATCH / TRACE). Values: `METHOD_UNSPECIFIED`, `GET`, `PUT`, `POST`, `DELETE`, `OPTIONS`, `HEAD`, `PATCH`, `TRACE`. |
| `path` | string | Required. HTTP path of the operation within the referenced spec. Match is exact (no template substitution): the path here must appear verbatim on an APIOperationRevision belonging to the spec. |
| `spec` | string | Required. Spec resource name: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}` |

### `GoogleCloudApihubV1HttpOperationDetails` fields

| Field | Type | Description |
|---|---|---|
| `httpOperation` | GoogleCloudApihubV1HttpOperation | Required. An HTTP Operation. |
| `pathParams` | `array<GoogleCloudApihubV1PathParam>` | Optional. Path params of HttpOperation |
| `queryParams` | `map<string, GoogleCloudApihubV1QueryParam>` | Optional. Query params of HttpOperation |
| `request` | GoogleCloudApihubV1HttpRequest | Optional. Request metadata. |
| `response` | GoogleCloudApihubV1HttpResponse | Optional. Response metadata. |

### `GoogleCloudApihubV1HttpRequest` fields

| Field | Type | Description |
|---|---|---|
| `headers` | `map<string, GoogleCloudApihubV1Header>` | Optional. Unordered map from header name to header metadata |

### `GoogleCloudApihubV1HttpResponse` fields

| Field | Type | Description |
|---|---|---|
| `headers` | `map<string, GoogleCloudApihubV1Header>` | Optional. Unordered map from header name to header metadata |
| `responseCodes` | `map<string, string (int64)>` | Optional. Map of status code to observed count |

### `GoogleCloudApihubV1Issue` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | Required. Rule code unique to each rule defined in linter. |
| `message` | string | Required. Human-readable message describing the issue found by the linter. |
| `path` | `array<string>` | Required. An array of strings indicating the location in the analyzed document where the rule was triggered. |
| `range` | GoogleCloudApihubV1Range | Required. Object describing where in the file the issue was found. |
| `severity` | string enum | Required. Severity level of the rule violation. Values: `SEVERITY_UNSPECIFIED`, `SEVERITY_ERROR`, `SEVERITY_WARNING`, `SEVERITY_INFO`, `SEVERITY_HINT`. |

### `GoogleCloudApihubV1LastExecution` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Output only. The last execution end time of the plugin instance. |
| `errorMessage` | string | Output only. Error message describing the failure, if any, during the last execution. |
| `result` | string enum | Output only. The result of the last execution of the plugin instance. Values: `RESULT_UNSPECIFIED`, `SUCCEEDED`, `FAILED`. |
| `resultMetadata` | string | Output only. The result metadata of the last execution of the plugin instance. This will be a string representation of a JSON object and will be available on successful execution. |
| `startTime` | string (google-datetime) | Output only. The last execution start time of the plugin instance. |

### `GoogleCloudApihubV1LintResponse` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Required. Timestamp when the linting response was generated. |
| `issues` | `array<GoogleCloudApihubV1Issue>` | Optional. Array of issues found in the analyzed document. |
| `linter` | string enum | Required. Name of the linter used. Values: `LINTER_UNSPECIFIED`, `SPECTRAL`, `OTHER`. |
| `source` | string | Required. Name of the linting application. |
| `state` | string enum | Required. Lint state represents success or failure for linting. Values: `LINT_STATE_UNSPECIFIED`, `LINT_STATE_SUCCESS`, `LINT_STATE_ERROR`. |
| `summary` | `array<GoogleCloudApihubV1SummaryEntry>` | Optional. Summary of all issue types and counts for each severity level. |

### `GoogleCloudApihubV1ListAddonsResponse` fields

| Field | Type | Description |
|---|---|---|
| `addons` | `array<GoogleCloudApihubV1Addon>` | The list of addons. |
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |

### `GoogleCloudApihubV1ListApiOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `apiOperations` | `array<GoogleCloudApihubV1ApiOperation>` | The operations corresponding to an API version. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudApihubV1ListApisResponse` fields

| Field | Type | Description |
|---|---|---|
| `apis` | `array<GoogleCloudApihubV1Api>` | The API resources present in the API hub. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudApihubV1ListAttributesResponse` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `array<GoogleCloudApihubV1Attribute>` | The list of all attributes. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudApihubV1ListCurationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `curations` | `array<GoogleCloudApihubV1Curation>` | The curation resources present in the API hub. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudApihubV1ListDependenciesResponse` fields

| Field | Type | Description |
|---|---|---|
| `dependencies` | `array<GoogleCloudApihubV1Dependency>` | The dependency resources present in the API hub. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudApihubV1ListDeploymentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `deployments` | `array<GoogleCloudApihubV1Deployment>` | The deployment resources present in the API hub. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudApihubV1ListDiscoveredApiObservationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `discoveredApiObservations` | `array<GoogleCloudApihubV1DiscoveredApiObservation>` | The DiscoveredApiObservation from the specified project and location. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudApihubV1ListDiscoveredApiOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `discoveredApiOperations` | `array<GoogleCloudApihubV1DiscoveredApiOperation>` | The DiscoveredApiOperations from the specified project, location and DiscoveredApiObservation. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudApihubV1ListExternalApisResponse` fields

| Field | Type | Description |
|---|---|---|
| `externalApis` | `array<GoogleCloudApihubV1ExternalApi>` | The External API resources present in the API hub. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudApihubV1ListGeneratedSpecApisResponse` fields

| Field | Type | Description |
|---|---|---|
| `generatedSpecApis` | `array<GoogleCloudApihubV1GeneratedSpecApi>` | The tracked APIs for the requested parent, ordered by `update_time desc`. |
| `nextPageToken` | string | A token to retrieve the next page of results; empty when there are no more results. |

### `GoogleCloudApihubV1ListHostProjectRegistrationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `hostProjectRegistrations` | `array<GoogleCloudApihubV1HostProjectRegistration>` | The list of host project registrations. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudApihubV1ListPluginInstancesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `pluginInstances` | `array<GoogleCloudApihubV1PluginInstance>` | The plugin instances from the specified parent resource. |

### `GoogleCloudApihubV1ListPluginsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `plugins` | `array<GoogleCloudApihubV1Plugin>` | The plugins from the specified parent resource. |

### `GoogleCloudApihubV1ListRuntimeProjectAttachmentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `runtimeProjectAttachments` | `array<GoogleCloudApihubV1RuntimeProjectAttachment>` | List of runtime project attachments. |

### `GoogleCloudApihubV1ListSpecsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `specs` | `array<GoogleCloudApihubV1Spec>` | The specs corresponding to an API Version. |

### `GoogleCloudApihubV1ListVersionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `versions` | `array<GoogleCloudApihubV1Version>` | The versions corresponding to an API. |

### `GoogleCloudApihubV1LookupApiHubInstanceResponse` fields

| Field | Type | Description |
|---|---|---|
| `apiHubInstance` | GoogleCloudApihubV1ApiHubInstance | API Hub instance for a project if it exists, empty otherwise. |

### `GoogleCloudApihubV1LookupRuntimeProjectAttachmentResponse` fields

| Field | Type | Description |
|---|---|---|
| `runtimeProjectAttachment` | GoogleCloudApihubV1RuntimeProjectAttachment | Runtime project attachment for a project if exists, empty otherwise. |

### `GoogleCloudApihubV1ManageAddonConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `config` | GoogleCloudApihubV1AddonConfig | Required. The config of the addon to be managed. This config will replace the config present in the addon. The type of the config should match the config type already present in the addon. |

### `GoogleCloudApihubV1ManagePluginInstanceSourceDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `action` | string enum | Required. Action to be performed. Values: `ACTION_UNSPECIFIED`, `UPLOAD`, `DELETE`. |
| `data` | string (byte) | Required. Data to be managed. |
| `dataType` | string enum | Required. Type of data to be managed. Values: `DATA_TYPE_UNSPECIFIED`, `PROXY_DEPLOYMENT_MANIFEST`, `ENVIRONMENT_MANIFEST`, `PROXY_BUNDLE`, `SHARED_FLOW_BUNDLE`. |
| `relativePath` | string | Required. Relative path of data being managed for a given plugin instance. |

### `GoogleCloudApihubV1MatchResult` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Output only. The name of the matched API Operation. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}` |

### `GoogleCloudApihubV1McpServerConfig` fields

| Field | Type | Description |
|---|---|---|
| `apigeeXTargetDetails` | GoogleCloudApihubV1ApigeeXTargetDetails | Optional. The target Apigee X configuration. |
| `tools` | `array<GoogleCloudApihubV1McpToolConfig>` | Required. The tools to expose on the MCP server. |

### `GoogleCloudApihubV1McpTool` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | GoogleCloudApihubV1ToolAnnotations | Optional. Optional annotations for the tool. |
| `description` | string | Optional. Description of what the tool does. |
| `inputSchema` | GoogleCloudApihubV1OperationSchema | Optional. Input schema for the operation. This can be parsed only from MCP schema type. |
| `name` | string | Required. The name of the tool, unique within its parent scope (version). |
| `outputSchema` | GoogleCloudApihubV1OperationSchema | Optional. Output schema for the operation. This can be parsed only from MCP schema type. |
| `title` | string | Optional. Optional title for the tool. |

### `GoogleCloudApihubV1McpToolConfig` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Required. Description of what the tool does and how it is used. Description serves as key reference for the agent to know about the tool capabilities. |
| `operation` | GoogleCloudApihubV1OperationConfig | Required. The API Hub operation this tool exposes. Each tool wraps exactly one operation; callers that want to expose multiple operations should declare multiple tools. |
| `toolId` | string | Required. Caller-supplied identifier for the tool; each tool must have a unique identifier. This will be by used by agents to invoke the tool. Tool ID must be unique across all tools in the given MCP server configuration. |

### `GoogleCloudApihubV1MetaData` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description for the server. For apigee target, this will be used as revision description. |
| `displayName` | string | Optional. Display name for the server. For apigee target, this will be used as revision display name. |

### `GoogleCloudApihubV1MultiIntValues` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<integer (int32)>` | Optional. The config variable value of data type multi int. |

### `GoogleCloudApihubV1MultiSelectValues` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<GoogleCloudApihubV1ConfigValueOption>` | Optional. The config variable value of data type multi select. |

### `GoogleCloudApihubV1MultiStringValues` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | Optional. The config variable value of data type multi string. |

### `GoogleCloudApihubV1Oauth2ClientCredentialsConfig` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | Required. The client identifier. |
| `clientSecret` | GoogleCloudApihubV1Secret | Required. Secret version reference containing the client secret. The `secretmanager.versions.access` permission should be granted to the service account accessing the secret. |

### `GoogleCloudApihubV1OpenApiSpecDetails` fields

| Field | Type | Description |
|---|---|---|
| `format` | string enum | Output only. The format of the spec. Values: `FORMAT_UNSPECIFIED`, `OPEN_API_SPEC_2_0`, `OPEN_API_SPEC_3_0`, `OPEN_API_SPEC_3_1`. |
| `owner` | GoogleCloudApihubV1Owner | Output only. Owner details for the spec. This maps to `info.contact` in OpenAPI spec. |
| `version` | string | Output only. The version in the spec. This maps to `info.version` in OpenAPI spec. |

### `GoogleCloudApihubV1OperationConfig` fields

| Field | Type | Description |
|---|---|---|
| `httpOperation` | GoogleCloudApihubV1HttpOperationConfig | The HTTP operation config. |
| `operation` | string | Full API Hub operation resource name: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}` |

### `GoogleCloudApihubV1OperationDetails` fields

| Field | Type | Description |
|---|---|---|
| `deprecated` | boolean | Optional. For OpenAPI spec, this will be set if `operation.deprecated`is marked as `true` in the spec. |
| `description` | string | Optional. Description of the operation behavior. For OpenAPI spec, this will map to `operation.description` in the spec, in case description is empty, `operation.summary` will be used. |
| `documentation` | GoogleCloudApihubV1Documentation | Optional. Additional external documentation for this operation. For OpenAPI spec, this will map to `operation.documentation` in the spec. |
| `httpOperation` | GoogleCloudApihubV1HttpOperation | The HTTP Operation. |
| `mcpTool` | GoogleCloudApihubV1McpTool | The MCP Tool Operation. |

### `GoogleCloudApihubV1OperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have been cancelled successfully have Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `GoogleCloudApihubV1OperationSchema` fields

| Field | Type | Description |
|---|---|---|
| `jsonSchema` | `map<string, any>` | The JSON schema. Only valid JSON is accepted but semantic validation of schema is not supported right now. |

### `GoogleCloudApihubV1Owner` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. The name of the owner. |
| `email` | string | Required. The email of the owner. |

### `GoogleCloudApihubV1Path` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. A short description for the path applicable to all operations. |
| `path` | string | Optional. Complete path relative to server endpoint. Note: Even though this field is optional, it is required for CreateApiOperation API and we will fail the request if not provided. |

### `GoogleCloudApihubV1PathParam` fields

| Field | Type | Description |
|---|---|---|
| `dataType` | string enum | Optional. Data type of path param Values: `DATA_TYPE_UNSPECIFIED`, `BOOL`, `INTEGER`, `FLOAT`, `STRING`, `UUID`. |
| `position` | integer (int32) | Optional. Segment location in the path, 1-indexed |

### `GoogleCloudApihubV1Plugin` fields

| Field | Type | Description |
|---|---|---|
| `actionsConfig` | `array<GoogleCloudApihubV1PluginActionConfig>` | Optional. The configuration of actions supported by the plugin. \*\*REQUIRED\*\*: This field must be provided when creating or updating a Plugin. The server will reject requests if this field is missing. |
| `configTemplate` | GoogleCloudApihubV1ConfigTemplate | Optional. The configuration template for the plugin. |
| `createTime` | string (google-datetime) | Output only. Timestamp indicating when the plugin was created. |
| `description` | string | Optional. The plugin description. Max length is 500000 characters (Unicode code points). |
| `displayName` | string | Required. The display name of the plugin. Max length is 500 characters (Unicode code points). |
| `documentation` | GoogleCloudApihubV1Documentation | Optional. The documentation of the plugin, that explains how to set up and use the plugin. |
| `gatewayType` | string enum | Optional. The type of the gateway. Values: `GATEWAY_TYPE_UNSPECIFIED`, `APIGEE_X_AND_HYBRID`, `APIGEE_EDGE_PUBLIC_CLOUD`, `APIGEE_EDGE_PRIVATE_CLOUD`, `CLOUD_API_GATEWAY`, `CLOUD_ENDPOINTS`, `API_DISCOVERY`, `OTHERS`, `AWS_API_GATEWAY`, `AZURE_API_MANAGEMENT`. |
| `hostingService` | GoogleCloudApihubV1HostingService | Optional. This field is optional. It is used to notify the plugin hosting service for any lifecycle changes of the plugin instance and trigger execution of plugin instance actions in case of API hub managed actions. This field should be provided if the plugin instance lifecycle of the developed plugin needs to be managed from API hub. Also, in this case the plugin hosting service interface needs to be implemented. This field should not be provided if the plugin wants to manage plugin instance lifecycle events outside of hub interface and use plugin framework for only registering of plugin and plugin instances to capture the source of data into hub. Note, in this case the plugin hosting service interface is not required to be implemented. Also, the plugin instance lifecycle actions will be disabled from API hub's UI. |
| `name` | string | Identifier. The name of the plugin. Format: `projects/{project}/locations/{location}/plugins/{plugin}` |
| `ownershipType` | string enum | Output only. The type of the plugin, indicating whether it is 'SYSTEM_OWNED' or 'USER_OWNED'. Values: `OWNERSHIP_TYPE_UNSPECIFIED`, `SYSTEM_OWNED`, `USER_OWNED`. |
| `pluginCategory` | string enum | Optional. The category of the plugin, identifying its primary category or purpose. This field is required for all plugins. Values: `PLUGIN_CATEGORY_UNSPECIFIED`, `API_GATEWAY`, `API_PRODUCER`. |
| `state` | string enum | Output only. Represents the state of the plugin. Note this field will not be set for plugins developed via plugin framework as the state will be managed at plugin instance level. Values: `STATE_UNSPECIFIED`, `ENABLED`, `DISABLED`. |
| `type` | GoogleCloudApihubV1AttributeValues | Optional. The type of the API. This maps to the following system defined attribute: `projects/{project}/locations/{location}/attributes/system-plugin-type` attribute. The number of allowed values for this attribute will be based on the cardinality of the attribute. The same can be retrieved via GetAttribute API. All values should be from the list of allowed values defined for the attribute. Note this field is not required for plugins developed via plugin framework. |
| `updateTime` | string (google-datetime) | Output only. Timestamp indicating when the plugin was last updated. |

### `GoogleCloudApihubV1PluginActionConfig` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Required. The description of the operation performed by the action. |
| `displayName` | string | Required. The display name of the action. |
| `id` | string | Required. The id of the action. |
| `triggerMode` | string enum | Required. The trigger mode supported by the action. Values: `TRIGGER_MODE_UNSPECIFIED`, `API_HUB_ON_DEMAND_TRIGGER`, `API_HUB_SCHEDULE_TRIGGER`, `NON_API_HUB_MANAGED`. |

### `GoogleCloudApihubV1PluginInstance` fields

| Field | Type | Description |
|---|---|---|
| `actions` | `array<GoogleCloudApihubV1PluginInstanceAction>` | Required. The action status for the plugin instance. |
| `additionalConfig` | `map<string, GoogleCloudApihubV1ConfigVariable>` | Optional. The additional information for this plugin instance corresponding to the additional config template of the plugin. This information will be sent to plugin hosting service on each call to plugin hosted service. The key will be the config_variable_template.display_name to uniquely identify the config variable. |
| `authConfig` | GoogleCloudApihubV1AuthConfig | Optional. The authentication information for this plugin instance. |
| `createTime` | string (google-datetime) | Output only. Timestamp indicating when the plugin instance was created. |
| `displayName` | string | Required. The display name for this plugin instance. Max length is 500 characters. |
| `errorMessage` | string | Output only. Error message describing the failure, if any, during Create, Delete or ApplyConfig operation corresponding to the plugin instance.This field will only be populated if the plugin instance is in the ERROR or FAILED state. |
| `name` | string | Identifier. The unique name of the plugin instance resource. Format: `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}` |
| `sourceEnvironmentsConfig` | `map<string, GoogleCloudApihubV1SourceEnvironment>` | Optional. The source environment's config present in the gateway instance linked to the plugin instance. The key is the `source_environment` name from the SourceEnvironment message. |
| `sourceProjectId` | string | Optional. The source project id of the plugin instance. This will be the id of runtime project in case of Google Cloud based plugins and org id in case of non-Google Cloud based plugins. This field will be a required field for Google provided on-ramp plugins. |
| `state` | string enum | Output only. The current state of the plugin instance (e.g., enabled, disabled, provisioning). Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `APPLYING_CONFIG`, `ERROR`, `FAILED`, `DELETING`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp indicating when the plugin instance was last updated. |

### `GoogleCloudApihubV1PluginInstanceAction` fields

| Field | Type | Description |
|---|---|---|
| `actionId` | string | Required. This should map to one of the action id specified in actions_config in the plugin. |
| `curationConfig` | GoogleCloudApihubV1CurationConfig | Optional. This configuration should be provided if the plugin action is publishing data to API hub curate layer. |
| `hubInstanceAction` | GoogleCloudApihubV1ExecutionStatus | Optional. The execution information for the plugin instance action done corresponding to an API hub instance. |
| `resourceConfig` | GoogleCloudApihubV1ResourceConfig | Output only. The configuration of resources created for a given plugin instance action. Note these will be returned only in case of non-Google Cloud plugins like OPDK. |
| `scheduleCronExpression` | string | Optional. The schedule for this plugin instance action. This can only be set if the plugin supports API_HUB_SCHEDULE_TRIGGER mode for this action. |
| `scheduleTimeZone` | string | Optional. The time zone for the schedule cron expression. If not provided, UTC will be used. |
| `serviceAccount` | string | Optional. The service account used to publish data. Note, the service account will only be accepted for non-Google Cloud plugins like OPDK. |
| `state` | string enum | Output only. The current state of the plugin action in the plugin instance. Values: `STATE_UNSPECIFIED`, `ENABLED`, `DISABLED`, `ENABLING`, `DISABLING`, `ERROR`. |

### `GoogleCloudApihubV1PluginInstanceActionID` fields

| Field | Type | Description |
|---|---|---|
| `actionId` | string | Output only. The action ID that is using the curation. This should map to one of the action IDs specified in action configs in the plugin. |
| `pluginInstance` | string | Output only. Plugin instance that is using the curation. Format is `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}` |

### `GoogleCloudApihubV1PluginInstanceActionSource` fields

| Field | Type | Description |
|---|---|---|
| `actionId` | string | Output only. The id of the plugin instance action. |
| `pluginInstance` | string | Output only. The resource name of the source plugin instance. Format is `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}` |

### `GoogleCloudApihubV1Point` fields

| Field | Type | Description |
|---|---|---|
| `character` | integer (int32) | Required. Character position within the line (zero-indexed). |
| `line` | integer (int32) | Required. Line number (zero-indexed). |

### `GoogleCloudApihubV1QueryParam` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | Optional. The number of occurrences of this query parameter across transactions. |
| `dataType` | string enum | Optional. Data type of path param Values: `DATA_TYPE_UNSPECIFIED`, `BOOL`, `INTEGER`, `FLOAT`, `STRING`, `UUID`. |
| `name` | string | Required. Name of query param |

### `GoogleCloudApihubV1Range` fields

| Field | Type | Description |
|---|---|---|
| `end` | GoogleCloudApihubV1Point | Required. End of the issue. |
| `start` | GoogleCloudApihubV1Point | Required. Start of the issue. |

### `GoogleCloudApihubV1ResourceConfig` fields

| Field | Type | Description |
|---|---|---|
| `actionType` | string enum | Output only. The type of the action. Values: `ACTION_TYPE_UNSPECIFIED`, `SYNC_METADATA`, `SYNC_RUNTIME_DATA`. |
| `pubsubTopic` | string | Output only. The pubsub topic to publish the data to. Format is projects/{project}/topics/{topic} |

### `GoogleCloudApihubV1RetrieveApiViewsResponse` fields

| Field | Type | Description |
|---|---|---|
| `apiViews` | `array<GoogleCloudApihubV1ApiView>` | Output only. The list of API views. |
| `nextPageToken` | string | Next page token. |

### `GoogleCloudApihubV1RuntimeProjectAttachment` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Create time. |
| `name` | string | Identifier. The resource name of a runtime project attachment. Format: "projects/{project}/locations/{location}/runtimeProjectAttachments/{runtime_project_attachment}". |
| `runtimeProject` | string | Required. Immutable. Google cloud project name in the format: "projects/abc" or "projects/123". As input, project name with either project id or number are accepted. As output, this field will contain project number. |

### `GoogleCloudApihubV1Schema` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Output only. The display name of the schema. This will map to the name of the schema in the spec. |
| `rawValue` | string (byte) | Output only. The raw value of the schema definition corresponding to the schema name in the spec. |

### `GoogleCloudApihubV1SearchResourcesRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Optional. An expression that filters the list of search results. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string, a number, or a boolean. The comparison operator must be `=`. Filters are not case sensitive. The following field names are eligible for filtering: \* `resource_type` - The type of resource in the search results. Must be one of the following: `Api`, `ApiOperation`, `Deployment`, `Definition`, `Spec` or `Version`. This field can only be specified once in the filter. Here are is an example: \* `resource_type = Api` - The resource_type is \_Api\_. |
| `pageSize` | integer (int32) | Optional. The maximum number of search results to return. The service may return fewer than this value. If unspecified at most 10 search results will be returned. If value is negative then `INVALID_ARGUMENT` error is returned. The maximum value is 25; values above 25 will be coerced to 25. While paginating, you can specify a new page size parameter for each page of search results to be listed. |
| `pageToken` | string | Optional. A page token, received from a previous SearchResources call. Specify this parameter to retrieve the next page of transactions. When paginating, you must specify the `page_token` parameter and all the other parameters except page_size should be specified with the same value which was used in the previous call. If the other fields are set with a different value than the previous call then `INVALID_ARGUMENT` error is returned. In REST JSON, `page_token` in the description is this `pageToken` field and `page_size` is `pageSize`; set it to the `nextPageToken` of the previous response. |
| `query` | string | Required. The free text search query. This query can contain keywords which could be related to any detail of the API-Hub resources such display names, descriptions, attributes etc. |

### `GoogleCloudApihubV1SearchResourcesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Pass this token in the SearchResourcesRequest to continue to list results. If all results have been returned, this field is an empty string or not present in the response. |
| `searchResults` | `array<GoogleCloudApihubV1SearchResult>` | List of search results according to the filter and search query specified. The order of search results represents the ranking. |

### `GoogleCloudApihubV1SearchResult` fields

| Field | Type | Description |
|---|---|---|
| `resource` | GoogleCloudApihubV1ApiHubResource | This represents the ApiHubResource. Note: Only selected fields of the resources are populated in response. |

### `GoogleCloudApihubV1Secret` fields

| Field | Type | Description |
|---|---|---|
| `secretVersion` | string | Required. The resource name of the secret version in the format, format as: `projects/*/secrets/*/versions/*`. |

### `GoogleCloudApihubV1SourceEnvironment` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Optional. The time at which the environment was created at the source. |
| `sourceEnvironment` | string | Required. The name of the environment at the source. This should map to Deployment. |
| `sourceEnvironmentUri` | string | The location where additional information about source environments can be found. The location should be relative path of the environment manifest with respect to a plugin instance. |
| `updateTime` | string (google-datetime) | Optional. The time at which the environment was last updated at the source. |

### `GoogleCloudApihubV1SourceMetadata` fields

| Field | Type | Description |
|---|---|---|
| `originalResourceCreateTime` | string (google-datetime) | Output only. The time at which the resource was created at the source. |
| `originalResourceId` | string | Output only. The unique identifier of the resource at the source. |
| `originalResourceUpdateTime` | string (google-datetime) | Output only. The time at which the resource was last updated at the source. |
| `pluginInstanceActionSource` | GoogleCloudApihubV1PluginInstanceActionSource | Output only. The source of the resource is a plugin instance action. |
| `sourceType` | string enum | Output only. The type of the source. Values: `SOURCE_TYPE_UNSPECIFIED`, `PLUGIN`. |

### `GoogleCloudApihubV1Spec` fields

| Field | Type | Description |
|---|---|---|
| `additionalSpecContents` | `array<GoogleCloudApihubV1AdditionalSpecContent>` | Output only. The additional spec contents for the spec. |
| `attributes` | `map<string, GoogleCloudApihubV1AttributeValues>` | Optional. The list of user defined attributes associated with the spec. The key is the attribute name. It will be of the format: `projects/{project}/locations/{location}/attributes/{attribute}`. The value is the attribute values associated with the resource. |
| `contents` | GoogleCloudApihubV1SpecContents | Optional. Input only. The contents of the uploaded spec. |
| `createTime` | string (google-datetime) | Output only. The time at which the spec was created. |
| `deployments` | `array<string>` | Optional. The deployments linked directly to this spec. Format is `projects/{project}/locations/{location}/deployments/{deployment}` |
| `details` | GoogleCloudApihubV1SpecDetails | Output only. Details parsed from the spec. |
| `displayName` | string | Required. The display name of the spec. This can contain the file name of the spec. |
| `documentation` | GoogleCloudApihubV1Documentation | Optional. The documentation of the spec. For OpenAPI spec, this will be populated from `externalDocs` in OpenAPI spec. |
| `lintResponse` | GoogleCloudApihubV1LintResponse | Optional. The lint response for the spec. |
| `name` | string | Identifier. The name of the spec. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}` |
| `parsingMode` | string enum | Optional. Input only. Enum specifying the parsing mode for OpenAPI Specification (OAS) parsing. Values: `PARSING_MODE_UNSPECIFIED`, `RELAXED`, `STRICT`. `PARSING_MODE_UNSPECIFIED` defaults to `RELAXED`. |
| `sourceMetadata` | `array<GoogleCloudApihubV1SourceMetadata>` | Output only. The list of sources and metadata from the sources of the spec. |
| `sourceUri` | string | Optional. The URI of the spec source in case file is uploaded from an external version control system. |
| `specType` | GoogleCloudApihubV1AttributeValues | Required. The type of spec. The value should be one of the allowed values defined for `projects/{project}/locations/{location}/attributes/system-spec-type` attribute. The number of values for this attribute will be based on the cardinality of the attribute. The same can be retrieved via GetAttribute API. Note, this field is mandatory if content is provided. |
| `updateTime` | string (google-datetime) | Output only. The time at which the spec was last updated. |

### `GoogleCloudApihubV1SpecContents` fields

| Field | Type | Description |
|---|---|---|
| `contents` | string (byte) | Required. The contents of the spec. The contents should be base64 encoded while calling the OnePlatform APIs like CreateSpec, UpdateSpec and CollectApiData. |
| `mimeType` | string | Required. The mime type of the content for example application/json, application/yaml, application/wsdl etc. |

### `GoogleCloudApihubV1SpecDetails` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. The description of the spec. |
| `openApiSpecDetails` | GoogleCloudApihubV1OpenApiSpecDetails | Output only. Additional details apart from `OperationDetails` parsed from an OpenAPI spec. The OperationDetails parsed from the spec can be obtained by using ListAPIOperations method. |

### `GoogleCloudApihubV1SpecMetadata` fields

| Field | Type | Description |
|---|---|---|
| `deploymentResourceUris` | `array<string>` | Optional. The gateway-side URIs of deployments that serve this spec. If provided, the API Hub service creates links between this spec and the deployments identified by these URIs. URIs that don't match any known deployment are ignored; a subsequent ingestion cycle that includes the missing deployment will re-establish the link. The maximum number of URIs allowed is 100. |
| `originalCreateTime` | string (google-datetime) | Optional. Timestamp indicating when the spec was created at the source. |
| `originalId` | string | Optional. The unique identifier of the spec in the system where it was originally created. |
| `originalUpdateTime` | string (google-datetime) | Required. Timestamp indicating when the spec was last updated at the source. |
| `spec` | GoogleCloudApihubV1Spec | Required. The spec resource to be pushed to Hub's collect layer. The ID of the spec will be generated by Hub. |

### `GoogleCloudApihubV1StringAttributeValues` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | Required. The attribute values in case attribute data type is string or JSON. |

### `GoogleCloudApihubV1StyleGuide` fields

| Field | Type | Description |
|---|---|---|
| `contents` | GoogleCloudApihubV1StyleGuideContents | Required. Input only. The contents of the uploaded style guide. |
| `linter` | string enum | Required. Target linter for the style guide. Values: `LINTER_UNSPECIFIED`, `SPECTRAL`, `OTHER`. |
| `name` | string | Identifier. The name of the style guide. Format: `projects/{project}/locations/{location}/plugins/{plugin}/styleGuide` |

### `GoogleCloudApihubV1StyleGuideContents` fields

| Field | Type | Description |
|---|---|---|
| `contents` | string (byte) | Required. The contents of the style guide. |
| `mimeType` | string | Required. The mime type of the content. |

### `GoogleCloudApihubV1SummaryEntry` fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | Required. Count of issues with the given severity. |
| `severity` | string enum | Required. Severity of the issue. Values: `SEVERITY_UNSPECIFIED`, `SEVERITY_ERROR`, `SEVERITY_WARNING`, `SEVERITY_INFO`, `SEVERITY_HINT`. |

## Notes

- Generated from the Discovery document(s) v1 of `apihub` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/apihub.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/apihub.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Corrected from the official docs (the Discovery text above is verbatim): `GatewayPluginConfig.pluginInstance` gives the format `projects/{project}/locations/{location}/plugins/{plugin}/pluginInstances/{plugin_instance}` (`pluginInstances`), but plugin instances are named `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}`: the Discovery path pattern of the plugin instance methods (`apihub.projects.locations.plugins.instances.get` and the others) is `^projects/[^/]+/locations/[^/]+/plugins/[^/]+/instances/[^/]+$`, the resource pattern of `PluginInstance` in google/cloud/apihub/v1/plugin_service.proto at googleapis commit `97f6460` is `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}`, and the proto comment of `GatewayPluginConfig.plugin_instance` in google/cloud/apihub/v1/addon_service.proto at googleapis commit `0b7370eb7343b2d55212f420624b832955c09594` (retrieved 2026-11-30) gives the same `.../plugins/{plugin}/instances/{instance}` format.
- Corrected from the official docs (the Discovery text above is verbatim): `ExternalApi.name` and the `name` parameter of `apihub.projects.locations.externalApis.patch` give the format `projects/{project}/locations/{location}/externalApi/{externalApi}` (singular `externalApi`; the proto comment of `ExternalApi.name` in google/cloud/apihub/v1/common_fields.proto at googleapis commit `97f6460` has the same text); the Discovery path pattern is `^projects/[^/]+/locations/[^/]+/externalApis/[^/]+$` and the proto resource pattern is `projects/{project}/locations/{location}/externalApis/{external_api}` (plural `externalApis`).
- Caution (the Discovery text above is verbatim): the `id` description of `GoogleCloudApihubV1AllowedValue` reads "This value should be 3-500 characters, and valid characters are `/a-z[0-9]-_/`."; the other ID descriptions of this Discovery document lost the bracket expression `[a-z][A-Z]` in the same way (the REST page of `apihub` restores them from the proto for the `create` methods), but the proto comment of `AllowedValue.id` at googleapis commit `97f6460` reads "This value should be 4-63 characters, and valid characters are `/[a-z][0-9]-/`." (`google/cloud/apihub/v1/common_fields.proto`, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/apihub/v1/common_fields.proto), so the original of the Discovery text is not known; do not use the expression as written to validate IDs.
- Corrected from the Discovery document: the description of `GoogleCloudApihubV1LookupApiHubInstanceResponse` ends with a backtick (U+0060) after "The LookupApiHubInstance method's response." that opens no code span; this page drops it (the proto comment of `LookupApiHubInstanceResponse` in google/cloud/apihub/v1/provisioning_service.proto at googleapis commit `97f6460`, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/apihub/v1/provisioning_service.proto, retrieved 2026-11-30, ends with the same backtick).
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `GoogleCloudApihubV1GeneratedSpecApiSource.sourceDisplayName`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Source: https://apihub.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
