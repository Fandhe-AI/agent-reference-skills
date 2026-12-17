---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json
---

# AWS Config operations (config-service) (part 1/2)

## Signature / Usage

Operations of `config-service` (sdkId `Config Service`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateResourceTypes`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: StarlingDoveService.AssociateResourceTypes
```

## Options / Props

### `AssociateResourceTypes`

- Adds all resource types specified in the `ResourceTypes` list to the [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html) of specified configuration recorder and includes those resource types when recording.<br>For this operation, the specified configuration recorder must use a [RecordingStrategy](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingStrategy.html) that is either `INCLUSION_BY_RESOURCE_TYPES` or `EXCLUSION_BY_RESOURCE_TYPES`.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.AssociateResourceTypes`
- CLI: `aws configservice associate-resource-types`
- boto3: `associate_resource_types` (client `config`)
- IAM actions: `config:AssociateResourceTypes`

Request (`AssociateResourceTypesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationRecorderArn` | string | yes | length 1..1000 | The Amazon Resource Name (ARN) of the specified configuration recorder. |
| `ResourceTypes` | list<[ResourceType](shapes-2.md#resourcetype)> | yes |  | The list of resource types you want to add to the recording group of the specified configuration recorder. |

Response (`AssociateResourceTypesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConfigurationRecorder` | [ConfigurationRecorder](shapes-2.md#configurationrecorder) |  |  |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`NoSuchConfigurationRecorderException`](shapes-1.md#nosuchconfigurationrecorderexception), [`ValidationException`](shapes-3.md#validationexception)

### `BatchGetAggregateResourceConfig`

- Returns the current configuration items for resources that are present in your Config aggregator. The operation also returns a list of resources that are not processed in the current request. If there are no unprocessed resources, the operation returns an empty `unprocessedResourceIdentifiers` list.<br>Note:<br>- The API does not return results for deleted resources.<br>- The API does not return tags and relationships.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.BatchGetAggregateResourceConfig`
- CLI: `aws configservice batch-get-aggregate-resource-config`
- boto3: `batch_get_aggregate_resource_config` (client `config`)
- IAM actions: `config:BatchGetAggregateResourceConfig`

Request (`BatchGetAggregateResourceConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationAggregatorName` | string | yes | length 1..256; pattern `^[\w\-]+$` | The name of the configuration aggregator. |
| `ResourceIdentifiers` | list<[AggregateResourceIdentifier](shapes-2.md#aggregateresourceidentifier)> | yes | length 1..100 | A list of aggregate ResourceIdentifiers objects. |

Response (`BatchGetAggregateResourceConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BaseConfigurationItems` | list<[BaseConfigurationItem](shapes-2.md#baseconfigurationitem)> |  | A list that contains the current configuration of one or more resources. |
| `UnprocessedResourceIdentifiers` | list<[AggregateResourceIdentifier](shapes-2.md#aggregateresourceidentifier)> |  | A list of resource identifiers that were not processed with current scope. The list is empty if all the resources are processed. |

Errors: [`NoSuchConfigurationAggregatorException`](shapes-1.md#nosuchconfigurationaggregatorexception), [`ValidationException`](shapes-3.md#validationexception)

### `BatchGetResourceConfig`

- Returns the `BaseConfigurationItem` for one or more requested resources. The operation also returns a list of resources that are not processed in the current request. If there are no unprocessed resources, the operation returns an empty unprocessedResourceKeys list.<br>Note:<br>- The API does not return results for deleted resources.<br>- The API does not return any tags for the requested resources. This information is filtered out of the supplementaryConfiguration section of the API response.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.BatchGetResourceConfig`
- CLI: `aws configservice batch-get-resource-config`
- boto3: `batch_get_resource_config` (client `config`)
- IAM actions: `config:BatchGetResourceConfig`

Request (`BatchGetResourceConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceKeys` | list<[ResourceKey](shapes-2.md#resourcekey)> | yes | length 1..100 | A list of resource keys to be processed with the current request. Each element in the list consists of the resource type and resource ID. |

Response (`BatchGetResourceConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `baseConfigurationItems` | list<[BaseConfigurationItem](shapes-2.md#baseconfigurationitem)> |  | A list that contains the current configuration of one or more resources. |
| `unprocessedResourceKeys` | list<[ResourceKey](shapes-2.md#resourcekey)> | length 1..100 | A list of resource keys that were not processed with the current response. The unprocessesResourceKeys value is in the same form as ResourceKeys, so the value can be directly provided to a subsequent BatchGetResourceConfig operation. If there are no unprocessed resource keys, the response contains an empty unprocessedResourceKeys list. |

Errors: [`NoAvailableConfigurationRecorderException`](shapes-1.md#noavailableconfigurationrecorderexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteAggregationAuthorization`

- Deletes the authorization granted to the specified configuration aggregator account in a specified region.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteAggregationAuthorization`
- CLI: `aws configservice delete-aggregation-authorization`
- boto3: `delete_aggregation_authorization` (client `config`)
- IAM actions: `config:DeleteAggregationAuthorization`

Request (`DeleteAggregationAuthorizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthorizedAccountId` | string | yes | pattern `^\d{12}$` | The 12-digit account ID of the account authorized to aggregate data. |
| `AuthorizedAwsRegion` | string | yes | length 1..64 | The region authorized to collect aggregated data. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `DeleteConfigRule`

- Deletes the specified Config rule and all of its evaluation results.<br>Config sets the state of a rule to `DELETING` until the deletion is complete. You cannot update a rule while it is in this state. If you make a `PutConfigRule` or `DeleteConfigRule` request for the rule, you will receive a `ResourceInUseException`.<br>You can check the state of a rule by using the `DescribeConfigRules` request.<br>Note:<br>Recommendation: Consider excluding the `AWS::Config::ResourceCompliance` resource type from recording before deleting rules<br>Deleting rules creates configuration items (CIs) for `AWS::Config::ResourceCompliance` that can affect your costs for the configuration recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in the number of CIs recorded.<br>To avoid the associated costs, you can opt to disable recording for the `AWS::Config::ResourceCompliance` resource type before deleting rules, and re-enable recording after the rules have been deleted.<br>However, since deleting rules is an asynchronous process, it might take an hour or more to complete. During the time when recording is disabled for `AWS::Config::ResourceCompliance`, rule evaluations will not be recorded in the associated resource’s history.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteConfigRule`
- CLI: `aws configservice delete-config-rule`
- boto3: `delete_config_rule` (client `config`)
- IAM actions: `config:DeleteConfigRule`

Request (`DeleteConfigRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | yes | length 1..128; pattern `\S` | The name of the Config rule that you want to delete. |

Response: none

Errors: [`NoSuchConfigRuleException`](shapes-1.md#nosuchconfigruleexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception)

### `DeleteConfigurationAggregator`

- Deletes the specified configuration aggregator and the aggregated data associated with the aggregator.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteConfigurationAggregator`
- CLI: `aws configservice delete-configuration-aggregator`
- boto3: `delete_configuration_aggregator` (client `config`)
- IAM actions: `config:DeleteConfigurationAggregator`

Request (`DeleteConfigurationAggregatorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationAggregatorName` | string | yes | length 1..256; pattern `^[\w\-]+$` | The name of the configuration aggregator. |

Response: none

Errors: [`NoSuchConfigurationAggregatorException`](shapes-1.md#nosuchconfigurationaggregatorexception)

### `DeleteConfigurationRecorder`

- Deletes the customer managed configuration recorder.<br>This operation does not delete the configuration information that was previously recorded. You will be able to access the previously recorded information by using the [GetResourceConfigHistory](https://docs.aws.amazon.com/config/latest/APIReference/API_GetResourceConfigHistory.html) operation, but you will not be able to access this information in the Config console until you have created a new customer managed configuration recorder.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteConfigurationRecorder`
- CLI: `aws configservice delete-configuration-recorder`
- boto3: `delete_configuration_recorder` (client `config`)
- IAM actions: `config:DeleteConfigurationRecorder`

Request (`DeleteConfigurationRecorderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationRecorderName` | string | yes | length 1..256 | The name of the customer managed configuration recorder that you want to delete. You can retrieve the name of your configuration recorders by using the [DescribeConfigurationRecorders](https://docs.aws.amazon.com/config/latest/APIReference/API_DescribeConfigurationRecorders.html) operation. |

Response: none

Errors: [`NoSuchConfigurationRecorderException`](shapes-1.md#nosuchconfigurationrecorderexception), [`UnmodifiableEntityException`](shapes-3.md#unmodifiableentityexception)

### `DeleteConformancePack`

- Deletes the specified conformance pack and all the Config rules, remediation actions, and all evaluation results within that conformance pack.<br>Config sets the conformance pack to `DELETE_IN_PROGRESS` until the deletion is complete. You cannot update a conformance pack while it is in this state.<br>Note:<br>Recommendation: Consider excluding the `AWS::Config::ResourceCompliance` resource type from recording before deleting rules<br>Deleting rules creates configuration items (CIs) for `AWS::Config::ResourceCompliance` that can affect your costs for the configuration recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in the number of CIs recorded.<br>To avoid the associated costs, you can opt to disable recording for the `AWS::Config::ResourceCompliance` resource type before deleting rules, and re-enable recording after the rules have been deleted.<br>However, since deleting rules is an asynchronous process, it might take an hour or more to complete. During the time when recording is disabled for `AWS::Config::ResourceCompliance`, rule evaluations will not be recorded in the associated resource’s history.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteConformancePack`
- CLI: `aws configservice delete-conformance-pack`
- boto3: `delete_conformance_pack` (client `config`)
- IAM actions: `config:DeleteConformancePack`

Request (`DeleteConformancePackRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConformancePackName` | string | yes | length 1..256; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | Name of the conformance pack you want to delete. |

Response: none

Errors: [`NoSuchConformancePackException`](shapes-1.md#nosuchconformancepackexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception)

### `DeleteConnector`

- Deletes the specified connector.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteConnector`
- CLI: `aws configservice delete-connector`
- boto3: `delete_connector` (client `config`)
- IAM actions: `config:DeleteConnector`

Request (`DeleteConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..1000 | The Amazon Resource Name (ARN) of the connector that you want to delete. |

Response: none

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteDeliveryChannel`

- Deletes the delivery channel.<br>Before you can delete the delivery channel, you must stop the customer managed configuration recorder. You can use the StopConfigurationRecorder operation to stop the customer managed configuration recorder.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteDeliveryChannel`
- CLI: `aws configservice delete-delivery-channel`
- boto3: `delete_delivery_channel` (client `config`)
- IAM actions: `config:DeleteDeliveryChannel`

Request (`DeleteDeliveryChannelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryChannelName` | string | yes | length 1..256 | The name of the delivery channel that you want to delete. |

Response: none

Errors: [`LastDeliveryChannelDeleteFailedException`](shapes-1.md#lastdeliverychanneldeletefailedexception), [`NoSuchDeliveryChannelException`](shapes-1.md#nosuchdeliverychannelexception)

### `DeleteEvaluationResults`

- Deletes the evaluation results for the specified Config rule. You can specify one Config rule per request. After you delete the evaluation results, you can call the StartConfigRulesEvaluation API to start evaluating your Amazon Web Services resources against the rule.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteEvaluationResults`
- CLI: `aws configservice delete-evaluation-results`
- boto3: `delete_evaluation_results` (client `config`)
- IAM actions: `config:DeleteEvaluationResults`

Request (`DeleteEvaluationResultsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | yes | length 1..64 | The name of the Config rule for which you want to delete the evaluation results. |

Response (`DeleteEvaluationResultsResponse`):

(no members)

Errors: [`NoSuchConfigRuleException`](shapes-1.md#nosuchconfigruleexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception)

### `DeleteOrganizationConfigRule`

- Deletes the specified organization Config rule and all of its evaluation results from all member accounts in that organization.<br>Only a management account and a delegated administrator account can delete an organization Config rule. When calling this API with a delegated administrator, you must ensure Organizations `ListDelegatedAdministrator` permissions are added.<br>Config sets the state of a rule to DELETE_IN_PROGRESS until the deletion is complete. You cannot update a rule while it is in this state.<br>Note:<br>Recommendation: Consider excluding the `AWS::Config::ResourceCompliance` resource type from recording before deleting rules<br>Deleting rules creates configuration items (CIs) for `AWS::Config::ResourceCompliance` that can affect your costs for the configuration recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in the number of CIs recorded.<br>To avoid the associated costs, you can opt to disable recording for the `AWS::Config::ResourceCompliance` resource type before deleting rules, and re-enable recording after the rules have been deleted.<br>However, since deleting rules is an asynchronous process, it might take an hour or more to complete. During the time when recording is disabled for `AWS::Config::ResourceCompliance`, rule evaluations will not be recorded in the associated resource’s history.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteOrganizationConfigRule`
- CLI: `aws configservice delete-organization-config-rule`
- boto3: `delete_organization_config_rule` (client `config`)
- IAM actions: `config:DeleteOrganizationConfigRule`

Request (`DeleteOrganizationConfigRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationConfigRuleName` | string | yes | length 1..64; pattern `^[A-Za-z0-9-_]+$` | The name of organization Config rule that you want to delete. |

Response: none

Errors: [`NoSuchOrganizationConfigRuleException`](shapes-1.md#nosuchorganizationconfigruleexception), [`OrganizationAccessDeniedException`](shapes-1.md#organizationaccessdeniedexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception)

### `DeleteOrganizationConformancePack`

- Deletes the specified organization conformance pack and all of the Config rules and remediation actions from all member accounts in that organization.<br>Only a management account or a delegated administrator account can delete an organization conformance pack. When calling this API with a delegated administrator, you must ensure Organizations `ListDelegatedAdministrator` permissions are added.<br>Config sets the state of a conformance pack to DELETE_IN_PROGRESS until the deletion is complete. You cannot update a conformance pack while it is in this state.<br>Note:<br>Recommendation: Consider excluding the `AWS::Config::ResourceCompliance` resource type from recording before deleting rules<br>Deleting rules creates configuration items (CIs) for `AWS::Config::ResourceCompliance` that can affect your costs for the configuration recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in the number of CIs recorded.<br>To avoid the associated costs, you can opt to disable recording for the `AWS::Config::ResourceCompliance` resource type before deleting rules, and re-enable recording after the rules have been deleted.<br>However, since deleting rules is an asynchronous process, it might take an hour or more to complete. During the time when recording is disabled for `AWS::Config::ResourceCompliance`, rule evaluations will not be recorded in the associated resource’s history.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteOrganizationConformancePack`
- CLI: `aws configservice delete-organization-conformance-pack`
- boto3: `delete_organization_conformance_pack` (client `config`)
- IAM actions: `config:DeleteOrganizationConformancePack`

Request (`DeleteOrganizationConformancePackRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationConformancePackName` | string | yes | length 1..128; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | The name of organization conformance pack that you want to delete. |

Response: none

Errors: [`NoSuchOrganizationConformancePackException`](shapes-1.md#nosuchorganizationconformancepackexception), [`OrganizationAccessDeniedException`](shapes-1.md#organizationaccessdeniedexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception)

### `DeletePendingAggregationRequest`

- Deletes pending authorization requests for a specified aggregator account in a specified region.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeletePendingAggregationRequest`
- CLI: `aws configservice delete-pending-aggregation-request`
- boto3: `delete_pending_aggregation_request` (client `config`)
- IAM actions: `config:DeletePendingAggregationRequest`

Request (`DeletePendingAggregationRequestRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequesterAccountId` | string | yes | pattern `^\d{12}$` | The 12-digit account ID of the account requesting to aggregate data. |
| `RequesterAwsRegion` | string | yes | length 1..64 | The region requesting to aggregate data. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `DeleteRemediationConfiguration`

- Deletes the remediation configuration.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteRemediationConfiguration`
- CLI: `aws configservice delete-remediation-configuration`
- boto3: `delete_remediation_configuration` (client `config`)
- IAM actions: `config:DeleteRemediationConfiguration`

Request (`DeleteRemediationConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | yes | length 1..128; pattern `\S` | The name of the Config rule for which you want to delete remediation configuration. |
| `ResourceType` | string | no |  | The type of a resource. |

Response (`DeleteRemediationConfigurationResponse`):

(no members)

Errors: [`InsufficientPermissionsException`](shapes-1.md#insufficientpermissionsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchRemediationConfigurationException`](shapes-1.md#nosuchremediationconfigurationexception), [`RemediationInProgressException`](shapes-2.md#remediationinprogressexception)

### `DeleteRemediationExceptions`

- Deletes one or more remediation exceptions mentioned in the resource keys.<br>Note:<br>Config generates a remediation exception when a problem occurs executing a remediation action to a specific resource. Remediation exceptions blocks auto-remediation until the exception is cleared.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteRemediationExceptions`
- CLI: `aws configservice delete-remediation-exceptions`
- boto3: `delete_remediation_exceptions` (client `config`)
- IAM actions: `config:DeleteRemediationExceptions`

Request (`DeleteRemediationExceptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | yes | length 1..128; pattern `\S` | The name of the Config rule for which you want to delete remediation exception configuration. |
| `ResourceKeys` | list<[RemediationExceptionResourceKey](shapes-2.md#remediationexceptionresourcekey)> | yes | length 1..100 | An exception list of resource exception keys to be processed with the current request. Config adds exception for each resource key. For example, Config adds 3 exceptions for 3 resource keys. |

Response (`DeleteRemediationExceptionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedBatches` | list<[FailedDeleteRemediationExceptionsBatch](shapes-2.md#faileddeleteremediationexceptionsbatch)> |  | Returns a list of failed delete remediation exceptions batch objects. Each object in the batch consists of a list of failed items and failure messages. |

Errors: [`NoSuchRemediationExceptionException`](shapes-1.md#nosuchremediationexceptionexception)

### `DeleteResourceConfig`

- Records the configuration state for a custom resource that has been deleted. This API records a new ConfigurationItem with a ResourceDeleted status. You can retrieve the ConfigurationItems recorded for this resource in your Config History.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteResourceConfig`
- CLI: `aws configservice delete-resource-config`
- boto3: `delete_resource_config` (client `config`)
- IAM actions: `config:DeleteResourceConfig`

Request (`DeleteResourceConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | yes | length 1..196 | The type of the resource. |
| `ResourceId` | string | yes | length 1..768 | Unique identifier of the resource. |

Response: none

Errors: [`NoRunningConfigurationRecorderException`](shapes-1.md#norunningconfigurationrecorderexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteRetentionConfiguration`

- Deletes the retention configuration.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteRetentionConfiguration`
- CLI: `aws configservice delete-retention-configuration`
- boto3: `delete_retention_configuration` (client `config`)
- IAM actions: `config:DeleteRetentionConfiguration`

Request (`DeleteRetentionConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetentionConfigurationName` | string | yes | length 1..256; pattern `^[\w\-]+$` | The name of the retention configuration to delete. |

Response: none

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchRetentionConfigurationException`](shapes-1.md#nosuchretentionconfigurationexception)

### `DeleteServiceLinkedConfigurationRecorder`

- Deletes an existing service-linked configuration recorder.<br>This operation does not delete the configuration information that was previously recorded. You will be able to access the previously recorded information by using the [GetResourceConfigHistory](https://docs.aws.amazon.com/config/latest/APIReference/API_GetResourceConfigHistory.html) operation, but you will not be able to access this information in the Config console until you have created a new service-linked configuration recorder for the same service.<br>Note:<br>The recording scope determines if you receive configuration items<br>The recording scope is set by the service that is linked to the configuration recorder and determines whether you receive configuration items (CIs) in the delivery channel. If the recording scope is internal, you will not receive CIs in the delivery channel.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteServiceLinkedConfigurationRecorder`
- CLI: `aws configservice delete-service-linked-configuration-recorder`
- boto3: `delete_service_linked_configuration_recorder` (client `config`)
- IAM actions: `config:DeleteServiceLinkedConfigurationRecorder`

Request (`DeleteServiceLinkedConfigurationRecorderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServicePrincipal` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The service principal of the Amazon Web Services service for the service-linked configuration recorder that you want to delete. This field is only supported for Amazon Web Services service principals. For third-party service-linked configuration recorders, use `Arn` instead. |
| `Arn` | string | no | length 1..1000 | The Amazon Resource Name (ARN) of the service-linked configuration recorder that you want to delete. For third-party service-linked configuration recorders, you must use `Arn`. You must specify exactly one of `Arn` or `ServicePrincipal`. |

Response (`DeleteServiceLinkedConfigurationRecorderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..1000 | The Amazon Resource Name (ARN) of the specified configuration recorder. |
| `Name` | string | length 1..256 | The name of the specified configuration recorder. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`NoSuchConfigurationRecorderException`](shapes-1.md#nosuchconfigurationrecorderexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteStoredQuery`

- Deletes the stored query for a single Amazon Web Services account and a single Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeleteStoredQuery`
- CLI: `aws configservice delete-stored-query`
- boto3: `delete_stored_query` (client `config`)
- IAM actions: `config:DeleteStoredQuery`

Request (`DeleteStoredQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The name of the query that you want to delete. |

Response (`DeleteStoredQueryResponse`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeliverConfigSnapshot`

- Schedules delivery of a configuration snapshot to the Amazon S3 bucket in the specified delivery channel. After the delivery has started, Config sends the following notifications using an Amazon SNS topic that you have specified.<br>- Notification of the start of the delivery.<br>- Notification of the completion of the delivery, if the delivery was successfully completed.<br>- Notification of delivery failure, if the delivery failed.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DeliverConfigSnapshot`
- CLI: `aws configservice deliver-config-snapshot`
- boto3: `deliver_config_snapshot` (client `config`)
- IAM actions: `config:DeliverConfigSnapshot`

Request (`DeliverConfigSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deliveryChannelName` | string | yes | length 1..256 | The name of the delivery channel through which the snapshot is delivered. |

Response (`DeliverConfigSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `configSnapshotId` | string |  | The ID of the snapshot that is being created. |

Errors: [`NoAvailableConfigurationRecorderException`](shapes-1.md#noavailableconfigurationrecorderexception), [`NoRunningConfigurationRecorderException`](shapes-1.md#norunningconfigurationrecorderexception), [`NoSuchDeliveryChannelException`](shapes-1.md#nosuchdeliverychannelexception)

### `DescribeAggregateComplianceByConfigRules`

- Returns a list of compliant and noncompliant rules with the number of resources for compliant and noncompliant rules. Does not display rules that do not have compliance results.<br>Note:<br>The results can return an empty result page, but if you have a `nextToken`, the results are displayed on the next page.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeAggregateComplianceByConfigRules`
- CLI: `aws configservice describe-aggregate-compliance-by-config-rules`
- boto3: `describe_aggregate_compliance_by_config_rules` (client `config`)
- IAM actions: `config:DescribeAggregateComplianceByConfigRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `Limit`

Request (`DescribeAggregateComplianceByConfigRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationAggregatorName` | string | yes | length 1..256; pattern `^[\w\-]+$` | The name of the configuration aggregator. |
| `Filters` | [ConfigRuleComplianceFilters](shapes-1.md#configrulecompliancefilters) | no |  | Filters the results by ConfigRuleComplianceFilters object. |
| `Limit` | integer | no | range 0..1000; model default `0` | The maximum number of evaluation results returned on each page. The default is maximum. If you specify 0, Config uses the default. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`DescribeAggregateComplianceByConfigRulesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AggregateComplianceByConfigRules` | list<[AggregateComplianceByConfigRule](shapes-1.md#aggregatecompliancebyconfigrule)> |  | Returns a list of AggregateComplianceByConfigRule object. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoSuchConfigurationAggregatorException`](shapes-1.md#nosuchconfigurationaggregatorexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeAggregateComplianceByConformancePacks`

- Returns a list of the existing and deleted conformance packs and their associated compliance status with the count of compliant and noncompliant Config rules within each conformance pack. Also returns the total rule count which includes compliant rules, noncompliant rules, and rules that cannot be evaluated due to insufficient data.<br>Note:<br>The results can return an empty result page, but if you have a `nextToken`, the results are displayed on the next page.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeAggregateComplianceByConformancePacks`
- CLI: `aws configservice describe-aggregate-compliance-by-conformance-packs`
- boto3: `describe_aggregate_compliance_by_conformance_packs` (client `config`)
- IAM actions: `config:DescribeAggregateComplianceByConformancePacks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AggregateComplianceByConformancePacks`, pageSize `Limit`

Request (`DescribeAggregateComplianceByConformancePacksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationAggregatorName` | string | yes | length 1..256; pattern `^[\w\-]+$` | The name of the configuration aggregator. |
| `Filters` | [AggregateConformancePackComplianceFilters](shapes-1.md#aggregateconformancepackcompliancefilters) | no |  | Filters the result by `AggregateConformancePackComplianceFilters` object. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of conformance packs compliance details returned on each page. The default is maximum. If you specify 0, Config uses the default. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`DescribeAggregateComplianceByConformancePacksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AggregateComplianceByConformancePacks` | list<[AggregateComplianceByConformancePack](shapes-1.md#aggregatecompliancebyconformancepack)> |  | Returns the `AggregateComplianceByConformancePack` object. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoSuchConfigurationAggregatorException`](shapes-1.md#nosuchconfigurationaggregatorexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeAggregationAuthorizations`

- Returns a list of authorizations granted to various aggregator accounts and regions.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeAggregationAuthorizations`
- CLI: `aws configservice describe-aggregation-authorizations`
- boto3: `describe_aggregation_authorizations` (client `config`)
- IAM actions: `config:DescribeAggregationAuthorizations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AggregationAuthorizations`, pageSize `Limit`

Request (`DescribeAggregationAuthorizationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of AggregationAuthorizations returned on each page. The default is maximum. If you specify 0, Config uses the default. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`DescribeAggregationAuthorizationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AggregationAuthorizations` | list<[AggregationAuthorization](shapes-1.md#aggregationauthorization)> |  | Returns a list of authorizations granted to various aggregator accounts and regions. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `DescribeComplianceByConfigRule`

- Indicates whether the specified Config rules are compliant. If a rule is noncompliant, this operation returns the number of Amazon Web Services resources that do not comply with the rule.<br>A rule is compliant if all of the evaluated resources comply with it. It is noncompliant if any of these resources do not comply.<br>If Config has no current evaluation results for the rule, it returns `INSUFFICIENT_DATA`. This result might indicate one of the following conditions:<br>- Config has never invoked an evaluation for the rule. To check whether it has, use the `DescribeConfigRuleEvaluationStatus` action to get the `LastSuccessfulInvocationTime` and `LastFailedInvocationTime`.<br>- The rule's Lambda function is failing to send evaluation results to Config. Verify that the role you assigned to your configuration recorder includes the `config:PutEvaluations` permission. If the rule is a custom rule, verify that the Lambda execution role includes the `config:PutEvaluations` permission.<br>- The rule's Lambda function has returned `NOT_APPLICABLE` for all evaluation results. This can occur if the resources were deleted or removed from the rule's scope.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeComplianceByConfigRule`
- CLI: `aws configservice describe-compliance-by-config-rule`
- boto3: `describe_compliance_by_config_rule` (client `config`)
- IAM actions: `config:DescribeComplianceByConfigRule`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `config:PutEvaluations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ComplianceByConfigRules`

Request (`DescribeComplianceByConfigRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleNames` | list<string> | no | length 0..25 | Specify one or more Config rule names to filter the results by rule. |
| `ComplianceTypes` | list<[ComplianceType](shapes-1.md#compliancetype)> | no | length 0..3 | Filters the results by compliance. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`DescribeComplianceByConfigRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ComplianceByConfigRules` | list<[ComplianceByConfigRule](shapes-1.md#compliancebyconfigrule)> |  | Indicates whether each of the specified Config rules is compliant. |
| `NextToken` | string |  | The string that you use in a subsequent request to get the next page of results in a paginated response. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchConfigRuleException`](shapes-1.md#nosuchconfigruleexception)

### `DescribeComplianceByResource`

- Indicates whether the specified Amazon Web Services resources are compliant. If a resource is noncompliant, this operation returns the number of Config rules that the resource does not comply with.<br>A resource is compliant if it complies with all the Config rules that evaluate it. It is noncompliant if it does not comply with one or more of these rules.<br>If Config has no current evaluation results for the resource, it returns `INSUFFICIENT_DATA`. This result might indicate one of the following conditions about the rules that evaluate the resource:<br>- Config has never invoked an evaluation for the rule. To check whether it has, use the `DescribeConfigRuleEvaluationStatus` action to get the `LastSuccessfulInvocationTime` and `LastFailedInvocationTime`.<br>- The rule's Lambda function is failing to send evaluation results to Config. Verify that the role that you assigned to your configuration recorder includes the `config:PutEvaluations` permission. If the rule is a custom rule, verify that the Lambda execution role includes the `config:PutEvaluations` permission.<br>- The rule's Lambda function has returned `NOT_APPLICABLE` for all evaluation results. This can occur if the resources were deleted or removed from the rule's scope.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeComplianceByResource`
- CLI: `aws configservice describe-compliance-by-resource`
- boto3: `describe_compliance_by_resource` (client `config`)
- IAM actions: `config:DescribeComplianceByResource`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `config:PutEvaluations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ComplianceByResources`, pageSize `Limit`

Request (`DescribeComplianceByResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no | length 1..256 | The types of Amazon Web Services resources for which you want compliance information (for example, `AWS::EC2::Instance`). For this operation, you can specify that the resource type is an Amazon Web Services account by specifying `AWS::::Account`. |
| `ResourceId` | string | no | length 1..768 | The ID of the Amazon Web Services resource for which you want compliance information. You can specify only one resource ID. If you specify a resource ID, you must also specify a type for `ResourceType`. |
| `ComplianceTypes` | list<[ComplianceType](shapes-1.md#compliancetype)> | no | length 0..3 | Filters the results by compliance. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of evaluation results returned on each page. The default is 10. You cannot specify a number greater than 100. If you specify 0, Config uses the default. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`DescribeComplianceByResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ComplianceByResources` | list<[ComplianceByResource](shapes-1.md#compliancebyresource)> |  | Indicates whether the specified Amazon Web Services resource complies with all of the Config rules that evaluate it. |
| `NextToken` | string |  | The string that you use in a subsequent request to get the next page of results in a paginated response. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `DescribeConfigRuleEvaluationStatus`

- Returns status information for each of your Config managed rules. The status includes information such as the last time Config invoked the rule, the last time Config failed to invoke the rule, and the related error for the last failure.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeConfigRuleEvaluationStatus`
- CLI: `aws configservice describe-config-rule-evaluation-status`
- boto3: `describe_config_rule_evaluation_status` (client `config`)
- IAM actions: `config:DescribeConfigRuleEvaluationStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConfigRulesEvaluationStatus`, pageSize `Limit`

Request (`DescribeConfigRuleEvaluationStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleNames` | list<string> | no | length 0..25 | The name of the Config managed rules for which you want status information. If you do not specify any names, Config returns status information for all Config managed rules that you use. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |
| `Limit` | integer | no | range 0..50; model default `0` | The number of rule evaluation results that you want returned.<br>This parameter is required if the rule limit for your account is more than the default of 1000 rules.<br>For information about requesting a rule limit increase, see [Config Limits](http://docs.aws.amazon.com/general/latest/gr/aws_service_limits.html#limits_config) in the Amazon Web Services General Reference Guide. |

Response (`DescribeConfigRuleEvaluationStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConfigRulesEvaluationStatus` | list<[ConfigRuleEvaluationStatus](shapes-1.md#configruleevaluationstatus)> |  | Status information about your Config managed rules. |
| `NextToken` | string |  | The string that you use in a subsequent request to get the next page of results in a paginated response. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchConfigRuleException`](shapes-1.md#nosuchconfigruleexception)

### `DescribeConfigRules`

- Returns details about your Config rules.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeConfigRules`
- CLI: `aws configservice describe-config-rules`
- boto3: `describe_config_rules` (client `config`)
- IAM actions: `config:DescribeConfigRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConfigRules`

Request (`DescribeConfigRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleNames` | list<string> | no | length 0..25 | The names of the Config rules for which you want details. If you do not specify any names, Config returns details for all your rules. |
| `Filters` | [DescribeConfigRulesFilters](shapes-2.md#describeconfigrulesfilters) | no |  | Returns a list of Detective or Proactive Config rules. By default, this API returns an unfiltered list. For more information on Detective or Proactive Config rules, see [Evaluation Mode](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config-rules.html) in the Config Developer Guide. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`DescribeConfigRulesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConfigRules` | list<[ConfigRule](shapes-2.md#configrule)> |  | The details about your Config rules. |
| `NextToken` | string |  | The string that you use in a subsequent request to get the next page of results in a paginated response. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchConfigRuleException`](shapes-1.md#nosuchconfigruleexception)

### `DescribeConfigurationAggregatorSourcesStatus`

- Returns status information for sources within an aggregator. The status includes information about the last time Config verified authorization between the source account and an aggregator account. In case of a failure, the status contains the related error code or message.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeConfigurationAggregatorSourcesStatus`
- CLI: `aws configservice describe-configuration-aggregator-sources-status`
- boto3: `describe_configuration_aggregator_sources_status` (client `config`)
- IAM actions: `config:DescribeConfigurationAggregatorSourcesStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AggregatedSourceStatusList`, pageSize `Limit`

Request (`DescribeConfigurationAggregatorSourcesStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationAggregatorName` | string | yes | length 1..256; pattern `^[\w\-]+$` | The name of the configuration aggregator. |
| `UpdateStatus` | list<[AggregatedSourceStatusType](shapes-1.md#aggregatedsourcestatustype)> | no | length 1.. | Filters the status type.<br>- Valid value FAILED indicates errors while moving data.<br>- Valid value SUCCEEDED indicates the data was successfully moved.<br>- Valid value OUTDATED indicates the data is not the most recent. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of AggregatorSourceStatus returned on each page. The default is maximum. If you specify 0, Config uses the default. |

Response (`DescribeConfigurationAggregatorSourcesStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AggregatedSourceStatusList` | list<[AggregatedSourceStatus](shapes-1.md#aggregatedsourcestatus)> |  | Returns an AggregatedSourceStatus object. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchConfigurationAggregatorException`](shapes-1.md#nosuchconfigurationaggregatorexception)

### `DescribeConfigurationAggregators`

- Returns the details of one or more configuration aggregators. If the configuration aggregator is not specified, this operation returns the details for all the configuration aggregators associated with the account.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeConfigurationAggregators`
- CLI: `aws configservice describe-configuration-aggregators`
- boto3: `describe_configuration_aggregators` (client `config`)
- IAM actions: `config:DescribeConfigurationAggregators`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConfigurationAggregators`, pageSize `Limit`

Request (`DescribeConfigurationAggregatorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationAggregatorNames` | list<string> | no | length 0..10 | The name of the configuration aggregators. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of configuration aggregators returned on each page. The default is maximum. If you specify 0, Config uses the default. |

Response (`DescribeConfigurationAggregatorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConfigurationAggregators` | list<[ConfigurationAggregator](shapes-1.md#configurationaggregator)> |  | Returns a ConfigurationAggregators object. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchConfigurationAggregatorException`](shapes-1.md#nosuchconfigurationaggregatorexception)

### `DescribeConfigurationRecorderStatus`

- Returns the current status of the configuration recorder you specify as well as the status of the last recording event for the configuration recorders.<br>For a detailed status of recording events over time, add your Config events to Amazon CloudWatch metrics and use CloudWatch metrics.<br>If a configuration recorder is not specified, this operation returns the status for the customer managed configuration recorder configured for the account, if applicable.<br>Note:<br>When making a request to this operation, you can only specify one configuration recorder.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeConfigurationRecorderStatus`
- CLI: `aws configservice describe-configuration-recorder-status`
- boto3: `describe_configuration_recorder_status` (client `config`)
- IAM actions: `config:DescribeConfigurationRecorderStatus`

Request (`DescribeConfigurationRecorderStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationRecorderNames` | list<string> | no |  | The name of the configuration recorder. If the name is not specified, the operation returns the status for the customer managed configuration recorder configured for the account, if applicable.<br>Note:<br>When making a request to this operation, you can only specify one configuration recorder. |
| `ServicePrincipal` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | For service-linked configuration recorders, you can use the service principal of the linked Amazon Web Services service to specify the configuration recorder. This field is only supported for Amazon Web Services service principals. For third-party service-linked configuration recorders, use `Arn` instead. |
| `Arn` | string | no | length 1..1000 | The Amazon Resource Name (ARN) of the configuration recorder that you want to specify. |

Response (`DescribeConfigurationRecorderStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConfigurationRecordersStatus` | list<[ConfigurationRecorderStatus](shapes-2.md#configurationrecorderstatus)> |  | A list that contains status of the specified recorders. |

Errors: [`NoSuchConfigurationRecorderException`](shapes-1.md#nosuchconfigurationrecorderexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeConfigurationRecorders`

- Returns details for the configuration recorder you specify.<br>If a configuration recorder is not specified, this operation returns details for the customer managed configuration recorder configured for the account, if applicable.<br>Note:<br>When making a request to this operation, you can only specify one configuration recorder.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeConfigurationRecorders`
- CLI: `aws configservice describe-configuration-recorders`
- boto3: `describe_configuration_recorders` (client `config`)
- IAM actions: `config:DescribeConfigurationRecorders`

Request (`DescribeConfigurationRecordersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationRecorderNames` | list<string> | no |  | A list of names of the configuration recorders that you want to specify.<br>Note:<br>When making a request to this operation, you can only specify one configuration recorder. |
| `ServicePrincipal` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | For service-linked configuration recorders, you can use the service principal of the linked Amazon Web Services service to specify the configuration recorder. This field is only supported for Amazon Web Services service principals. For third-party service-linked configuration recorders, use `Arn` instead. |
| `Arn` | string | no | length 1..1000 | The Amazon Resource Name (ARN) of the configuration recorder that you want to specify. |

Response (`DescribeConfigurationRecordersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConfigurationRecorders` | list<[ConfigurationRecorder](shapes-2.md#configurationrecorder)> |  | A list that contains the descriptions of the specified configuration recorders. |

Errors: [`NoSuchConfigurationRecorderException`](shapes-1.md#nosuchconfigurationrecorderexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeConformancePackCompliance`

- Returns compliance details for each rule in that conformance pack.<br>Note:<br>You must provide exact rule names.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeConformancePackCompliance`
- CLI: `aws configservice describe-conformance-pack-compliance`
- boto3: `describe_conformance_pack_compliance` (client `config`)
- IAM actions: `config:DescribeConformancePackCompliance`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConformancePackRuleComplianceList`, pageSize `Limit`

Request (`DescribeConformancePackComplianceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConformancePackName` | string | yes | length 1..256; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | Name of the conformance pack. |
| `Filters` | [ConformancePackComplianceFilters](shapes-1.md#conformancepackcompliancefilters) | no |  | A `ConformancePackComplianceFilters` object. |
| `Limit` | integer | no | range 0..1000; model default `0` | The maximum number of Config rules within a conformance pack are returned on each page. |
| `NextToken` | string | no |  | The `nextToken` string returned in a previous request that you use to request the next page of results in a paginated response. |

Response (`DescribeConformancePackComplianceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConformancePackName` | string | length 1..256; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | Name of the conformance pack. |
| `ConformancePackRuleComplianceList` | list<[ConformancePackRuleCompliance](shapes-1.md#conformancepackrulecompliance)> | length 0..1000 | Returns a list of `ConformancePackRuleCompliance` objects. |
| `NextToken` | string |  | The `nextToken` string returned in a previous request that you use to request the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchConfigRuleInConformancePackException`](shapes-1.md#nosuchconfigruleinconformancepackexception), [`NoSuchConformancePackException`](shapes-1.md#nosuchconformancepackexception)

### `DescribeConformancePackStatus`

- Provides one or more conformance packs deployment status.<br>Note:<br>If there are no conformance packs then you will see an empty result.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeConformancePackStatus`
- CLI: `aws configservice describe-conformance-pack-status`
- boto3: `describe_conformance_pack_status` (client `config`)
- IAM actions: `config:DescribeConformancePackStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConformancePackStatusDetails`, pageSize `Limit`

Request (`DescribeConformancePackStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConformancePackNames` | list<string> | no | length 0..25 | Comma-separated list of conformance pack names. |
| `Filters` | [DescribeConformancePacksFilters](shapes-1.md#describeconformancepacksfilters) | no |  | Returns a filtered list of custom or managed conformance pack statuses. By default, if the filter is not defined, Config returns details for all your conformance packs. |
| `Limit` | integer | no | range 0..20; model default `0` | The maximum number of conformance packs status returned on each page. |
| `NextToken` | string | no |  | The `nextToken` string returned in a previous request that you use to request the next page of results in a paginated response. |

Response (`DescribeConformancePackStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConformancePackStatusDetails` | list<[ConformancePackStatusDetail](shapes-1.md#conformancepackstatusdetail)> | length 0..25 | A list of `ConformancePackStatusDetail` objects. |
| `NextToken` | string |  | The `nextToken` string returned in a previous request that you use to request the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `DescribeConformancePacks`

- Returns a list of one or more conformance packs.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeConformancePacks`
- CLI: `aws configservice describe-conformance-packs`
- boto3: `describe_conformance_packs` (client `config`)
- IAM actions: `config:DescribeConformancePacks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConformancePackDetails`, pageSize `Limit`

Request (`DescribeConformancePacksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConformancePackNames` | list<string> | no | length 0..25 | Comma-separated list of conformance pack names for which you want details. If you do not specify any names, Config returns details for all your conformance packs. |
| `Filters` | [DescribeConformancePacksFilters](shapes-1.md#describeconformancepacksfilters) | no |  | Returns a filtered list of custom or managed conformance packs. By default, if the filter is not defined, Config returns details for all your conformance packs. |
| `Limit` | integer | no | range 0..20; model default `0` | The maximum number of conformance packs returned on each page. |
| `NextToken` | string | no |  | The `nextToken` string returned in a previous request that you use to request the next page of results in a paginated response. |

Response (`DescribeConformancePacksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConformancePackDetails` | list<[ConformancePackDetail](shapes-3.md#conformancepackdetail)> | length 0..25 | Returns a list of `ConformancePackDetail` objects. |
| `NextToken` | string |  | The `nextToken` string returned in a previous request that you use to request the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchConformancePackException`](shapes-1.md#nosuchconformancepackexception)

### `DescribeDeliveryChannelStatus`

- Returns the current status of the specified delivery channel. If a delivery channel is not specified, this operation returns the current status of all delivery channels associated with the account.<br>Note:<br>Currently, you can specify only one delivery channel per region in your account.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeDeliveryChannelStatus`
- CLI: `aws configservice describe-delivery-channel-status`
- boto3: `describe_delivery_channel_status` (client `config`)
- IAM actions: `config:DescribeDeliveryChannelStatus`

Request (`DescribeDeliveryChannelStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryChannelNames` | list<string> | no |  | A list of delivery channel names. |

Response (`DescribeDeliveryChannelStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeliveryChannelsStatus` | list<[DeliveryChannelStatus](shapes-1.md#deliverychannelstatus)> |  | A list that contains the status of a specified delivery channel. |

Errors: [`NoSuchDeliveryChannelException`](shapes-1.md#nosuchdeliverychannelexception)

### `DescribeDeliveryChannels`

- Returns details about the specified delivery channel. If a delivery channel is not specified, this operation returns the details of all delivery channels associated with the account.<br>Note:<br>Currently, you can specify only one delivery channel per region in your account.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeDeliveryChannels`
- CLI: `aws configservice describe-delivery-channels`
- boto3: `describe_delivery_channels` (client `config`)
- IAM actions: `config:DescribeDeliveryChannels`

Request (`DescribeDeliveryChannelsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryChannelNames` | list<string> | no |  | A list of delivery channel names. |

Response (`DescribeDeliveryChannelsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeliveryChannels` | list<[DeliveryChannel](shapes-1.md#deliverychannel)> |  | A list that contains the descriptions of the specified delivery channel. |

Errors: [`NoSuchDeliveryChannelException`](shapes-1.md#nosuchdeliverychannelexception)

### `DescribeOrganizationConfigRuleStatuses`

- Provides organization Config rule deployment status for an organization.<br>Note:<br>The status is not considered successful until organization Config rule is successfully deployed in all the member accounts with an exception of excluded accounts.<br>When you specify the limit and the next token, you receive a paginated response. Limit and next token are not applicable if you specify organization Config rule names. It is only applicable, when you request all the organization Config rules.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeOrganizationConfigRuleStatuses`
- CLI: `aws configservice describe-organization-config-rule-statuses`
- boto3: `describe_organization_config_rule_statuses` (client `config`)
- IAM actions: `config:DescribeOrganizationConfigRuleStatuses`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `OrganizationConfigRuleStatuses`, pageSize `Limit`

Request (`DescribeOrganizationConfigRuleStatusesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationConfigRuleNames` | list<string> | no | length 0..25 | The names of organization Config rules for which you want status details. If you do not specify any names, Config returns details for all your organization Config rules. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of `OrganizationConfigRuleStatuses` returned on each page. If you do no specify a number, Config uses the default. The default is 100. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`DescribeOrganizationConfigRuleStatusesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationConfigRuleStatuses` | list<[OrganizationConfigRuleStatus](shapes-2.md#organizationconfigrulestatus)> |  | A list of `OrganizationConfigRuleStatus` objects. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoSuchOrganizationConfigRuleException`](shapes-1.md#nosuchorganizationconfigruleexception), [`OrganizationAccessDeniedException`](shapes-1.md#organizationaccessdeniedexception)

### `DescribeOrganizationConfigRules`

- Returns a list of organization Config rules.<br>Note:<br>When you specify the limit and the next token, you receive a paginated response.<br>Limit and next token are not applicable if you specify organization Config rule names. It is only applicable, when you request all the organization Config rules.<br>For accounts within an organization<br>If you deploy an organizational rule or conformance pack in an organization administrator account, and then establish a delegated administrator and deploy an organizational rule or conformance pack in the delegated administrator account, you won't be able to see the organizational rule or conformance pack in the organization administrator account from the delegated administrator account or see the organizational rule or conformance pack in the delegated administrator account from organization administrator account. The `DescribeOrganizationConfigRules` and `DescribeOrganizationConformancePacks` APIs can only see and interact with the organization-related resource that were deployed from within the account calling those APIs.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeOrganizationConfigRules`
- CLI: `aws configservice describe-organization-config-rules`
- boto3: `describe_organization_config_rules` (client `config`)
- IAM actions: `config:DescribeOrganizationConfigRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `OrganizationConfigRules`, pageSize `Limit`

Request (`DescribeOrganizationConfigRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationConfigRuleNames` | list<string> | no | length 0..25 | The names of organization Config rules for which you want details. If you do not specify any names, Config returns details for all your organization Config rules. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of organization Config rules returned on each page. If you do no specify a number, Config uses the default. The default is 100. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`DescribeOrganizationConfigRulesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationConfigRules` | list<[OrganizationConfigRule](shapes-1.md#organizationconfigrule)> |  | Returns a list of `OrganizationConfigRule` objects. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoSuchOrganizationConfigRuleException`](shapes-1.md#nosuchorganizationconfigruleexception), [`OrganizationAccessDeniedException`](shapes-1.md#organizationaccessdeniedexception)

### `DescribeOrganizationConformancePackStatuses`

- Provides organization conformance pack deployment status for an organization.<br>Note:<br>The status is not considered successful until organization conformance pack is successfully deployed in all the member accounts with an exception of excluded accounts.<br>When you specify the limit and the next token, you receive a paginated response. Limit and next token are not applicable if you specify organization conformance pack names. They are only applicable, when you request all the organization conformance packs.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeOrganizationConformancePackStatuses`
- CLI: `aws configservice describe-organization-conformance-pack-statuses`
- boto3: `describe_organization_conformance_pack_statuses` (client `config`)
- IAM actions: `config:DescribeOrganizationConformancePackStatuses`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `OrganizationConformancePackStatuses`, pageSize `Limit`

Request (`DescribeOrganizationConformancePackStatusesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationConformancePackNames` | list<string> | no | length 0..25 | The names of organization conformance packs for which you want status details. If you do not specify any names, Config returns details for all your organization conformance packs. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of OrganizationConformancePackStatuses returned on each page. If you do no specify a number, Config uses the default. The default is 100. |
| `NextToken` | string | no |  | The nextToken string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`DescribeOrganizationConformancePackStatusesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationConformancePackStatuses` | list<[OrganizationConformancePackStatus](shapes-2.md#organizationconformancepackstatus)> |  | A list of `OrganizationConformancePackStatus` objects. |
| `NextToken` | string |  | The nextToken string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoSuchOrganizationConformancePackException`](shapes-1.md#nosuchorganizationconformancepackexception), [`OrganizationAccessDeniedException`](shapes-1.md#organizationaccessdeniedexception)

### `DescribeOrganizationConformancePacks`

- Returns a list of organization conformance packs.<br>Note:<br>When you specify the limit and the next token, you receive a paginated response.<br>Limit and next token are not applicable if you specify organization conformance packs names. They are only applicable, when you request all the organization conformance packs.<br>For accounts within an organization<br>If you deploy an organizational rule or conformance pack in an organization administrator account, and then establish a delegated administrator and deploy an organizational rule or conformance pack in the delegated administrator account, you won't be able to see the organizational rule or conformance pack in the organization administrator account from the delegated administrator account or see the organizational rule or conformance pack in the delegated administrator account from organization administrator account. The `DescribeOrganizationConfigRules` and `DescribeOrganizationConformancePacks` APIs can only see and interact with the organization-related resource that were deployed from within the account calling those APIs.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeOrganizationConformancePacks`
- CLI: `aws configservice describe-organization-conformance-packs`
- boto3: `describe_organization_conformance_packs` (client `config`)
- IAM actions: `config:DescribeOrganizationConformancePacks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `OrganizationConformancePacks`, pageSize `Limit`

Request (`DescribeOrganizationConformancePacksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationConformancePackNames` | list<string> | no | length 0..25 | The name that you assign to an organization conformance pack. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of organization config packs returned on each page. If you do no specify a number, Config uses the default. The default is 100. |
| `NextToken` | string | no |  | The nextToken string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`DescribeOrganizationConformancePacksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationConformancePacks` | list<[OrganizationConformancePack](shapes-1.md#organizationconformancepack)> |  | Returns a list of OrganizationConformancePacks objects. |
| `NextToken` | string |  | The nextToken string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoSuchOrganizationConformancePackException`](shapes-1.md#nosuchorganizationconformancepackexception), [`OrganizationAccessDeniedException`](shapes-1.md#organizationaccessdeniedexception)

### `DescribePendingAggregationRequests`

- Returns a list of all pending aggregation requests.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribePendingAggregationRequests`
- CLI: `aws configservice describe-pending-aggregation-requests`
- boto3: `describe_pending_aggregation_requests` (client `config`)
- IAM actions: `config:DescribePendingAggregationRequests`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PendingAggregationRequests`, pageSize `Limit`

Request (`DescribePendingAggregationRequestsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Limit` | integer | no | range 0..20; model default `0` | The maximum number of evaluation results returned on each page. The default is maximum. If you specify 0, Config uses the default. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`DescribePendingAggregationRequestsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PendingAggregationRequests` | list<[PendingAggregationRequest](shapes-2.md#pendingaggregationrequest)> |  | Returns a PendingAggregationRequests object. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `DescribeRemediationConfigurations`

- Returns the details of one or more remediation configurations.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeRemediationConfigurations`
- CLI: `aws configservice describe-remediation-configurations`
- boto3: `describe_remediation_configurations` (client `config`)
- IAM actions: `config:DescribeRemediationConfigurations`

Request (`DescribeRemediationConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleNames` | list<string> | yes | length 0..25 | A list of Config rule names of remediation configurations for which you want details. |

Response (`DescribeRemediationConfigurationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RemediationConfigurations` | list<[RemediationConfiguration](shapes-2.md#remediationconfiguration)> | length 0..25 | Returns a remediation configuration object. |

### `DescribeRemediationExceptions`

- Returns the details of one or more remediation exceptions. A detailed view of a remediation exception for a set of resources that includes an explanation of an exception and the time when the exception will be deleted. When you specify the limit and the next token, you receive a paginated response.<br>Note:<br>Config generates a remediation exception when a problem occurs executing a remediation action to a specific resource. Remediation exceptions blocks auto-remediation until the exception is cleared.<br>When you specify the limit and the next token, you receive a paginated response.<br>Limit and next token are not applicable if you request resources in batch. It is only applicable, when you request all resources.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeRemediationExceptions`
- CLI: `aws configservice describe-remediation-exceptions`
- boto3: `describe_remediation_exceptions` (client `config`)
- IAM actions: `config:DescribeRemediationExceptions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `Limit`

Request (`DescribeRemediationExceptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | yes | length 1..128; pattern `\S` | The name of the Config rule. |
| `ResourceKeys` | list<[RemediationExceptionResourceKey](shapes-2.md#remediationexceptionresourcekey)> | no | length 1..100 | An exception list of resource exception keys to be processed with the current request. Config adds exception for each resource key. For example, Config adds 3 exceptions for 3 resource keys. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of RemediationExceptionResourceKey returned on each page. The default is 25. If you specify 0, Config uses the default. |
| `NextToken` | string | no |  | The `nextToken` string returned in a previous request that you use to request the next page of results in a paginated response. |

Response (`DescribeRemediationExceptionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RemediationExceptions` | list<[RemediationException](shapes-2.md#remediationexception)> | length 0..25 | Returns a list of remediation exception objects. |
| `NextToken` | string |  | The `nextToken` string returned in a previous request that you use to request the next page of results in a paginated response. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `DescribeRemediationExecutionStatus`

- Provides a detailed view of a Remediation Execution for a set of resources including state, timestamps for when steps for the remediation execution occur, and any error messages for steps that have failed. When you specify the limit and the next token, you receive a paginated response.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeRemediationExecutionStatus`
- CLI: `aws configservice describe-remediation-execution-status`
- boto3: `describe_remediation_execution_status` (client `config`)
- IAM actions: `config:DescribeRemediationExecutionStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RemediationExecutionStatuses`, pageSize `Limit`

Request (`DescribeRemediationExecutionStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | yes | length 1..128; pattern `\S` | The name of the Config rule. |
| `ResourceKeys` | list<[ResourceKey](shapes-2.md#resourcekey)> | no | length 1..100 | A list of resource keys to be processed with the current request. Each element in the list consists of the resource type and resource ID. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of RemediationExecutionStatuses returned on each page. The default is maximum. If you specify 0, Config uses the default. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`DescribeRemediationExecutionStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RemediationExecutionStatuses` | list<[RemediationExecutionStatus](shapes-2.md#remediationexecutionstatus)> |  | Returns a list of remediation execution statuses objects. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchRemediationConfigurationException`](shapes-1.md#nosuchremediationconfigurationexception)

### `DescribeRetentionConfigurations`

- Returns the details of one or more retention configurations. If the retention configuration name is not specified, this operation returns the details for all the retention configurations for that account.<br>Note:<br>Currently, Config supports only one retention configuration per region in your account.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DescribeRetentionConfigurations`
- CLI: `aws configservice describe-retention-configurations`
- boto3: `describe_retention_configurations` (client `config`)
- IAM actions: `config:DescribeRetentionConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RetentionConfigurations`

Request (`DescribeRetentionConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetentionConfigurationNames` | list<string> | no | length 0..1 | A list of names of retention configurations for which you want details. If you do not specify a name, Config returns details for all the retention configurations for that account.<br>Note:<br>Currently, Config supports only one retention configuration per region in your account. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`DescribeRetentionConfigurationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RetentionConfigurations` | list<[RetentionConfiguration](shapes-2.md#retentionconfiguration)> |  | Returns a retention configuration object. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchRetentionConfigurationException`](shapes-1.md#nosuchretentionconfigurationexception)

### `DisassociateResourceTypes`

- Removes all resource types specified in the `ResourceTypes` list from the [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html) of configuration recorder and excludes these resource types when recording.<br>For this operation, the configuration recorder must use a [RecordingStrategy](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingStrategy.html) that is either `INCLUSION_BY_RESOURCE_TYPES` or `EXCLUSION_BY_RESOURCE_TYPES`.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.DisassociateResourceTypes`
- CLI: `aws configservice disassociate-resource-types`
- boto3: `disassociate_resource_types` (client `config`)
- IAM actions: `config:DisassociateResourceTypes`

Request (`DisassociateResourceTypesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationRecorderArn` | string | yes | length 1..1000 | The Amazon Resource Name (ARN) of the specified configuration recorder. |
| `ResourceTypes` | list<[ResourceType](shapes-2.md#resourcetype)> | yes |  | The list of resource types you want to remove from the recording group of the specified configuration recorder. |

Response (`DisassociateResourceTypesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConfigurationRecorder` | [ConfigurationRecorder](shapes-2.md#configurationrecorder) |  |  |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`NoSuchConfigurationRecorderException`](shapes-1.md#nosuchconfigurationrecorderexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAggregateComplianceDetailsByConfigRule`

- Returns the evaluation results for the specified Config rule for a specific resource in a rule. The results indicate which Amazon Web Services resources were evaluated by the rule, when each resource was last evaluated, and whether each resource complies with the rule.<br>Note:<br>The results can return an empty result page. But if you have a `nextToken`, the results are displayed on the next page.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetAggregateComplianceDetailsByConfigRule`
- CLI: `aws configservice get-aggregate-compliance-details-by-config-rule`
- boto3: `get_aggregate_compliance_details_by_config_rule` (client `config`)
- IAM actions: `config:GetAggregateComplianceDetailsByConfigRule`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AggregateEvaluationResults`, pageSize `Limit`

Request (`GetAggregateComplianceDetailsByConfigRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationAggregatorName` | string | yes | length 1..256; pattern `^[\w\-]+$` | The name of the configuration aggregator. |
| `ConfigRuleName` | string | yes | length 1..128; pattern `\S` | The name of the Config rule for which you want compliance information. |
| `AccountId` | string | yes | pattern `^\d{12}$` | The 12-digit account ID of the source account. |
| `AwsRegion` | string | yes | length 1..64 | The source region from where the data is aggregated. |
| `ComplianceType` | [ComplianceType](shapes-1.md#compliancetype) | no |  | The resource compliance status.<br>Note:<br>For the `GetAggregateComplianceDetailsByConfigRuleRequest` data type, Config supports only the `COMPLIANT` and `NON_COMPLIANT`. Config does not support the `NOT_APPLICABLE` and `INSUFFICIENT_DATA` values. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of evaluation results returned on each page. The default is 50. You cannot specify a number greater than 100. If you specify 0, Config uses the default. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`GetAggregateComplianceDetailsByConfigRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AggregateEvaluationResults` | list<[AggregateEvaluationResult](shapes-1.md#aggregateevaluationresult)> |  | Returns an AggregateEvaluationResults object. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoSuchConfigurationAggregatorException`](shapes-1.md#nosuchconfigurationaggregatorexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAggregateConfigRuleComplianceSummary`

- Returns the number of compliant and noncompliant rules for one or more accounts and regions in an aggregator.<br>Note:<br>The results can return an empty result page, but if you have a nextToken, the results are displayed on the next page.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetAggregateConfigRuleComplianceSummary`
- CLI: `aws configservice get-aggregate-config-rule-compliance-summary`
- boto3: `get_aggregate_config_rule_compliance_summary` (client `config`)
- IAM actions: `config:GetAggregateConfigRuleComplianceSummary`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `Limit`

Request (`GetAggregateConfigRuleComplianceSummaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationAggregatorName` | string | yes | length 1..256; pattern `^[\w\-]+$` | The name of the configuration aggregator. |
| `Filters` | [ConfigRuleComplianceSummaryFilters](shapes-1.md#configrulecompliancesummaryfilters) | no |  | Filters the results based on the ConfigRuleComplianceSummaryFilters object. |
| `GroupByKey` | [ConfigRuleComplianceSummaryGroupKey](shapes-1.md#configrulecompliancesummarygroupkey) | no |  | Groups the result based on ACCOUNT_ID or AWS_REGION. |
| `Limit` | integer | no | range 0..1000; model default `0` | The maximum number of evaluation results returned on each page. The default is 1000. You cannot specify a number greater than 1000. If you specify 0, Config uses the default. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`GetAggregateConfigRuleComplianceSummaryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GroupByKey` | string | length 1..256 | Groups the result based on ACCOUNT_ID or AWS_REGION. |
| `AggregateComplianceCounts` | list<[AggregateComplianceCount](shapes-1.md#aggregatecompliancecount)> |  | Returns a list of AggregateComplianceCounts object. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoSuchConfigurationAggregatorException`](shapes-1.md#nosuchconfigurationaggregatorexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAggregateConformancePackComplianceSummary`

- Returns the count of compliant and noncompliant conformance packs across all Amazon Web Services accounts and Amazon Web Services Regions in an aggregator. You can filter based on Amazon Web Services account ID or Amazon Web Services Region.<br>Note:<br>The results can return an empty result page, but if you have a nextToken, the results are displayed on the next page.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetAggregateConformancePackComplianceSummary`
- CLI: `aws configservice get-aggregate-conformance-pack-compliance-summary`
- boto3: `get_aggregate_conformance_pack_compliance_summary` (client `config`)
- IAM actions: `config:GetAggregateConformancePackComplianceSummary`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `Limit`

Request (`GetAggregateConformancePackComplianceSummaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationAggregatorName` | string | yes | length 1..256; pattern `^[\w\-]+$` | The name of the configuration aggregator. |
| `Filters` | [AggregateConformancePackComplianceSummaryFilters](shapes-1.md#aggregateconformancepackcompliancesummaryfilters) | no |  | Filters the results based on the `AggregateConformancePackComplianceSummaryFilters` object. |
| `GroupByKey` | [AggregateConformancePackComplianceSummaryGroupKey](shapes-1.md#aggregateconformancepackcompliancesummarygroupkey) | no |  | Groups the result based on Amazon Web Services account ID or Amazon Web Services Region. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of results returned on each page. The default is maximum. If you specify 0, Config uses the default. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`GetAggregateConformancePackComplianceSummaryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AggregateConformancePackComplianceSummaries` | list<[AggregateConformancePackComplianceSummary](shapes-1.md#aggregateconformancepackcompliancesummary)> |  | Returns a list of `AggregateConformancePackComplianceSummary` object. |
| `GroupByKey` | string | length 1..256 | Groups the result based on Amazon Web Services account ID or Amazon Web Services Region. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoSuchConfigurationAggregatorException`](shapes-1.md#nosuchconfigurationaggregatorexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAggregateDiscoveredResourceCounts`

- Returns the resource counts across accounts and regions that are present in your Config aggregator. You can request the resource counts by providing filters and GroupByKey.<br>For example, if the input contains accountID 12345678910 and region us-east-1 in filters, the API returns the count of resources in account ID 12345678910 and region us-east-1. If the input contains ACCOUNT_ID as a GroupByKey, the API returns resource counts for all source accounts that are present in your aggregator.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetAggregateDiscoveredResourceCounts`
- CLI: `aws configservice get-aggregate-discovered-resource-counts`
- boto3: `get_aggregate_discovered_resource_counts` (client `config`)
- IAM actions: `config:GetAggregateDiscoveredResourceCounts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `Limit`

Request (`GetAggregateDiscoveredResourceCountsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationAggregatorName` | string | yes | length 1..256; pattern `^[\w\-]+$` | The name of the configuration aggregator. |
| `Filters` | [ResourceCountFilters](shapes-2.md#resourcecountfilters) | no |  | Filters the results based on the `ResourceCountFilters` object. |
| `GroupByKey` | [ResourceCountGroupKey](shapes-2.md#resourcecountgroupkey) | no |  | The key to group the resource counts. |
| `Limit` | integer | no | range 0..1000; model default `0` | The maximum number of GroupedResourceCount objects returned on each page. The default is 1000. You cannot specify a number greater than 1000. If you specify 0, Config uses the default. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`GetAggregateDiscoveredResourceCountsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TotalDiscoveredResources` | long | model default `0` | The total number of resources that are present in an aggregator with the filters that you provide. |
| `GroupByKey` | string | length 1..256 | The key passed into the request object. If `GroupByKey` is not provided, the result will be empty. |
| `GroupedResourceCounts` | list<[GroupedResourceCount](shapes-1.md#groupedresourcecount)> |  | Returns a list of GroupedResourceCount objects. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoSuchConfigurationAggregatorException`](shapes-1.md#nosuchconfigurationaggregatorexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetAggregateResourceConfig`

- Returns configuration item that is aggregated for your specific resource in a specific source account and region.<br>Note:<br>The API does not return results for deleted resources.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetAggregateResourceConfig`
- CLI: `aws configservice get-aggregate-resource-config`
- boto3: `get_aggregate_resource_config` (client `config`)
- IAM actions: `config:GetAggregateResourceConfig`

Request (`GetAggregateResourceConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationAggregatorName` | string | yes | length 1..256; pattern `^[\w\-]+$` | The name of the configuration aggregator. |
| `ResourceIdentifier` | [AggregateResourceIdentifier](shapes-2.md#aggregateresourceidentifier) | yes |  | An object that identifies aggregate resource. |

Response (`GetAggregateResourceConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConfigurationItem` | [ConfigurationItem](shapes-2.md#configurationitem) |  | Returns a `ConfigurationItem` object. |

Errors: [`NoSuchConfigurationAggregatorException`](shapes-1.md#nosuchconfigurationaggregatorexception), [`OversizedConfigurationItemException`](shapes-2.md#oversizedconfigurationitemexception), [`ResourceNotDiscoveredException`](shapes-2.md#resourcenotdiscoveredexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetComplianceDetailsByConfigRule`

- Returns the evaluation results for the specified Config rule. The results indicate which Amazon Web Services resources were evaluated by the rule, when each resource was last evaluated, and whether each resource complies with the rule.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetComplianceDetailsByConfigRule`
- CLI: `aws configservice get-compliance-details-by-config-rule`
- boto3: `get_compliance_details_by_config_rule` (client `config`)
- IAM actions: `config:GetComplianceDetailsByConfigRule`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EvaluationResults`, pageSize `Limit`

Request (`GetComplianceDetailsByConfigRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | yes | length 1..64 | The name of the Config rule for which you want compliance information. |
| `ComplianceTypes` | list<[ComplianceType](shapes-1.md#compliancetype)> | no | length 0..3 | Filters the results by compliance.<br>`INSUFFICIENT_DATA` is a valid `ComplianceType` that is returned when an Config rule cannot be evaluated. However, `INSUFFICIENT_DATA` cannot be used as a `ComplianceType` for filtering results. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of evaluation results returned on each page. The default is 10. You cannot specify a number greater than 100. If you specify 0, Config uses the default. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`GetComplianceDetailsByConfigRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EvaluationResults` | list<[EvaluationResult](shapes-1.md#evaluationresult)> |  | Indicates whether the Amazon Web Services resource complies with the specified Config rule. |
| `NextToken` | string |  | The string that you use in a subsequent request to get the next page of results in a paginated response. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchConfigRuleException`](shapes-1.md#nosuchconfigruleexception)

### `GetComplianceDetailsByResource`

- Returns the evaluation results for the specified Amazon Web Services resource. The results indicate which Config rules were used to evaluate the resource, when each rule was last invoked, and whether the resource complies with each rule.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetComplianceDetailsByResource`
- CLI: `aws configservice get-compliance-details-by-resource`
- boto3: `get_compliance_details_by_resource` (client `config`)
- IAM actions: `config:GetComplianceDetailsByResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EvaluationResults`

Request (`GetComplianceDetailsByResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no | length 1..256 | The type of the Amazon Web Services resource for which you want compliance information. |
| `ResourceId` | string | no | length 1..768 | The ID of the Amazon Web Services resource for which you want compliance information. |
| `ComplianceTypes` | list<[ComplianceType](shapes-1.md#compliancetype)> | no | length 0..3 | Filters the results by compliance.<br>`INSUFFICIENT_DATA` is a valid `ComplianceType` that is returned when an Config rule cannot be evaluated. However, `INSUFFICIENT_DATA` cannot be used as a `ComplianceType` for filtering results. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |
| `ResourceEvaluationId` | string | no | length 1..128 | The unique ID of Amazon Web Services resource execution for which you want to retrieve evaluation results.<br>Note:<br>You need to only provide either a `ResourceEvaluationID` or a `ResourceID`and `ResourceType`. |

Response (`GetComplianceDetailsByResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EvaluationResults` | list<[EvaluationResult](shapes-1.md#evaluationresult)> |  | Indicates whether the specified Amazon Web Services resource complies each Config rule. |
| `NextToken` | string |  | The string that you use in a subsequent request to get the next page of results in a paginated response. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `GetComplianceSummaryByConfigRule`

- Returns the number of Config rules that are compliant and noncompliant, up to a maximum of 25 for each.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetComplianceSummaryByConfigRule`
- CLI: `aws configservice get-compliance-summary-by-config-rule`
- boto3: `get_compliance_summary_by_config_rule` (client `config`)
- IAM actions: `config:GetComplianceSummaryByConfigRule`

Request: none

Response (`GetComplianceSummaryByConfigRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ComplianceSummary` | [ComplianceSummary](shapes-1.md#compliancesummary) |  | The number of Config rules that are compliant and the number that are noncompliant, up to a maximum of 25 for each. |

### `GetComplianceSummaryByResourceType`

- Returns the number of resources that are compliant and the number that are noncompliant. You can specify one or more resource types to get these numbers for each resource type. The maximum number returned is 100.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetComplianceSummaryByResourceType`
- CLI: `aws configservice get-compliance-summary-by-resource-type`
- boto3: `get_compliance_summary_by_resource_type` (client `config`)
- IAM actions: `config:GetComplianceSummaryByResourceType`

Request (`GetComplianceSummaryByResourceTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceTypes` | list<string> | no | length 0..20 | Specify one or more resource types to get the number of resources that are compliant and the number that are noncompliant for each resource type.<br>For this request, you can specify an Amazon Web Services resource type such as `AWS::EC2::Instance`. You can specify that the resource type is an Amazon Web Services account by specifying `AWS::::Account`. |

Response (`GetComplianceSummaryByResourceTypeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ComplianceSummariesByResourceType` | list<[ComplianceSummaryByResourceType](shapes-1.md#compliancesummarybyresourcetype)> |  | The number of resources that are compliant and the number that are noncompliant. If one or more resource types were provided with the request, the numbers are returned for each resource type. The maximum number returned is 100. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `GetConformancePackComplianceDetails`

- Returns compliance details of a conformance pack for all Amazon Web Services resources that are monitered by conformance pack.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetConformancePackComplianceDetails`
- CLI: `aws configservice get-conformance-pack-compliance-details`
- boto3: `get_conformance_pack_compliance_details` (client `config`)
- IAM actions: `config:GetConformancePackComplianceDetails`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `Limit`

Request (`GetConformancePackComplianceDetailsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConformancePackName` | string | yes | length 1..256; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | Name of the conformance pack. |
| `Filters` | [ConformancePackEvaluationFilters](shapes-1.md#conformancepackevaluationfilters) | no |  | A `ConformancePackEvaluationFilters` object. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of evaluation results returned on each page. If you do no specify a number, Config uses the default. The default is 100. |
| `NextToken` | string | no |  | The `nextToken` string returned in a previous request that you use to request the next page of results in a paginated response. |

Response (`GetConformancePackComplianceDetailsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConformancePackName` | string | length 1..256; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | Name of the conformance pack. |
| `ConformancePackRuleEvaluationResults` | list<[ConformancePackEvaluationResult](shapes-1.md#conformancepackevaluationresult)> | length 0..100 | Returns a list of `ConformancePackEvaluationResult` objects. |
| `NextToken` | string |  | The `nextToken` string returned in a previous request that you use to request the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchConfigRuleInConformancePackException`](shapes-1.md#nosuchconfigruleinconformancepackexception), [`NoSuchConformancePackException`](shapes-1.md#nosuchconformancepackexception)

### `GetConformancePackComplianceSummary`

- Returns compliance details for the conformance pack based on the cumulative compliance results of all the rules in that conformance pack.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetConformancePackComplianceSummary`
- CLI: `aws configservice get-conformance-pack-compliance-summary`
- boto3: `get_conformance_pack_compliance_summary` (client `config`)
- IAM actions: `config:GetConformancePackComplianceSummary`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConformancePackComplianceSummaryList`, pageSize `Limit`

Request (`GetConformancePackComplianceSummaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConformancePackNames` | list<string> | yes | length 1..5 | Names of conformance packs. |
| `Limit` | integer | no | range 0..20; model default `0` | The maximum number of conformance packs returned on each page. |
| `NextToken` | string | no |  | The nextToken string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`GetConformancePackComplianceSummaryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConformancePackComplianceSummaryList` | list<[ConformancePackComplianceSummary](shapes-1.md#conformancepackcompliancesummary)> | length 1..5 | A list of `ConformancePackComplianceSummary` objects. |
| `NextToken` | string |  | The nextToken string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoSuchConformancePackException`](shapes-1.md#nosuchconformancepackexception)

### `GetConnector`

- Returns the details of the specified connector.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetConnector`
- CLI: `aws configservice get-connector`
- boto3: `get_connector` (client `config`)
- IAM actions: `config:GetConnector`

Request (`GetConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..1000 | The Amazon Resource Name (ARN) of the connector. |

Response (`GetConnectorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Connector` | [Connector](shapes-1.md#connector) |  | The details of the specified connector. |

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetCustomRulePolicy`

- Returns the policy definition containing the logic for your Config Custom Policy rule.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetCustomRulePolicy`
- CLI: `aws configservice get-custom-rule-policy`
- boto3: `get_custom_rule_policy` (client `config`)
- IAM actions: `config:GetCustomRulePolicy`

Request (`GetCustomRulePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | no | length 1..128; pattern `\S` | The name of your Config Custom Policy rule. |

Response (`GetCustomRulePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyText` | string | length 0..10000 | The policy definition containing the logic for your Config Custom Policy rule. |

Errors: [`NoSuchConfigRuleException`](shapes-1.md#nosuchconfigruleexception)

### `GetDiscoveredResourceCounts`

- Returns the resource types, the number of each resource type, and the total number of resources that Config is recording in this region for your Amazon Web Services account.<br>Example<br>- Config is recording three resource types in the US East (Ohio) Region for your account: 25 EC2 instances, 20 IAM users, and 15 S3 buckets.<br>- You make a call to the `GetDiscoveredResourceCounts` action and specify that you want all resource types.<br>- Config returns the following:<br>- The resource types (EC2 instances, IAM users, and S3 buckets).<br>- The number of each resource type (25, 20, and 15).<br>- The total number of all resources (60).<br>The response is paginated. By default, Config lists 100 ResourceCount objects on each page. You can customize this number with the `limit` parameter. The response includes a `nextToken` string. To get the next page of results, run the request again and specify the string for the `nextToken` parameter.<br>Note:<br>If you make a call to the GetDiscoveredResourceCounts action, you might not immediately receive resource counts in the following situations:<br>- You are a new Config customer.<br>- You just enabled resource recording.<br>It might take a few minutes for Config to record and count your resources. Wait a few minutes and then retry the GetDiscoveredResourceCounts action.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetDiscoveredResourceCounts`
- CLI: `aws configservice get-discovered-resource-counts`
- boto3: `get_discovered_resource_counts` (client `config`)
- IAM actions: `config:GetDiscoveredResourceCounts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `limit`

Request (`GetDiscoveredResourceCountsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceTypes` | list<string> | no | length 0..20 | The comma-separated list that specifies the resource types that you want Config to return (for example, `"AWS::EC2::Instance"`, `"AWS::IAM::User"`).<br>If a value for `resourceTypes` is not specified, Config returns all resource types that Config is recording in the region for your account.<br>Note:<br>If the configuration recorder is turned off, Config returns an empty list of ResourceCount objects. If the configuration recorder is not recording a specific resource type (for example, S3 buckets), that resource type is not returned in the list of ResourceCount objects. |
| `limit` | integer | no | range 0..100; model default `0` | The maximum number of ResourceCount objects returned on each page. The default is 100. You cannot specify a number greater than 100. If you specify 0, Config uses the default. |
| `nextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`GetDiscoveredResourceCountsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `totalDiscoveredResources` | long | model default `0` | The total number of resources that Config is recording in the region for your account. If you specify resource types in the request, Config returns only the total number of resources for those resource types.<br>Example<br>- Config is recording three resource types in the US East (Ohio) Region for your account: 25 EC2 instances, 20 IAM users, and 15 S3 buckets, for a total of 60 resources.<br>- You make a call to the `GetDiscoveredResourceCounts` action and specify the resource type, `"AWS::EC2::Instances"`, in the request.<br>- Config returns 25 for `totalDiscoveredResources`. |
| `resourceCounts` | list<[ResourceCount](shapes-2.md#resourcecount)> |  | The list of `ResourceCount` objects. Each object is listed in descending order by the number of resources. |
| `nextToken` | string |  | The string that you use in a subsequent request to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_config.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/config/2014-11-12/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/configservice/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
