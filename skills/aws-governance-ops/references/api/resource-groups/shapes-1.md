---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resource-groups/service/2017-11-27/resource-groups-2017-11-27.json
---

# AWS Resource Groups data types (resource-groups)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `resource-groups`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resource-groups/service/2017-11-27/resource-groups-2017-11-27.json#L3627-L3637 (shape `ResourceFilterName`, lines 3627-3637 of the model file, verbatim):

```json
    "com.amazonaws.resourcegroups#ResourceFilterName": {
      "type": "enum",
      "members": {
        "ResourceType": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "resource-type"
          }
        }
      }
    },
```

## Options / Props

### AccountSettings

- Kind: structure
- The Resource Groups settings for this Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupLifecycleEventsDesiredStatus` | [GroupLifecycleEventsDesiredStatus](shapes-1.md#grouplifecycleeventsdesiredstatus) | no |  | The desired target status of the group lifecycle events feature. If |
| `GroupLifecycleEventsStatus` | [GroupLifecycleEventsStatus](shapes-1.md#grouplifecycleeventsstatus) | no |  | The current status of the group lifecycle events feature. |
| `GroupLifecycleEventsStatusMessage` | string | no | length 1..1024 | The text of any error message occurs during an attempt to turn group lifecycle events on or off. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The request includes one or more parameters that violate validation rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### FailedResource

- Kind: structure
- A resource that failed to be added to or removed from a group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | pattern `^arn:aws(-[a-z]+)*:[a-z0-9\-]*:([a-z]{2}(-[a-z]+)+-\d{1})?:([0-9]{12})?:.+$` | The Amazon resource name (ARN) of the resource that failed to be added or removed. |
| `ErrorMessage` | string | no | length 1..1024 | The error message text associated with the failure. |
| `ErrorCode` | string | no | length 1..128 | The error code associated with the failure. |

### ForbiddenException

- Kind: structure (error, client, HTTP 403)
- The caller isn't authorized to make the request. Check permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### Group

- Kind: structure
- A resource group that contains Amazon Web Services resources. You can assign resources to the group by associating either of the following elements with the group:<br>- ResourceQuery - Use a resource query to specify a set of tag keys and values. All resources in the same Amazon Web Services Region and Amazon Web Services account that have those keys with the same values are included in the group. You can add a resource query when you create the group, or later by using the PutGroupConfiguration operation.<br>- GroupConfiguration - Use a service configuration to associate the group with an Amazon Web Services service. The configuration specifies which resource types can be included in the group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupArn` | string | yes | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The Amazon resource name (ARN) of the resource group. |
| `Name` | string | yes | length 1..300; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}$` | The name of the resource group. |
| `Description` | string | no | length 0..1024; pattern `^[\sa-zA-Z0-9_\.-]*$` | The description of the resource group. |
| `Criticality` | integer | no | range 1..10 | The critical rank of the application group on a scale of 1 to 10, with a rank of 1 being the most critical, and a rank of 10 being least critical. |
| `Owner` | string | no | length 0..300; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A name, email address or other identifier for the person or group who is considered as the owner of this application group within your organization. |
| `DisplayName` | string | no | length 0..300; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the application group, which you can change at any time. |
| `ApplicationTag` | map<string, string> | no |  | A tag that defines the application group membership. This tag is only supported for application groups. |

### GroupConfiguration

- Kind: structure
- A service configuration associated with a resource group. The configuration options are determined by the Amazon Web Services service that defines the `Type`, and specifies which resources can be included in the group. You can add a service configuration when you create the group by using CreateGroup, or later by using the PutGroupConfiguration operation. For details about group service configuration syntax, see [Service configurations for resource groups](https://docs.aws.amazon.com/ARG/latest/APIReference/about-slg.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Configuration` | list<[GroupConfigurationItem](shapes-1.md#groupconfigurationitem)> | no | length 0..2 | The configuration currently associated with the group and in effect. |
| `ProposedConfiguration` | list<[GroupConfigurationItem](shapes-1.md#groupconfigurationitem)> | no | length 0..2 | If present, the new configuration that is in the process of being applied to the group. |
| `Status` | [GroupConfigurationStatus](shapes-1.md#groupconfigurationstatus) | no |  | The current status of an attempt to update the group configuration. |
| `FailureReason` | string | no |  | If present, the reason why a request to update the group configuration failed. |

### GroupConfigurationItem

- Kind: structure
- An item in a group configuration. A group service configuration can have one or more items. For details about group service configuration syntax, see [Service configurations for resource groups](https://docs.aws.amazon.com/ARG/latest/APIReference/about-slg.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | yes | length 0..40; pattern `^AWS::[a-zA-Z0-9]+::[a-zA-Z0-9]+$` | Specifies the type of group configuration item. Each item must have a unique value for `type`. For the list of types that you can specify for a configuration item, see [Supported resource types and parameters](https://docs.aws.amazon.com/ARG/latest/APIReference/about-slg.html#about-slg-types). |
| `Parameters` | list<[GroupConfigurationParameter](shapes-1.md#groupconfigurationparameter)> | no |  | A collection of parameters for this group configuration item. For the list of parameters that you can use with each configuration item type, see [Supported resource types and parameters](https://docs.aws.amazon.com/ARG/latest/APIReference/about-slg.html#about-slg-types). |

### GroupConfigurationParameter

- Kind: structure
- A parameter for a group configuration item. For details about group service configuration syntax, see [Service configurations for resource groups](https://docs.aws.amazon.com/ARG/latest/APIReference/about-slg.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..80; pattern `^[a-z-]+$` | The name of the group configuration parameter. For the list of parameters that you can use with each configuration item type, see [Supported resource types and parameters](https://docs.aws.amazon.com/ARG/latest/APIReference/about-slg.html#about-slg-types). |
| `Values` | list<string> | no |  | The value or values to be used for the specified parameter. For the list of values you can use with each parameter, see [Supported resource types and parameters](https://docs.aws.amazon.com/ARG/latest/APIReference/about-slg.html#about-slg-types). |

### GroupConfigurationStatus

- Kind: enum

| Value | Description |
|---|---|
| `UPDATING` |  |
| `UPDATE_COMPLETE` |  |
| `UPDATE_FAILED` |  |

### GroupFilter

- Kind: structure
- A filter collection that you can use to restrict the results from a `List` operation to only those you want to include.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [GroupFilterName](shapes-1.md#groupfiltername) | yes |  | The name of the filter. Filter names are case-sensitive. |
| `Values` | list<string> | yes | length 1..5 | One or more filter values. Allowed filter values vary by group filter name, and are case-sensitive. |

### GroupFilterName

- Kind: enum

| Value | Description |
|---|---|
| `resource-type` |  |
| `configuration-type` |  |
| `owner` |  |
| `display-name` |  |
| `criticality` |  |

### GroupIdentifier

- Kind: structure
- The unique identifiers for a resource group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | no | length 1..300; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}$` | The name of the resource group. |
| `GroupArn` | string | no | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The Amazon resource name (ARN) of the resource group. |
| `Description` | string | no | length 0..1024; pattern `^[\sa-zA-Z0-9_\.-]*$` | The description of the application group. |
| `Criticality` | integer | no | range 1..10 | The critical rank of the application group on a scale of 1 to 10, with a rank of 1 being the most critical, and a rank of 10 being least critical. |
| `Owner` | string | no | length 0..300; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A name, email address or other identifier for the person or group who is considered as the owner of this group within your organization. |
| `DisplayName` | string | no | length 0..300; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the application group, which you can change at any time. |

### GroupLifecycleEventsDesiredStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### GroupLifecycleEventsStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |
| `IN_PROGRESS` |  |
| `ERROR` |  |

### GroupQuery

- Kind: structure
- A mapping of a query attached to a resource group that determines the Amazon Web Services resources that are members of the group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..300; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}$` | The name of the resource group that is associated with the specified resource query. |
| `ResourceQuery` | [ResourceQuery](shapes-1.md#resourcequery) | yes |  | The resource query that determines which Amazon Web Services resources are members of the associated resource group. |

### GroupingStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `FAILED` |  |
| `IN_PROGRESS` |  |
| `SKIPPED` |  |

### GroupingStatusesItem

- Kind: structure
- The information about a grouping or ungrouping resource action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | pattern `^arn:aws(-[a-z]+)*:[a-z0-9\-]*:([a-z]{2}(-[a-z]+)+-\d{1})?:([0-9]{12})?:.+$` | The Amazon resource name (ARN) of a resource. |
| `Action` | [GroupingType](shapes-1.md#groupingtype) | no |  | Describes the resource grouping action with values of `GROUP` or `UNGROUP`. |
| `Status` | [GroupingStatus](shapes-1.md#groupingstatus) | no |  | Describes the resource grouping status with values of `SUCCESS`, `FAILED`, `IN_PROGRESS`, or `SKIPPED`. |
| `ErrorMessage` | string | no | length 1..1024 | A message that explains the `ErrorCode`. |
| `ErrorCode` | string | no | length 1..128 | Specifies the error code that was raised. |
| `UpdatedAt` | timestamp | no |  | A timestamp of when the status was last updated. |

### GroupingType

- Kind: enum

| Value | Description |
|---|---|
| `GROUP` |  |
| `UNGROUP` |  |

### InternalServerErrorException

- Kind: structure (error, server, HTTP 500)
- An internal error occurred while processing the request. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### ListGroupResourcesItem

- Kind: structure
- A structure returned by the ListGroupResources operation that contains identity and group membership status information for one of the resources in the group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | [ResourceIdentifier](shapes-1.md#resourceidentifier) | no |  |  |
| `Status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | A structure that contains the status of this resource's membership in the group.<br>Note:<br>This field is present in the response only if the group is of type `AWS::EC2::HostManagement`. |

### ListGroupingStatusesFilter

- Kind: structure
- A filter name and value pair that is used to obtain more specific results from the list of grouping statuses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ListGroupingStatusesFilterName](shapes-1.md#listgroupingstatusesfiltername) | yes |  | The name of the filter. Filter names are case-sensitive. |
| `Values` | list<string> | yes | length 1..10 | One or more filter values. Allowed filter values vary by resource filter name, and are case-sensitive. |

### ListGroupingStatusesFilterName

- Kind: enum

| Value | Description |
|---|---|
| `status` |  |
| `resource-arn` |  |

### ListTagSyncTasksFilter

- Kind: structure
- Returns tag-sync tasks filtered by the Amazon resource name (ARN) or name of a specified application group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupArn` | string | no | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The Amazon resource name (ARN) of the application group. |
| `GroupName` | string | no | length 1..300; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}$` | The name of the application group. |

### MethodNotAllowedException

- Kind: structure (error, client, HTTP 405)
- The request uses an HTTP method that isn't allowed for the specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- One or more of the specified resources don't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### PendingResource

- Kind: structure
- A structure that identifies a resource that is currently pending addition to the group as a member. Adding a resource to a resource group happens asynchronously as a background task and this one isn't completed yet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | pattern `^arn:aws(-[a-z]+)*:[a-z0-9\-]*:([a-z]{2}(-[a-z]+)+-\d{1})?:([0-9]{12})?:.+$` | The Amazon resource name (ARN) of the resource that's in a pending state. |

### QueryError

- Kind: structure
- A two-part error structure that can occur in `ListGroupResources` or `SearchResources`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | [QueryErrorCode](shapes-1.md#queryerrorcode) | no |  | Specifies the error code that was raised. |
| `Message` | string | no |  | A message that explains the `ErrorCode`. |

### QueryErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `CLOUDFORMATION_STACK_INACTIVE` |  |
| `CLOUDFORMATION_STACK_NOT_EXISTING` |  |
| `CLOUDFORMATION_STACK_UNASSUMABLE_ROLE` |  |
| `RESOURCE_TYPE_NOT_SUPPORTED` |  |

### QueryType

- Kind: enum

| Value | Description |
|---|---|
| `TAG_FILTERS_1_0` |  |
| `CLOUDFORMATION_STACK_1_0` |  |

### ResourceFilter

- Kind: structure
- A filter name and value pair that is used to obtain more specific results from a list of resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ResourceFilterName](shapes-1.md#resourcefiltername) | yes |  | The name of the filter. Filter names are case-sensitive. |
| `Values` | list<string> | yes | length 1..5 | One or more filter values. Allowed filter values vary by resource filter name, and are case-sensitive. |

### ResourceFilterName

- Kind: enum

| Value | Description |
|---|---|
| `resource-type` |  |

### ResourceIdentifier

- Kind: structure
- A structure that contains the ARN of a resource and its resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | pattern `^arn:aws(-[a-z]+)*:[a-z0-9\-]*:([a-z]{2}(-[a-z]+)+-\d{1})?:([0-9]{12})?:.+$` | The Amazon resource name (ARN) of a resource. |
| `ResourceType` | string | no | pattern `^AWS::[a-zA-Z0-9]+::\w+$` | The resource type of a resource, such as `AWS::EC2::Instance`. |

### ResourceQuery

- Kind: structure
- The query you can use to define a resource group or a search for resources. A `ResourceQuery` specifies both a query `Type` and a `Query` string as JSON string objects. See the examples section for example JSON strings. For more information about creating a resource group with a resource query, see [Build queries and groups in Resource Groups](https://docs.aws.amazon.com/ARG/latest/userguide/gettingstarted-query.html) in the Resource Groups User Guide<br>When you combine all of the elements together into a single string, any double quotes that are embedded inside another double quote pair must be escaped by preceding the embedded double quote with a backslash character (\). For example, a complete `ResourceQuery` parameter must be formatted like the following CLI parameter example:<br>`--resource-query '{"Type":"TAG_FILTERS_1_0","Query":"{\"ResourceTypeFilters\":[\"AWS::AllSupported\"],\"TagFilters\":[{\"Key\":\"Stage\",\"Values\":[\"Test\"]}]}"}'`<br>In the preceding example, all of the double quote characters in the value part of the `Query` element must be escaped because the value itself is surrounded by double quotes. For more information, see [Quoting strings](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-quoting-strings.html) in the Command Line Interface User Guide.<br>For the complete list of resource types that you can use in the array value for `ResourceTypeFilters`, see [Resources you can use with Resource Groups and Tag Editor](https://docs.aws.amazon.com/ARG/latest/userguide/supported-resources.html) in the Resource Groups User Guide. For example:<br>`"ResourceTypeFilters":["AWS::S3::Bucket", "AWS::EC2::Instance"]`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [QueryType](shapes-1.md#querytype) | yes | length 1..128; pattern `^\w+$` | The type of the query to perform. This can have one of two values:<br>- `CLOUDFORMATION_STACK_1_0:` Specifies that you want the group to contain the members of an CloudFormation stack. The `Query` contains a `StackIdentifier` element with an Amazon resource name (ARN) for a CloudFormation stack.<br>- `TAG_FILTERS_1_0:` Specifies that you want the group to include resource that have tags that match the query. |
| `Query` | string | yes | length 0..4096; pattern `^[\s\S]*$` | The query that defines a group or a search. The contents depends on the value of the `Type` element.<br>- `ResourceTypeFilters` – Applies to all `ResourceQuery` objects of either `Type`. This element contains one of the following two items:<br>- The value `AWS::AllSupported`. This causes the ResourceQuery to match resources of any resource type that also match the query.<br>- A list (a JSON array) of resource type identifiers that limit the query to only resources of the specified types. For the complete list of resource types that you can use in the array value for `ResourceTypeFilters`, see [Resources you can use with Resource Groups and Tag Editor](https://docs.aws.amazon.com/ARG/latest/userguide/supported-resources.html) in the Resource Groups User Guide.<br>Example: `"ResourceTypeFilters": ["AWS::AllSupported"]` or `"ResourceTypeFilters": ["AWS::EC2::Instance", "AWS::S3::Bucket"]`<br>- `TagFilters` – applicable only if `Type` = `TAG_FILTERS_1_0`. The `Query` contains a JSON string that represents a collection of simple tag filters. The JSON string uses a syntax similar to the `[GetResources](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/API_GetResources.html)` operation, but uses only the `[ResourceTypeFilters](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/API_GetResources.html#resourcegrouptagging-GetResources-request-ResourceTypeFilters)` and `[TagFilters](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/API_GetResources.html#resourcegrouptagging-GetResources-request-TagFiltersTagFilters)` fields. If you specify more than one tag key, only resources that match all tag keys, and at least one value of each specified tag key, are returned in your query. If you specify more than one value for a tag key, a resource matches the filter if it has a tag key value that matches any of the specified values.<br>For example, consider the following sample query for resources that have two tags, `Stage` and `Version`, with two values each:<br>`[{"Stage":["Test","Deploy"]},{"Version":["1","2"]}]`<br>The results of this resource query could include the following.<br>- An Amazon EC2 instance that has the following two tags: `{"Stage":"Deploy"}`, and `{"Version":"2"}`<br>- An S3 bucket that has the following two tags: `{"Stage":"Test"}`, and `{"Version":"1"}`<br>The resource query results would not include the following items in the results, however.<br>- An Amazon EC2 instance that has only the following tag: `{"Stage":"Deploy"}`.<br>The instance does not have all of the tag keys specified in the filter, so it is excluded from the results.<br>- An RDS database that has the following two tags: `{"Stage":"Archived"}` and `{"Version":"4"}`<br>The database has all of the tag keys, but none of those keys has an associated value that matches at least one of the specified values in the filter.<br>Example: `"TagFilters": [ { "Key": "Stage", "Values": [ "Gamma", "Beta" ] }`<br>- `StackIdentifier` – applicable only if `Type` = `CLOUDFORMATION_STACK_1_0`. The value of this parameter is the Amazon Resource Name (ARN) of the CloudFormation stack whose resources you want included in the group. |

### ResourceStatus

- Kind: structure
- A structure that identifies the current group membership status for a resource. Adding a resource to a resource group is performed asynchronously as a background task. A `PENDING` status indicates, for this resource, that the process isn't completed yet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ResourceStatusValue](shapes-1.md#resourcestatusvalue) | no |  | The current status. |

### ResourceStatusValue

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |

### TagSyncTaskItem

- Kind: structure
- The Amazon resource name (ARN) of the tag-sync task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupArn` | string | no | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The Amazon resource name (ARN) of the application group. |
| `GroupName` | string | no | length 1..300; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}$` | The name of the application group. |
| `TaskArn` | string | no | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}/tag-sync-task/[a-z0-9]{26}$` | The Amazon resource name (ARN) of the tag-sync task. |
| `TagKey` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The tag key. |
| `TagValue` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The tag value. |
| `ResourceQuery` | [ResourceQuery](shapes-1.md#resourcequery) | no |  |  |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon resource name (ARN) of the role assumed by the service to tag and untag resources on your behalf. |
| `Status` | [TagSyncTaskStatus](shapes-1.md#tagsynctaskstatus) | no |  | The status of the tag-sync task.<br>Valid values include:<br>- `ACTIVE` - The tag-sync task is actively managing resources in the application by adding or removing the `awsApplication` tag from resources when they are tagged or untagged with the specified tag key-value pair.<br>- `ERROR` - The tag-sync task is not actively managing resources in the application. Review the `ErrorMessage` for more information about resolving the error. |
| `ErrorMessage` | string | no | length 1..1024 | The specific error message in cases where the tag-sync task status is `Error`. |
| `CreatedAt` | timestamp | no |  | The timestamp of when the tag-sync task was created. |

### TagSyncTaskStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `ERROR` |  |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- You've exceeded throttling limits by making too many requests in a period of time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- The request was rejected because it doesn't have valid credentials for the target resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resource-groups/service/2017-11-27/resource-groups-2017-11-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Source inconsistency: the model documentation of `AccountSettings.GroupLifecycleEventsDesiredStatus` says "The desired target status of the group lifecycle events feature. If"; the AWS Resource Groups API Reference (AccountSettings) (https://docs.aws.amazon.com/ARG/latest/APIReference/API_AccountSettings.html, retrieved 2026-12-19) states "The desired target status of the group lifecycle events feature. If"; the model sentence is cut off after "If" and the API Reference page repeats the cut-off text, so no complete description of this member is published; the descriptions of the other two members of `AccountSettings` (`GroupLifecycleEventsStatus`, `GroupLifecycleEventsStatusMessage`) are complete. The table keeps the model text.

## Related

- [README](README.md)
