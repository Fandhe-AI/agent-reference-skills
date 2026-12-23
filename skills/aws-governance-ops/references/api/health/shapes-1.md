---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/health/service/2016-08-04/health-2016-08-04.json
---

# AWS Health APIs and Notifications data types (health)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `health`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/health/service/2016-08-04/health-2016-08-04.json#L2003-L2013 (shape `AccountTagType`, lines 2003-2013 of the model file, verbatim):

```json
    "com.amazonaws.health#AccountTagType": {
      "type": "enum",
      "members": {
        "ACCOUNT_RESOURCE_TAG": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ACCOUNT_RESOURCE_TAG"
          }
        }
      }
    },
```

## Options / Props

### AccountEntity

- Kind: structure
- An entity representing an affected account, including its account ID and associated tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 0..12; pattern `^\S+$` | The 12-digit Amazon Web Services account numbers that contains the affected entities. |
| `accountTags` | map<string, string> | no | length 0..10 | A map of tag key-value pairs attached to the affected account. |

### AccountEntityAggregate

- Kind: structure
- The number of entities in an account that are impacted by a specific event aggregated by the entity status codes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 0..1600; pattern `^arn:aws(-[a-z]+(-[a-z]+)?)?:health:[^:]*:[^:]*:event(?:/[\w-]+){3}$` | The 12-digit Amazon Web Services account numbers that contains the affected entities. |
| `count` | integer | no | model default `0` | The number of entities that match the filter criteria for the specified events. |
| `statuses` | map<[entityStatusCode](shapes-1.md#entitystatuscode), integer> | no |  | The number of affected entities aggregated by the entity status codes. |

### AccountTag

- Kind: structure
- A tag key-value pair associated with a resource in an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no | length 0..127; pattern `^.{0,127}$` | The tag key. |
| `value` | string | no | length 0..255; pattern `^.{0,255}$` | The tag value. |
| `type` | [AccountTagType](shapes-1.md#accounttagtype) | no |  | The type of tag (resource tag or account tag). |

### AccountTagType

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT_RESOURCE_TAG` |  |

### AffectedAccountFilter

- Kind: structure
- A filter for narrowing down affected accounts in an organization event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventArn` | string | no | length 0..1600; pattern `^arn:aws(-[a-z]+(-[a-z]+)?)?:health:[^:]*:[^:]*:event(?:/[\w-]+){3}$` | The unique identifier for the event. The event ARN has the `arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID` format.<br>For example, an event ARN might look like the following:<br>`arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456` |
| `tags` | map<string, list<string>> | no | length 0..10 | A map of tag keys to lists of tag values. A tag matches when its key is in the map and its value is one of the values listed for that key. Matching is case sensitive, and the filter matches when at least one key in the map matches.<br>An account is returned when its own tags, or the tags of one of its affected resources, match. |

### AffectedEntity

- Kind: structure
- Information about an entity that is affected by a Health event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityArn` | string | no | length 0..1600; pattern `^.{0,1600}$` | The unique identifier for the entity. Format: `arn:aws:health:entity-region:aws-account:entity/entity-id`. Example: `arn:aws:health:us-east-1:111222333444:entity/AVh5GGT7ul1arKr1sE1K` |
| `eventArn` | string | no | length 0..1600; pattern `^arn:aws(-[a-z]+(-[a-z]+)?)?:health:[^:]*:[^:]*:event(?:/[\w-]+){3}$` | The unique identifier for the event. The event ARN has the `arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID` format.<br>For example, an event ARN might look like the following:<br>`arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456` |
| `entityValue` | string | no | length 0..1224; pattern `^.{0,1224}$` | The ID of the affected entity. |
| `entityUrl` | string | no |  | The URL of the affected entity. |
| `awsAccountId` | string | no | length 0..12; pattern `^\S+$` | The 12-digit Amazon Web Services account number that contains the affected entity. |
| `lastUpdatedTime` | timestamp | no |  | The most recent time that the entity was updated. |
| `statusCode` | [entityStatusCode](shapes-1.md#entitystatuscode) | no |  | The most recent status of the entity affected by the event. The possible values are `IMPAIRED`, `UNIMPAIRED`, `UNKNOWN`, `PENDING`, and `RESOLVED`. |
| `resourceTags` | map<string, string> | no | length 0..10 | A map of resource tag key-value pairs attached to the affected entity. |
| `accountTags` | map<string, string> | no | length 0..10 | A map of account tag key-value pairs for the account that owns the affected entity. This field is returned only by DescribeAffectedEntitiesForOrganization and is not populated by DescribeAffectedEntities. |
| `entityMetadata` | map<string, string> | no |  | Additional metadata about the affected entity. |

### ConcurrentModificationException

- Kind: structure (error, client)
- [EnableHealthServiceAccessForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_EnableHealthServiceAccessForOrganization.html) is already in progress. Wait for the action to complete before trying again. To get the current status, use the [DescribeHealthServiceStatusForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeHealthServiceStatusForOrganization.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConfigureTagsTagKey

- Kind: structure
- A resource tag key to configure for Health event tracking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..127; pattern `^[a-zA-Z0-9 _.:\/=+\-@]{1,127}$` | The tag key name. |
| `enabledForEventBridge` | boolean | no | model default `false` | Whether this tag key is enabled for EventBridge notifications. |

### DateTimeRange

- Kind: structure
- A range of dates and times that is used by the [EventFilter](https://docs.aws.amazon.com/health/latest/APIReference/API_EventFilter.html) and [EntityFilter](https://docs.aws.amazon.com/health/latest/APIReference/API_EntityFilter.html) objects. If `from` is set and `to` is set: match items where the timestamp (`startTime`, `endTime`, or `lastUpdatedTime`) is between `from` and `to` inclusive. If `from` is set and `to` is not set: match items where the timestamp value is equal to or after `from`. If `from` is not set and `to` is set: match items where the timestamp value is equal to or before `to`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `from` | timestamp | no |  | The starting date and time of a time range. |
| `to` | timestamp | no |  | The ending date and time of a time range. |

### DescribeTagsForOrganizationFilter

- Kind: structure
- A filter for narrowing down the tags returned by DescribeTagsForOrganization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tagTypes` | list<[OrganizationTagType](shapes-1.md#organizationtagtype)> | no | length 1..2 | The types of tags to include in the results. |

### EntityAccountFilter

- Kind: structure
- A JSON set of elements including the `awsAccountId`, `eventArn` and a set of `statusCodes`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventArn` | string | yes | length 0..1600; pattern `^arn:aws(-[a-z]+(-[a-z]+)?)?:health:[^:]*:[^:]*:event(?:/[\w-]+){3}$` | The unique identifier for the event. The event ARN has the `arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID` format.<br>For example, an event ARN might look like the following:<br>`arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456` |
| `awsAccountId` | string | no | length 0..12; pattern `^\S+$` | The 12-digit Amazon Web Services account numbers that contains the affected entities. |
| `statusCodes` | list<[entityStatusCode](shapes-1.md#entitystatuscode)> | no | length 1..5 | A list of entity status codes. |
| `tags` | map<string, list<string>> | no | length 0..10 | A map of tag keys to lists of tag values. A tag matches when its key is in the map and its value is one of the values listed for that key. Matching is case sensitive, and the filter matches when at least one key in the map matches.<br>An entity is returned when the tags of the resource, or of the account it belongs to, match. When you specify several filters in `organizationEntityAccountFilters`, the tags must be identical in every filter. |

### EntityAggregate

- Kind: structure
- The number of entities that are affected by one or more events. Returned by the [DescribeEntityAggregates](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEntityAggregates.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventArn` | string | no | length 0..1600; pattern `^arn:aws(-[a-z]+(-[a-z]+)?)?:health:[^:]*:[^:]*:event(?:/[\w-]+){3}$` | The unique identifier for the event. The event ARN has the `arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID` format.<br>For example, an event ARN might look like the following:<br>`arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456` |
| `count` | integer | no | model default `0` | The number of entities that match the criteria for the specified events. |
| `statuses` | map<[entityStatusCode](shapes-1.md#entitystatuscode), integer> | no |  | The number of affected entities aggregated by the entity status codes. |

### EntityAggregateFilter

- Kind: structure
- A filter for narrowing down the entity aggregates returned by DescribeEntityAggregates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, list<string>> | no | length 0..10 | A map of tag keys to lists of tag values. A tag matches when its key is in the map and its value is one of the values listed for that key. Matching is case sensitive, and the filter matches when at least one key in the map matches.<br>Only entities whose tags match are included in the aggregates. |

### EntityFilter

- Kind: structure
- The values to use to filter results from the [DescribeAffectedEntities](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeAffectedEntities.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventArns` | list<string> | yes | length 1..10 | A list of event ARNs (unique identifiers). For example: `"arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-CDE456", "arn:aws:health:us-west-1::event/EBS/AWS_EBS_LOST_VOLUME/AWS_EBS_LOST_VOLUME_CHI789_JKL101"` |
| `entityArns` | list<string> | no | length 1..99 | A list of entity ARNs (unique identifiers). |
| `entityValues` | list<string> | no | length 1..99 | A list of IDs for affected entities. |
| `lastUpdatedTimes` | list<[DateTimeRange](shapes-1.md#datetimerange)> | no | length 1..10 | A list of the most recent dates and times that the entity was updated. |
| `tags` | map<string, list<string>> | no | length 0..10 | A map of tag keys to lists of tag values. A tag matches when its key is in the map and its value is one of the values listed for that key. The filter matches when at least one key in the map matches. |
| `statusCodes` | list<[entityStatusCode](shapes-1.md#entitystatuscode)> | no | length 1..5 | A list of entity status codes (`IMPAIRED`, `UNIMPAIRED`, or `UNKNOWN`). |

### Event

- Kind: structure
- Summary information about an Health event.<br>Health events can be public or account-specific:<br>- Public events might be service events that are not specific to an Amazon Web Services account. For example, if there is an issue with an Amazon Web Services Region, Health provides information about the event, even if you don't use services or resources in that Region.<br>- Account-specific events are specific to either your Amazon Web Services account or an account in your organization. For example, if there's an issue with Amazon Elastic Compute Cloud in a Region that you use, Health provides information about the event and the affected resources in the account.<br>You can determine if an event is public or account-specific by using the `eventScopeCode` parameter. For more information, see [eventScopeCode](https://docs.aws.amazon.com/health/latest/APIReference/API_Event.html#AWSHealth-Type-Event-eventScopeCode).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 0..1600; pattern `^arn:aws(-[a-z]+(-[a-z]+)?)?:health:[^:]*:[^:]*:event(?:/[\w-]+){3}$` | The unique identifier for the event. The event ARN has the `arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID` format.<br>For example, an event ARN might look like the following:<br>`arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456` |
| `service` | string | no | length 2..30; pattern `^[^:/]{2,30}$` | The Amazon Web Services service that is affected by the event. For example, `EC2`, `RDS`. |
| `eventTypeCode` | string | no | length 3..100; pattern `^[a-zA-Z0-9\_\-]{3,100}$` | The unique identifier for the event type. The format is `AWS_SERVICE_DESCRIPTION`; for example, `AWS_EC2_SYSTEM_MAINTENANCE_EVENT`. |
| `eventTypeCategory` | [eventTypeCategory](shapes-1.md#eventtypecategory) | no | length 3..255 | A list of event type category codes. Possible values are `issue`, `accountNotification`, or `scheduledChange`. Currently, the `investigation` value isn't supported at this time. |
| `region` | string | no | length 2..25; pattern `^[^:/]{2,25}$` | The Amazon Web Services Region name of the event. |
| `availabilityZone` | string | no | length 6..18; pattern `^[a-z]{2,4}\-[0-9a-z\-]{4,16}$` | The Amazon Web Services Availability Zone of the event. For example, us-east-1a. |
| `startTime` | timestamp | no |  | The date and time that the event began. |
| `endTime` | timestamp | no |  | The date and time that the event ended. |
| `lastUpdatedTime` | timestamp | no |  | The most recent date and time that the event was updated. |
| `statusCode` | [eventStatusCode](shapes-1.md#eventstatuscode) | no |  | The most recent status of the event. Possible values are `open`, `closed`, and `upcoming`. |
| `eventScopeCode` | [eventScopeCode](shapes-1.md#eventscopecode) | no |  | This parameter specifies if the Health event is a public Amazon Web Services service event or an account-specific event.<br>- If the `eventScopeCode` value is `PUBLIC`, then the `affectedAccounts` value is always empty.<br>- If the `eventScopeCode` value is `ACCOUNT_SPECIFIC`, then the `affectedAccounts` value lists the affected Amazon Web Services accounts in your organization. For example, if an event affects a service such as Amazon Elastic Compute Cloud and you have Amazon Web Services accounts that use that service, those account IDs appear in the response.<br>- If the `eventScopeCode` value is `NONE`, then the `eventArn` that you specified in the request is invalid or doesn't exist. |
| `actionability` | [EventActionability](shapes-1.md#eventactionability) | no |  | The actionability classification of the event. Possible values are `ACTION_REQUIRED`, `ACTION_MAY_BE_REQUIRED` and `INFORMATIONAL`. Events with `ACTION_REQUIRED` actionability require customer action to resolve or mitigate the event. Events with `ACTION_MAY_BE_REQUIRED` actionability indicates that the current status is unknown or conditional and inspection is needed to determine if action is required. Events with `INFORMATIONAL` actionability are provided for awareness and do not require immediate action. |
| `personas` | list<[EventPersona](shapes-1.md#eventpersona)> | no | length 1..3 | A list of persona classifications that indicate the target audience for the event. Possible values are `OPERATIONS`, `SECURITY`, and `BILLING`. Events can be associated with multiple personas to indicate relevance to different teams or roles within an organization. |

### EventAccountFilter

- Kind: structure
- The values used to filter results from the [DescribeEventDetailsForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEventDetailsForOrganization.html) and [DescribeAffectedEntitiesForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeAffectedEntitiesForOrganization.html) operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventArn` | string | yes | length 0..1600; pattern `^arn:aws(-[a-z]+(-[a-z]+)?)?:health:[^:]*:[^:]*:event(?:/[\w-]+){3}$` | The unique identifier for the event. The event ARN has the `arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID` format.<br>For example, an event ARN might look like the following:<br>`arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456` |
| `awsAccountId` | string | no | length 0..12; pattern `^\S+$` | The 12-digit Amazon Web Services account numbers that contains the affected entities. |

### EventActionability

- Kind: enum

| Value | Description |
|---|---|
| `ACTION_REQUIRED` |  |
| `ACTION_MAY_BE_REQUIRED` |  |
| `INFORMATIONAL` |  |

### EventAggregate

- Kind: structure
- The number of events of each issue type. Returned by the [DescribeEventAggregates](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEventAggregates.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aggregateValue` | string | no |  | The issue type for the associated count. |
| `count` | integer | no | model default `0` | The number of events of the associated issue type. |

### EventDescription

- Kind: structure
- The detailed description of the event. Included in the information returned by the [DescribeEventDetails](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEventDetails.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `latestDescription` | string | no |  | The most recent description of the event. |

### EventDetails

- Kind: structure
- Detailed information about an event. A combination of an [Event](https://docs.aws.amazon.com/health/latest/APIReference/API_Event.html) object, an [EventDescription](https://docs.aws.amazon.com/health/latest/APIReference/API_EventDescription.html) object, and additional metadata about the event. Returned by the [DescribeEventDetails](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEventDetails.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `event` | [Event](shapes-1.md#event) | no |  | Summary information about the event. |
| `eventDescription` | [EventDescription](shapes-1.md#eventdescription) | no |  | The most recent description of the event. |
| `eventMetadata` | map<string, string> | no |  | Additional metadata about the event. |

### EventDetailsErrorItem

- Kind: structure
- Error information returned when a [DescribeEventDetails](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEventDetails.html) operation can't find a specified event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventArn` | string | no | length 0..1600; pattern `^arn:aws(-[a-z]+(-[a-z]+)?)?:health:[^:]*:[^:]*:event(?:/[\w-]+){3}$` | The unique identifier for the event. The event ARN has the `arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID` format.<br>For example, an event ARN might look like the following:<br>`arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456` |
| `errorName` | string | no |  | The name of the error. |
| `errorMessage` | string | no |  | A message that describes the error. |

### EventFilter

- Kind: structure
- The values to use to filter results from the [DescribeEvents](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEvents.html) and [DescribeEventAggregates](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEventAggregates.html) operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionabilities` | list<[EventActionability](shapes-1.md#eventactionability)> | no | length 1..3 | A list of actionability values to filter events. Use this to filter events based on whether they require action (`ACTION_REQUIRED`), may require action (`ACTION_MAY_BE_REQUIRED`) or are informational (`INFORMATIONAL`). |
| `eventArns` | list<string> | no | length 1..10 | A list of event ARNs (unique identifiers). For example: `"arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-CDE456", "arn:aws:health:us-west-1::event/EBS/AWS_EBS_LOST_VOLUME/AWS_EBS_LOST_VOLUME_CHI789_JKL101"` |
| `eventTypeCodes` | list<string> | no | length 1..10 | A list of unique identifiers for event types. For example, `"AWS_EC2_SYSTEM_MAINTENANCE_EVENT","AWS_RDS_MAINTENANCE_SCHEDULED".` |
| `services` | list<string> | no | length 1..10 | The Amazon Web Services services associated with the event. For example, `EC2`, `RDS`. |
| `regions` | list<string> | no | length 1..10 | A list of Amazon Web Services Regions. |
| `availabilityZones` | list<string> | no |  | A list of Amazon Web Services Availability Zones. |
| `startTimes` | list<[DateTimeRange](shapes-1.md#datetimerange)> | no | length 1..10 | A list of dates and times that the event began. |
| `endTimes` | list<[DateTimeRange](shapes-1.md#datetimerange)> | no | length 1..10 | A list of dates and times that the event ended. |
| `lastUpdatedTimes` | list<[DateTimeRange](shapes-1.md#datetimerange)> | no | length 1..10 | A list of dates and times that the event was last updated. |
| `entityArns` | list<string> | no | length 1..99 | A list of entity ARNs (unique identifiers). |
| `entityValues` | list<string> | no | length 1..99 | A list of entity identifiers, such as EC2 instance IDs (`i-34ab692e`) or EBS volumes (`vol-426ab23e`). |
| `eventTypeCategories` | list<[eventTypeCategory](shapes-1.md#eventtypecategory)> | no | length 1..10 | A list of event type category codes. Possible values are `issue`, `accountNotification`, or `scheduledChange`. Currently, the `investigation` value isn't supported at this time. |
| `tags` | map<string, list<string>> | no | length 0..10 | A map of tag keys to lists of tag values. A tag matches when its key is in the map and its value is one of the values listed for that key. The filter matches when at least one key in the map matches. |
| `eventStatusCodes` | list<[eventStatusCode](shapes-1.md#eventstatuscode)> | no | length 1..6 | A list of event status codes. |
| `personas` | list<[EventPersona](shapes-1.md#eventpersona)> | no | length 1..3 | A list of persona values to filter events. Use this to filter events based on their target audience: `OPERATIONS`, `SECURITY`, or `BILLING`. |

### EventPersona

- Kind: enum

| Value | Description |
|---|---|
| `OPERATIONS` |  |
| `SECURITY` |  |
| `BILLING` |  |

### EventType

- Kind: structure
- Contains the metadata about a type of event that is reported by Health. The `EventType` shows the category, service, and the event type code of the event. For example, an `issue` might be the category, `EC2` the service, and `AWS_EC2_SYSTEM_MAINTENANCE_EVENT` the event type code.<br>You can use the [DescribeEventTypes](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEventTypes.html) API operation to return this information about an event.<br>You can also use the Amazon CloudWatch Events console to create a rule so that you can get notified or take action when Health delivers a specific event to your Amazon Web Services account. For more information, see [Monitor for Health events with Amazon CloudWatch Events](https://docs.aws.amazon.com/health/latest/ug/cloudwatch-events-health.html) in the Health User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `service` | string | no | length 2..30; pattern `^[^:/]{2,30}$` | The Amazon Web Services service that is affected by the event. For example, `EC2`, `RDS`. |
| `code` | string | no | length 3..100; pattern `^[a-zA-Z0-9\_\-]{3,100}$` | The unique identifier for the event type. The format is `AWS_SERVICE_DESCRIPTION`; for example, `AWS_EC2_SYSTEM_MAINTENANCE_EVENT`. |
| `category` | [eventTypeCategory](shapes-1.md#eventtypecategory) | no | length 3..255 | A list of event type category codes. Possible values are `issue`, `accountNotification`, or `scheduledChange`. Currently, the `investigation` value isn't supported at this time. |
| `actionability` | [EventTypeActionability](shapes-1.md#eventtypeactionability) | no |  | The actionability classification of the event. Possible values are `ACTION_REQUIRED`, `ACTION_MAY_BE_REQUIRED` and `INFORMATIONAL`. Events with `ACTION_REQUIRED` actionability require customer action to resolve or mitigate the event. Events with `ACTION_MAY_BE_REQUIRED` actionability indicates that the current status is unknown or conditional and inspection is needed to determine if action is required. Events with `INFORMATIONAL` actionability are provided for awareness and do not require immediate action. |
| `personas` | list<[EventTypePersona](shapes-1.md#eventtypepersona)> | no | length 1..3 | A list of persona classifications that indicate the target audience for the event. Possible values are `OPERATIONS`, `SECURITY`, and `BILLING`. Events can be associated with multiple personas to indicate relevance to different teams or roles within an organization. |

### EventTypeActionability

- Kind: enum

| Value | Description |
|---|---|
| `ACTION_REQUIRED` |  |
| `ACTION_MAY_BE_REQUIRED` |  |
| `INFORMATIONAL` |  |

### EventTypeFilter

- Kind: structure
- The values to use to filter results from the [DescribeEventTypes](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEventTypes.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventTypeCodes` | list<string> | no | length 1..10 | A list of event type codes. |
| `services` | list<string> | no | length 1..10 | The Amazon Web Services services associated with the event. For example, `EC2`, `RDS`. |
| `eventTypeCategories` | list<[eventTypeCategory](shapes-1.md#eventtypecategory)> | no | length 1..10 | A list of event type category codes. Possible values are `issue`, `accountNotification`, or `scheduledChange`. Currently, the `investigation` value isn't supported at this time. |
| `actionabilities` | list<[EventTypeActionability](shapes-1.md#eventtypeactionability)> | no | length 1..3 | A list of actionability values to filter event types. Possible values are `ACTION_REQUIRED`, `ACTION_MAY_BE_REQUIRED` and `INFORMATIONAL`. |
| `personas` | list<[EventTypePersona](shapes-1.md#eventtypepersona)> | no | length 1..3 | A list of persona classifications to filter event types. Possible values are `OPERATIONS`, `SECURITY`, and `BILLING`. |

### EventTypePersona

- Kind: enum

| Value | Description |
|---|---|
| `OPERATIONS` |  |
| `SECURITY` |  |
| `BILLING` |  |

### InvalidPaginationToken

- Kind: structure (error, client)
- The specified pagination token (`nextToken`) is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LifecycleEvent

- Kind: structure
- A lifecycle event for an Amazon Web Services service version, such as end-of-support or end-of-life.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lifecycleEventType` | string | no |  | The type of lifecycle event (for example, end-of-support, end-of-life). |
| `date` | timestamp | no |  | The date of the lifecycle event. |
| `regions` | list<string> | no | length 1..10 | The Amazon Web Services Regions affected by this lifecycle event. |
| `impactRisks` | list<string> | no |  | The potential impact risks associated with this lifecycle event. |
| `description` | string | no |  | A description of the lifecycle event. |

### OrganizationAffectedEntitiesErrorItem

- Kind: structure
- Error information returned when a [DescribeAffectedEntitiesForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeAffectedEntitiesForOrganization.html) operation can't find or process a specific entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsAccountId` | string | no | length 0..12; pattern `^\S+$` | The 12-digit Amazon Web Services account numbers that contains the affected entities. |
| `eventArn` | string | no | length 0..1600; pattern `^arn:aws(-[a-z]+(-[a-z]+)?)?:health:[^:]*:[^:]*:event(?:/[\w-]+){3}$` | The unique identifier for the event. The event ARN has the `arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID` format.<br>For example, an event ARN might look like the following:<br>`arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456` |
| `errorName` | string | no |  | The name of the error. |
| `errorMessage` | string | no |  | A message that describes the error. Follow the error message and retry your request.<br>For example, the `InvalidAccountInputError` error message appears if you call the `DescribeAffectedEntitiesForOrganization` operation and specify the `AccountSpecific` value for the `EventScopeCode` parameter, but don't specify an Amazon Web Services account. |

### OrganizationEntityAggregate

- Kind: structure
- The aggregate results of entities affected by the specified event in your organization. The results are aggregated by the entity status codes for the specified set of accountsIDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventArn` | string | no | length 0..1600; pattern `^arn:aws(-[a-z]+(-[a-z]+)?)?:health:[^:]*:[^:]*:event(?:/[\w-]+){3}$` | A list of event ARNs (unique identifiers). For example: `"arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-CDE456", "arn:aws:health:us-west-1::event/EBS/AWS_EBS_LOST_VOLUME/AWS_EBS_LOST_VOLUME_CHI789_JKL101"` |
| `count` | integer | no | model default `0` | The number of entities for the organization that match the filter criteria for the specified events. |
| `statuses` | map<[entityStatusCode](shapes-1.md#entitystatuscode), integer> | no |  | The number of affected entities aggregated by the entitiy status codes. |
| `accounts` | list<[AccountEntityAggregate](shapes-1.md#accountentityaggregate)> | no |  | A list of entity aggregates for each of the specified accounts in your organization that are affected by a specific event. If there are no `awsAccountIds` provided in the request, this field will be empty in the response. |

### OrganizationEntityAggregateFilter

- Kind: structure
- A filter for narrowing down the entity aggregates returned by DescribeEntityAggregatesForOrganization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, list<string>> | no | length 0..10 | A map of tag keys to lists of tag values. A tag matches when its key is in the map and its value is one of the values listed for that key. Matching is case sensitive, and the filter matches when at least one key in the map matches.<br>Only entities whose tags match are included in the aggregates. |

### OrganizationEvent

- Kind: structure
- Summary information about an event, returned by the [DescribeEventsForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEventsForOrganization.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 0..1600; pattern `^arn:aws(-[a-z]+(-[a-z]+)?)?:health:[^:]*:[^:]*:event(?:/[\w-]+){3}$` | The unique identifier for the event. The event ARN has the `arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID` format.<br>For example, an event ARN might look like the following:<br>`arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456` |
| `service` | string | no | length 2..30; pattern `^[^:/]{2,30}$` | The Amazon Web Services service that is affected by the event, such as EC2 and RDS. |
| `eventTypeCode` | string | no | length 3..100; pattern `^[a-zA-Z0-9\_\-]{3,100}$` | The unique identifier for the event type. The format is `AWS_SERVICE_DESCRIPTION`. For example, `AWS_EC2_SYSTEM_MAINTENANCE_EVENT`. |
| `eventTypeCategory` | [eventTypeCategory](shapes-1.md#eventtypecategory) | no | length 3..255 | A list of event type category codes. Possible values are `issue`, `accountNotification`, or `scheduledChange`. Currently, the `investigation` value isn't supported at this time. |
| `eventScopeCode` | [eventScopeCode](shapes-1.md#eventscopecode) | no |  | This parameter specifies if the Health event is a public Amazon Web Services service event or an account-specific event.<br>- If the `eventScopeCode` value is `PUBLIC`, then the `affectedAccounts` value is always empty.<br>- If the `eventScopeCode` value is `ACCOUNT_SPECIFIC`, then the `affectedAccounts` value lists the affected Amazon Web Services accounts in your organization. For example, if an event affects a service such as Amazon Elastic Compute Cloud and you have Amazon Web Services accounts that use that service, those account IDs appear in the response.<br>- If the `eventScopeCode` value is `NONE`, then the `eventArn` that you specified in the request is invalid or doesn't exist. |
| `region` | string | no | length 2..25; pattern `^[^:/]{2,25}$` | The Amazon Web Services Region name of the event. |
| `startTime` | timestamp | no |  | The date and time that the event began. |
| `endTime` | timestamp | no |  | The date and time that the event ended. |
| `lastUpdatedTime` | timestamp | no |  | The most recent date and time that the event was updated. |
| `statusCode` | [eventStatusCode](shapes-1.md#eventstatuscode) | no |  | The most recent status of the event. Possible values are `open`, `closed`, and `upcoming`. |
| `actionability` | [EventActionability](shapes-1.md#eventactionability) | no |  | The actionability classification of the event. Possible values are `ACTION_REQUIRED`, `ACTION_MAY_BE_REQUIRED` and `INFORMATIONAL`. Events with `ACTION_REQUIRED` actionability require customer action to resolve or mitigate the event. Events with `ACTION_MAY_BE_REQUIRED` actionability indicates that the current status is unknown or conditional and inspection is needed to determine if action is required. Events with `INFORMATIONAL` actionability are provided for awareness and do not require immediate action. |
| `personas` | list<[EventPersona](shapes-1.md#eventpersona)> | no | length 1..3 | A list of persona classifications that indicate the target audience for the event. Possible values are `OPERATIONS`, `SECURITY`, and `BILLING`. Events can be associated with multiple personas to indicate relevance to different teams or roles within an organization. |

### OrganizationEventDetails

- Kind: structure
- Detailed information about an event. A combination of an [Event](https://docs.aws.amazon.com/health/latest/APIReference/API_Event.html) object, an [EventDescription](https://docs.aws.amazon.com/health/latest/APIReference/API_EventDescription.html) object, and additional metadata about the event. Returned by the [DescribeEventDetailsForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEventDetailsForOrganization.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsAccountId` | string | no | length 0..12; pattern `^\S+$` | The 12-digit Amazon Web Services account numbers that contains the affected entities. |
| `event` | [Event](shapes-1.md#event) | no |  |  |
| `eventDescription` | [EventDescription](shapes-1.md#eventdescription) | no |  |  |
| `eventMetadata` | map<string, string> | no |  | Additional metadata about the event. |

### OrganizationEventDetailsErrorItem

- Kind: structure
- Error information returned when a [DescribeEventDetailsForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEventDetailsForOrganization.html) operation can't find a specified event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsAccountId` | string | no | length 0..12; pattern `^\S+$` | Error information returned when a [DescribeEventDetailsForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEventDetailsForOrganization.html) operation can't find a specified event. |
| `eventArn` | string | no | length 0..1600; pattern `^arn:aws(-[a-z]+(-[a-z]+)?)?:health:[^:]*:[^:]*:event(?:/[\w-]+){3}$` | The unique identifier for the event. The event ARN has the `arn:aws:health:event-region::event/SERVICE/EVENT_TYPE_CODE/EVENT_TYPE_PLUS_ID` format.<br>For example, an event ARN might look like the following:<br>`arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456` |
| `errorName` | string | no |  | The name of the error. |
| `errorMessage` | string | no |  | A message that describes the error.<br>If you call the `DescribeEventDetailsForOrganization` operation and receive one of the following errors, follow the recommendations in the message:<br>- We couldn't find a public event that matches your request. To find an event that is account specific, you must enter an Amazon Web Services account ID in the request.<br>- We couldn't find an account specific event for the specified Amazon Web Services account. To find an event that is public, you must enter a null value for the Amazon Web Services account ID in the request.<br>- Your Amazon Web Services account doesn't include the Amazon Web Services Support plan required to use the Health API. You must have either a Amazon Web Services Business Support+, Amazon Web Services Enterprise Support, or Amazon Web Services Unified Operations plan. |

### OrganizationEventFilter

- Kind: structure
- The values to filter results from the [DescribeEventsForOrganization](https://docs.aws.amazon.com/health/latest/APIReference/API_DescribeEventsForOrganization.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionabilities` | list<[EventActionability](shapes-1.md#eventactionability)> | no | length 1..3 | A list of actionability values to filter events. Use this to filter events based on whether they require action (`ACTION_REQUIRED`), may require action (`ACTION_MAY_BE_REQUIRED`) or are informational (`INFORMATIONAL`). |
| `eventTypeCodes` | list<string> | no | length 1..10 | A list of unique identifiers for event types. For example, `"AWS_EC2_SYSTEM_MAINTENANCE_EVENT","AWS_RDS_MAINTENANCE_SCHEDULED".` |
| `awsAccountIds` | list<string> | no | length 1..50 | A list of 12-digit Amazon Web Services account numbers that contains the affected entities. |
| `services` | list<string> | no | length 1..10 | The Amazon Web Services services associated with the event. For example, `EC2`, `RDS`. |
| `regions` | list<string> | no | length 1..10 | A list of Amazon Web Services Regions. |
| `startTime` | [DateTimeRange](shapes-1.md#datetimerange) | no |  |  |
| `endTime` | [DateTimeRange](shapes-1.md#datetimerange) | no |  |  |
| `lastUpdatedTime` | [DateTimeRange](shapes-1.md#datetimerange) | no |  |  |
| `entityArns` | list<string> | no | length 1..99 | A list of entity ARNs (unique identifiers). |
| `entityValues` | list<string> | no | length 1..99 | A list of entity identifiers, such as EC2 instance IDs (i-34ab692e) or EBS volumes (vol-426ab23e). |
| `eventTypeCategories` | list<[eventTypeCategory](shapes-1.md#eventtypecategory)> | no | length 1..10 | A list of event type category codes. Possible values are `issue`, `accountNotification`, or `scheduledChange`. Currently, the `investigation` value isn't supported at this time. |
| `eventStatusCodes` | list<[eventStatusCode](shapes-1.md#eventstatuscode)> | no | length 1..6 | A list of event status codes. |
| `personas` | list<[EventPersona](shapes-1.md#eventpersona)> | no | length 1..3 | A list of persona values to filter events. Use this to filter events based on their target audience: `OPERATIONS`, `SECURITY`, or `BILLING`. |
| `tags` | map<string, list<string>> | no | length 0..10 | A map of tag keys to lists of tag values. A tag matches when its key is in the map and its value is one of the values listed for that key. Matching is case sensitive, and the filter matches when at least one key in the map matches.<br>An event is returned when one of its affected accounts, or one of the entities of those accounts, has tags that match. |

### OrganizationTag

- Kind: structure
- A tag key-value pair associated with a resource across an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no | length 0..127; pattern `^.{0,127}$` | The tag key. |
| `value` | string | no | length 0..255; pattern `^.{0,255}$` | The tag value. |
| `type` | [OrganizationTagType](shapes-1.md#organizationtagtype) | no |  | The type of organization tag. |

### OrganizationTagKey

- Kind: structure
- A tag key configured for Health event tracking across an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no | length 1..127; pattern `^[a-zA-Z0-9 _.:/=+\-@]{1,127}$` | The tag key name. |
| `enabledForEventBridge` | boolean | no | model default `false` | Whether this tag key is enabled for EventBridge notifications. |
| `status` | [TagKeyStatus](shapes-1.md#tagkeystatus) | no |  | The current status of the tag key configuration. |

### OrganizationTagType

- Kind: enum

| Value | Description |
|---|---|
| `ORGANIZATION_RESOURCE_TAG` |  |
| `ORGANIZATION_ACCOUNT_TAG` |  |

### ResourceTagKey

- Kind: structure
- A resource tag key configured for Health event tracking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no | length 1..127; pattern `^[a-zA-Z0-9 _.:\/=+\-@]{1,127}$` | The tag key name. |
| `enabledForEventBridge` | boolean | no | model default `false` | Whether this tag key is enabled for EventBridge notifications. |
| `status` | [TagKeyStatus](shapes-1.md#tagkeystatus) | no |  | The current status of the tag key configuration. |

### ServiceLifecycle

- Kind: structure
- Contains lifecycle information for an Amazon Web Services service version, including lifecycle events and version recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `service` | string | no | length 2..30; pattern `^[^:/]{2,30}$` | The name of the Amazon Web Services service. |
| `version` | string | no |  | The version of the service. |
| `title` | string | no |  | A human-readable title for the lifecycle entry. |
| `recommendedVersion` | string | no |  | The recommended version to upgrade to. |
| `lifecycleEvents` | list<[LifecycleEvent](shapes-1.md#lifecycleevent)> | no |  | The list of lifecycle events for this service version. |

### ServiceLifecycleFilter

- Kind: structure
- A filter for narrowing down service lifecycle results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `service` | string | no | length 2..30; pattern `^[^:/]{2,30}$` | The Amazon Web Services service name to filter by. |

### TagKeyForOrganization

- Kind: structure
- A tag key configured for an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..127; pattern `^[a-zA-Z0-9 _.:/=+\-@]{1,127}$` | The tag key name. |
| `enabledForEventBridge` | boolean | no | model default `false` | Whether this tag key is enabled for EventBridge notifications. |

### TagKeyStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ACTIVE` |  |

### TagsOnboardingStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### TagsOnboardingStatusForOrganization

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### UnsupportedLocale

- Kind: structure (error, client)
- The specified locale is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### entityStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `IMPAIRED` |  |
| `UNIMPAIRED` |  |
| `UNKNOWN` |  |
| `PENDING` |  |
| `RESOLVED` |  |

### eventAggregateField

- Kind: enum

| Value | Description |
|---|---|
| `eventTypeCategory` |  |

### eventScopeCode

- Kind: enum

| Value | Description |
|---|---|
| `PUBLIC` |  |
| `ACCOUNT_SPECIFIC` |  |
| `NONE` |  |

### eventStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `open` |  |
| `closed` |  |
| `upcoming` |  |

### eventTypeCategory

- Kind: enum

| Value | Description |
|---|---|
| `issue` |  |
| `accountNotification` |  |
| `scheduledChange` |  |
| `investigation` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/health/service/2016-08-04/health-2016-08-04.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
