---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json
---

# AWS Config operations (config-service) (part 2/2)

## Signature / Usage

Operations of `config-service` (sdkId `Config Service`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetOrganizationConfigRuleDetailedStatus`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: StarlingDoveService.GetOrganizationConfigRuleDetailedStatus
```

## Options / Props

### `GetOrganizationConfigRuleDetailedStatus`

- Returns detailed status for each member account within an organization for a given organization Config rule.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetOrganizationConfigRuleDetailedStatus`
- CLI: `aws configservice get-organization-config-rule-detailed-status`
- boto3: `get_organization_config_rule_detailed_status` (client `config`)
- IAM actions: `config:GetOrganizationConfigRuleDetailedStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `OrganizationConfigRuleDetailedStatus`, pageSize `Limit`

Request (`GetOrganizationConfigRuleDetailedStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationConfigRuleName` | string | yes | length 1..64; pattern `^[A-Za-z0-9-_]+$` | The name of your organization Config rule for which you want status details for member accounts. |
| `Filters` | [StatusDetailFilters](shapes-2.md#statusdetailfilters) | no |  | A `StatusDetailFilters` object. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of `OrganizationConfigRuleDetailedStatus` returned on each page. If you do not specify a number, Config uses the default. The default is 100. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`GetOrganizationConfigRuleDetailedStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationConfigRuleDetailedStatus` | list<[MemberAccountStatus](shapes-1.md#memberaccountstatus)> |  | A list of `MemberAccountStatus` objects. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoSuchOrganizationConfigRuleException`](shapes-1.md#nosuchorganizationconfigruleexception), [`OrganizationAccessDeniedException`](shapes-1.md#organizationaccessdeniedexception)

### `GetOrganizationConformancePackDetailedStatus`

- Returns detailed status for each member account within an organization for a given organization conformance pack.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetOrganizationConformancePackDetailedStatus`
- CLI: `aws configservice get-organization-conformance-pack-detailed-status`
- boto3: `get_organization_conformance_pack_detailed_status` (client `config`)
- IAM actions: `config:GetOrganizationConformancePackDetailedStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `OrganizationConformancePackDetailedStatuses`, pageSize `Limit`

Request (`GetOrganizationConformancePackDetailedStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationConformancePackName` | string | yes | length 1..128; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | The name of organization conformance pack for which you want status details for member accounts. |
| `Filters` | [OrganizationResourceDetailedStatusFilters](shapes-2.md#organizationresourcedetailedstatusfilters) | no |  | An `OrganizationResourceDetailedStatusFilters` object. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of `OrganizationConformancePackDetailedStatuses` returned on each page. If you do not specify a number, Config uses the default. The default is 100. |
| `NextToken` | string | no |  | The nextToken string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`GetOrganizationConformancePackDetailedStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationConformancePackDetailedStatuses` | list<[OrganizationConformancePackDetailedStatus](shapes-2.md#organizationconformancepackdetailedstatus)> |  | A list of `OrganizationConformancePackDetailedStatus` objects. |
| `NextToken` | string |  | The nextToken string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoSuchOrganizationConformancePackException`](shapes-1.md#nosuchorganizationconformancepackexception), [`OrganizationAccessDeniedException`](shapes-1.md#organizationaccessdeniedexception)

### `GetOrganizationCustomRulePolicy`

- Returns the policy definition containing the logic for your organization Config Custom Policy rule.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetOrganizationCustomRulePolicy`
- CLI: `aws configservice get-organization-custom-rule-policy`
- boto3: `get_organization_custom_rule_policy` (client `config`)
- IAM actions: `config:GetOrganizationCustomRulePolicy`

Request (`GetOrganizationCustomRulePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationConfigRuleName` | string | yes | length 1..64; pattern `^[A-Za-z0-9-_]+$` | The name of your organization Config Custom Policy rule. |

Response (`GetOrganizationCustomRulePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyText` | string | length 0..10000 | The policy definition containing the logic for your organization Config Custom Policy rule. |

Errors: [`NoSuchOrganizationConfigRuleException`](shapes-1.md#nosuchorganizationconfigruleexception), [`OrganizationAccessDeniedException`](shapes-1.md#organizationaccessdeniedexception)

### `GetResourceConfigHistory`

- Important:<br>For accurate reporting on the compliance status, you must record the `AWS::Config::ResourceCompliance` resource type.<br>For more information, see [Recording Amazon Web Services Resources](https://docs.aws.amazon.com/config/latest/developerguide/select-resources.html) in the Config Resources Developer Guide.<br>Returns a list of configurations items (CIs) for the specified resource.<br>Contents<br>The list contains details about each state of the resource during the specified time interval. If you specified a retention period to retain your CIs between a minimum of 30 days and a maximum of 7 years (2557 days), Config returns the CIs for the specified retention period.<br>Pagination<br>The response is paginated. By default, Config returns a limit of 10 configuration items per page. You can customize this number with the `limit` parameter. The response includes a `nextToken` string. To get the next page of results, run the request again and specify the string for the `nextToken` parameter.<br>Note:<br>Each call to the API is limited to span a duration of seven days. It is likely that the number of records returned is smaller than the specified `limit`. In such cases, you can make another call, using the `nextToken`.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetResourceConfigHistory`
- CLI: `aws configservice get-resource-config-history`
- boto3: `get_resource_config_history` (client `config`)
- IAM actions: `config:GetResourceConfigHistory`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `configurationItems`, pageSize `limit`

Request (`GetResourceConfigHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | yes |  | The resource type. |
| `resourceId` | string | yes | length 1..768 | The ID of the resource (for example., `sg-xxxxxx`). |
| `laterTime` | timestamp | no |  | The chronologically latest time in the time range for which the history requested. If not specified, current time is taken. |
| `earlierTime` | timestamp | no |  | The chronologically earliest time in the time range for which the history requested. If not specified, the action returns paginated results that contain configuration items that start when the first configuration item was recorded. |
| `chronologicalOrder` | [ChronologicalOrder](shapes-1.md#chronologicalorder) | no |  | The chronological order for configuration items listed. By default, the results are listed in reverse chronological order. |
| `limit` | integer | no | range 0..100; model default `0` | The maximum number of configuration items returned on each page. The default is 10. You cannot specify a number greater than 100. If you specify 0, Config uses the default. |
| `nextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`GetResourceConfigHistoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `configurationItems` | list<[ConfigurationItem](shapes-2.md#configurationitem)> |  | An array of `ConfigurationItems` Objects. Contatins the configuration history for one or more resources. |
| `nextToken` | string |  | The string that you use in a subsequent request to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidTimeRangeException`](shapes-1.md#invalidtimerangeexception), [`NoAvailableConfigurationRecorderException`](shapes-1.md#noavailableconfigurationrecorderexception), [`ResourceNotDiscoveredException`](shapes-2.md#resourcenotdiscoveredexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetResourceEvaluationSummary`

- Returns a summary of resource evaluation for the specified resource evaluation ID from the proactive rules that were run. The results indicate which evaluation context was used to evaluate the rules, which resource details were evaluated, the evaluation mode that was run, and whether the resource details comply with the configuration of the proactive rules.<br>Note:<br>To see additional information about the evaluation result, such as which rule flagged a resource as NON_COMPLIANT, use the [GetComplianceDetailsByResource](https://docs.aws.amazon.com/config/latest/APIReference/API_GetComplianceDetailsByResource.html) API. For more information, see the [Examples](https://docs.aws.amazon.com/config/latest/APIReference/API_GetResourceEvaluationSummary.html#API_GetResourceEvaluationSummary_Examples) section.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetResourceEvaluationSummary`
- CLI: `aws configservice get-resource-evaluation-summary`
- boto3: `get_resource_evaluation_summary` (client `config`)
- IAM actions: `config:GetResourceEvaluationSummary`

Request (`GetResourceEvaluationSummaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceEvaluationId` | string | yes | length 1..128 | The unique `ResourceEvaluationId` of Amazon Web Services resource execution for which you want to retrieve the evaluation summary. |

Response (`GetResourceEvaluationSummaryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceEvaluationId` | string | length 1..128 | The unique `ResourceEvaluationId` of Amazon Web Services resource execution for which you want to retrieve the evaluation summary. |
| `EvaluationMode` | [EvaluationMode](shapes-1.md#evaluationmode) |  | Lists results of the mode that you requested to retrieve the resource evaluation summary. The valid values are Detective or Proactive. |
| `EvaluationStatus` | [EvaluationStatus](shapes-2.md#evaluationstatus) |  | Returns an `EvaluationStatus` object. |
| `EvaluationStartTimestamp` | timestamp |  | The start timestamp when Config rule starts evaluating compliance for the provided resource details. |
| `Compliance` | [ComplianceType](shapes-1.md#compliancetype) |  | The compliance status of the resource evaluation summary. |
| `EvaluationContext` | [EvaluationContext](shapes-1.md#evaluationcontext) |  | Returns an `EvaluationContext` object. |
| `ResourceDetails` | [ResourceDetails](shapes-2.md#resourcedetails) |  | Returns a `ResourceDetails` object. |

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `GetStoredQuery`

- Returns the details of a specific stored query.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.GetStoredQuery`
- CLI: `aws configservice get-stored-query`
- boto3: `get_stored_query` (client `config`)
- IAM actions: `config:GetStoredQuery`

Request (`GetStoredQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The name of the query. |

Response (`GetStoredQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StoredQuery` | [StoredQuery](shapes-2.md#storedquery) |  | Returns a `StoredQuery` object. |

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListAggregateDiscoveredResources`

- Accepts a resource type and returns a list of resource identifiers that are aggregated for a specific resource type across accounts and regions. A resource identifier includes the resource type, ID, (if available) the custom resource name, source account, and source region. You can narrow the results to include only resources that have specific resource IDs, or a resource name, or source account ID, or source region.<br>For example, if the input consists of accountID 12345678910 and the region is us-east-1 for resource type `AWS::EC2::Instance` then the API returns all the EC2 instance identifiers of accountID 12345678910 and region us-east-1.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.ListAggregateDiscoveredResources`
- CLI: `aws configservice list-aggregate-discovered-resources`
- boto3: `list_aggregate_discovered_resources` (client `config`)
- IAM actions: `config:ListAggregateDiscoveredResources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceIdentifiers`, pageSize `Limit`

Request (`ListAggregateDiscoveredResourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationAggregatorName` | string | yes | length 1..256; pattern `^[\w\-]+$` | The name of the configuration aggregator. |
| `ResourceType` | [ResourceType](shapes-2.md#resourcetype) | yes |  | The type of resources that you want Config to list in the response. |
| `Filters` | [ResourceFilters](shapes-2.md#resourcefilters) | no |  | Filters the results based on the `ResourceFilters` object. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of resource identifiers returned on each page. You cannot specify a number greater than 100. If you specify 0, Config uses the default. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`ListAggregateDiscoveredResourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceIdentifiers` | list<[AggregateResourceIdentifier](shapes-2.md#aggregateresourceidentifier)> |  | Returns a list of `ResourceIdentifiers` objects. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoSuchConfigurationAggregatorException`](shapes-1.md#nosuchconfigurationaggregatorexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListConfigurationRecorders`

- Returns a list of configuration recorders depending on the filters you specify.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.ListConfigurationRecorders`
- CLI: `aws configservice list-configuration-recorders`
- boto3: `list_configuration_recorders` (client `config`)
- IAM actions: `config:ListConfigurationRecorders`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConfigurationRecorderSummaries`, pageSize `MaxResults`

Request (`ListConfigurationRecordersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[ConfigurationRecorderFilter](shapes-1.md#configurationrecorderfilter)> | no |  | Filters the results based on a list of `ConfigurationRecorderFilter` objects that you specify. |
| `MaxResults` | integer | no | range 0..20 | The maximum number of results to include in the response. |
| `NextToken` | string | no |  | The `NextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`ListConfigurationRecordersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConfigurationRecorderSummaries` | list<[ConfigurationRecorderSummary](shapes-2.md#configurationrecordersummary)> |  | A list of `ConfigurationRecorderSummary` objects that includes. |
| `NextToken` | string |  | The `NextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`ValidationException`](shapes-3.md#validationexception)

### `ListConformancePackComplianceScores`

- Returns a list of conformance pack compliance scores. A compliance score is the percentage of the number of compliant rule-resource combinations in a conformance pack compared to the number of total possible rule-resource combinations in the conformance pack. This metric provides you with a high-level view of the compliance state of your conformance packs. You can use it to identify, investigate, and understand the level of compliance in your conformance packs.<br>Note:<br>Conformance packs with no evaluation results will have a compliance score of `INSUFFICIENT_DATA`.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.ListConformancePackComplianceScores`
- CLI: `aws configservice list-conformance-pack-compliance-scores`
- boto3: `list_conformance_pack_compliance_scores` (client `config`)
- IAM actions: `config:ListConformancePackComplianceScores`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `Limit`

Request (`ListConformancePackComplianceScoresRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | [ConformancePackComplianceScoresFilters](shapes-1.md#conformancepackcompliancescoresfilters) | no |  | Filters the results based on the `ConformancePackComplianceScoresFilters`. |
| `SortOrder` | [SortOrder](shapes-2.md#sortorder) | no |  | Determines the order in which conformance pack compliance scores are sorted. Either in ascending or descending order.<br>By default, conformance pack compliance scores are sorted in alphabetical order by name of the conformance pack. Conformance pack compliance scores are sorted in reverse alphabetical order if you enter `DESCENDING`.<br>You can sort conformance pack compliance scores by the numerical value of the compliance score by entering `SCORE` in the `SortBy` action. When compliance scores are sorted by `SCORE`, conformance packs with a compliance score of `INSUFFICIENT_DATA` will be last when sorting by ascending order and first when sorting by descending order. |
| `SortBy` | [SortBy](shapes-2.md#sortby) | no |  | Sorts your conformance pack compliance scores in either ascending or descending order, depending on `SortOrder`.<br>By default, conformance pack compliance scores are sorted in alphabetical order by name of the conformance pack. Enter `SCORE`, to sort conformance pack compliance scores by the numerical value of the compliance score. |
| `Limit` | integer | no | range 0..20; model default `0` | The maximum number of conformance pack compliance scores returned on each page. |
| `NextToken` | string | no |  | The `nextToken` string in a prior request that you can use to get the paginated response for the next set of conformance pack compliance scores. |

Response (`ListConformancePackComplianceScoresResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The `nextToken` string that you can use to get the next page of results in a paginated response. |
| `ConformancePackComplianceScores` | list<[ConformancePackComplianceScore](shapes-1.md#conformancepackcompliancescore)> |  | A list of `ConformancePackComplianceScore` objects. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `ListConnectors`

- Returns a list of connectors depending on the filters you specify.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.ListConnectors`
- CLI: `aws configservice list-connectors`
- boto3: `list_connectors` (client `config`)
- IAM actions: `config:ListConnectors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConnectorSummaries`, pageSize `MaxResults`

Request (`ListConnectorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 0..100; model default `0` | The maximum number of results to include in the response. |
| `NextToken` | string | no |  | The `NextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |
| `Filters` | list<[ConnectorFilter](shapes-1.md#connectorfilter)> | no | length 0..5 | Filters the results based on a list of `ConnectorFilter` objects that you specify. |

Response (`ListConnectorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectorSummaries` | list<[ConnectorSummary](shapes-2.md#connectorsummary)> | length 0..100 | A list of `ConnectorSummary` objects. |
| `NextToken` | string |  | The `NextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`ValidationException`](shapes-3.md#validationexception)

### `ListDiscoveredResources`

- Returns a list of resource resource identifiers for the specified resource types for the resources of that type. A resource identifier includes the resource type, ID, and (if available) the custom resource name.<br>The results consist of resources that Config has discovered, including those that Config is not currently recording. You can narrow the results to include only resources that have specific resource IDs or a resource name.<br>Note:<br>You can specify either resource IDs or a resource name, but not both, in the same request.<br>Important:<br>CloudFormation stack recording behavior in Config<br>When a CloudFormation stack fails to create (for example, it enters the `ROLLBACK_FAILED` state), Config does not record a configuration item (CI) for that stack. Configuration items are only recorded for stacks that reach the following states:<br>- `CREATE_COMPLETE`<br>- `UPDATE_COMPLETE`<br>- `UPDATE_ROLLBACK_COMPLETE`<br>- `UPDATE_ROLLBACK_FAILED`<br>- `DELETE_FAILED`<br>- `DELETE_COMPLETE`<br>Because no CI is created for a failed stack creation, you won't see configuration history for that stack in Config, even after the stack is deleted. This helps make sure that Config only tracks resources that were successfully provisioned.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.ListDiscoveredResources`
- CLI: `aws configservice list-discovered-resources`
- boto3: `list_discovered_resources` (client `config`)
- IAM actions: `config:ListDiscoveredResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `resourceIdentifiers`, pageSize `limit`

Request (`ListDiscoveredResourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | yes |  | The type of resources that you want Config to list in the response. |
| `resourceIds` | list<string> | no |  | The IDs of only those resources that you want Config to list in the response. If you do not specify this parameter, Config lists all resources of the specified type that it has discovered. You can list a minimum of 1 resourceID and a maximum of 20 resourceIds. |
| `resourceName` | string | no |  | The custom name of only those resources that you want Config to list in the response. If you do not specify this parameter, Config lists all resources of the specified type that it has discovered. |
| `limit` | integer | no | range 0..100; model default `0` | The maximum number of resource identifiers returned on each page. The default is 100. You cannot specify a number greater than 100. If you specify 0, Config uses the default. |
| `includeDeletedResources` | boolean | no | model default `false` | Specifies whether Config includes deleted resources in the results. By default, deleted resources are not included. |
| `nextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`ListDiscoveredResourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourceIdentifiers` | list<[ResourceIdentifier](shapes-2.md#resourceidentifier)> |  | The details that identify a resource that is discovered by Config, including the resource type, ID, and (if available) the custom resource name. |
| `nextToken` | string |  | The string that you use in a subsequent request to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoAvailableConfigurationRecorderException`](shapes-1.md#noavailableconfigurationrecorderexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListResourceEvaluations`

- Returns a list of proactive resource evaluations.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.ListResourceEvaluations`
- CLI: `aws configservice list-resource-evaluations`
- boto3: `list_resource_evaluations` (client `config`)
- IAM actions: `config:ListResourceEvaluations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceEvaluations`, pageSize `Limit`

Request (`ListResourceEvaluationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | [ResourceEvaluationFilters](shapes-3.md#resourceevaluationfilters) | no |  | Returns a `ResourceEvaluationFilters` object. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of evaluations returned on each page. The default is 10. You cannot specify a number greater than 100. If you specify 0, Config uses the default. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`ListResourceEvaluationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceEvaluations` | list<[ResourceEvaluation](shapes-2.md#resourceevaluation)> |  | Returns a `ResourceEvaluations` object. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidTimeRangeException`](shapes-1.md#invalidtimerangeexception)

### `ListStoredQueries`

- Lists the stored queries for a single Amazon Web Services account and a single Amazon Web Services Region. The default is 100.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.ListStoredQueries`
- CLI: `aws configservice list-stored-queries`
- boto3: `list_stored_queries` (client `config`)
- IAM actions: `config:ListStoredQueries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListStoredQueriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | The nextToken string returned in a previous request that you use to request the next page of results in a paginated response. |
| `MaxResults` | integer | no | range 0..100 | The maximum number of results to be returned with a single call. |

Response (`ListStoredQueriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StoredQueryMetadata` | list<[StoredQueryMetadata](shapes-2.md#storedquerymetadata)> |  | A list of `StoredQueryMetadata` objects. |
| `NextToken` | string |  | If the previous paginated request didn't return all of the remaining results, the response object's `NextToken` parameter value is set to a token. To retrieve the next set of results, call this operation again and assign that token to the request object's `NextToken` parameter. If there are no remaining results, the previous response object's `NextToken` parameter is set to `null`. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListTagsForResource`

- List the tags for Config resource.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.ListTagsForResource`
- CLI: `aws configservice list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `config`)
- IAM actions: `config:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tags`, pageSize `Limit`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1000 | The Amazon Resource Name (ARN) that identifies the resource for which to list the tags. The following resources are supported:<br>- `ConfigurationRecorder`<br>- `ConfigRule`<br>- `OrganizationConfigRule`<br>- `ConformancePack`<br>- `OrganizationConformancePack`<br>- `ConfigurationAggregator`<br>- `AggregationAuthorization`<br>- `StoredQuery`<br>- `Connector` |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of tags returned on each page. The limit maximum is 50. You cannot specify a number greater than 50. If you specify 0, Config uses the default. |
| `NextToken` | string | no |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-2.md#tag)> | length 1..50 | The tags for the resource. |
| `NextToken` | string |  | The `nextToken` string returned on a previous page that you use to get the next page of results in a paginated response. |

Errors: [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutAggregationAuthorization`

- Authorizes the aggregator account and region to collect data from the source account and region.<br>Note:<br>Tags are added at creation and cannot be updated with this operation<br>`PutAggregationAuthorization` is an idempotent API. Subsequent requests won’t create a duplicate resource if one was already created. If a following request has different `tags` values, Config will ignore these differences and treat it as an idempotent request of the previous. In this case, `tags` will not be updated, even if they are different.<br>Use [TagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_TagResource.html) and [UntagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_UntagResource.html) to update tags after creation.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutAggregationAuthorization`
- CLI: `aws configservice put-aggregation-authorization`
- boto3: `put_aggregation_authorization` (client `config`)
- IAM actions: `config:PutAggregationAuthorization`, `config:TagResource`

Request (`PutAggregationAuthorizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthorizedAccountId` | string | yes | pattern `^\d{12}$` | The 12-digit account ID of the account authorized to aggregate data. |
| `AuthorizedAwsRegion` | string | yes | length 1..64 | The region authorized to collect aggregated data. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | An array of tag object. |

Response (`PutAggregationAuthorizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AggregationAuthorization` | [AggregationAuthorization](shapes-1.md#aggregationauthorization) |  | Returns an AggregationAuthorization object. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `PutConfigRule`

- Adds or updates an Config rule to evaluate if your Amazon Web Services resources comply with your desired configurations. For information on how many Config rules you can have per account, see [Service Limits](https://docs.aws.amazon.com/config/latest/developerguide/configlimits.html) in the Config Developer Guide.<br>There are two types of rules: Config Managed Rules and Config Custom Rules. You can use `PutConfigRule` to create both Config Managed Rules and Config Custom Rules.<br>Config Managed Rules are predefined, customizable rules created by Config. For a list of managed rules, see [List of Config Managed Rules](https://docs.aws.amazon.com/config/latest/developerguide/managed-rules-by-aws-config.html). If you are adding an Config managed rule, you must specify the rule's identifier for the `SourceIdentifier` key.<br>Config Custom Rules are rules that you create from scratch. There are two ways to create Config custom rules: with Lambda functions ([Lambda Developer Guide](https://docs.aws.amazon.com/config/latest/developerguide/gettingstarted-concepts.html#gettingstarted-concepts-function)) and with Guard ([Guard GitHub Repository](https://github.com/aws-cloudformation/cloudformation-guard)), a policy-as-code language. Config custom rules created with Lambda are called Config Custom Lambda Rules and Config custom rules created with Guard are called Config Custom Policy Rules.<br>If you are adding a new Config Custom Lambda rule, you first need to create an Lambda function that the rule invokes to evaluate your resources. When you use `PutConfigRule` to add a Custom Lambda rule to Config, you must specify the Amazon Resource Name (ARN) that Lambda assigns to the function. You specify the ARN in the `SourceIdentifier` key. This key is part of the `Source` object, which is part of the `ConfigRule` object.<br>For any new Config rule that you add, specify the `ConfigRuleName` in the `ConfigRule` object. Do not specify the `ConfigRuleArn` or the `ConfigRuleId`. These values are generated by Config for new rules.<br>If you are updating a rule that you added previously, you can specify the rule by `ConfigRuleName`, `ConfigRuleId`, or `ConfigRuleArn` in the `ConfigRule` data type that you use in this request.<br>For more information about developing and using Config rules, see [Evaluating Resources with Config Rules](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config.html) in the Config Developer Guide.<br>Note:<br>Tags are added at creation and cannot be updated with this operation<br>`PutConfigRule` is an idempotent API. Subsequent requests won’t create a duplicate resource if one was already created. If a following request has different `tags` values, Config will ignore these differences and treat it as an idempotent request of the previous. In this case, `tags` will not be updated, even if they are different.<br>Use [TagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_TagResource.html) and [UntagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_UntagResource.html) to update tags after creation.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutConfigRule`
- CLI: `aws configservice put-config-rule`
- boto3: `put_config_rule` (client `config`)
- IAM actions: `config:PutConfigRule`, `config:TagResource`

Request (`PutConfigRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRule` | [ConfigRule](shapes-2.md#configrule) | yes |  | The rule that you want to add to your account. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | An array of tag object. |

Response: none

Errors: [`InsufficientPermissionsException`](shapes-1.md#insufficientpermissionsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MaxNumberOfConfigRulesExceededException`](shapes-1.md#maxnumberofconfigrulesexceededexception), [`NoAvailableConfigurationRecorderException`](shapes-1.md#noavailableconfigurationrecorderexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception)

### `PutConfigurationAggregator`

- Creates and updates the configuration aggregator with the selected source accounts and regions. The source account can be individual account(s) or an organization.<br>`accountIds` that are passed will be replaced with existing accounts. If you want to add additional accounts into the aggregator, call `DescribeConfigurationAggregators` to get the previous accounts and then append new ones.<br>Note:<br>Config should be enabled in source accounts and regions you want to aggregate.<br>If your source type is an organization, you must be signed in to the management account or a registered delegated administrator and all the features must be enabled in your organization. If the caller is a management account, Config calls `EnableAwsServiceAccess` API to enable integration between Config and Organizations. If the caller is a registered delegated administrator, Config calls `ListDelegatedAdministrators` API to verify whether the caller is a valid delegated administrator.<br>To register a delegated administrator, see [Register a Delegated Administrator](https://docs.aws.amazon.com/config/latest/developerguide/set-up-aggregator-cli.html#register-a-delegated-administrator-cli) in the Config developer guide.<br>Note:<br>Tags are added at creation and cannot be updated with this operation<br>`PutConfigurationAggregator` is an idempotent API. Subsequent requests won’t create a duplicate resource if one was already created. If a following request has different `tags` values, Config will ignore these differences and treat it as an idempotent request of the previous. In this case, `tags` will not be updated, even if they are different.<br>Use [TagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_TagResource.html) and [UntagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_UntagResource.html) to update tags after creation.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutConfigurationAggregator`
- CLI: `aws configservice put-configuration-aggregator`
- boto3: `put_configuration_aggregator` (client `config`)
- IAM actions: `config:PutConfigurationAggregator`, `config:TagResource`, `iam:PassRole`

Request (`PutConfigurationAggregatorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationAggregatorName` | string | yes | length 1..256; pattern `^[\w\-]+$` | The name of the configuration aggregator. |
| `AccountAggregationSources` | list<[AccountAggregationSource](shapes-1.md#accountaggregationsource)> | no | length 0..1 | A list of AccountAggregationSource object. |
| `OrganizationAggregationSource` | [OrganizationAggregationSource](shapes-1.md#organizationaggregationsource) | no |  | An OrganizationAggregationSource object. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | An array of tag object. |
| `AggregatorFilters` | [AggregatorFilters](shapes-1.md#aggregatorfilters) | no |  | An object to filter configuration recorders in an aggregator. Either `ResourceType` or `ServicePrincipal` is required. |

Response (`PutConfigurationAggregatorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConfigurationAggregator` | [ConfigurationAggregator](shapes-1.md#configurationaggregator) |  | Returns a ConfigurationAggregator object. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRoleException`](shapes-1.md#invalidroleexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoAvailableOrganizationException`](shapes-1.md#noavailableorganizationexception), [`OrganizationAccessDeniedException`](shapes-1.md#organizationaccessdeniedexception), [`OrganizationAllFeaturesNotEnabledException`](shapes-1.md#organizationallfeaturesnotenabledexception)

### `PutConfigurationRecorder`

- Creates or updates the customer managed configuration recorder.<br>You can use this operation to create a new customer managed configuration recorder or to update the `roleARN` and the `recordingGroup` for an existing customer managed configuration recorder.<br>To start the customer managed configuration recorder and begin recording configuration changes for the resource types you specify, use the [StartConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_StartConfigurationRecorder.html) operation.<br>For more information, see [Working with the Configuration Recorder](https://docs.aws.amazon.com/config/latest/developerguide/stop-start-recorder.html) in the Config Developer Guide.<br>Note:<br>One customer managed configuration recorder per account per Region<br>You can create only one customer managed configuration recorder for each account for each Amazon Web Services Region.<br>Default is to record all supported resource types, excluding the global IAM resource types<br>If you have not specified values for the `recordingGroup` field, the default for the customer managed configuration recorder is to record all supported resource types, excluding the global IAM resource types: `AWS::IAM::Group`, `AWS::IAM::Policy`, `AWS::IAM::Role`, and `AWS::IAM::User`.<br>Tags are added at creation and cannot be updated<br>`PutConfigurationRecorder` is an idempotent API. Subsequent requests won’t create a duplicate resource if one was already created. If a following request has different tags values, Config will ignore these differences and treat it as an idempotent request of the previous. In this case, tags will not be updated, even if they are different.<br>Use [TagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_TagResource.html) and [UntagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_UntagResource.html) to update tags after creation.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutConfigurationRecorder`
- CLI: `aws configservice put-configuration-recorder`
- boto3: `put_configuration_recorder` (client `config`)
- IAM actions: `config:PutConfigurationRecorder`, `config:TagResource`, `iam:PassRole`

Request (`PutConfigurationRecorderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationRecorder` | [ConfigurationRecorder](shapes-2.md#configurationrecorder) | yes |  | An object for the configuration recorder. A configuration recorder records configuration changes for the resource types in scope. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | The tags for the customer managed configuration recorder. Each tag consists of a key and an optional value, both of which you define. |

Response: none

Errors: [`InvalidConfigurationRecorderNameException`](shapes-1.md#invalidconfigurationrecordernameexception), [`InvalidRecordingGroupException`](shapes-1.md#invalidrecordinggroupexception), [`InvalidRoleException`](shapes-1.md#invalidroleexception), [`MaxNumberOfConfigurationRecordersExceededException`](shapes-1.md#maxnumberofconfigurationrecordersexceededexception), [`UnmodifiableEntityException`](shapes-3.md#unmodifiableentityexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutConformancePack`

- Creates or updates a conformance pack. A conformance pack is a collection of Config rules that can be easily deployed in an account and a region and across an organization. For information on how many conformance packs you can have per account, see [Service Limits](https://docs.aws.amazon.com/config/latest/developerguide/configlimits.html) in the Config Developer Guide.<br>Important:<br>When you use `PutConformancePack` to deploy conformance packs in your account, the operation can create Config rules and remediation actions without requiring `config:PutConfigRule` or `config:PutRemediationConfigurations` permissions in your account IAM policies.<br>This API uses the `AWSServiceRoleForConfigConforms` service-linked role in your account to create conformance pack resources. This service-linked role includes the permissions to create Config rules and remediation configurations, even if your account IAM policies explicitly deny these actions.<br>This API creates a service-linked role `AWSServiceRoleForConfigConforms` in your account. The service-linked role is created only when the role does not exist in your account.<br>Note:<br>For custom conformance packs, you must specify only one of `TemplateS3Uri`, `TemplateBody`, `TemplateSSMDocumentDetails`.<br>For managed conformance packs, you must specify `Source`. Do not specify `TemplateS3Uri`, `TemplateBody`, `TemplateSSMDocumentDetails`, `DeliveryS3Bucket`, or `DeliveryS3KeyPrefix`.<br>Note:<br>Tags are added at creation and cannot be updated with this operation<br>`PutConformancePack` is an idempotent API. Subsequent requests won't create a duplicate resource if one was already created. If a following request has different `tags` values, Config will ignore these differences and treat it as an idempotent request of the previous. In this case, `tags` will not be updated, even if they are different.<br>Use [TagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_TagResource.html) and [UntagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_UntagResource.html) to update tags after creation.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutConformancePack`
- CLI: `aws configservice put-conformance-pack`
- boto3: `put_conformance_pack` (client `config`)
- IAM actions: `config:PutConformancePack`, `config:TagResource`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `config:PutConfigRule`, `config:PutRemediationConfigurations`

Request (`PutConformancePackRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConformancePackName` | string | yes | length 1..256; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | The unique name of the conformance pack you want to deploy. |
| `TemplateS3Uri` | string | no | length 1..1024; pattern `^s3://` | The location of the file containing the template body (`s3://bucketname/prefix`). The uri must point to a conformance pack template (max size: 300 KB) that is located in an Amazon S3 bucket in the same Region as the conformance pack.<br>Note:<br>You must have access to read Amazon S3 bucket. In addition, in order to ensure a successful deployment, the template object must not be in an [archived storage class](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html) if this parameter is passed. |
| `TemplateBody` | string | no | length 1..51200 | A string that contains the full conformance pack template body. The structure containing the template body has a minimum length of 1 byte and a maximum length of 51,200 bytes.<br>Note:<br>You can use a YAML template with two resource types: Config rule (`AWS::Config::ConfigRule`) and remediation action (`AWS::Config::RemediationConfiguration`). |
| `DeliveryS3Bucket` | string | no | length 0..63 | The name of the Amazon S3 bucket where Config stores conformance pack templates.<br>Note:<br>This field is optional. |
| `DeliveryS3KeyPrefix` | string | no | length 0..1024 | The prefix for the Amazon S3 bucket.<br>Note:<br>This field is optional. |
| `ConformancePackInputParameters` | list<[ConformancePackInputParameter](shapes-1.md#conformancepackinputparameter)> | no | length 0..330 | A list of `ConformancePackInputParameter` objects. Custom conformance packs can have at most 60 input parameters. Managed conformance packs can have at most 330 input parameters. |
| `TemplateSSMDocumentDetails` | [TemplateSSMDocumentDetails](shapes-2.md#templatessmdocumentdetails) | no |  | An object of type `TemplateSSMDocumentDetails`, which contains the name or the Amazon Resource Name (ARN) of the Amazon Web Services Systems Manager document (SSM document) and the version of the SSM document that is used to create a conformance pack. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | The tags for the conformance pack. Each tag consists of a key and an optional value, both of which you define. |
| `Source` | [ConformancePackSource](shapes-1.md#conformancepacksource) | no |  | An object of type `ConformancePackSource`, which contains the identifier of the managed conformance pack that you want to deploy. If you specify a source, Config creates a managed conformance pack. Managed conformance packs are predefined collections of Config rules that are created and maintained by Amazon Web Services.<br>Note:<br>If you specify a source, you cannot specify `TemplateS3Uri`, `TemplateBody`, `TemplateSSMDocumentDetails`, `DeliveryS3Bucket`, or `DeliveryS3KeyPrefix`. You cannot convert an existing conformance pack between a managed conformance pack and a custom conformance pack. You also cannot change the source of an existing managed conformance pack. |
| `Scope` | [ConformancePackScope](shapes-1.md#conformancepackscope) | no |  | An object of type `ConformancePackScope` that defines which resources can trigger an evaluation for Config rules in the conformance pack. The scope can include a tag key and optional tag value. Specify a scope to constrain the resources that can trigger an evaluation for rules in the conformance pack. If you do not specify a scope, all rules in the conformance pack are unscoped.<br>Note:<br>This field is optional and is supported only for managed conformance packs. If you specify a scope, you must also specify `Source`. |

Response (`PutConformancePackResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConformancePackArn` | string | length 1..2048 | ARN of the conformance pack. |

Errors: [`ConformancePackTemplateValidationException`](shapes-1.md#conformancepacktemplatevalidationexception), [`InsufficientPermissionsException`](shapes-1.md#insufficientpermissionsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MaxNumberOfConformancePacksExceededException`](shapes-1.md#maxnumberofconformancepacksexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception)

### `PutConnector`

- Creates a connector that specifies the connection between a third-party cloud service provider and Config.<br>A connector is required to create a service-linked configuration recorder for a third-party cloud service provider using the [PutThirdPartyServiceLinkedConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_PutThirdPartyServiceLinkedConfigurationRecorder.html) operation.<br>This API creates a service-linked role `AWSServiceRoleForConfigThirdParty` in your account. The service-linked role is created only when the role does not exist in your account.<br>Note:<br>Connectors cannot be updated<br>To update the connector configuration, you must delete all associated configuration recorders, delete the connector, and recreate it with the updated configuration.<br>Note:<br>Tags are added at creation and cannot be updated with this operation<br>Use [TagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_TagResource.html) and [UntagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_UntagResource.html) to update tags after creation.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutConnector`
- CLI: `aws configservice put-connector`
- boto3: `put_connector` (client `config`)
- IAM actions: `config:PutConnector`, `config:TagResource`

Request (`PutConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectorConfiguration` | [ConnectorConfiguration](shapes-1.md#connectorconfiguration) | yes |  | The provider-specific configuration for connecting to the third-party cloud service provider. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | The tags for the connector. Each tag consists of a key and an optional value, both of which you define. |

Response (`PutConnectorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..1000 | The Amazon Resource Name (ARN) of the connector. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InsufficientPermissionsException`](shapes-1.md#insufficientpermissionsexception), [`MaxNumberOfConnectorsExceededException`](shapes-1.md#maxnumberofconnectorsexceededexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutDeliveryChannel`

- Creates or updates a delivery channel to deliver configuration information and other compliance information.<br>You can use this operation to create a new delivery channel or to update the Amazon S3 bucket and the Amazon SNS topic of an existing delivery channel.<br>For more information, see [Working with the Delivery Channel](https://docs.aws.amazon.com/config/latest/developerguide/manage-delivery-channel.html) in the Config Developer Guide.<br>Note:<br>One delivery channel per account per Region<br>You can have only one delivery channel for each account for each Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutDeliveryChannel`
- CLI: `aws configservice put-delivery-channel`
- boto3: `put_delivery_channel` (client `config`)
- IAM actions: `config:PutDeliveryChannel`

Request (`PutDeliveryChannelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryChannel` | [DeliveryChannel](shapes-1.md#deliverychannel) | yes |  | An object for the delivery channel. A delivery channel sends notifications and updated configuration states. |

Response: none

Errors: [`InsufficientDeliveryPolicyException`](shapes-1.md#insufficientdeliverypolicyexception), [`InvalidDeliveryChannelNameException`](shapes-1.md#invaliddeliverychannelnameexception), [`InvalidS3KeyPrefixException`](shapes-1.md#invalids3keyprefixexception), [`InvalidS3KmsKeyArnException`](shapes-1.md#invalids3kmskeyarnexception), [`InvalidSNSTopicARNException`](shapes-1.md#invalidsnstopicarnexception), [`MaxNumberOfDeliveryChannelsExceededException`](shapes-1.md#maxnumberofdeliverychannelsexceededexception), [`NoAvailableConfigurationRecorderException`](shapes-1.md#noavailableconfigurationrecorderexception), [`NoSuchBucketException`](shapes-1.md#nosuchbucketexception)

### `PutEvaluations`

- Used by an Lambda function to deliver evaluation results to Config. This operation is required in every Lambda function that is invoked by an Config rule.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutEvaluations`
- CLI: `aws configservice put-evaluations`
- boto3: `put_evaluations` (client `config`)
- IAM actions: `config:PutEvaluations`

Request (`PutEvaluationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Evaluations` | list<[Evaluation](shapes-1.md#evaluation)> | no | length 0..100 | The assessments that the Lambda function performs. Each evaluation identifies an Amazon Web Services resource and indicates whether it complies with the Config rule that invokes the Lambda function. |
| `ResultToken` | string | yes |  | An encrypted token that associates an evaluation with an Config rule. Identifies the rule and the event that triggered the evaluation. |
| `TestMode` | boolean | no | model default `false` | Use this parameter to specify a test run for `PutEvaluations`. You can verify whether your Lambda function will deliver evaluation results to Config. No updates occur to your existing evaluations, and evaluation results are not sent to Config.<br>Note:<br>When `TestMode` is `true`, `PutEvaluations` doesn't require a valid value for the `ResultToken` parameter, but the value cannot be null. |

Response (`PutEvaluationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedEvaluations` | list<[Evaluation](shapes-1.md#evaluation)> | length 0..100 | Requests that failed because of a client or server error. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidResultTokenException`](shapes-1.md#invalidresulttokenexception), [`NoSuchConfigRuleException`](shapes-1.md#nosuchconfigruleexception)

### `PutExternalEvaluation`

- Add or updates the evaluations for process checks. This API checks if the rule is a process check when the name of the Config rule is provided.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutExternalEvaluation`
- CLI: `aws configservice put-external-evaluation`
- boto3: `put_external_evaluation` (client `config`)
- IAM actions: `config:PutExternalEvaluation`

Request (`PutExternalEvaluationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | yes | length 1..128; pattern `\S` | The name of the Config rule. |
| `ExternalEvaluation` | [ExternalEvaluation](shapes-1.md#externalevaluation) | yes |  | An `ExternalEvaluation` object that provides details about compliance. |

Response (`PutExternalEvaluationResponse`):

(no members)

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchConfigRuleException`](shapes-1.md#nosuchconfigruleexception)

### `PutOrganizationConfigRule`

- Adds or updates an Config rule for your entire organization to evaluate if your Amazon Web Services resources comply with your desired configurations. For information on how many organization Config rules you can have per account, see [Service Limits](https://docs.aws.amazon.com/config/latest/developerguide/configlimits.html) in the Config Developer Guide.<br>Only a management account and a delegated administrator can create or update an organization Config rule. When calling this API with a delegated administrator, you must ensure Organizations `ListDelegatedAdministrator` permissions are added. An organization can have up to 3 delegated administrators.<br>This API enables organization service access through the `EnableAWSServiceAccess` action and creates a service-linked role `AWSServiceRoleForConfigMultiAccountSetup` in the management or delegated administrator account of your organization. The service-linked role is created only when the role does not exist in the caller account. Config verifies the existence of role with `GetRole` action.<br>To use this API with delegated administrator, register a delegated administrator by calling Amazon Web Services Organization `register-delegated-administrator` for `config-multiaccountsetup.amazonaws.com`.<br>There are two types of rules: Config Managed Rules and Config Custom Rules. You can use `PutOrganizationConfigRule` to create both Config Managed Rules and Config Custom Rules.<br>Config Managed Rules are predefined, customizable rules created by Config. For a list of managed rules, see [List of Config Managed Rules](https://docs.aws.amazon.com/config/latest/developerguide/managed-rules-by-aws-config.html). If you are adding an Config managed rule, you must specify the rule's identifier for the `RuleIdentifier` key.<br>Config Custom Rules are rules that you create from scratch. There are two ways to create Config custom rules: with Lambda functions ([Lambda Developer Guide](https://docs.aws.amazon.com/config/latest/developerguide/gettingstarted-concepts.html#gettingstarted-concepts-function)) and with Guard ([Guard GitHub Repository](https://github.com/aws-cloudformation/cloudformation-guard)), a policy-as-code language. Config custom rules created with Lambda are called Config Custom Lambda Rules and Config custom rules created with Guard are called Config Custom Policy Rules.<br>If you are adding a new Config Custom Lambda rule, you first need to create an Lambda function in the management account or a delegated administrator that the rule invokes to evaluate your resources. You also need to create an IAM role in the managed account that can be assumed by the Lambda function. When you use `PutOrganizationConfigRule` to add a Custom Lambda rule to Config, you must specify the Amazon Resource Name (ARN) that Lambda assigns to the function.<br>Note:<br>Prerequisite: Ensure you call `EnableAllFeatures` API to enable all features in an organization.<br>Make sure to specify one of either `OrganizationCustomPolicyRuleMetadata` for Custom Policy rules, `OrganizationCustomRuleMetadata` for Custom Lambda rules, or `OrganizationManagedRuleMetadata` for managed rules.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutOrganizationConfigRule`
- CLI: `aws configservice put-organization-config-rule`
- boto3: `put_organization_config_rule` (client `config`)
- IAM actions: `config:PutOrganizationConfigRule`, `config:TagResource`

Request (`PutOrganizationConfigRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationConfigRuleName` | string | yes | length 1..64; pattern `^[A-Za-z0-9-_]+$` | The name that you assign to an organization Config rule. |
| `OrganizationManagedRuleMetadata` | [OrganizationManagedRuleMetadata](shapes-1.md#organizationmanagedrulemetadata) | no |  | An `OrganizationManagedRuleMetadata` object. This object specifies organization managed rule metadata such as resource type and ID of Amazon Web Services resource along with the rule identifier. It also provides the frequency with which you want Config to run evaluations for the rule if the trigger type is periodic. |
| `OrganizationCustomRuleMetadata` | [OrganizationCustomRuleMetadata](shapes-1.md#organizationcustomrulemetadata) | no |  | An `OrganizationCustomRuleMetadata` object. This object specifies organization custom rule metadata such as resource type, resource ID of Amazon Web Services resource, Lambda function ARN, and organization trigger types that trigger Config to evaluate your Amazon Web Services resources against a rule. It also provides the frequency with which you want Config to run evaluations for the rule if the trigger type is periodic. |
| `ExcludedAccounts` | list<string> | no | length 0..1000 | A comma-separated list of accounts that you want to exclude from an organization Config rule. |
| `OrganizationCustomPolicyRuleMetadata` | [OrganizationCustomPolicyRuleMetadata](shapes-1.md#organizationcustompolicyrulemetadata) | no |  | An `OrganizationCustomPolicyRuleMetadata` object. This object specifies metadata for your organization's Config Custom Policy rule. The metadata includes the runtime system in use, which accounts have debug logging enabled, and other custom rule metadata, such as resource type, resource ID of Amazon Web Services resource, and organization trigger types that initiate Config to evaluate Amazon Web Services resources against a rule. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | The tags for the organization Config rule. Each tag consists of a key and an optional value, both of which you define. |

Response (`PutOrganizationConfigRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationConfigRuleArn` | string | length 1..256 | The Amazon Resource Name (ARN) of an organization Config rule. |

Errors: [`InsufficientPermissionsException`](shapes-1.md#insufficientpermissionsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MaxNumberOfOrganizationConfigRulesExceededException`](shapes-1.md#maxnumberoforganizationconfigrulesexceededexception), [`NoAvailableOrganizationException`](shapes-1.md#noavailableorganizationexception), [`OrganizationAccessDeniedException`](shapes-1.md#organizationaccessdeniedexception), [`OrganizationAllFeaturesNotEnabledException`](shapes-1.md#organizationallfeaturesnotenabledexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutOrganizationConformancePack`

- Deploys conformance packs across member accounts in an Amazon Web Services Organization. For information on how many organization conformance packs and how many Config rules you can have per account, see [Service Limits](https://docs.aws.amazon.com/config/latest/developerguide/configlimits.html) in the Config Developer Guide.<br>Only a management account and a delegated administrator can call this API. When calling this API with a delegated administrator, you must ensure Organizations `ListDelegatedAdministrator` permissions are added. An organization can have up to 3 delegated administrators.<br>Important:<br>When you use `PutOrganizationConformancePack` to deploy conformance packs across member accounts, the operation can create Config rules and remediation actions without requiring `config:PutConfigRule` or `config:PutRemediationConfigurations` permissions in member account IAM policies.<br>This API uses the `AWSServiceRoleForConfigConforms` service-linked role in each member account to create conformance pack resources. This service-linked role includes the permissions to create Config rules and remediation configurations, even if member account IAM policies explicitly deny these actions.<br>This API enables organization service access for `config-multiaccountsetup.amazonaws.com` through the `EnableAWSServiceAccess` action and creates a service-linked role `AWSServiceRoleForConfigMultiAccountSetup` in the management or delegated administrator account of your organization. The service-linked role is created only when the role does not exist in the caller account. To use this API with delegated administrator, register a delegated administrator by calling Amazon Web Services Organization `register-delegate-admin` for `config-multiaccountsetup.amazonaws.com`.<br>Note:<br>Prerequisite: Ensure you call `EnableAllFeatures` API to enable all features in an organization.<br>You must specify either the `TemplateS3Uri` or the `TemplateBody` parameter, but not both. If you provide both Config uses the `TemplateS3Uri` parameter and ignores the `TemplateBody` parameter.<br>Config sets the state of a conformance pack to CREATE_IN_PROGRESS and UPDATE_IN_PROGRESS until the conformance pack is created or updated. You cannot update a conformance pack while it is in this state.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutOrganizationConformancePack`
- CLI: `aws configservice put-organization-conformance-pack`
- boto3: `put_organization_conformance_pack` (client `config`)
- IAM actions: `config:PutOrganizationConformancePack`, `config:TagResource`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `config:PutConfigRule`, `config:PutRemediationConfigurations`

Request (`PutOrganizationConformancePackRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationConformancePackName` | string | yes | length 1..128; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | Name of the organization conformance pack you want to create. |
| `TemplateS3Uri` | string | no | length 1..1024; pattern `^s3://` | Location of file containing the template body. The uri must point to the conformance pack template (max size: 300 KB).<br>Note:<br>You must have access to read Amazon S3 bucket. In addition, in order to ensure a successful deployment, the template object must not be in an [archived storage class](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html) if this parameter is passed. |
| `TemplateBody` | string | no | length 1..51200 | A string that contains the full conformance pack template body. Structure containing the template body with a minimum length of 1 byte and a maximum length of 51,200 bytes. |
| `DeliveryS3Bucket` | string | no | length 0..63 | The name of the Amazon S3 bucket where Config stores conformance pack templates.<br>Note:<br>This field is optional. If used, it must be prefixed with `awsconfigconforms`. |
| `DeliveryS3KeyPrefix` | string | no | length 0..1024 | The prefix for the Amazon S3 bucket.<br>Note:<br>This field is optional. |
| `ConformancePackInputParameters` | list<[ConformancePackInputParameter](shapes-1.md#conformancepackinputparameter)> | no | length 0..330 | A list of `ConformancePackInputParameter` objects. |
| `ExcludedAccounts` | list<string> | no | length 0..1000 | A list of Amazon Web Services accounts to be excluded from an organization conformance pack while deploying a conformance pack. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | The tags for the organization conformance pack. Each tag consists of a key and an optional value, both of which you define. |

Response (`PutOrganizationConformancePackResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationConformancePackArn` | string | length 1..256 | ARN of the organization conformance pack. |

Errors: [`InsufficientPermissionsException`](shapes-1.md#insufficientpermissionsexception), [`MaxNumberOfOrganizationConformancePacksExceededException`](shapes-1.md#maxnumberoforganizationconformancepacksexceededexception), [`NoAvailableOrganizationException`](shapes-1.md#noavailableorganizationexception), [`OrganizationAccessDeniedException`](shapes-1.md#organizationaccessdeniedexception), [`OrganizationAllFeaturesNotEnabledException`](shapes-1.md#organizationallfeaturesnotenabledexception), [`OrganizationConformancePackTemplateValidationException`](shapes-1.md#organizationconformancepacktemplatevalidationexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutRemediationConfigurations`

- Adds or updates the remediation configuration with a specific Config rule with the selected target or action. The API creates the `RemediationConfiguration` object for the Config rule. The Config rule must already exist for you to add a remediation configuration. The target (SSM document) must exist and have permissions to use the target.<br>Note:<br>Be aware of backward incompatible changes<br>If you make backward incompatible changes to the SSM document, you must call this again to ensure the remediations can run.<br>This API does not support adding remediation configurations for service-linked Config Rules such as Organization Config rules, the rules deployed by conformance packs, and rules deployed by Amazon Web Services Security Hub.<br>Note:<br>Required fields<br>For manual remediation configuration, you need to provide a value for `automationAssumeRole` or use a value in the `assumeRole`field to remediate your resources. The SSM automation document can use either as long as it maps to a valid parameter.<br>However, for automatic remediation configuration, the only valid `assumeRole` field value is `AutomationAssumeRole` and you need to provide a value for `AutomationAssumeRole` to remediate your resources.<br>Note:<br>Auto remediation can be initiated even for compliant resources<br>If you enable auto remediation for a specific Config rule using the [PutRemediationConfigurations](https://docs.aws.amazon.com/config/latest/APIReference/emAPI_PutRemediationConfigurations.html) API or the Config console, it initiates the remediation process for all non-compliant resources for that specific rule. The auto remediation process relies on the compliance data snapshot which is captured on a periodic basis. Any non-compliant resource that is updated between the snapshot schedule will continue to be remediated based on the last known compliance data snapshot.<br>This means that in some cases auto remediation can be initiated even for compliant resources, since the bootstrap processor uses a database that can have stale evaluation results based on the last known compliance data snapshot.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutRemediationConfigurations`
- CLI: `aws configservice put-remediation-configurations`
- boto3: `put_remediation_configurations` (client `config`)
- IAM actions: `config:PutRemediationConfigurations`, `iam:PassRole`

Request (`PutRemediationConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RemediationConfigurations` | list<[RemediationConfiguration](shapes-2.md#remediationconfiguration)> | yes | length 0..25 | A list of remediation configuration objects. |

Response (`PutRemediationConfigurationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedBatches` | list<[FailedRemediationBatch](shapes-2.md#failedremediationbatch)> |  | Returns a list of failed remediation batch objects. |

Errors: [`InsufficientPermissionsException`](shapes-1.md#insufficientpermissionsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `PutRemediationExceptions`

- A remediation exception is when a specified resource is no longer considered for auto-remediation. This API adds a new exception or updates an existing exception for a specified resource with a specified Config rule.<br>Note:<br>Exceptions block auto remediation<br>Config generates a remediation exception when a problem occurs running a remediation action for a specified resource. Remediation exceptions blocks auto-remediation until the exception is cleared.<br>Note:<br>Manual remediation is recommended when placing an exception<br>When placing an exception on an Amazon Web Services resource, it is recommended that remediation is set as manual remediation until the given Config rule for the specified resource evaluates the resource as `NON_COMPLIANT`. Once the resource has been evaluated as `NON_COMPLIANT`, you can add remediation exceptions and change the remediation type back from Manual to Auto if you want to use auto-remediation. Otherwise, using auto-remediation before a `NON_COMPLIANT` evaluation result can delete resources before the exception is applied.<br>Note:<br>Exceptions can only be performed on non-compliant resources<br>Placing an exception can only be performed on resources that are `NON_COMPLIANT`. If you use this API for `COMPLIANT` resources or resources that are `NOT_APPLICABLE`, a remediation exception will not be generated. For more information on the conditions that initiate the possible Config evaluation results, see [Concepts | Config Rules](https://docs.aws.amazon.com/config/latest/developerguide/config-concepts.html#aws-config-rules) in the Config Developer Guide.<br>Note:<br>Exceptions cannot be placed on service-linked remediation actions<br>You cannot place an exception on service-linked remediation actions, such as remediation actions put by an organizational conformance pack.<br>Note:<br>Auto remediation can be initiated even for compliant resources<br>If you enable auto remediation for a specific Config rule using the [PutRemediationConfigurations](https://docs.aws.amazon.com/config/latest/APIReference/emAPI_PutRemediationConfigurations.html) API or the Config console, it initiates the remediation process for all non-compliant resources for that specific rule. The auto remediation process relies on the compliance data snapshot which is captured on a periodic basis. Any non-compliant resource that is updated between the snapshot schedule will continue to be remediated based on the last known compliance data snapshot.<br>This means that in some cases auto remediation can be initiated even for compliant resources, since the bootstrap processor uses a database that can have stale evaluation results based on the last known compliance data snapshot.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutRemediationExceptions`
- CLI: `aws configservice put-remediation-exceptions`
- boto3: `put_remediation_exceptions` (client `config`)
- IAM actions: `config:PutRemediationExceptions`

Request (`PutRemediationExceptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | yes | length 1..128; pattern `\S` | The name of the Config rule for which you want to create remediation exception. |
| `ResourceKeys` | list<[RemediationExceptionResourceKey](shapes-2.md#remediationexceptionresourcekey)> | yes | length 1..100 | An exception list of resource exception keys to be processed with the current request. Config adds exception for each resource key. For example, Config adds 3 exceptions for 3 resource keys. |
| `Message` | string | no | length 1..1024 | The message contains an explanation of the exception. |
| `ExpirationTime` | timestamp | no |  | The exception is automatically deleted after the expiration date. |

Response (`PutRemediationExceptionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedBatches` | list<[FailedRemediationExceptionBatch](shapes-2.md#failedremediationexceptionbatch)> |  | Returns a list of failed remediation exceptions batch objects. Each object in the batch consists of a list of failed items and failure messages. |

Errors: [`InsufficientPermissionsException`](shapes-1.md#insufficientpermissionsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `PutResourceConfig`

- Records the configuration state for the resource provided in the request. The configuration state of a resource is represented in Config as Configuration Items. Once this API records the configuration item, you can retrieve the list of configuration items for the custom resource type using existing Config APIs.<br>Note:<br>The custom resource type must be registered with CloudFormation. This API accepts the configuration item registered with CloudFormation.<br>When you call this API, Config only stores configuration state of the resource provided in the request. This API does not change or remediate the configuration of the resource.<br>Write-only schema properites are not recorded as part of the published configuration item.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutResourceConfig`
- CLI: `aws configservice put-resource-config`
- boto3: `put_resource_config` (client `config`)
- IAM actions: `config:PutResourceConfig`

Request (`PutResourceConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | yes | length 1..196 | The type of the resource. The custom resource type must be registered with CloudFormation.<br>Note:<br>You cannot use the organization names “amzn”, “amazon”, “alexa”, “custom” with custom resource types. It is the first part of the ResourceType up to the first ::. |
| `SchemaVersionId` | string | yes | length 1..128; pattern `^[A-Za-z0-9-]+$` | Version of the schema registered for the ResourceType in CloudFormation. |
| `ResourceId` | string | yes | length 1..768 | Unique identifier of the resource. |
| `ResourceName` | string | no |  | Name of the resource. |
| `Configuration` | string | yes |  | The configuration object of the resource in valid JSON format. It must match the schema registered with CloudFormation.<br>Note:<br>The configuration JSON must not exceed 64 KB. |
| `Tags` | map<string, string> | no |  | Tags associated with the resource.<br>Note:<br>This field is not to be confused with the Amazon Web Services-wide tag feature for Amazon Web Services resources. Tags for `PutResourceConfig` are tags that you supply for the configuration items of your custom resources. |

Response: none

Errors: [`InsufficientPermissionsException`](shapes-1.md#insufficientpermissionsexception), [`MaxActiveResourcesExceededException`](shapes-1.md#maxactiveresourcesexceededexception), [`NoRunningConfigurationRecorderException`](shapes-1.md#norunningconfigurationrecorderexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutRetentionConfiguration`

- Creates and updates the retention configuration with details about retention period (number of days) that Config stores your historical information. The API creates the `RetentionConfiguration` object and names the object as default. When you have a `RetentionConfiguration` object named default, calling the API modifies the default object.<br>Note:<br>Currently, Config supports only one retention configuration per region in your account.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutRetentionConfiguration`
- CLI: `aws configservice put-retention-configuration`
- boto3: `put_retention_configuration` (client `config`)
- IAM actions: `config:PutRetentionConfiguration`

Request (`PutRetentionConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetentionPeriodInDays` | integer | yes | range 30..2557 | Number of days Config stores your historical information.<br>Note:<br>Currently, only applicable to the configuration item history. |

Response (`PutRetentionConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RetentionConfiguration` | [RetentionConfiguration](shapes-2.md#retentionconfiguration) |  | Returns a retention configuration object. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MaxNumberOfRetentionConfigurationsExceededException`](shapes-1.md#maxnumberofretentionconfigurationsexceededexception)

### `PutServiceLinkedConfigurationRecorder`

- Creates a service-linked configuration recorder that is linked to a specific Amazon Web Services service based on the `ServicePrincipal` you specify.<br>The configuration recorder's `name`, `recordingGroup`, `recordingMode`, and `recordingScope` is set by the service that is linked to the configuration recorder.<br>For more information and a list of supported services/service principals, see [Working with the Configuration Recorder](https://docs.aws.amazon.com/config/latest/developerguide/stop-start-recorder.html) in the Config Developer Guide.<br>This API creates a service-linked role `AWSServiceRoleForConfig` in your account. The service-linked role is created only when the role does not exist in your account.<br>Note:<br>The recording scope determines if you receive configuration items<br>The recording scope is set by the service that is linked to the configuration recorder and determines whether you receive configuration items (CIs) in the delivery channel. If the recording scope is internal, you will not receive CIs in the delivery channel.<br>Tags are added at creation and cannot be updated with this operation<br>Use [TagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_TagResource.html) and [UntagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_UntagResource.html) to update tags after creation.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutServiceLinkedConfigurationRecorder`
- CLI: `aws configservice put-service-linked-configuration-recorder`
- boto3: `put_service_linked_configuration_recorder` (client `config`)
- IAM actions: `config:PutServiceLinkedConfigurationRecorder`, `config:TagResource`

Request (`PutServiceLinkedConfigurationRecorderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServicePrincipal` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The service principal of the Amazon Web Services service for the service-linked configuration recorder that you want to create. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | The tags for a service-linked configuration recorder. Each tag consists of a key and an optional value, both of which you define. |

Response (`PutServiceLinkedConfigurationRecorderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..1000 | The Amazon Resource Name (ARN) of the specified configuration recorder. |
| `Name` | string | length 1..256 | The name of the specified configuration recorder.<br>For service-linked configuration recorders, Config automatically assigns a name that has the prefix "`AWSConfigurationRecorderFor`" to the new service-linked configuration recorder. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InsufficientPermissionsException`](shapes-1.md#insufficientpermissionsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutStoredQuery`

- Saves a new query or updates an existing saved query. The `QueryName` must be unique for a single Amazon Web Services account and a single Amazon Web Services Region. You can create upto 300 queries in a single Amazon Web Services account and a single Amazon Web Services Region.<br>Note:<br>Tags are added at creation and cannot be updated<br>`PutStoredQuery` is an idempotent API. Subsequent requests won’t create a duplicate resource if one was already created. If a following request has different `tags` values, Config will ignore these differences and treat it as an idempotent request of the previous. In this case, `tags` will not be updated, even if they are different.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutStoredQuery`
- CLI: `aws configservice put-stored-query`
- boto3: `put_stored_query` (client `config`)
- IAM actions: `config:PutStoredQuery`, `config:TagResource`

Request (`PutStoredQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StoredQuery` | [StoredQuery](shapes-2.md#storedquery) | yes |  | A list of `StoredQuery` objects. The mandatory fields are `QueryName` and `Expression`.<br>Note:<br>When you are creating a query, you must provide a query name and an expression. When you are updating a query, you must provide a query name but updating the description is optional. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | A list of `Tags` object. |

Response (`PutStoredQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `QueryArn` | string | length 1..500; pattern `^arn:aws[a-z\-]*:config:[a-z\-\d]+:\d+:stored-query/[a-zA-Z0-9-_]+/query-[a-zA-Z\d-_/]+$` | Amazon Resource Name (ARN) of the query. For example, arn:partition:service:region:account-id:resource-type/resource-name/resource-id. |

Errors: [`ResourceConcurrentModificationException`](shapes-2.md#resourceconcurrentmodificationexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

### `PutThirdPartyServiceLinkedConfigurationRecorder`

- Creates or updates a service-linked configuration recorder that is linked to a third-party cloud service provider based on the `ConnectorArn` you specify.<br>The configuration recorder's `name`, `recordingGroup`, `recordingMode`, and `recordingScope` is set by the service that is linked to the configuration recorder.<br>If a service-linked configuration recorder already exists for the specified service principal and connector, calling this operation again updates the `ScopeConfiguration`.<br>Note:<br>This operation can only be called by the Amazon Web Services service linked to the configuration recorder<br>Customers cannot call this operation directly. Only the linked Amazon Web Services service can create or update the service-linked configuration recorder.<br>Note:<br>Tags are added at creation and cannot be updated with this operation<br>Use [TagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_TagResource.html) and [UntagResource](https://docs.aws.amazon.com/config/latest/APIReference/API_UntagResource.html) to update tags after creation.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.PutThirdPartyServiceLinkedConfigurationRecorder`
- CLI: `aws configservice put-third-party-service-linked-configuration-recorder`
- boto3: `put_third_party_service_linked_configuration_recorder` (client `config`)
- IAM actions: `config:GetConnector`, `config:PutThirdPartyServiceLinkedConfigurationRecorder`

Request (`PutThirdPartyServiceLinkedConfigurationRecorderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServicePrincipal` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The service principal of the Amazon Web Services service for the service-linked configuration recorder that you want to create. |
| `ConnectorArn` | string | yes | length 1..1000 | The Amazon Resource Name (ARN) of the connector that specifies the connection between the third-party cloud service provider and Config. The specified connector must exist. |
| `ScopeConfiguration` | [ScopeConfiguration](shapes-2.md#scopeconfiguration) | yes |  | Specifies the scope of resources to record from the third-party cloud service provider. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | The tags for a service-linked configuration recorder. Each tag consists of a key and an optional value, both of which you define. |

Response (`PutThirdPartyServiceLinkedConfigurationRecorderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..1000 | The Amazon Resource Name (ARN) of the specified configuration recorder. |
| `Name` | string | length 1..256 | The name of the specified configuration recorder. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InsufficientPermissionsException`](shapes-1.md#insufficientpermissionsexception), [`ValidationException`](shapes-3.md#validationexception)

### `SelectAggregateResourceConfig`

- Accepts a structured query language (SQL) SELECT command and an aggregator to query configuration state of Amazon Web Services resources across multiple accounts and regions, performs the corresponding search, and returns resource configurations matching the properties.<br>For more information about query components, see the [Query Components](https://docs.aws.amazon.com/config/latest/developerguide/query-components.html) section in the Config Developer Guide.<br>Note:<br>If you run an aggregation query (i.e., using `GROUP BY` or using aggregate functions such as `COUNT`; e.g., `SELECT resourceId, COUNT(*) WHERE resourceType = 'AWS::IAM::Role' GROUP BY resourceId`) and do not specify the `MaxResults` or the `Limit` query parameters, the default page size is set to 500.<br>If you run a non-aggregation query (i.e., not using `GROUP BY` or aggregate function; e.g., `SELECT * WHERE resourceType = 'AWS::IAM::Role'`) and do not specify the `MaxResults` or the `Limit` query parameters, the default page size is set to 25.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.SelectAggregateResourceConfig`
- CLI: `aws configservice select-aggregate-resource-config`
- boto3: `select_aggregate_resource_config` (client `config`)
- IAM actions: `config:SelectAggregateResourceConfig`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Results`, pageSize `Limit`

Request (`SelectAggregateResourceConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | yes | length 1..4096 | The SQL query SELECT command. |
| `ConfigurationAggregatorName` | string | yes | length 1..256; pattern `^[\w\-]+$` | The name of the configuration aggregator. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of query results returned on each page. |
| `MaxResults` | integer | no | range 0..100; model default `0` | The maximum number of query results returned on each page. Config also allows the Limit request parameter. |
| `NextToken` | string | no |  | The nextToken string returned in a previous request that you use to request the next page of results in a paginated response. |

Response (`SelectAggregateResourceConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Results` | list<string> |  | Returns the results for the SQL query. |
| `QueryInfo` | [QueryInfo](shapes-2.md#queryinfo) |  |  |
| `NextToken` | string |  | The nextToken string returned in a previous request that you use to request the next page of results in a paginated response. |

Errors: [`InvalidExpressionException`](shapes-1.md#invalidexpressionexception), [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NoSuchConfigurationAggregatorException`](shapes-1.md#nosuchconfigurationaggregatorexception)

### `SelectResourceConfig`

- Accepts a structured query language (SQL) `SELECT` command, performs the corresponding search, and returns resource configurations matching the properties.<br>For more information about query components, see the [Query Components](https://docs.aws.amazon.com/config/latest/developerguide/query-components.html) section in the Config Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.SelectResourceConfig`
- CLI: `aws configservice select-resource-config`
- boto3: `select_resource_config` (client `config`)
- IAM actions: `config:SelectResourceConfig`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Results`, pageSize `Limit`

Request (`SelectResourceConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | yes | length 1..4096 | The SQL query `SELECT` command. |
| `Limit` | integer | no | range 0..100; model default `0` | The maximum number of query results returned on each page. |
| `NextToken` | string | no |  | The `nextToken` string returned in a previous request that you use to request the next page of results in a paginated response. |

Response (`SelectResourceConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Results` | list<string> |  | Returns the results for the SQL query. |
| `QueryInfo` | [QueryInfo](shapes-2.md#queryinfo) |  | Returns the `QueryInfo` object. |
| `NextToken` | string |  | The `nextToken` string returned in a previous request that you use to request the next page of results in a paginated response. |

Errors: [`InvalidExpressionException`](shapes-1.md#invalidexpressionexception), [`InvalidLimitException`](shapes-1.md#invalidlimitexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `StartConfigRulesEvaluation`

- Runs an on-demand evaluation for the specified Config rules against the last known configuration state of the resources. Use `StartConfigRulesEvaluation` when you want to test that a rule you updated is working as expected. `StartConfigRulesEvaluation` does not re-record the latest configuration state for your resources. It re-runs an evaluation against the last known state of your resources.<br>You can specify up to 25 Config rules per request.<br>An existing `StartConfigRulesEvaluation` call for the specified rules must complete before you can call the API again. If you chose to have Config stream to an Amazon SNS topic, you will receive a `ConfigRuleEvaluationStarted` notification when the evaluation starts.<br>Note:<br>You don't need to call the `StartConfigRulesEvaluation` API to run an evaluation for a new rule. When you create a rule, Config evaluates your resources against the rule automatically.<br>The `StartConfigRulesEvaluation` API is useful if you want to run on-demand evaluations, such as the following example:<br>- You have a custom rule that evaluates your IAM resources every 24 hours.<br>- You update your Lambda function to add additional conditions to your rule.<br>- Instead of waiting for the next periodic evaluation, you call the `StartConfigRulesEvaluation` API.<br>- Config invokes your Lambda function and evaluates your IAM resources.<br>- Your custom rule will still run periodic evaluations every 24 hours.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.StartConfigRulesEvaluation`
- CLI: `aws configservice start-config-rules-evaluation`
- boto3: `start_config_rules_evaluation` (client `config`)
- IAM actions: `config:StartConfigRulesEvaluation`

Request (`StartConfigRulesEvaluationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleNames` | list<string> | no | length 1..25 | The list of names of Config rules that you want to run evaluations for. |

Response (`StartConfigRulesEvaluationResponse`):

(no members)

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchConfigRuleException`](shapes-1.md#nosuchconfigruleexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception)

### `StartConfigurationRecorder`

- Starts the customer managed configuration recorder. The customer managed configuration recorder will begin recording configuration changes for the resource types you specify.<br>You must have created a delivery channel to successfully start the customer managed configuration recorder. You can use the [PutDeliveryChannel](https://docs.aws.amazon.com/config/latest/APIReference/API_PutDeliveryChannel.html) operation to create a delivery channel.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.StartConfigurationRecorder`
- CLI: `aws configservice start-configuration-recorder`
- boto3: `start_configuration_recorder` (client `config`)
- IAM actions: `config:StartConfigurationRecorder`

Request (`StartConfigurationRecorderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationRecorderName` | string | yes | length 1..256 | The name of the customer managed configuration recorder that you want to start. |

Response: none

Errors: [`NoAvailableDeliveryChannelException`](shapes-1.md#noavailabledeliverychannelexception), [`NoSuchConfigurationRecorderException`](shapes-1.md#nosuchconfigurationrecorderexception), [`UnmodifiableEntityException`](shapes-3.md#unmodifiableentityexception)

### `StartRemediationExecution`

- Runs an on-demand remediation for the specified Config rules against the last known remediation configuration. It runs an execution against the current state of your resources. Remediation execution is asynchronous.<br>You can specify up to 100 resource keys per request. An existing StartRemediationExecution call for the specified resource keys must complete before you can call the API again.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.StartRemediationExecution`
- CLI: `aws configservice start-remediation-execution`
- boto3: `start_remediation_execution` (client `config`)
- IAM actions: `config:StartRemediationExecution`

Request (`StartRemediationExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | yes | length 1..128; pattern `\S` | The list of names of Config rules that you want to run remediation execution for. |
| `ResourceKeys` | list<[ResourceKey](shapes-2.md#resourcekey)> | yes | length 1..100 | A list of resource keys to be processed with the current request. Each element in the list consists of the resource type and resource ID. |

Response (`StartRemediationExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailureMessage` | string |  | Returns a failure message. For example, the resource is already compliant. |
| `FailedItems` | list<[ResourceKey](shapes-2.md#resourcekey)> | length 1..100 | For resources that have failed to start execution, the API returns a resource key object. |

Errors: [`InsufficientPermissionsException`](shapes-1.md#insufficientpermissionsexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoSuchRemediationConfigurationException`](shapes-1.md#nosuchremediationconfigurationexception)

### `StartResourceEvaluation`

- Runs an on-demand evaluation for the specified resource to determine whether the resource details will comply with configured Config rules. You can also use it for evaluation purposes. Config recommends using an evaluation context. It runs an execution against the resource details with all of the Config rules in your account that match with the specified proactive mode and resource type.<br>Note:<br>Ensure you have the `cloudformation:DescribeType` role setup to validate the resource type schema.<br>You can find the [Resource type schema](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html) in "Amazon Web Services public extensions" within the CloudFormation registry or with the following CLI commmand: `aws cloudformation describe-type --type-name "AWS::S3::Bucket" --type RESOURCE`.<br>For more information, see [Managing extensions through the CloudFormation registry](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry.html#registry-view) and [Amazon Web Services resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the CloudFormation User Guide.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.StartResourceEvaluation`
- CLI: `aws configservice start-resource-evaluation`
- boto3: `start_resource_evaluation` (client `config`)
- IAM actions: `config:StartResourceEvaluation`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `cloudformation:DescribeType`

Request (`StartResourceEvaluationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceDetails` | [ResourceDetails](shapes-2.md#resourcedetails) | yes |  | Returns a `ResourceDetails` object. |
| `EvaluationContext` | [EvaluationContext](shapes-1.md#evaluationcontext) | no |  | Returns an `EvaluationContext` object. |
| `EvaluationMode` | [EvaluationMode](shapes-1.md#evaluationmode) | yes |  | The mode of an evaluation.<br>Note:<br>The only valid value for this API is `PROACTIVE`. |
| `EvaluationTimeout` | integer | no | range 0..3600; model default `0` | The timeout for an evaluation. The default is 900 seconds. You cannot specify a number greater than 3600. If you specify 0, Config uses the default. |
| `ClientToken` | string | no | length 64..256 | A client token is a unique, case-sensitive string of up to 64 ASCII characters. To make an idempotent API request using one of these actions, specify a client token in the request.<br>Note:<br>Avoid reusing the same client token for other API requests. If you retry a request that completed successfully using the same client token and the same parameters, the retry succeeds without performing any further actions. If you retry a successful request using the same client token, but one or more of the parameters are different, other than the Region or Availability Zone, the retry fails with an IdempotentParameterMismatch error. |

Response (`StartResourceEvaluationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceEvaluationId` | string | length 1..128 | A unique ResourceEvaluationId that is associated with a single execution. |

Errors: [`IdempotentParameterMismatch`](shapes-1.md#idempotentparametermismatch), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `StopConfigurationRecorder`

- Stops the customer managed configuration recorder. The customer managed configuration recorder will stop recording configuration changes for the resource types you have specified.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.StopConfigurationRecorder`
- CLI: `aws configservice stop-configuration-recorder`
- boto3: `stop_configuration_recorder` (client `config`)
- IAM actions: `config:StopConfigurationRecorder`

Request (`StopConfigurationRecorderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationRecorderName` | string | yes | length 1..256 | The name of the customer managed configuration recorder that you want to stop. |

Response: none

Errors: [`NoSuchConfigurationRecorderException`](shapes-1.md#nosuchconfigurationrecorderexception), [`UnmodifiableEntityException`](shapes-3.md#unmodifiableentityexception)

### `TagResource`

- Associates the specified tags to a resource with the specified `ResourceArn`. If existing tags on a resource are not specified in the request parameters, they are not changed. If existing tags are specified, however, then their values will be updated. When a resource is deleted, the tags associated with that resource are deleted as well.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.TagResource`
- CLI: `aws configservice tag-resource`
- boto3: `tag_resource` (client `config`)
- IAM actions: `config:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1000 | The Amazon Resource Name (ARN) that identifies the resource for which to list the tags. The following resources are supported:<br>- `ConfigurationRecorder`<br>- `ConfigRule`<br>- `OrganizationConfigRule`<br>- `ConformancePack`<br>- `OrganizationConformancePack`<br>- `ConfigurationAggregator`<br>- `AggregationAuthorization`<br>- `StoredQuery`<br>- `Connector` |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes | length 1..50 | An array of tag object. |

Response: none

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-3.md#toomanytagsexception), [`ValidationException`](shapes-3.md#validationexception)

### `UntagResource`

- Deletes specified tags from a resource.
- HTTP: `POST /` with `X-Amz-Target: StarlingDoveService.UntagResource`
- CLI: `aws configservice untag-resource`
- boto3: `untag_resource` (client `config`)
- IAM actions: `config:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1000 | The Amazon Resource Name (ARN) that identifies the resource for which to list the tags. The following resources are supported:<br>- `ConfigurationRecorder`<br>- `ConfigRule`<br>- `OrganizationConfigRule`<br>- `ConformancePack`<br>- `OrganizationConformancePack`<br>- `ConfigurationAggregator`<br>- `AggregationAuthorization`<br>- `StoredQuery`<br>- `Connector` |
| `TagKeys` | list<string> | yes | length 1..50 | The keys of the tags to be removed. |

Response: none

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_config.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/config/2014-11-12/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/configservice/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
