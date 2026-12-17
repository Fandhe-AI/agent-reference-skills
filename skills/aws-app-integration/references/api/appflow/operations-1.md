---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appflow/service/2020-08-23/appflow-2020-08-23.json
---

# Amazon Appflow operations (appflow)

## Signature / Usage

Operations of `appflow` (sdkId `Appflow`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CancelFlowExecutions`, built from the `smithy.api#http` trait; no values or body.

```http
POST /cancel-flow-executions HTTP/1.1
```

## Options / Props

### `CancelFlowExecutions`

- Cancels active runs for a flow.<br>You can cancel all of the active runs for a flow, or you can cancel specific runs by providing their IDs.<br>You can cancel a flow run only when the run is in progress. You can't cancel a run that has already completed or failed. You also can't cancel a run that's scheduled to occur but hasn't started yet. To prevent a scheduled run, you can deactivate the flow with the `StopFlow` action.<br>You cannot resume a run after you cancel it.<br>When you send your request, the status for each run becomes `CancelStarted`. When the cancellation completes, the status becomes `Canceled`.<br>Note:<br>When you cancel a run, you still incur charges for any data that the run already processed before the cancellation. If the run had already written some data to the flow destination, then that data remains in the destination. If you configured the flow to use a batch API (such as the Salesforce Bulk API 2.0), then the run will finish reading or writing its entire batch of data after the cancellation. For these operations, the data processing charges for Amazon AppFlow apply. For the pricing information, see [Amazon AppFlow pricing](http://aws.amazon.com/appflow/pricing/).
- HTTP: `POST /cancel-flow-executions` (success 200)
- CLI: `aws appflow cancel-flow-executions`
- boto3: `cancel_flow_executions` (client `appflow`)
- IAM actions: `appflow:CancelFlowExecutions`

Request (`CancelFlowExecutionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowName` | string | body | yes | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The name of a flow with active runs that you want to cancel. |
| `executionIds` | list<string> | body | no | length 0..100 | The ID of each active run to cancel. These runs must belong to the flow you specify in your request.<br>If you omit this parameter, your request ends all active runs that belong to the flow. |

Response (`CancelFlowExecutionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `invalidExecutions` | list<string> | body | length 0..100 | The IDs of runs that Amazon AppFlow couldn't cancel. These runs might be ineligible for canceling because they haven't started yet or have already completed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateConnectorProfile`

- Creates a new connector profile associated with your Amazon Web Services account. There is a soft quota of 100 connector profiles per Amazon Web Services account. If you need more connector profiles than this quota allows, you can submit a request to the Amazon AppFlow team through the Amazon AppFlow support channel. In each connector profile that you create, you can provide the credentials and properties for only one connector.
- HTTP: `POST /create-connector-profile` (success 200)
- CLI: `aws appflow create-connector-profile`
- boto3: `create_connector_profile` (client `appflow`)
- IAM actions: `appflow:CreateConnectorProfile`, `appflow:DescribeConnector`, `iam:PassRole`

Request (`CreateConnectorProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorProfileName` | string | body | yes | length 0..256; pattern `^[\w/!@#+=.-]+$` | The name of the connector profile. The name is unique for each `ConnectorProfile` in your Amazon Web Services account. |
| `kmsArn` | string | body | no | length 20..2048; pattern `^arn:aws:kms:.*:[0-9]+:` | The ARN (Amazon Resource Name) of the Key Management Service (KMS) key you provide for encryption. This is required if you do not want to use the Amazon AppFlow-managed KMS key. If you don't provide anything here, Amazon AppFlow uses the Amazon AppFlow-managed KMS key. |
| `connectorType` | [ConnectorType](shapes-1.md#connectortype) | body | yes |  | The type of connector, such as Salesforce, Amplitude, and so on. |
| `connectorLabel` | string | body | no | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The label of the connector. The label is unique for each `ConnectorRegistration` in your Amazon Web Services account. Only needed if calling for CUSTOMCONNECTOR connector type/. |
| `connectionMode` | [ConnectionMode](shapes-1.md#connectionmode) | body | yes |  | Indicates the connection mode and specifies whether it is public or private. Private flows use Amazon Web Services PrivateLink to route data over Amazon Web Services infrastructure without exposing it to the public internet. |
| `connectorProfileConfig` | [ConnectorProfileConfig](shapes-2.md#connectorprofileconfig) | body | yes |  | Defines the connector-specific configuration and credentials. |
| `clientToken` | string | body | no | length 1..256; pattern `^[ -~]+$` | The `clientToken` parameter is an idempotency token. It ensures that your `CreateConnectorProfile` request completes only once. You choose the value to pass. For example, if you don't receive a response from your request, you can safely retry the request with the same `clientToken` parameter value.<br>If you omit a `clientToken` value, the Amazon Web Services SDK that you are using inserts a value for you. This way, the SDK can safely retry requests multiple times after a network error. You must provide your own value for other use cases.<br>If you specify input parameters that differ from your first request, an error occurs. If you use a different value for `clientToken`, Amazon AppFlow considers it a new call to `CreateConnectorProfile`. The token is active for 8 hours. |

Response (`CreateConnectorProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorProfileArn` | string | body | length 0..512; pattern `^arn:aws:appflow:.*:[0-9]+:` | The Amazon Resource Name (ARN) of the connector profile. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ConnectorAuthenticationException`](shapes-1.md#connectorauthenticationexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateFlow`

- Enables your application to create a new flow using Amazon AppFlow. You must create a connector profile before calling this API. Please note that the Request Syntax below shows syntax for multiple destinations, however, you can only transfer data to one item in this list at a time. Amazon AppFlow does not currently support flows to multiple destinations at once.
- HTTP: `POST /create-flow` (success 200)
- CLI: `aws appflow create-flow`
- boto3: `create_flow` (client `appflow`)
- IAM actions: `appflow:CreateFlow`, `appflow:TagResource`, `appflow:UseConnectorProfile`, `iam:PassRole`

Request (`CreateFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowName` | string | body | yes | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The specified name of the flow. Spaces are not allowed. Use underscores (\_) or hyphens (-) only. |
| `description` | string | body | no | length 0..2048; pattern `^[\w!@#\-.?,\s]*$` | A description of the flow you want to create. |
| `kmsArn` | string | body | no | length 20..2048; pattern `^arn:aws:kms:.*:[0-9]+:` | The ARN (Amazon Resource Name) of the Key Management Service (KMS) key you provide for encryption. This is required if you do not want to use the Amazon AppFlow-managed KMS key. If you don't provide anything here, Amazon AppFlow uses the Amazon AppFlow-managed KMS key. |
| `triggerConfig` | [TriggerConfig](shapes-2.md#triggerconfig) | body | yes |  | The trigger settings that determine how and when the flow runs. |
| `sourceFlowConfig` | [SourceFlowConfig](shapes-2.md#sourceflowconfig) | body | yes |  | The configuration that controls how Amazon AppFlow retrieves data from the source connector. |
| `destinationFlowConfigList` | list<[DestinationFlowConfig](shapes-2.md#destinationflowconfig)> | body | yes |  | The configuration that controls how Amazon AppFlow places data in the destination connector. |
| `tasks` | list<[Task](shapes-2.md#task)> | body | yes |  | A list of tasks that Amazon AppFlow performs while transferring the data in the flow run. |
| `tags` | map<string, string> | body | no | length 0..50 | The tags used to organize, track, or control access for your flow. |
| `metadataCatalogConfig` | [MetadataCatalogConfig](shapes-1.md#metadatacatalogconfig) | body | no |  | Specifies the configuration that Amazon AppFlow uses when it catalogs the data that's transferred by the associated flow. When Amazon AppFlow catalogs the data from a flow, it stores metadata in a data catalog. |
| `clientToken` | string | body | no | length 1..256; pattern `^[ -~]+$` | The `clientToken` parameter is an idempotency token. It ensures that your `CreateFlow` request completes only once. You choose the value to pass. For example, if you don't receive a response from your request, you can safely retry the request with the same `clientToken` parameter value.<br>If you omit a `clientToken` value, the Amazon Web Services SDK that you are using inserts a value for you. This way, the SDK can safely retry requests multiple times after a network error. You must provide your own value for other use cases.<br>If you specify input parameters that differ from your first request, an error occurs. If you use a different value for `clientToken`, Amazon AppFlow considers it a new call to `CreateFlow`. The token is active for 8 hours. |

Response (`CreateFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `flowArn` | string | body | length 0..512; pattern `^arn:aws:appflow:.*:[0-9]+:` | The flow's Amazon Resource Name (ARN). |
| `flowStatus` | [FlowStatus](shapes-1.md#flowstatus) | body |  | Indicates the current status of the flow. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ConnectorAuthenticationException`](shapes-1.md#connectorauthenticationexception), [`ConnectorServerException`](shapes-1.md#connectorserverexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteConnectorProfile`

- Enables you to delete an existing connector profile.
- HTTP: `POST /delete-connector-profile` (success 200)
- CLI: `aws appflow delete-connector-profile`
- boto3: `delete_connector_profile` (client `appflow`)
- IAM actions: `appflow:DeleteConnectorProfile`

Request (`DeleteConnectorProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorProfileName` | string | body | yes | length 0..256; pattern `^[\w/!@#+=.-]+$` | The name of the connector profile. The name is unique for each `ConnectorProfile` in your account. |
| `forceDelete` | boolean | body | no | model default `false` | Indicates whether Amazon AppFlow should delete the profile, even if it is currently in use in one or more flows. |

Response (`DeleteConnectorProfileResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteFlow`

- Enables your application to delete an existing flow. Before deleting the flow, Amazon AppFlow validates the request by checking the flow configuration and status. You can delete flows one at a time.
- HTTP: `POST /delete-flow` (success 200)
- CLI: `aws appflow delete-flow`
- boto3: `delete_flow` (client `appflow`)
- IAM actions: `appflow:DeleteFlow`

Request (`DeleteFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowName` | string | body | yes | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The specified name of the flow. Spaces are not allowed. Use underscores (\_) or hyphens (-) only. |
| `forceDelete` | boolean | body | no | model default `false` | Indicates whether Amazon AppFlow should delete the flow, even if it is currently in use. |

Response (`DeleteFlowResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeConnector`

- Describes the given custom connector registered in your Amazon Web Services account. This API can be used for custom connectors that are registered in your account and also for Amazon authored connectors.
- HTTP: `POST /describe-connector` (success 200)
- CLI: `aws appflow describe-connector`
- boto3: `describe_connector` (client `appflow`)
- IAM actions: `appflow:DescribeConnector`

Request (`DescribeConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorType` | [ConnectorType](shapes-1.md#connectortype) | body | yes |  | The connector type, such as CUSTOMCONNECTOR, Saleforce, Marketo. Please choose CUSTOMCONNECTOR for Lambda based custom connectors. |
| `connectorLabel` | string | body | no | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The label of the connector. The label is unique for each `ConnectorRegistration` in your Amazon Web Services account. Only needed if calling for CUSTOMCONNECTOR connector type/. |

Response (`DescribeConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorConfiguration` | [ConnectorConfiguration](shapes-2.md#connectorconfiguration) | body |  | Configuration info of all the connectors that the user requested. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeConnectorEntity`

- Provides details regarding the entity used with the connector, with a description of the data model for each field in that entity.
- HTTP: `POST /describe-connector-entity` (success 200)
- CLI: `aws appflow describe-connector-entity`
- boto3: `describe_connector_entity` (client `appflow`)
- IAM actions: `appflow:DescribeConnectorEntity`

Request (`DescribeConnectorEntityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorEntityName` | string | body | yes | length 0..1024; pattern `^\S+$` | The entity name for that connector. |
| `connectorType` | [ConnectorType](shapes-1.md#connectortype) | body | no |  | The type of connector application, such as Salesforce, Amplitude, and so on. |
| `connectorProfileName` | string | body | no | length 0..256; pattern `^[\w/!@#+=.-]+$` | The name of the connector profile. The name is unique for each `ConnectorProfile` in the Amazon Web Services account. |
| `apiVersion` | string | body | no | length 0..256; pattern `^\S+$` | The version of the API that's used by the connector. |

Response (`DescribeConnectorEntityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorEntityFields` | list<[ConnectorEntityField](shapes-2.md#connectorentityfield)> | body |  | Describes the fields for that connector entity. For example, for an account entity, the fields would be account name, account ID, and so on. |

Errors: [`ConnectorAuthenticationException`](shapes-1.md#connectorauthenticationexception), [`ConnectorServerException`](shapes-1.md#connectorserverexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeConnectorProfiles`

- Returns a list of `connector-profile` details matching the provided `connector-profile` names and `connector-types`. Both input lists are optional, and you can use them to filter the result.<br>If no names or `connector-types` are provided, returns all connector profiles in a paginated form. If there is no match, this operation returns an empty list.
- HTTP: `POST /describe-connector-profiles` (success 200)
- CLI: `aws appflow describe-connector-profiles`
- boto3: `describe_connector_profiles` (client `appflow`)
- IAM actions: `appflow:DescribeConnectorProfiles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`DescribeConnectorProfilesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorProfileNames` | list<string> | body | no | length 0..100 | The name of the connector profile. The name is unique for each `ConnectorProfile` in the Amazon Web Services account. |
| `connectorType` | [ConnectorType](shapes-1.md#connectortype) | body | no |  | The type of connector, such as Salesforce, Amplitude, and so on. |
| `connectorLabel` | string | body | no | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The name of the connector. The name is unique for each `ConnectorRegistration` in your Amazon Web Services account. Only needed if calling for CUSTOMCONNECTOR connector type/. |
| `maxResults` | integer | body | no | range 1..100 | Specifies the maximum number of items that should be returned in the result set. The default for `maxResults` is 20 (for all paginated API operations). |
| `nextToken` | string | body | no | length 0..2048; pattern `^\S+$` | The pagination token for the next page of data. |

Response (`DescribeConnectorProfilesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorProfileDetails` | list<[ConnectorProfile](shapes-2.md#connectorprofile)> | body |  | Returns information about the connector profiles associated with the flow. |
| `nextToken` | string | body | length 0..2048; pattern `^\S+$` | The pagination token for the next page of data. If `nextToken=null`, this means that all records have been fetched. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeConnectors`

- Describes the connectors vended by Amazon AppFlow for specified connector types. If you don't specify a connector type, this operation describes all connectors vended by Amazon AppFlow. If there are more connectors than can be returned in one page, the response contains a `nextToken` object, which can be be passed in to the next call to the `DescribeConnectors` API operation to retrieve the next page.
- HTTP: `POST /describe-connectors` (success 200)
- CLI: `aws appflow describe-connectors`
- boto3: `describe_connectors` (client `appflow`)
- IAM actions: `appflow:DescribeConnectors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`DescribeConnectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorTypes` | list<[ConnectorType](shapes-1.md#connectortype)> | body | no | length 0..100 | The type of connector, such as Salesforce, Amplitude, and so on. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items that should be returned in the result set. The default is 20. |
| `nextToken` | string | body | no | length 0..2048; pattern `^\S+$` | The pagination token for the next page of data. |

Response (`DescribeConnectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorConfigurations` | map<[ConnectorType](shapes-1.md#connectortype), [ConnectorConfiguration](shapes-2.md#connectorconfiguration)> | body |  | The configuration that is applied to the connectors used in the flow. |
| `connectors` | list<[ConnectorDetail](shapes-2.md#connectordetail)> | body |  | Information about the connectors supported in Amazon AppFlow. |
| `nextToken` | string | body | length 0..2048; pattern `^\S+$` | The pagination token for the next page of data. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeFlow`

- Provides a description of the specified flow.
- HTTP: `POST /describe-flow` (success 200)
- CLI: `aws appflow describe-flow`
- boto3: `describe_flow` (client `appflow`)
- IAM actions: `appflow:DescribeFlow`

Request (`DescribeFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowName` | string | body | yes | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The specified name of the flow. Spaces are not allowed. Use underscores (\_) or hyphens (-) only. |

Response (`DescribeFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `flowArn` | string | body | length 0..512; pattern `^arn:aws:appflow:.*:[0-9]+:` | The flow's Amazon Resource Name (ARN). |
| `description` | string | body | length 0..2048; pattern `^[\w!@#\-.?,\s]*$` | A description of the flow. |
| `flowName` | string | body | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The specified name of the flow. Spaces are not allowed. Use underscores (\_) or hyphens (-) only. |
| `kmsArn` | string | body | length 20..2048; pattern `^arn:aws:kms:.*:[0-9]+:` | The ARN (Amazon Resource Name) of the Key Management Service (KMS) key you provide for encryption. This is required if you do not want to use the Amazon AppFlow-managed KMS key. If you don't provide anything here, Amazon AppFlow uses the Amazon AppFlow-managed KMS key. |
| `flowStatus` | [FlowStatus](shapes-1.md#flowstatus) | body |  | Indicates the current status of the flow. |
| `flowStatusMessage` | string | body | length 0..2048; pattern `^[\s\w/!@#+=.-]*$` | Contains an error message if the flow status is in a suspended or error state. This applies only to scheduled or event-triggered flows. |
| `sourceFlowConfig` | [SourceFlowConfig](shapes-2.md#sourceflowconfig) | body |  | The configuration that controls how Amazon AppFlow retrieves data from the source connector. |
| `destinationFlowConfigList` | list<[DestinationFlowConfig](shapes-2.md#destinationflowconfig)> | body |  | The configuration that controls how Amazon AppFlow transfers data to the destination connector. |
| `lastRunExecutionDetails` | [ExecutionDetails](shapes-1.md#executiondetails) | body |  | Describes the details of the most recent flow run. |
| `triggerConfig` | [TriggerConfig](shapes-2.md#triggerconfig) | body |  | The trigger settings that determine how and when the flow runs. |
| `tasks` | list<[Task](shapes-2.md#task)> | body |  | A list of tasks that Amazon AppFlow performs while transferring the data in the flow run. |
| `createdAt` | timestamp | body |  | Specifies when the flow was created. |
| `lastUpdatedAt` | timestamp | body |  | Specifies when the flow was last updated. |
| `createdBy` | string | body | length 0..256; pattern `^\S+$` | The ARN of the user who created the flow. |
| `lastUpdatedBy` | string | body | length 0..256; pattern `^\S+$` | Specifies the user name of the account that performed the most recent update. |
| `tags` | map<string, string> | body | length 0..50 | The tags used to organize, track, or control access for your flow. |
| `metadataCatalogConfig` | [MetadataCatalogConfig](shapes-1.md#metadatacatalogconfig) | body |  | Specifies the configuration that Amazon AppFlow uses when it catalogs the data that's transferred by the associated flow. When Amazon AppFlow catalogs the data from a flow, it stores metadata in a data catalog. |
| `lastRunMetadataCatalogDetails` | list<[MetadataCatalogDetail](shapes-1.md#metadatacatalogdetail)> | body |  | Describes the metadata catalog, metadata table, and data partitions that Amazon AppFlow used for the associated flow run. |
| `schemaVersion` | long | body |  | The version number of your data schema. Amazon AppFlow assigns this version number. The version number increases by one when you change any of the following settings in your flow configuration:<br>- Source-to-destination field mappings<br>- Field data types<br>- Partition keys |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeFlowExecutionRecords`

- Fetches the execution history of the flow.
- HTTP: `POST /describe-flow-execution-records` (success 200)
- CLI: `aws appflow describe-flow-execution-records`
- boto3: `describe_flow_execution_records` (client `appflow`)
- IAM actions: `appflow:DescribeFlowExecutionRecords`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`DescribeFlowExecutionRecordsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowName` | string | body | yes | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The specified name of the flow. Spaces are not allowed. Use underscores (\_) or hyphens (-) only. |
| `maxResults` | integer | body | no | range 1..100 | Specifies the maximum number of items that should be returned in the result set. The default for `maxResults` is 20 (for all paginated API operations). |
| `nextToken` | string | body | no | length 0..2048; pattern `^\S+$` | The pagination token for the next page of data. |

Response (`DescribeFlowExecutionRecordsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `flowExecutions` | list<[ExecutionRecord](shapes-1.md#executionrecord)> | body |  | Returns a list of all instances when this flow was run. |
| `nextToken` | string | body | length 0..2048; pattern `^\S+$` | The pagination token for the next page of data. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListConnectorEntities`

- Returns the list of available connector entities supported by Amazon AppFlow. For example, you can query Salesforce for Account and Opportunity entities, or query ServiceNow for the Incident entity.
- HTTP: `POST /list-connector-entities` (success 200)
- CLI: `aws appflow list-connector-entities`
- boto3: `list_connector_entities` (client `appflow`)
- IAM actions: `appflow:ListConnectorEntities`

Request (`ListConnectorEntitiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorProfileName` | string | body | no | length 0..256; pattern `^[\w/!@#+=.-]+$` | The name of the connector profile. The name is unique for each `ConnectorProfile` in the Amazon Web Services account, and is used to query the downstream connector. |
| `connectorType` | [ConnectorType](shapes-1.md#connectortype) | body | no |  | The type of connector, such as Salesforce, Amplitude, and so on. |
| `entitiesPath` | string | body | no | length 0..256; pattern `^[\s\w/!@#+=,.-]*$` | This optional parameter is specific to connector implementation. Some connectors support multiple levels or categories of entities. You can find out the list of roots for such providers by sending a request without the `entitiesPath` parameter. If the connector supports entities at different roots, this initial request returns the list of roots. Otherwise, this request returns all entities supported by the provider. |
| `apiVersion` | string | body | no | length 0..256; pattern `^\S+$` | The version of the API that's used by the connector. |
| `maxResults` | integer | body | no | range 1..10000 | The maximum number of items that the operation returns in the response. |
| `nextToken` | string | body | no | length 0..2048; pattern `^\S+$` | A token that was provided by your prior `ListConnectorEntities` operation if the response was too big for the page size. You specify this token to get the next page of results in paginated response. |

Response (`ListConnectorEntitiesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorEntityMap` | map<string, list<[ConnectorEntity](shapes-1.md#connectorentity)>> | body |  | The response of `ListConnectorEntities` lists entities grouped by category. This map's key represents the group name, and its value contains the list of entities belonging to that group. |
| `nextToken` | string | body | length 0..2048; pattern `^\S+$` | A token that you specify in your next `ListConnectorEntities` operation to get the next page of results in paginated response. The `ListConnectorEntities` operation provides this token if the response is too big for the page size. |

Errors: [`ConnectorAuthenticationException`](shapes-1.md#connectorauthenticationexception), [`ConnectorServerException`](shapes-1.md#connectorserverexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListConnectors`

- Returns the list of all registered custom connectors in your Amazon Web Services account. This API lists only custom connectors registered in this account, not the Amazon Web Services authored connectors.
- HTTP: `POST /list-connectors` (success 200)
- CLI: `aws appflow list-connectors`
- boto3: `list_connectors` (client `appflow`)
- IAM actions: `appflow:ListConnectors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListConnectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..100 | Specifies the maximum number of items that should be returned in the result set. The default for `maxResults` is 20 (for all paginated API operations). |
| `nextToken` | string | body | no | length 0..2048; pattern `^\S+$` | The pagination token for the next page of data. |

Response (`ListConnectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectors` | list<[ConnectorDetail](shapes-2.md#connectordetail)> | body |  | Contains information about the connectors supported by Amazon AppFlow. |
| `nextToken` | string | body | length 0..2048; pattern `^\S+$` | The pagination token for the next page of data. If nextToken=null, this means that all records have been fetched. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListFlows`

- Lists all of the flows associated with your account.
- HTTP: `POST /list-flows` (success 200)
- CLI: `aws appflow list-flows`
- boto3: `list_flows` (client `appflow`)
- IAM actions: `appflow:ListFlows`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListFlowsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..100 | Specifies the maximum number of items that should be returned in the result set. |
| `nextToken` | string | body | no | length 0..2048; pattern `^\S+$` | The pagination token for next page of data. |

Response (`ListFlowsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `flows` | list<[FlowDefinition](shapes-2.md#flowdefinition)> | body |  | The list of flows associated with your account. |
| `nextToken` | string | body | length 0..2048; pattern `^\S+$` | The pagination token for next page of data. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTagsForResource`

- Retrieves the tags that are associated with a specified flow.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws appflow list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `appflow`)
- IAM actions: `appflow:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 0..512; pattern `^arn:aws:.*:.*:[0-9]+:` | The Amazon Resource Name (ARN) of the specified flow. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..50 | The tags used to organize, track, or control access for your flow. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `RegisterConnector`

- Registers a new custom connector with your Amazon Web Services account. Before you can register the connector, you must deploy the associated AWS lambda function in your account.
- HTTP: `POST /register-connector` (success 200)
- CLI: `aws appflow register-connector`
- boto3: `register_connector` (client `appflow`)
- IAM actions: `appflow:RegisterConnector`

Request (`RegisterConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorLabel` | string | body | no | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The name of the connector. The name is unique for each `ConnectorRegistration` in your Amazon Web Services account. |
| `description` | string | body | no | length 0..1024; pattern `^[\s\w/!@#+=.-]*$` | A description about the connector that's being registered. |
| `connectorProvisioningType` | [ConnectorProvisioningType](shapes-1.md#connectorprovisioningtype) | body | no |  | The provisioning type of the connector. Currently the only supported value is LAMBDA. |
| `connectorProvisioningConfig` | [ConnectorProvisioningConfig](shapes-1.md#connectorprovisioningconfig) | body | no |  | The provisioning type of the connector. Currently the only supported value is LAMBDA. |
| `clientToken` | string | body | no | length 1..256; pattern `^[ -~]+$` | The `clientToken` parameter is an idempotency token. It ensures that your `RegisterConnector` request completes only once. You choose the value to pass. For example, if you don't receive a response from your request, you can safely retry the request with the same `clientToken` parameter value.<br>If you omit a `clientToken` value, the Amazon Web Services SDK that you are using inserts a value for you. This way, the SDK can safely retry requests multiple times after a network error. You must provide your own value for other use cases.<br>If you specify input parameters that differ from your first request, an error occurs. If you use a different value for `clientToken`, Amazon AppFlow considers it a new call to `RegisterConnector`. The token is active for 8 hours. |

Response (`RegisterConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorArn` | string | body | length 0..512; pattern `^arn:aws:.*:.*:[0-9]+:` | The ARN of the connector being registered. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ConnectorAuthenticationException`](shapes-1.md#connectorauthenticationexception), [`ConnectorServerException`](shapes-1.md#connectorserverexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ResetConnectorMetadataCache`

- Resets metadata about your connector entities that Amazon AppFlow stored in its cache. Use this action when you want Amazon AppFlow to return the latest information about the data that you have in a source application.<br>Amazon AppFlow returns metadata about your entities when you use the ListConnectorEntities or DescribeConnectorEntities actions. Following these actions, Amazon AppFlow caches the metadata to reduce the number of API requests that it must send to the source application. Amazon AppFlow automatically resets the cache once every hour, but you can use this action when you want to get the latest metadata right away.
- HTTP: `POST /reset-connector-metadata-cache` (success 200)
- CLI: `aws appflow reset-connector-metadata-cache`
- boto3: `reset_connector_metadata_cache` (client `appflow`)
- IAM actions: `appflow:ResetConnectorMetadataCache`

Request (`ResetConnectorMetadataCacheRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorProfileName` | string | body | no | length 0..256; pattern `^[\w/!@#+=.-]+$` | The name of the connector profile that you want to reset cached metadata for.<br>You can omit this parameter if you're resetting the cache for any of the following connectors: Connect Customer, Amazon EventBridge, Amazon Lookout for Metrics, Amazon S3, or Upsolver. If you're resetting the cache for any other connector, you must include this parameter in your request. |
| `connectorType` | [ConnectorType](shapes-1.md#connectortype) | body | no |  | The type of connector to reset cached metadata for.<br>You must include this parameter in your request if you're resetting the cache for any of the following connectors: Connect Customer, Amazon EventBridge, Amazon Lookout for Metrics, Amazon S3, or Upsolver. If you're resetting the cache for any other connector, you can omit this parameter from your request. |
| `connectorEntityName` | string | body | no | length 0..1024; pattern `^\S+$` | Use this parameter if you want to reset cached metadata about the details for an individual entity.<br>If you don't include this parameter in your request, Amazon AppFlow only resets cached metadata about entity names, not entity details. |
| `entitiesPath` | string | body | no | length 0..256; pattern `^[\s\w/!@#+=,.-]*$` | Use this parameter only if you’re resetting the cached metadata about a nested entity. Only some connectors support nested entities. A nested entity is one that has another entity as a parent. To use this parameter, specify the name of the parent entity.<br>To look up the parent-child relationship of entities, you can send a ListConnectorEntities request that omits the entitiesPath parameter. Amazon AppFlow will return a list of top-level entities. For each one, it indicates whether the entity has nested entities. Then, in a subsequent ListConnectorEntities request, you can specify a parent entity name for the entitiesPath parameter. Amazon AppFlow will return a list of the child entities for that parent. |
| `apiVersion` | string | body | no | length 0..256; pattern `^\S+$` | The API version that you specified in the connector profile that you’re resetting cached metadata for. You must use this parameter only if the connector supports multiple API versions or if the connector type is CustomConnector.<br>To look up how many versions a connector supports, use the DescribeConnectors action. In the response, find the value that Amazon AppFlow returns for the connectorVersion parameter.<br>To look up the connector type, use the DescribeConnectorProfiles action. In the response, find the value that Amazon AppFlow returns for the connectorType parameter.<br>To look up the API version that you specified in a connector profile, use the DescribeConnectorProfiles action. |

Response (`ResetConnectorMetadataCacheResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartFlow`

- Activates an existing flow. For on-demand flows, this operation runs the flow immediately. For schedule and event-triggered flows, this operation activates the flow.
- HTTP: `POST /start-flow` (success 200)
- CLI: `aws appflow start-flow`
- boto3: `start_flow` (client `appflow`)
- IAM actions: `appflow:StartFlow`

Request (`StartFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowName` | string | body | yes | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The specified name of the flow. Spaces are not allowed. Use underscores (\_) or hyphens (-) only. |
| `clientToken` | string | body | no | length 1..256; pattern `^[ -~]+$` | The `clientToken` parameter is an idempotency token. It ensures that your `StartFlow` request completes only once. You choose the value to pass. For example, if you don't receive a response from your request, you can safely retry the request with the same `clientToken` parameter value.<br>If you omit a `clientToken` value, the Amazon Web Services SDK that you are using inserts a value for you. This way, the SDK can safely retry requests multiple times after a network error. You must provide your own value for other use cases.<br>If you specify input parameters that differ from your first request, an error occurs for flows that run on a schedule or based on an event. However, the error doesn't occur for flows that run on demand. You set the conditions that initiate your flow for the `triggerConfig` parameter.<br>If you use a different value for `clientToken`, Amazon AppFlow considers it a new call to `StartFlow`. The token is active for 8 hours. |

Response (`StartFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `flowArn` | string | body | length 0..512; pattern `^arn:aws:appflow:.*:[0-9]+:` | The flow's Amazon Resource Name (ARN). |
| `flowStatus` | [FlowStatus](shapes-1.md#flowstatus) | body |  | Indicates the current status of the flow. |
| `executionId` | string | body | length 0..256; pattern `^\S+$` | Returns the internal execution ID of an on-demand flow when the flow is started. For scheduled or event-triggered flows, this value is null. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception)

### `StopFlow`

- Deactivates the existing flow. For on-demand flows, this operation returns an `unsupportedOperationException` error message. For schedule and event-triggered flows, this operation deactivates the flow.
- HTTP: `POST /stop-flow` (success 200)
- CLI: `aws appflow stop-flow`
- boto3: `stop_flow` (client `appflow`)
- IAM actions: `appflow:StopFlow`

Request (`StopFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowName` | string | body | yes | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The specified name of the flow. Spaces are not allowed. Use underscores (\_) or hyphens (-) only. |

Response (`StopFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `flowArn` | string | body | length 0..512; pattern `^arn:aws:appflow:.*:[0-9]+:` | The flow's Amazon Resource Name (ARN). |
| `flowStatus` | [FlowStatus](shapes-1.md#flowstatus) | body |  | Indicates the current status of the flow. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception)

### `TagResource`

- Applies a tag to the specified flow.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws appflow tag-resource`
- boto3: `tag_resource` (client `appflow`)
- IAM actions: `appflow:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 0..512; pattern `^arn:aws:.*:.*:[0-9]+:` | The Amazon Resource Name (ARN) of the flow that you want to tag. |
| `tags` | map<string, string> | body | yes | length 0..50 | The tags used to organize, track, or control access for your flow. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UnregisterConnector`

- Unregisters the custom connector registered in your account that matches the connector label provided in the request.
- HTTP: `POST /unregister-connector` (success 200)
- CLI: `aws appflow unregister-connector`
- boto3: `unregister_connector` (client `appflow`)
- IAM actions: `appflow:UnRegisterConnector`

Request (`UnregisterConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorLabel` | string | body | yes | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The label of the connector. The label is unique for each `ConnectorRegistration` in your Amazon Web Services account. |
| `forceDelete` | boolean | body | no | model default `false` | Indicates whether Amazon AppFlow should unregister the connector, even if it is currently in use in one or more connector profiles. The default value is false. |

Response (`UnregisterConnectorResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- Removes a tag from the specified flow.
- HTTP: `DELETE /tags/{resourceArn}` (success 200)
- CLI: `aws appflow untag-resource`
- boto3: `untag_resource` (client `appflow`)
- IAM actions: `appflow:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 0..512; pattern `^arn:aws:.*:.*:[0-9]+:` | The Amazon Resource Name (ARN) of the flow that you want to untag. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..50 | The tag keys associated with the tag that you want to remove from your flow. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateConnectorProfile`

- Updates a given connector profile associated with your account.
- HTTP: `POST /update-connector-profile` (success 200)
- CLI: `aws appflow update-connector-profile`
- boto3: `update_connector_profile` (client `appflow`)
- IAM actions: `appflow:UpdateConnectorProfile`, `iam:PassRole`

Request (`UpdateConnectorProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorProfileName` | string | body | yes | length 0..256; pattern `^[\w/!@#+=.-]+$` | The name of the connector profile and is unique for each `ConnectorProfile` in the Amazon Web Services account. |
| `connectionMode` | [ConnectionMode](shapes-1.md#connectionmode) | body | yes |  | Indicates the connection mode and if it is public or private. |
| `connectorProfileConfig` | [ConnectorProfileConfig](shapes-2.md#connectorprofileconfig) | body | yes |  | Defines the connector-specific profile configuration and credentials. |
| `clientToken` | string | body | no | length 1..256; pattern `^[ -~]+$` | The `clientToken` parameter is an idempotency token. It ensures that your `UpdateConnectorProfile` request completes only once. You choose the value to pass. For example, if you don't receive a response from your request, you can safely retry the request with the same `clientToken` parameter value.<br>If you omit a `clientToken` value, the Amazon Web Services SDK that you are using inserts a value for you. This way, the SDK can safely retry requests multiple times after a network error. You must provide your own value for other use cases.<br>If you specify input parameters that differ from your first request, an error occurs. If you use a different value for `clientToken`, Amazon AppFlow considers it a new call to `UpdateConnectorProfile`. The token is active for 8 hours. |

Response (`UpdateConnectorProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorProfileArn` | string | body | length 0..512; pattern `^arn:aws:appflow:.*:[0-9]+:` | The Amazon Resource Name (ARN) of the connector profile. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ConnectorAuthenticationException`](shapes-1.md#connectorauthenticationexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateConnectorRegistration`

- Updates a custom connector that you've previously registered. This operation updates the connector with one of the following:<br>- The latest version of the AWS Lambda function that's assigned to the connector<br>- A new AWS Lambda function that you specify
- HTTP: `POST /update-connector-registration` (success 200)
- CLI: `aws appflow update-connector-registration`
- boto3: `update_connector_registration` (client `appflow`)
- IAM actions: `appflow:UpdateConnectorRegistration`

Request (`UpdateConnectorRegistrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorLabel` | string | body | yes | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The name of the connector. The name is unique for each connector registration in your AWS account. |
| `description` | string | body | no | length 0..1024; pattern `^[\s\w/!@#+=.-]*$` | A description about the update that you're applying to the connector. |
| `connectorProvisioningConfig` | [ConnectorProvisioningConfig](shapes-1.md#connectorprovisioningconfig) | body | no |  |  |
| `clientToken` | string | body | no | length 1..256; pattern `^[ -~]+$` | The `clientToken` parameter is an idempotency token. It ensures that your `UpdateConnectorRegistration` request completes only once. You choose the value to pass. For example, if you don't receive a response from your request, you can safely retry the request with the same `clientToken` parameter value.<br>If you omit a `clientToken` value, the Amazon Web Services SDK that you are using inserts a value for you. This way, the SDK can safely retry requests multiple times after a network error. You must provide your own value for other use cases.<br>If you specify input parameters that differ from your first request, an error occurs. If you use a different value for `clientToken`, Amazon AppFlow considers it a new call to `UpdateConnectorRegistration`. The token is active for 8 hours. |

Response (`UpdateConnectorRegistrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorArn` | string | body | length 0..512; pattern `^arn:aws:.*:.*:[0-9]+:` | The ARN of the connector being updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ConnectorAuthenticationException`](shapes-1.md#connectorauthenticationexception), [`ConnectorServerException`](shapes-1.md#connectorserverexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateFlow`

- Updates an existing flow.
- HTTP: `POST /update-flow` (success 200)
- CLI: `aws appflow update-flow`
- boto3: `update_flow` (client `appflow`)
- IAM actions: `appflow:UpdateFlow`, `appflow:UseConnectorProfile`, `iam:PassRole`

Request (`UpdateFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `flowName` | string | body | yes | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The specified name of the flow. Spaces are not allowed. Use underscores (\_) or hyphens (-) only. |
| `description` | string | body | no | length 0..2048; pattern `^[\w!@#\-.?,\s]*$` | A description of the flow. |
| `triggerConfig` | [TriggerConfig](shapes-2.md#triggerconfig) | body | yes |  | The trigger settings that determine how and when the flow runs. |
| `sourceFlowConfig` | [SourceFlowConfig](shapes-2.md#sourceflowconfig) | body | yes |  |  |
| `destinationFlowConfigList` | list<[DestinationFlowConfig](shapes-2.md#destinationflowconfig)> | body | yes |  | The configuration that controls how Amazon AppFlow transfers data to the destination connector. |
| `tasks` | list<[Task](shapes-2.md#task)> | body | yes |  | A list of tasks that Amazon AppFlow performs while transferring the data in the flow run. |
| `metadataCatalogConfig` | [MetadataCatalogConfig](shapes-1.md#metadatacatalogconfig) | body | no |  | Specifies the configuration that Amazon AppFlow uses when it catalogs the data that's transferred by the associated flow. When Amazon AppFlow catalogs the data from a flow, it stores metadata in a data catalog. |
| `clientToken` | string | body | no | length 1..256; pattern `^[ -~]+$` | The `clientToken` parameter is an idempotency token. It ensures that your `UpdateFlow` request completes only once. You choose the value to pass. For example, if you don't receive a response from your request, you can safely retry the request with the same `clientToken` parameter value.<br>If you omit a `clientToken` value, the Amazon Web Services SDK that you are using inserts a value for you. This way, the SDK can safely retry requests multiple times after a network error. You must provide your own value for other use cases.<br>If you specify input parameters that differ from your first request, an error occurs. If you use a different value for `clientToken`, Amazon AppFlow considers it a new call to `UpdateFlow`. The token is active for 8 hours. |

Response (`UpdateFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `flowStatus` | [FlowStatus](shapes-1.md#flowstatus) | body |  | Indicates the current status of the flow. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ConnectorAuthenticationException`](shapes-1.md#connectorauthenticationexception), [`ConnectorServerException`](shapes-1.md#connectorserverexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appflow/service/2020-08-23/appflow-2020-08-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appflow.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/appflow/2020-08-23/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/appflow/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
