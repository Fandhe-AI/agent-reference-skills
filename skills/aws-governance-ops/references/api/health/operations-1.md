---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/health/service/2016-08-04/health-2016-08-04.json
---

# AWS Health APIs and Notifications operations (health)

## Signature / Usage

Operations of `health` (sdkId `Health`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ConfigureTags`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSHealth_20160804.ConfigureTags
```

## Options / Props

### `ConfigureTags`

- Configures which resource tag keys are tracked by Health for your account. This operation replaces the existing configuration with the specified tag keys. Only configured tag keys will appear in Health event data.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.ConfigureTags`
- CLI: `aws health configure-tags`
- boto3: `configure_tags` (client `health`)
- IAM actions: `health:ConfigureTags`
- Idempotent

Request (`ConfigureTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tagKeys` | list<[ConfigureTagsTagKey](shapes-1.md#configuretagstagkey)> | yes | length 1..10 | The list of resource tag keys to configure for Health event tracking. |

Response (`ConfigureTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `configuredTagKeys` | list<[ResourceTagKey](shapes-1.md#resourcetagkey)> | length 1..10 | The list of resource tag keys that were successfully configured. |

### `ConfigureTagsForOrganization`

- Configures which tag keys are tracked by Health for all accounts in your organization. This operation replaces the existing configuration with the specified tag keys. Only configured tag keys will appear in Health event data across the organization.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.ConfigureTagsForOrganization`
- CLI: `aws health configure-tags-for-organization`
- boto3: `configure_tags_for_organization` (client `health`)
- IAM actions: `health:ConfigureTagsForOrganization`
- Idempotent

Request (`ConfigureTagsForOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tagKeys` | list<[TagKeyForOrganization](shapes-1.md#tagkeyfororganization)> | yes | length 1..10 | The list of tag keys to configure for Health event tracking across the organization. |

Response (`ConfigureTagsForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `configuredTagKeys` | list<[OrganizationTagKey](shapes-1.md#organizationtagkey)> | length 1..10 | The list of tag keys that were successfully configured for the organization, with the current status of each tag key. |

### `DescribeAffectedAccountsForOrganization`

- Returns a list of accounts in the organization from Organizations that are affected by the provided event. For more information about the different types of Health events, see [Event](https://docs.aws.amazon.com/health/latest/APIReference/API_Event.html).<br>Before you can call this operation, you must first enable Health to work with Organizations. To do this, call the [EnableHealthServiceAccessForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_EnableHealthServiceAccessForOrganization.html) operation from your organization's management account.<br>Note:<br>This API operation uses pagination. Specify the `nextToken` parameter in the next request to return more results.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeAffectedAccountsForOrganization`
- CLI: `aws health describe-affected-accounts-for-organization`
- boto3: `describe_affected_accounts_for_organization` (client `health`)
- IAM actions: `health:DescribeAffectedAccountsForOrganization`, `organizations:ListAccounts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `affectedAccounts`, pageSize `maxResults`
- Idempotent

Request (`DescribeAffectedAccountsForOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventArn` | string | yes | length 0..1600; pattern `^arn:aws(-[a-z]+(-[a-z]+)?)?:health:[^:]*:[^:]*:event(?:/[\w-]+){3}$` | The unique identifier for the event. The event ARN has the `arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID` format.<br>For example, an event ARN might look like the following:<br>`arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456` |
| `nextToken` | string | no | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |
| `maxResults` | integer | no | range 10..100 | The maximum number of items to return in one batch, between 10 and 100, inclusive. |
| `filter` | [AffectedAccountFilter](shapes-1.md#affectedaccountfilter) | no |  | Values to narrow the results returned. |

Response (`DescribeAffectedAccountsForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `affectedAccounts` | list<string> |  | A JSON set of elements of the affected accounts. |
| `affectedAccountEntities` | list<[AccountEntity](shapes-1.md#accountentity)> |  | The list of affected account entities, including account IDs and their associated tags. |
| `eventScopeCode` | [eventScopeCode](shapes-1.md#eventscopecode) |  | This parameter specifies if the Health event is a public Amazon Web Services service event or an account-specific event.<br>- If the `eventScopeCode` value is `PUBLIC`, then the `affectedAccounts` value is always empty.<br>- If the `eventScopeCode` value is `ACCOUNT_SPECIFIC`, then the `affectedAccounts` value lists the affected Amazon Web Services accounts in your organization. For example, if an event affects a service such as Amazon Elastic Compute Cloud and you have Amazon Web Services accounts that use that service, those account IDs appear in the response.<br>- If the `eventScopeCode` value is `NONE`, then the `eventArn` that you specified in the request is invalid or doesn't exist. |
| `nextToken` | string | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |

Errors: [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken)

### `DescribeAffectedEntities`

- Returns a list of entities that have been affected by the specified events, based on the specified filter criteria. Entities can refer to individual customer resources, groups of customer resources, or any other construct, depending on the Amazon Web Services service. Events that have impact beyond that of the affected entities, or where the extent of impact is unknown, include at least one entity indicating this.<br>At least one event ARN is required.<br>Note:<br>- This API operation uses pagination. Specify the `nextToken` parameter in the next request to return more results.<br>- This operation supports resource-level permissions. You can use this operation to allow or deny access to specific Health events. For more information, see [Resource- and action-based conditions](https://docs.aws.amazon.com/health/latest/ug/security_iam_id-based-policy-examples.html#resource-action-based-conditions) in the Health User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeAffectedEntities`
- CLI: `aws health describe-affected-entities`
- boto3: `describe_affected_entities` (client `health`)
- IAM actions: `health:DescribeAffectedEntities`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `entities`, pageSize `maxResults`
- Idempotent

Request (`DescribeAffectedEntitiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | [EntityFilter](shapes-1.md#entityfilter) | yes |  | Values to narrow the results returned. At least one event ARN is required. |
| `locale` | string | no | length 2..256; pattern `^.{2,256}$` | The locale (language) to return information in. English (en) is the default and the only supported value at this time. |
| `nextToken` | string | no | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |
| `maxResults` | integer | no | range 1..100 | The maximum number of items to return in one batch, between 1 and 100, inclusive. |

Response (`DescribeAffectedEntitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `entities` | list<[AffectedEntity](shapes-1.md#affectedentity)> |  | The entities that match the filter criteria. |
| `nextToken` | string | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |

Errors: [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken), [`UnsupportedLocale`](shapes-1.md#unsupportedlocale)

### `DescribeAffectedEntitiesForOrganization`

- Returns a list of entities that have been affected by one or more events for one or more accounts in your organization in Organizations, based on the filter criteria. Entities can refer to individual customer resources, groups of customer resources, or any other construct, depending on the Amazon Web Services service.<br>At least one event Amazon Resource Name (ARN) and account ID are required.<br>Before you can call this operation, you must first enable Health to work with Organizations. To do this, call the [EnableHealthServiceAccessForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_EnableHealthServiceAccessForOrganization.html) operation from your organization's management account.<br>Note:<br>- This API operation uses pagination. Specify the `nextToken` parameter in the next request to return more results.<br>- This operation doesn't support resource-level permissions. You can't use this operation to allow or deny access to specific Health events. For more information, see [Resource- and action-based conditions](https://docs.aws.amazon.com/health/latest/ug/security_iam_id-based-policy-examples.html#resource-action-based-conditions) in the Health User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeAffectedEntitiesForOrganization`
- CLI: `aws health describe-affected-entities-for-organization`
- boto3: `describe_affected_entities_for_organization` (client `health`)
- IAM actions: `health:DescribeAffectedEntitiesForOrganization`, `organizations:ListAccounts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `entities`, pageSize `maxResults`
- Idempotent

Request (`DescribeAffectedEntitiesForOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `organizationEntityFilters` | list<[EventAccountFilter](shapes-1.md#eventaccountfilter)> | no | length 1..10; deprecated: This property is deprecated, use organizationEntityAccountFilters instead. | A JSON set of elements including the `awsAccountId` and the `eventArn`. |
| `locale` | string | no | length 2..256; pattern `^.{2,256}$` | The locale (language) to return information in. English (en) is the default and the only supported value at this time. |
| `nextToken` | string | no | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |
| `maxResults` | integer | no | range 1..100 | The maximum number of items to return in one batch, between 1 and 100, inclusive. |
| `organizationEntityAccountFilters` | list<[EntityAccountFilter](shapes-1.md#entityaccountfilter)> | no | length 1..10 | A JSON set of elements including the `awsAccountId`, `eventArn` and a set of `statusCodes`. |

Response (`DescribeAffectedEntitiesForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `entities` | list<[AffectedEntity](shapes-1.md#affectedentity)> |  | A JSON set of elements including the `awsAccountId` and its `entityArn`, `entityValue` and its `entityArn`, `lastUpdatedTime`, and `statusCode`. |
| `failedSet` | list<[OrganizationAffectedEntitiesErrorItem](shapes-1.md#organizationaffectedentitieserroritem)> |  | A JSON set of elements of the failed response, including the `awsAccountId`, `errorMessage`, `errorName`, and `eventArn`. |
| `nextToken` | string | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |

Errors: [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken), [`UnsupportedLocale`](shapes-1.md#unsupportedlocale)

### `DescribeEntityAggregates`

- Returns the number of entities that are affected by each of the specified events.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeEntityAggregates`
- CLI: `aws health describe-entity-aggregates`
- boto3: `describe_entity_aggregates` (client `health`)
- IAM actions: `health:DescribeEntityAggregates`
- Idempotent

Request (`DescribeEntityAggregatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventArns` | list<string> | no | length 1..50 | A list of event ARNs (unique identifiers). For example: `"arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-CDE456", "arn:aws:health:us-west-1::event/EBS/AWS_EBS_LOST_VOLUME/AWS_EBS_LOST_VOLUME_CHI789_JKL101"` |
| `filter` | [EntityAggregateFilter](shapes-1.md#entityaggregatefilter) | no |  | Values to narrow the results returned. |

Response (`DescribeEntityAggregatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `entityAggregates` | list<[EntityAggregate](shapes-1.md#entityaggregate)> |  | The number of entities that are affected by each of the specified events. |

### `DescribeEntityAggregatesForOrganization`

- Returns a list of entity aggregates for your Organizations that are affected by each of the specified events.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeEntityAggregatesForOrganization`
- CLI: `aws health describe-entity-aggregates-for-organization`
- boto3: `describe_entity_aggregates_for_organization` (client `health`)
- IAM actions: `health:DescribeEntityAggregatesForOrganization`, `organizations:ListAccounts`
- Idempotent

Request (`DescribeEntityAggregatesForOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventArns` | list<string> | yes | length 1..25 | A list of event ARNs (unique identifiers). For example: `"arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-CDE456", "arn:aws:health:us-west-1::event/EBS/AWS_EBS_LOST_VOLUME/AWS_EBS_LOST_VOLUME_CHI789_JKL101"` |
| `awsAccountIds` | list<string> | no | length 1..25 | A list of 12-digit Amazon Web Services account numbers that contains the affected entities. |
| `filter` | [OrganizationEntityAggregateFilter](shapes-1.md#organizationentityaggregatefilter) | no |  | Values to narrow the results returned. |

Response (`DescribeEntityAggregatesForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `organizationEntityAggregates` | list<[OrganizationEntityAggregate](shapes-1.md#organizationentityaggregate)> |  | The list of entity aggregates for each of the specified accounts that are affected by each of the specified events. |

### `DescribeEventAggregates`

- Returns the number of events of each event type (issue, scheduled change, and account notification). If no filter is specified, the counts of all events in each category are returned.<br>Note:<br>This API operation uses pagination. Specify the `nextToken` parameter in the next request to return more results.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeEventAggregates`
- CLI: `aws health describe-event-aggregates`
- boto3: `describe_event_aggregates` (client `health`)
- IAM actions: `health:DescribeEventAggregates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `eventAggregates`, pageSize `maxResults`
- Idempotent

Request (`DescribeEventAggregatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | [EventFilter](shapes-1.md#eventfilter) | no |  | Values to narrow the results returned. |
| `aggregateField` | [eventAggregateField](shapes-1.md#eventaggregatefield) | yes |  | The only currently supported value is `eventTypeCategory`. |
| `maxResults` | integer | no | range 10..100 | The maximum number of items to return in one batch, between 10 and 100, inclusive. |
| `nextToken` | string | no | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |

Response (`DescribeEventAggregatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `eventAggregates` | list<[EventAggregate](shapes-1.md#eventaggregate)> |  | The number of events in each category that meet the optional filter criteria. |
| `nextToken` | string | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |

Errors: [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken)

### `DescribeEventDetails`

- Returns detailed information about one or more specified events. Information includes standard event data (Amazon Web Services Region, service, and so on, as returned by [DescribeEvents](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEvents.html)), a detailed event description, and possible additional metadata that depends upon the nature of the event. Affected entities are not included. To retrieve the entities, use the [DescribeAffectedEntities](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeAffectedEntities.html) operation.<br>If a specified event can't be retrieved, an error message is returned for that event.<br>Note:<br>This operation supports resource-level permissions. You can use this operation to allow or deny access to specific Health events. For more information, see [Resource- and action-based conditions](https://docs.aws.amazon.com/health/latest/ug/security_iam_id-based-policy-examples.html#resource-action-based-conditions) in the Health User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeEventDetails`
- CLI: `aws health describe-event-details`
- boto3: `describe_event_details` (client `health`)
- IAM actions: `health:DescribeEventDetails`
- Idempotent

Request (`DescribeEventDetailsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventArns` | list<string> | yes | length 1..10 | A list of event ARNs (unique identifiers). For example: `"arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-CDE456", "arn:aws:health:us-west-1::event/EBS/AWS_EBS_LOST_VOLUME/AWS_EBS_LOST_VOLUME_CHI789_JKL101"` |
| `locale` | string | no | length 2..256; pattern `^.{2,256}$` | The locale (language) to return information in. English (en) is the default and the only supported value at this time. |

Response (`DescribeEventDetailsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `successfulSet` | list<[EventDetails](shapes-1.md#eventdetails)> |  | Information about the events that could be retrieved. |
| `failedSet` | list<[EventDetailsErrorItem](shapes-1.md#eventdetailserroritem)> |  | Error messages for any events that could not be retrieved. |

Errors: [`UnsupportedLocale`](shapes-1.md#unsupportedlocale)

### `DescribeEventDetailsForOrganization`

- Returns detailed information about one or more specified events for one or more Amazon Web Services accounts in your organization. This information includes standard event data (such as the Amazon Web Services Region and service), an event description, and (depending on the event) possible metadata. This operation doesn't return affected entities, such as the resources related to the event. To return affected entities, use the [DescribeAffectedEntitiesForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeAffectedEntitiesForOrganization.html) operation.<br>Note:<br>Before you can call this operation, you must first enable Health to work with Organizations. To do this, call the [EnableHealthServiceAccessForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_EnableHealthServiceAccessForOrganization.html) operation from your organization's management account.<br>When you call the `DescribeEventDetailsForOrganization` operation, specify the `organizationEventDetailFilters` object in the request. Depending on the Health event type, note the following differences:<br>- To return event details for a public event, you must specify a null value for the `awsAccountId` parameter. If you specify an account ID for a public event, Health returns an error message because public events aren't specific to an account.<br>- To return event details for an event that is specific to an account in your organization, you must specify the `awsAccountId` parameter in the request. If you don't specify an account ID, Health returns an error message because the event is specific to an account in your organization.<br>For more information, see [Event](https://docs.aws.amazon.com/health/latest/APIReference/API_Event.html).<br>Note:<br>This operation doesn't support resource-level permissions. You can't use this operation to allow or deny access to specific Health events. For more information, see [Resource- and action-based conditions](https://docs.aws.amazon.com/health/latest/ug/security_iam_id-based-policy-examples.html#resource-action-based-conditions) in the Health User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeEventDetailsForOrganization`
- CLI: `aws health describe-event-details-for-organization`
- boto3: `describe_event_details_for_organization` (client `health`)
- IAM actions: `health:DescribeEventDetailsForOrganization`, `organizations:ListAccounts`
- Idempotent

Request (`DescribeEventDetailsForOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `organizationEventDetailFilters` | list<[EventAccountFilter](shapes-1.md#eventaccountfilter)> | yes | length 1..10 | A set of JSON elements that includes the `awsAccountId` and the `eventArn`. |
| `locale` | string | no | length 2..256; pattern `^.{2,256}$` | The locale (language) to return information in. English (en) is the default and the only supported value at this time. |

Response (`DescribeEventDetailsForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `successfulSet` | list<[OrganizationEventDetails](shapes-1.md#organizationeventdetails)> |  | Information about the events that could be retrieved. |
| `failedSet` | list<[OrganizationEventDetailsErrorItem](shapes-1.md#organizationeventdetailserroritem)> |  | Error messages for any events that could not be retrieved. |

Errors: [`UnsupportedLocale`](shapes-1.md#unsupportedlocale)

### `DescribeEventTypes`

- Returns the event types that meet the specified filter criteria. You can use this API operation to find information about the Health event, such as the category, Amazon Web Services service, and event code. The metadata for each event appears in the [EventType](https://docs.aws.amazon.com/health/latest/APIReference/API_EventType.html) object.<br>If you don't specify a filter criteria, the API operation returns all event types, in no particular order.<br>Note:<br>This API operation uses pagination. Specify the `nextToken` parameter in the next request to return more results.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeEventTypes`
- CLI: `aws health describe-event-types`
- boto3: `describe_event_types` (client `health`)
- IAM actions: `health:DescribeEventTypes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `eventTypes`, pageSize `maxResults`
- Idempotent

Request (`DescribeEventTypesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | [EventTypeFilter](shapes-1.md#eventtypefilter) | no |  | Values to narrow the results returned. |
| `locale` | string | no | length 2..256; pattern `^.{2,256}$` | The locale (language) to return information in. English (en) is the default and the only supported value at this time. |
| `nextToken` | string | no | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |
| `maxResults` | integer | no | range 10..100 | The maximum number of items to return in one batch, between 10 and 100, inclusive.<br>Note:<br>If you don't specify the `maxResults` parameter, this operation returns a maximum of 30 items by default. |

Response (`DescribeEventTypesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `eventTypes` | list<[EventType](shapes-1.md#eventtype)> |  | A list of event types that match the filter criteria. Event types have a category (`issue`, `accountNotification`, or `scheduledChange`), a service (for example, `EC2`, `RDS`, `DATAPIPELINE`, `BILLING`), and a code (in the format `AWS_SERVICE_DESCRIPTION`; for example, `AWS_EC2_SYSTEM_MAINTENANCE_EVENT`). |
| `nextToken` | string | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |

Errors: [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken), [`UnsupportedLocale`](shapes-1.md#unsupportedlocale)

### `DescribeEvents`

- Returns information about events that meet the specified filter criteria. Events are returned in a summary form and do not include the detailed description, any additional metadata that depends on the event type, or any affected resources. To retrieve that information, use the [DescribeEventDetails](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEventDetails.html) and [DescribeAffectedEntities](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeAffectedEntities.html) operations.<br>If no filter criteria are specified, all events are returned. Results are sorted by `lastModifiedTime`, starting with the most recent event.<br>Note:<br>- When you call the `DescribeEvents` operation and specify an entity for the `entityValues` parameter, Health might return public events that aren't specific to that resource. For example, if you call `DescribeEvents` and specify an ID for an Amazon Elastic Compute Cloud (Amazon EC2) instance, Health might return events that aren't specific to that resource or service. To get events that are specific to a service, use the `services` parameter in the `filter` object. For more information, see [Event](https://docs.aws.amazon.com/health/latest/APIReference/API_Event.html).<br>- This API operation uses pagination. Specify the `nextToken` parameter in the next request to return more results.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeEvents`
- CLI: `aws health describe-events`
- boto3: `describe_events` (client `health`)
- IAM actions: `health:DescribeEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `events`, pageSize `maxResults`
- Idempotent

Request (`DescribeEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | [EventFilter](shapes-1.md#eventfilter) | no |  | Values to narrow the results returned. |
| `nextToken` | string | no | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |
| `maxResults` | integer | no | range 1..100 | The maximum number of items to return in one batch, between 1 and 100, inclusive. |
| `locale` | string | no | length 2..256; pattern `^.{2,256}$` | The locale (language) to return information in. English (en) is the default and the only supported value at this time. |

Response (`DescribeEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `events` | list<[Event](shapes-1.md#event)> |  | The events that match the specified filter criteria. |
| `nextToken` | string | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |

Errors: [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken), [`UnsupportedLocale`](shapes-1.md#unsupportedlocale)

### `DescribeEventsForOrganization`

- Returns information about events across your organization in Organizations. You can use the`filters` parameter to specify the events that you want to return. Events are returned in a summary form and don't include the affected accounts, detailed description, any additional metadata that depends on the event type, or any affected resources. To retrieve that information, use the following operations:<br>- [DescribeAffectedAccountsForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeAffectedAccountsForOrganization.html)<br>- [DescribeEventDetailsForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEventDetailsForOrganization.html)<br>- [DescribeAffectedEntitiesForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeAffectedEntitiesForOrganization.html)<br>If you don't specify a `filter`, the `DescribeEventsForOrganizations` returns all events across your organization. Results are sorted by `lastModifiedTime`, starting with the most recent event.<br>For more information about the different types of Health events, see [Event](https://docs.aws.amazon.com/health/latest/APIReference/API_Event.html).<br>Before you can call this operation, you must first enable Health to work with Organizations. To do this, call the [EnableHealthServiceAccessForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_EnableHealthServiceAccessForOrganization.html) operation from your organization's management account.<br>Note:<br>This API operation uses pagination. Specify the `nextToken` parameter in the next request to return more results.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeEventsForOrganization`
- CLI: `aws health describe-events-for-organization`
- boto3: `describe_events_for_organization` (client `health`)
- IAM actions: `health:DescribeEventsForOrganization`, `organizations:ListAccounts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `events`, pageSize `maxResults`
- Idempotent

Request (`DescribeEventsForOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | [OrganizationEventFilter](shapes-1.md#organizationeventfilter) | no |  | Values to narrow the results returned. |
| `nextToken` | string | no | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |
| `maxResults` | integer | no | range 1..100 | The maximum number of items to return in one batch, between 1 and 100, inclusive. |
| `locale` | string | no | length 2..256; pattern `^.{2,256}$` | The locale (language) to return information in. English (en) is the default and the only supported value at this time. |

Response (`DescribeEventsForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `events` | list<[OrganizationEvent](shapes-1.md#organizationevent)> |  | The events that match the specified filter criteria. |
| `nextToken` | string | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |

Errors: [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken), [`UnsupportedLocale`](shapes-1.md#unsupportedlocale)

### `DescribeHealthServiceStatusForOrganization`

- This operation provides status information on enabling or disabling Health to work with your organization. To call this operation, you must use the organization's management account.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeHealthServiceStatusForOrganization`
- CLI: `aws health describe-health-service-status-for-organization`
- boto3: `describe_health_service_status_for_organization` (client `health`)
- IAM actions: `health:DescribeHealthServiceStatusForOrganization`, `organizations:ListAccounts`
- Idempotent

Request: none

Response (`DescribeHealthServiceStatusForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `healthServiceAccessStatusForOrganization` | string |  | Information about the status of enabling or disabling the Health organizational view feature in your organization.<br>Valid values are `ENABLED \| DISABLED \| PENDING`. |

### `DescribeServiceLifecycle`

- Returns lifecycle information for Amazon Web Services services, including end-of-life dates, version recommendations, and lifecycle events.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeServiceLifecycle`
- CLI: `aws health describe-service-lifecycle`
- boto3: `describe_service_lifecycle` (client `health`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `serviceLifecycles`, pageSize `maxResults`
- Idempotent

Request (`DescribeServiceLifecycleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | [ServiceLifecycleFilter](shapes-1.md#servicelifecyclefilter) | no |  | Values to narrow the results returned. |
| `nextToken` | string | no | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |
| `maxResults` | integer | no | range 1..20 | The maximum number of items to return in one batch, between 10 and 100, inclusive. |

Response (`DescribeServiceLifecycleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceLifecycles` | list<[ServiceLifecycle](shapes-1.md#servicelifecycle)> |  | The list of service lifecycle entries matching the filter criteria. |
| `nextToken` | string | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |

Errors: [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken)

### `DescribeTagKeys`

- Returns the list of resource tag keys configured for Health event tracking in your account.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeTagKeys`
- CLI: `aws health describe-tag-keys`
- boto3: `describe_tag_keys` (client `health`)
- IAM actions: `health:DescribeTagKeys`
- Idempotent

Request: none

Response (`DescribeTagKeysResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `keys` | list<[ResourceTagKey](shapes-1.md#resourcetagkey)> |  | The list of configured resource tag keys and their status. |

### `DescribeTagKeysForOrganization`

- Returns the list of tag keys configured for Health event tracking across your organization.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeTagKeysForOrganization`
- CLI: `aws health describe-tag-keys-for-organization`
- boto3: `describe_tag_keys_for_organization` (client `health`)
- IAM actions: `health:DescribeTagKeysForOrganization`, `organizations:ListAccounts`
- Idempotent

Request: none

Response (`DescribeTagKeysForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `keys` | list<[OrganizationTagKey](shapes-1.md#organizationtagkey)> |  | The list of configured tag keys for the organization and their status. |

### `DescribeTags`

- Returns the resource tags associated with Health events for your account. Use this operation to retrieve the actual tag key-value pairs attached to affected entities.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeTags`
- CLI: `aws health describe-tags`
- boto3: `describe_tags` (client `health`)
- IAM actions: `health:DescribeTags`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `tags`, pageSize `maxResults`
- Idempotent

Request (`DescribeTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |
| `maxResults` | integer | no | range 1..100 | The maximum number of items to return in one batch, between 10 and 100, inclusive. |

Response (`DescribeTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[AccountTag](shapes-1.md#accounttag)> |  | The list of resource tags associated with Health events. |
| `nextToken` | string | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |

Errors: [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken)

### `DescribeTagsForOrganization`

- Returns the tags associated with Health events across all accounts in your organization.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeTagsForOrganization`
- CLI: `aws health describe-tags-for-organization`
- boto3: `describe_tags_for_organization` (client `health`)
- IAM actions: `health:DescribeTagsForOrganization`, `organizations:ListAccounts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `tags`, pageSize `maxResults`
- Idempotent

Request (`DescribeTagsForOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | [DescribeTagsForOrganizationFilter](shapes-1.md#describetagsfororganizationfilter) | no |  | Values to narrow the results returned. |
| `nextToken` | string | no | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |
| `maxResults` | integer | no | range 1..100 | The maximum number of items to return in one batch, between 10 and 100, inclusive. |

Response (`DescribeTagsForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[OrganizationTag](shapes-1.md#organizationtag)> |  | The list of tags associated with Health events across the organization. |
| `nextToken` | string | length 4..10000; pattern `^[a-zA-Z0-9=/+_.-]{4,10000}$` | If the results of a search are large, only a portion of the results are returned, and a `nextToken` pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value. |

Errors: [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken)

### `DescribeTagsOnboardingStatus`

- Returns the current onboarding status of the Health tags feature for your account.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeTagsOnboardingStatus`
- CLI: `aws health describe-tags-onboarding-status`
- boto3: `describe_tags_onboarding_status` (client `health`)
- IAM actions: `health:DescribeTagsOnboardingStatus`
- Idempotent

Request: none

Response (`DescribeTagsOnboardingStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | [TagsOnboardingStatus](shapes-1.md#tagsonboardingstatus) |  | The current onboarding status of the tags feature for the account. |

### `DescribeTagsOnboardingStatusForOrganization`

- Returns the current onboarding status of the Health tags feature for your organization.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DescribeTagsOnboardingStatusForOrganization`
- CLI: `aws health describe-tags-onboarding-status-for-organization`
- boto3: `describe_tags_onboarding_status_for_organization` (client `health`)
- IAM actions: `health:DescribeTagsOnboardingStatusForOrganization`, `organizations:ListAccounts`
- Idempotent

Request: none

Response (`DescribeTagsOnboardingStatusForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | [TagsOnboardingStatusForOrganization](shapes-1.md#tagsonboardingstatusfororganization) |  | The current onboarding status of the tags feature for the organization. |

### `DisableHealthServiceAccessForOrganization`

- Disables Health from working with Organizations. To call this operation, you must sign in to the organization's management account. For more information, see [Aggregating Health events](https://docs.aws.amazon.com/health/latest/ug/aggregate-events.html) in the Health User Guide.<br>This operation doesn't remove the service-linked role from the management account in your organization. You must use the IAM console, API, or Command Line Interface (CLI) to remove the service-linked role. For more information, see [Deleting a Service-Linked Role](https://docs.aws.amazon.com/IAM/latest/UserGuide/using-service-linked-roles.html#delete-service-linked-role) in the IAM User Guide.<br>Note:<br>You can also disable the organizational feature by using the Organizations [DisableAWSServiceAccess](https://docs.aws.amazon.com/organizations/latest/APIReference/API_DisableAWSServiceAccess.html) API operation. After you call this operation, Health stops aggregating events for all other Amazon Web Services accounts in your organization. If you call the Health API operations for organizational view, Health returns an error. Health continues to aggregate health events for your Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DisableHealthServiceAccessForOrganization`
- CLI: `aws health disable-health-service-access-for-organization`
- boto3: `disable_health_service_access_for_organization` (client `health`)
- IAM actions: `health:DisableHealthServiceAccessForOrganization`, `organizations:DisableAWSServiceAccess`, `organizations:ListAccounts`
- Idempotent

Request: none

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception)

### `DisableTags`

- Disables the Health tags feature for your account. After disabling, Health events will no longer include resource tag information. Previously configured tag keys are discarded.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DisableTags`
- CLI: `aws health disable-tags`
- boto3: `disable_tags` (client `health`)
- IAM actions: `health:DisableTags`
- Idempotent

Request: none

Response: none

### `DisableTagsForOrganization`

- Disables the Health tags feature for all accounts in your organization.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.DisableTagsForOrganization`
- CLI: `aws health disable-tags-for-organization`
- boto3: `disable_tags_for_organization` (client `health`)
- IAM actions: `health:DisableTagsForOrganization`, `organizations:ListAccounts`
- Idempotent

Request: none

Response: none

### `EnableHealthServiceAccessForOrganization`

- Enables Health to work with Organizations. You can use the organizational view feature to aggregate events from all Amazon Web Services accounts in your organization in a centralized location.<br>This operation also creates a service-linked role for the management account in the organization.<br>Note:<br>To call this operation, you must meet the following requirements:<br>- You must have a Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan from [Amazon Web Services Support](http://aws.amazon.com/premiumsupport/) to use the Health API. If you call the Health API from an Amazon Web Services account that doesn't have a Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan, you receive a `SubscriptionRequiredException` error.<br>- You must have permission to call this operation from the organization's management account. For example IAM policies, see [Health identity-based policy examples](https://docs.aws.amazon.com/health/latest/ug/security_iam_id-based-policy-examples.html).<br>If you don't have the required support plan, you can instead use the Health console to enable the organizational view feature. For more information, see [Aggregating Health events](https://docs.aws.amazon.com/health/latest/ug/aggregate-events.html) in the Health User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.EnableHealthServiceAccessForOrganization`
- CLI: `aws health enable-health-service-access-for-organization`
- boto3: `enable_health_service_access_for_organization` (client `health`)
- IAM actions: `health:EnableHealthServiceAccessForOrganization`, `iam:CreateServiceLinkedRole`, `organizations:EnableAWSServiceAccess`, `organizations:ListAccounts`
- Idempotent

Request: none

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception)

### `EnableTags`

- Enables the Health tags feature for your account. Once enabled, Health events will include resource tag information for affected entities. If the feature is already enabled, this operation has no effect.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.EnableTags`
- CLI: `aws health enable-tags`
- boto3: `enable_tags` (client `health`)
- IAM actions: `health:EnableTags`
- Idempotent

Request: none

Response: none

### `EnableTagsForOrganization`

- Enables the Health tags feature for all accounts in your organization. Once enabled, Health events will include resource tag information for affected entities across your organization.
- HTTP: `POST /` with `X-Amz-Target: AWSHealth_20160804.EnableTagsForOrganization`
- CLI: `aws health enable-tags-for-organization`
- boto3: `enable_tags_for_organization` (client `health`)
- IAM actions: `health:EnableTagsForOrganization`
- Idempotent

Request: none

Response: none

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/health/service/2016-08-04/health-2016-08-04.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `DescribeAffectedEntitiesForOrganization`: `organizationEntityFilters` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated, use organizationEntityAccountFilters instead.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_health.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/health/2016-08-04/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/health/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
