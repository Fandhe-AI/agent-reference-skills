---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resource-groups/service/2017-11-27/resource-groups-2017-11-27.json
---

# AWS Resource Groups operations (resource-groups)

## Signature / Usage

Operations of `resource-groups` (sdkId `Resource Groups`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CancelTagSyncTask`, built from the `smithy.api#http` trait; no values or body.

```http
POST /cancel-tag-sync-task HTTP/1.1
```

## Options / Props

### `CancelTagSyncTask`

- Cancels the specified tag-sync task.<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:CancelTagSyncTask` on the application group<br>- `resource-groups:DeleteGroup`
- HTTP: `POST /cancel-tag-sync-task` (success 200)
- CLI: `aws resource-groups cancel-tag-sync-task`
- boto3: `cancel_tag_sync_task` (client `resource-groups`)
- IAM actions: `resource-groups:CancelTagSyncTask`, `resource-groups:DeleteGroup`

Request (`CancelTagSyncTaskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TaskArn` | string | body | yes | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}/tag-sync-task/[a-z0-9]{26}$` | The Amazon resource name (ARN) of the tag-sync task. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateGroup`

- Creates a resource group with the specified name and description. You can optionally include either a resource query or a service configuration. For more information about constructing a resource query, see [Build queries and groups in Resource Groups](https://docs.aws.amazon.com/ARG/latest/userguide/getting_started-query.html) in the Resource Groups User Guide. For more information about service-linked groups and service configurations, see [Service configurations for Resource Groups](https://docs.aws.amazon.com/ARG/latest/APIReference/about-slg.html).<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:CreateGroup`
- HTTP: `POST /groups` (success 200)
- CLI: `aws resource-groups create-group`
- boto3: `create_group` (client `resource-groups`)
- IAM actions: `resource-groups:CreateGroup`, `resource-groups:Tag`

Request (`CreateGroupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..300; pattern `^[a-zA-Z0-9_\.-]+$` | The name of the group, which is the identifier of the group in other operations. You can't change the name of a resource group after you create it. A resource group name can consist of letters, numbers, hyphens, periods, and underscores. The name cannot start with `AWS`, `aws`, or any other possible capitalization; these are reserved. A resource group name must be unique within each Amazon Web Services Region in your Amazon Web Services account. |
| `Description` | string | body | no | length 0..1024; pattern `^[\sa-zA-Z0-9_\.-]*$` | The description of the resource group. Descriptions can consist of letters, numbers, hyphens, underscores, periods, and spaces. |
| `ResourceQuery` | [ResourceQuery](shapes-1.md#resourcequery) | body | no |  | The resource query that determines which Amazon Web Services resources are members of this group. For more information about resource queries, see [Create a tag-based group in Resource Groups](https://docs.aws.amazon.com/ARG/latest/userguide/gettingstarted-query.html#gettingstarted-query-cli-tag).<br>Note:<br>A resource group can contain either a `ResourceQuery` or a `Configuration`, but not both. |
| `Tags` | map<string, string> | body | no |  | The tags to add to the group. A tag is key-value pair string. |
| `Configuration` | list<[GroupConfigurationItem](shapes-1.md#groupconfigurationitem)> | body | no | length 0..2 | A configuration associates the resource group with an Amazon Web Services service and specifies how the service can interact with the resources in the group. A configuration is an array of GroupConfigurationItem elements. For details about the syntax of service configurations, see [Service configurations for Resource Groups](https://docs.aws.amazon.com/ARG/latest/APIReference/about-slg.html).<br>Note:<br>A resource group can contain either a `Configuration` or a `ResourceQuery`, but not both. |
| `Criticality` | integer | body | no | range 1..10 | The critical rank of the application group on a scale of 1 to 10, with a rank of 1 being the most critical, and a rank of 10 being least critical. |
| `Owner` | string | body | no | length 0..300; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A name, email address or other identifier for the person or group who is considered as the owner of this application group within your organization. |
| `DisplayName` | string | body | no | length 0..300; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the application group, which you can change at any time. |

Response (`CreateGroupOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Group` | [Group](shapes-1.md#group) | body |  | The description of the resource group. |
| `ResourceQuery` | [ResourceQuery](shapes-1.md#resourcequery) | body |  | The resource query associated with the group. For more information about resource queries, see [Create a tag-based group in Resource Groups](https://docs.aws.amazon.com/ARG/latest/userguide/gettingstarted-query.html#gettingstarted-query-cli-tag). |
| `Tags` | map<string, string> | body |  | The tags associated with the group. |
| `GroupConfiguration` | [GroupConfiguration](shapes-1.md#groupconfiguration) | body |  | The service configuration associated with the resource group. For details about the syntax of a service configuration, see [Service configurations for Resource Groups](https://docs.aws.amazon.com/ARG/latest/APIReference/about-slg.html). |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteGroup`

- Deletes the specified resource group. Deleting a resource group does not delete any resources that are members of the group; it only deletes the group structure.<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:DeleteGroup`
- HTTP: `POST /delete-group` (success 200)
- CLI: `aws resource-groups delete-group`
- boto3: `delete_group` (client `resource-groups`)
- IAM actions: `resource-groups:DeleteGroup`

Request (`DeleteGroupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | body | no | length 1..300; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}$`; deprecated: This field is deprecated, use Group instead. | Deprecated - don't use this parameter. Use `Group` instead. |
| `Group` | string | body | no | length 1..1600; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}\|arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The name or the Amazon resource name (ARN) of the resource group to delete. |

Response (`DeleteGroupOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Group` | [Group](shapes-1.md#group) | body |  | A full description of the deleted resource group. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetAccountSettings`

- Retrieves the current status of optional features in Resource Groups.
- HTTP: `POST /get-account-settings` (success 200)
- CLI: `aws resource-groups get-account-settings`
- boto3: `get_account_settings` (client `resource-groups`)
- IAM actions: `resource-groups:GetAccountSettings`

Request: none

Response (`GetAccountSettingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccountSettings` | [AccountSettings](shapes-1.md#accountsettings) | body |  | The current settings for the optional features in Resource Groups. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetGroup`

- Returns information about a specified resource group.<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:GetGroup`
- HTTP: `POST /get-group` (success 200)
- CLI: `aws resource-groups get-group`
- boto3: `get_group` (client `resource-groups`)
- IAM actions: `resource-groups:GetGroup`

Request (`GetGroupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | body | no | length 1..300; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}$`; deprecated: This field is deprecated, use Group instead. | Deprecated - don't use this parameter. Use `Group` instead. |
| `Group` | string | body | no | length 1..1600; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}\|arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The name or the Amazon resource name (ARN) of the resource group to retrieve. |

Response (`GetGroupOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Group` | [Group](shapes-1.md#group) | body |  | A structure that contains the metadata details for the specified resource group. Use GetGroupQuery and GetGroupConfiguration to get those additional details of the resource group. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetGroupConfiguration`

- Retrieves the service configuration associated with the specified resource group. For details about the service configuration syntax, see [Service configurations for Resource Groups](https://docs.aws.amazon.com/ARG/latest/APIReference/about-slg.html).<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:GetGroupConfiguration`
- HTTP: `POST /get-group-configuration` (success 200)
- CLI: `aws resource-groups get-group-configuration`
- boto3: `get_group_configuration` (client `resource-groups`)
- IAM actions: `resource-groups:GetGroupConfiguration`

Request (`GetGroupConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Group` | string | body | no | length 1..1600; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}\|arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The name or the Amazon resource name (ARN) of the resource group for which you want to retrive the service configuration. |

Response (`GetGroupConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupConfiguration` | [GroupConfiguration](shapes-1.md#groupconfiguration) | body |  | A structure that describes the service configuration attached with the specified group. For details about the service configuration syntax, see [Service configurations for Resource Groups](https://docs.aws.amazon.com/ARG/latest/APIReference/about-slg.html). |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetGroupQuery`

- Retrieves the resource query associated with the specified resource group. For more information about resource queries, see [Create a tag-based group in Resource Groups](https://docs.aws.amazon.com/ARG/latest/userguide/gettingstarted-query.html#gettingstarted-query-cli-tag).<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:GetGroupQuery`
- HTTP: `POST /get-group-query` (success 200)
- CLI: `aws resource-groups get-group-query`
- boto3: `get_group_query` (client `resource-groups`)
- IAM actions: `resource-groups:GetGroupQuery`

Request (`GetGroupQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | body | no | length 1..300; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}$`; deprecated: This field is deprecated, use Group instead. | Don't use this parameter. Use `Group` instead. |
| `Group` | string | body | no | length 1..1600; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}\|arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The name or the Amazon resource name (ARN) of the resource group to query. |

Response (`GetGroupQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupQuery` | [GroupQuery](shapes-1.md#groupquery) | body |  | The resource query associated with the specified group. For more information about resource queries, see [Create a tag-based group in Resource Groups](https://docs.aws.amazon.com/ARG/latest/userguide/gettingstarted-query.html#gettingstarted-query-cli-tag). |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTagSyncTask`

- Returns information about a specified tag-sync task.<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:GetTagSyncTask` on the application group
- HTTP: `POST /get-tag-sync-task` (success 200)
- CLI: `aws resource-groups get-tag-sync-task`
- boto3: `get_tag_sync_task` (client `resource-groups`)
- IAM actions: `resource-groups:GetTagSyncTask`

Request (`GetTagSyncTaskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TaskArn` | string | body | yes | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}/tag-sync-task/[a-z0-9]{26}$` | The Amazon resource name (ARN) of the tag-sync task. |

Response (`GetTagSyncTaskOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupArn` | string | body | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The Amazon resource name (ARN) of the application group. |
| `GroupName` | string | body | length 1..300; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}$` | The name of the application group. |
| `TaskArn` | string | body | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}/tag-sync-task/[a-z0-9]{26}$` | The Amazon resource name (ARN) of the tag-sync task. |
| `TagKey` | string | body | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The tag key. |
| `TagValue` | string | body | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The tag value. |
| `ResourceQuery` | [ResourceQuery](shapes-1.md#resourcequery) | body |  |  |
| `RoleArn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon resource name (ARN) of the role assumed by Resource Groups to tag and untag resources on your behalf.<br>For more information about this role, review [Tag-sync required permissions](https://docs.aws.amazon.com/servicecatalog/latest/arguide/app-tag-sync.html#tag-sync-role). |
| `Status` | [TagSyncTaskStatus](shapes-1.md#tagsynctaskstatus) | body |  | The status of the tag-sync task.<br>Valid values include:<br>- `ACTIVE` - The tag-sync task is actively managing resources in the application by adding or removing the `awsApplication` tag from resources when they are tagged or untagged with the specified tag key-value pair.<br>- `ERROR` - The tag-sync task is not actively managing resources in the application. Review the `ErrorMessage` for more information about resolving the error. |
| `ErrorMessage` | string | body | length 1..1024 | The specific error message in cases where the tag-sync task status is `ERROR`. |
| `CreatedAt` | timestamp | body |  | The timestamp of when the tag-sync task was created. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetTags`

- Returns a list of tags that are associated with a resource group, specified by an Amazon resource name (ARN).<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:GetTags`
- HTTP: `GET /resources/{Arn}/tags` (success 200)
- CLI: `aws resource-groups get-tags`
- boto3: `get_tags` (client `resource-groups`)
- IAM actions: `resource-groups:GetTags`

Request (`GetTagsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The Amazon resource name (ARN) of the resource group whose tags you want to retrieve. |

Response (`GetTagsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | TheAmazon resource name (ARN) of the tagged resource group. |
| `Tags` | map<string, string> | body |  | The tags associated with the specified resource group. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GroupResources`

- Adds the specified resources to the specified group.<br>Important:<br>You can only use this operation with the following groups:<br>- `AWS::EC2::HostManagement`<br>- `AWS::EC2::CapacityReservationPool`<br>- `AWS::ResourceGroups::ApplicationGroup`<br>Other resource group types and resource types are not currently supported by this operation.<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:GroupResources`
- HTTP: `POST /group-resources` (success 200)
- CLI: `aws resource-groups group-resources`
- boto3: `group_resources` (client `resource-groups`)
- IAM actions: `resource-groups:GroupResources`

Request (`GroupResourcesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Group` | string | body | yes | length 1..1600; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}\|arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The name or the Amazon resource name (ARN) of the resource group to add resources to. |
| `ResourceArns` | list<string> | body | yes | length 1..10 | The list of Amazon resource names (ARNs) of the resources to be added to the group. |

Response (`GroupResourcesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Succeeded` | list<string> | body | length 1..10 | A list of Amazon resource names (ARNs) of the resources that this operation successfully added to the group. |
| `Failed` | list<[FailedResource](shapes-1.md#failedresource)> | body |  | A list of Amazon resource names (ARNs) of any resources that this operation failed to add to the group. |
| `Pending` | list<[PendingResource](shapes-1.md#pendingresource)> | body |  | A list of Amazon resource names (ARNs) of any resources that this operation is still in the process adding to the group. These pending additions continue asynchronously. You can check the status of pending additions by using the `ListGroupResources` operation, and checking the `Resources` array in the response and the `Status` field of each object in that array. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListGroupResources`

- Returns a list of Amazon resource names (ARNs) of the resources that are members of a specified resource group.<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:ListGroupResources`<br>- `cloudformation:DescribeStacks`<br>- `cloudformation:ListStackResources`<br>- `tag:GetResources`
- HTTP: `POST /list-group-resources` (success 200)
- CLI: `aws resource-groups list-group-resources`
- boto3: `list_group_resources` (client `resource-groups`)
- IAM actions: `resource-groups:ListGroupResources`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `cloudformation:DescribeStacks`, `cloudformation:ListStackResources`, `tag:GetResources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceIdentifiers`, pageSize `MaxResults`

Request (`ListGroupResourcesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | body | no | length 1..300; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}$`; deprecated: This field is deprecated, use Group instead. | Important:<br>Deprecated - don't use this parameter. Use the `Group` request field instead. |
| `Group` | string | body | no | length 1..1600; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}\|arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The name or the Amazon resource name (ARN) of the resource group. |
| `Filters` | list<[ResourceFilter](shapes-1.md#resourcefilter)> | body | no |  | Filters, formatted as ResourceFilter objects, that you want to apply to a `ListGroupResources` operation. Filters the results to include only those of the specified resource types.<br>- `resource-type` - Filter resources by their type. Specify up to five resource types in the format `AWS::ServiceCode::ResourceType`. For example, `AWS::EC2::Instance`, or `AWS::S3::Bucket`.<br>When you specify a `resource-type` filter for `ListGroupResources`, Resource Groups validates your filter resource types against the types that are defined in the query associated with the group. For example, if a group contains only S3 buckets because its query specifies only that resource type, but your `resource-type` filter includes EC2 instances, AWS Resource Groups does not filter for EC2 instances. In this case, a `ListGroupResources` request returns a `BadRequestException` error with a message similar to the following:<br>`The resource types specified as filters in the request are not valid.`<br>The error includes a list of resource types that failed the validation because they are not part of the query associated with the group. This validation doesn't occur when the group query specifies `AWS::AllSupported`, because a group based on such a query can contain any of the allowed resource types for the query type (tag-based or Amazon CloudFront stack-based queries). |
| `MaxResults` | integer | body | no | range 1..50 | The total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the maximum you specify, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `NextToken` | string | body | no | length 0..8192; pattern `^[a-zA-Z0-9+/]*={0,2}$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value provided by a previous call's `NextToken` response to indicate where the output should continue from. |

Response (`ListGroupResourcesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Resources` | list<[ListGroupResourcesItem](shapes-1.md#listgroupresourcesitem)> | body |  | An array of resources from which you can determine each resource's identity, type, and group membership status. |
| `ResourceIdentifiers` | list<[ResourceIdentifier](shapes-1.md#resourceidentifier)> | body | deprecated: This field is deprecated, use Resources instead. | Important:<br>Deprecated - don't use this parameter. Use the `Resources` response field instead. |
| `NextToken` | string | body | length 0..8192; pattern `^[a-zA-Z0-9+/]*={0,2}$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |
| `QueryErrors` | list<[QueryError](shapes-1.md#queryerror)> | body |  | A list of `QueryError` objects. Each error contains an `ErrorCode` and `Message`. Possible values for ErrorCode are `CLOUDFORMATION_STACK_INACTIVE`, `CLOUDFORMATION_STACK_NOT_EXISTING`, `CLOUDFORMATION_STACK_UNASSUMABLE_ROLE` and `RESOURCE_TYPE_NOT_SUPPORTED`. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListGroupingStatuses`

- Returns the status of the last grouping or ungrouping action for each resource in the specified application group.
- HTTP: `POST /list-grouping-statuses` (success 200)
- CLI: `aws resource-groups list-grouping-statuses`
- boto3: `list_grouping_statuses` (client `resource-groups`)
- IAM actions: `resource-groups:ListGroupingStatuses`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `GroupingStatuses`, pageSize `MaxResults`

Request (`ListGroupingStatusesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Group` | string | body | yes | length 1..1600; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}\|arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The application group identifier, expressed as an Amazon resource name (ARN) or the application group name. |
| `MaxResults` | integer | body | no | range 1..50 | The maximum number of resources and their statuses returned in the response. |
| `Filters` | list<[ListGroupingStatusesFilter](shapes-1.md#listgroupingstatusesfilter)> | body | no |  | The filter name and value pair that is used to return more specific results from a list of resources. |
| `NextToken` | string | body | no | length 0..8192; pattern `^[a-zA-Z0-9+/]*={0,2}$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value provided by a previous call's `NextToken` response to indicate where the output should continue from. |

Response (`ListGroupingStatusesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Group` | string | body | length 1..1600; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}\|arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The application group identifier, expressed as an Amazon resource name (ARN) or the application group name. |
| `GroupingStatuses` | list<[GroupingStatusesItem](shapes-1.md#groupingstatusesitem)> | body |  | Returns details about the grouping or ungrouping status of the resources in the specified application group. |
| `NextToken` | string | body | length 0..8192; pattern `^[a-zA-Z0-9+/]*={0,2}$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListGroups`

- Returns a list of existing Resource Groups in your account.<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:ListGroups`
- HTTP: `POST /groups-list` (success 200)
- CLI: `aws resource-groups list-groups`
- boto3: `list_groups` (client `resource-groups`)
- IAM actions: `resource-groups:ListGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `GroupIdentifiers`, pageSize `MaxResults`

Request (`ListGroupsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | list<[GroupFilter](shapes-1.md#groupfilter)> | body | no |  | Filters, formatted as GroupFilter objects, that you want to apply to a `ListGroups` operation.<br>- `resource-type` - Filter the results to include only those resource groups that have the specified resource type in their `ResourceTypeFilter`. For example, `AWS::EC2::Instance` would return any resource group with a `ResourceTypeFilter` that includes `AWS::EC2::Instance`.<br>- `configuration-type` - Filter the results to include only those groups that have the specified configuration types attached. The current supported values are:<br>- `AWS::ResourceGroups::ApplicationGroup`<br>- `AWS::AppRegistry::Application`<br>- `AWS::AppRegistry::ApplicationResourceGroup`<br>- `AWS::CloudFormation::Stack`<br>- `AWS::EC2::CapacityReservationPool`<br>- `AWS::EC2::HostManagement`<br>- `AWS::NetworkFirewall::RuleGroup` |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the maximum you specify, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `NextToken` | string | query `nextToken` | no | length 0..8192; pattern `^[a-zA-Z0-9+/]*={0,2}$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value provided by a previous call's `NextToken` response to indicate where the output should continue from. |

Response (`ListGroupsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupIdentifiers` | list<[GroupIdentifier](shapes-1.md#groupidentifier)> | body |  | A list of GroupIdentifier objects. Each identifier is an object that contains both the `Name` and the `GroupArn`. |
| `Groups` | list<[Group](shapes-1.md#group)> | body | deprecated: This field is deprecated, use GroupIdentifiers instead. | Important:<br>Deprecated - don't use this field. Use the `GroupIdentifiers` response field instead. |
| `NextToken` | string | body | length 0..8192; pattern `^[a-zA-Z0-9+/]*={0,2}$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListTagSyncTasks`

- Returns a list of tag-sync tasks.<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:ListTagSyncTasks` with the group passed in the filters as the resource or \* if using no filters
- HTTP: `POST /list-tag-sync-tasks` (success 200)
- CLI: `aws resource-groups list-tag-sync-tasks`
- boto3: `list_tag_sync_tasks` (client `resource-groups`)
- IAM actions: `resource-groups:ListTagSyncTasks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TagSyncTasks`, pageSize `MaxResults`

Request (`ListTagSyncTasksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | list<[ListTagSyncTasksFilter](shapes-1.md#listtagsynctasksfilter)> | body | no |  | The Amazon resource name (ARN) or name of the application group for which you want to return a list of tag-sync tasks. |
| `MaxResults` | integer | body | no | range 1..50 | The maximum number of results to be included in the response. |
| `NextToken` | string | body | no | length 0..8192; pattern `^[a-zA-Z0-9+/]*={0,2}$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value provided by a previous call's `NextToken` response to indicate where the output should continue from. |

Response (`ListTagSyncTasksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TagSyncTasks` | list<[TagSyncTaskItem](shapes-1.md#tagsynctaskitem)> | body |  | A list of tag-sync tasks and information about each task. |
| `NextToken` | string | body | length 0..8192; pattern `^[a-zA-Z0-9+/]*={0,2}$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `PutGroupConfiguration`

- Attaches a service configuration to the specified group. This occurs asynchronously, and can take time to complete. You can use GetGroupConfiguration to check the status of the update.<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:PutGroupConfiguration`
- HTTP: `POST /put-group-configuration` (success 202)
- CLI: `aws resource-groups put-group-configuration`
- boto3: `put_group_configuration` (client `resource-groups`)
- IAM actions: `resource-groups:PutGroupConfiguration`

Request (`PutGroupConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Group` | string | body | no | length 1..1600; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}\|arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The name or Amazon resource name (ARN) of the resource group with the configuration that you want to update. |
| `Configuration` | list<[GroupConfigurationItem](shapes-1.md#groupconfigurationitem)> | body | no | length 0..2 | The new configuration to associate with the specified group. A configuration associates the resource group with an Amazon Web Services service and specifies how the service can interact with the resources in the group. A configuration is an array of GroupConfigurationItem elements.<br>For information about the syntax of a service configuration, see [Service configurations for Resource Groups](https://docs.aws.amazon.com/ARG/latest/APIReference/about-slg.html).<br>Note:<br>A resource group can contain either a `Configuration` or a `ResourceQuery`, but not both. |

Response (`PutGroupConfigurationOutput`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `SearchResources`

- Returns a list of Amazon Web Services resource identifiers that matches the specified query. The query uses the same format as a resource query in a CreateGroup or UpdateGroupQuery operation.<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:SearchResources`<br>- `cloudformation:DescribeStacks`<br>- `cloudformation:ListStackResources`<br>- `tag:GetResources`
- HTTP: `POST /resources/search` (success 200)
- CLI: `aws resource-groups search-resources`
- boto3: `search_resources` (client `resource-groups`)
- IAM actions: `resource-groups:SearchResources`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `cloudformation:DescribeStacks`, `cloudformation:ListStackResources`, `tag:GetResources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceIdentifiers`, pageSize `MaxResults`

Request (`SearchResourcesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceQuery` | [ResourceQuery](shapes-1.md#resourcequery) | body | yes |  | The search query, using the same formats that are supported for resource group definition. For more information, see CreateGroup. |
| `MaxResults` | integer | body | no | range 1..50 | The total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the maximum you specify, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `NextToken` | string | body | no | length 0..8192; pattern `^[a-zA-Z0-9+/]*={0,2}$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value provided by a previous call's `NextToken` response to indicate where the output should continue from. |

Response (`SearchResourcesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdentifiers` | list<[ResourceIdentifier](shapes-1.md#resourceidentifier)> | body |  | The ARNs and resource types of resources that are members of the group that you specified. |
| `NextToken` | string | body | length 0..8192; pattern `^[a-zA-Z0-9+/]*={0,2}$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |
| `QueryErrors` | list<[QueryError](shapes-1.md#queryerror)> | body |  | A list of `QueryError` objects. Each error contains an `ErrorCode` and `Message`.<br>Possible values for `ErrorCode`:<br>- `CLOUDFORMATION_STACK_INACTIVE`<br>- `CLOUDFORMATION_STACK_NOT_EXISTING`<br>- `CLOUDFORMATION_STACK_UNASSUMABLE_ROLE` |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `StartTagSyncTask`

- Creates a new tag-sync task to onboard and sync resources tagged with a specific tag key-value pair to an application. To start a tag-sync task, you need a [resource tagging role](https://docs.aws.amazon.com/servicecatalog/latest/arguide/app-tag-sync.html#tag-sync-role). The resource tagging role grants permissions to tag and untag applications resources and must include a trust policy that allows Resource Groups to assume the role and perform resource tagging tasks on your behalf.<br>For instructions on creating a tag-sync task, see [Create a tag-sync using the Resource Groups API](https://docs.aws.amazon.com/servicecatalog/latest/arguide/app-tag-sync.html#create-tag-sync) in the Amazon Web Services Service Catalog AppRegistry Administrator Guide.<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:StartTagSyncTask` on the application group<br>- `resource-groups:CreateGroup`<br>- `iam:PassRole` on the role provided in the request
- HTTP: `POST /start-tag-sync-task` (success 200)
- CLI: `aws resource-groups start-tag-sync-task`
- boto3: `start_tag_sync_task` (client `resource-groups`)
- IAM actions: `resource-groups:CreateGroup`, `resource-groups:StartTagSyncTask`, `iam:PassRole`

Request (`StartTagSyncTaskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Group` | string | body | yes | length 1..1600; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}\|arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The Amazon resource name (ARN) or name of the application group for which you want to create a tag-sync task. |
| `TagKey` | string | body | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The tag key. Resources tagged with this tag key-value pair will be added to the application. If a resource with this tag is later untagged, the tag-sync task removes the resource from the application.<br>When using the `TagKey` parameter, you must also specify the `TagValue` parameter. If you specify a tag key-value pair, you can't use the `ResourceQuery` parameter. |
| `TagValue` | string | body | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The tag value. Resources tagged with this tag key-value pair will be added to the application. If a resource with this tag is later untagged, the tag-sync task removes the resource from the application.<br>When using the `TagValue` parameter, you must also specify the `TagKey` parameter. If you specify a tag key-value pair, you can't use the `ResourceQuery` parameter. |
| `ResourceQuery` | [ResourceQuery](shapes-1.md#resourcequery) | body | no |  | The query you can use to create the tag-sync task. With this method, all resources matching the query are added to the specified application group. A `ResourceQuery` specifies both a query `Type` and a `Query` string as JSON string objects. For more information on defining a resource query for a tag-sync task, see the tag-based query type in [Types of resource group queries](https://docs.aws.amazon.com/ARG/latest/userguide/gettingstarted-query.html#getting_started-query_types) in Resource Groups User Guide.<br>When using the `ResourceQuery` parameter, you cannot use the `TagKey` and `TagValue` parameters.<br>When you combine all of the elements together into a single string, any double quotes that are embedded inside another double quote pair must be escaped by preceding the embedded double quote with a backslash character (\). For example, a complete `ResourceQuery` parameter must be formatted like the following CLI parameter example:<br>`--resource-query '{"Type":"TAG_FILTERS_1_0","Query":"{\"ResourceTypeFilters\":[\"AWS::AllSupported\"],\"TagFilters\":[{\"Key\":\"Stage\",\"Values\":[\"Test\"]}]}"}'`<br>In the preceding example, all of the double quote characters in the value part of the `Query` element must be escaped because the value itself is surrounded by double quotes. For more information, see [Quoting strings](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-quoting-strings.html) in the Command Line Interface User Guide.<br>For the complete list of resource types that you can use in the array value for `ResourceTypeFilters`, see [Resources you can use with Resource Groups and Tag Editor](https://docs.aws.amazon.com/ARG/latest/userguide/supported-resources.html) in the Resource Groups User Guide. For example:<br>`"ResourceTypeFilters":["AWS::S3::Bucket", "AWS::EC2::Instance"]` |
| `RoleArn` | string | body | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon resource name (ARN) of the role assumed by the service to tag and untag resources on your behalf. |

Response (`StartTagSyncTaskOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupArn` | string | body | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The Amazon resource name (ARN) of the application group for which you want to add or remove resources. |
| `GroupName` | string | body | length 1..300; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}$` | The name of the application group to onboard and sync resources. |
| `TaskArn` | string | body | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}/tag-sync-task/[a-z0-9]{26}$` | The Amazon resource name (ARN) of the new tag-sync task. |
| `TagKey` | string | body | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The tag key of the tag-sync task. |
| `TagValue` | string | body | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The tag value of the tag-sync task. |
| `ResourceQuery` | [ResourceQuery](shapes-1.md#resourcequery) | body |  |  |
| `RoleArn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon resource name (ARN) of the role assumed by the service to tag and untag resources on your behalf. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `Tag`

- Adds tags to a resource group with the specified Amazon resource name (ARN). Existing tags on a resource group are not changed if they are not specified in the request parameters.<br>Important:<br>Do not store personally identifiable information (PII) or other confidential or sensitive information in tags. We use tags to provide you with billing and administration services. Tags are not intended to be used for private or sensitive data.<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:Tag`
- HTTP: `PUT /resources/{Arn}/tags` (success 200)
- CLI: `aws resource-groups tag`
- boto3: `tag` (client `resource-groups`)
- IAM actions: `resource-groups:Tag`

Request (`TagInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The Amazon resource name (ARN) of the resource group to which to add tags. |
| `Tags` | map<string, string> | body | yes |  | The tags to add to the specified resource group. A tag is a string-to-string map of key-value pairs. |

Response (`TagOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The Amazon resource name (ARN) of the tagged resource. |
| `Tags` | map<string, string> | body |  | The tags that have been added to the specified resource group. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UngroupResources`

- Removes the specified resources from the specified group. This operation works only with static groups that you populated using the GroupResources operation. It doesn't work with any resource groups that are automatically populated by tag-based or CloudFormation stack-based queries.<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:UngroupResources`
- HTTP: `POST /ungroup-resources` (success 200)
- CLI: `aws resource-groups ungroup-resources`
- boto3: `ungroup_resources` (client `resource-groups`)
- IAM actions: `resource-groups:UngroupResources`

Request (`UngroupResourcesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Group` | string | body | yes | length 1..1600; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}\|arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The name or the Amazon resource name (ARN) of the resource group from which to remove the resources. |
| `ResourceArns` | list<string> | body | yes | length 1..10 | The Amazon resource names (ARNs) of the resources to be removed from the group. |

Response (`UngroupResourcesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Succeeded` | list<string> | body | length 1..10 | A list of resources that were successfully removed from the group by this operation. |
| `Failed` | list<[FailedResource](shapes-1.md#failedresource)> | body |  | A list of any resources that failed to be removed from the group by this operation. |
| `Pending` | list<[PendingResource](shapes-1.md#pendingresource)> | body |  | A list of any resources that are still in the process of being removed from the group by this operation. These pending removals continue asynchronously. You can check the status of pending removals by using the `ListGroupResources` operation. After the resource is successfully removed, it no longer appears in the response. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `Untag`

- Deletes tags from a specified resource group.<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:Untag`
- HTTP: `PATCH /resources/{Arn}/tags` (success 200)
- CLI: `aws resource-groups untag`
- boto3: `untag` (client `resource-groups`)
- IAM actions: `resource-groups:Untag`

Request (`UntagInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The Amazon resource name (ARN) of the resource group from which to remove tags. The command removed both the specified keys and any values associated with those keys. |
| `Keys` | list<string> | body | yes |  | The keys of the tags to be removed. |

Response (`UntagOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 12..1600; pattern `^arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The Amazon resource name (ARN) of the resource group from which tags have been removed. |
| `Keys` | list<string> | body |  | The keys of the tags that were removed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateAccountSettings`

- Turns on or turns off optional features in Resource Groups.<br>The preceding example shows that the request to turn on group lifecycle events is `IN_PROGRESS`. You can call the GetAccountSettings operation to check for completion by looking for `GroupLifecycleEventsStatus` to change to `ACTIVE`.
- HTTP: `POST /update-account-settings` (success 200)
- CLI: `aws resource-groups update-account-settings`
- boto3: `update_account_settings` (client `resource-groups`)
- IAM actions: `resource-groups:UpdateAccountSettings`

Request (`UpdateAccountSettingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupLifecycleEventsDesiredStatus` | [GroupLifecycleEventsDesiredStatus](shapes-1.md#grouplifecycleeventsdesiredstatus) | body | no |  | Specifies whether you want to turn [group lifecycle events](https://docs.aws.amazon.com/ARG/latest/userguide/monitor-groups.html) on or off.<br>You can't turn on group lifecycle events if your resource groups quota is greater than 2,000. |

Response (`UpdateAccountSettingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccountSettings` | [AccountSettings](shapes-1.md#accountsettings) | body |  | A structure that displays the status of the optional features in the account. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateGroup`

- Updates the description for an existing group. You cannot update the name of a resource group.<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:UpdateGroup`
- HTTP: `POST /update-group` (success 200)
- CLI: `aws resource-groups update-group`
- boto3: `update_group` (client `resource-groups`)
- IAM actions: `resource-groups:UpdateGroup`

Request (`UpdateGroupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | body | no | length 1..300; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}$`; deprecated: This field is deprecated, use Group instead. | Don't use this parameter. Use `Group` instead. |
| `Group` | string | body | no | length 1..1600; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}\|arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The name or the ARN of the resource group to update. |
| `Description` | string | body | no | length 0..1024; pattern `^[\sa-zA-Z0-9_\.-]*$` | The new description that you want to update the resource group with. Descriptions can contain letters, numbers, hyphens, underscores, periods, and spaces. |
| `Criticality` | integer | body | no | range 1..10 | The critical rank of the application group on a scale of 1 to 10, with a rank of 1 being the most critical, and a rank of 10 being least critical. |
| `Owner` | string | body | no | length 0..300; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A name, email address or other identifier for the person or group who is considered as the owner of this application group within your organization. |
| `DisplayName` | string | body | no | length 0..300; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the application group, which you can change at any time. |

Response (`UpdateGroupOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Group` | [Group](shapes-1.md#group) | body |  | The update description of the resource group. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateGroupQuery`

- Updates the resource query of a group. For more information about resource queries, see [Create a tag-based group in Resource Groups](https://docs.aws.amazon.com/ARG/latest/userguide/gettingstarted-query.html#gettingstarted-query-cli-tag).<br>Minimum permissions<br>To run this command, you must have the following permissions:<br>- `resource-groups:UpdateGroupQuery`
- HTTP: `POST /update-group-query` (success 200)
- CLI: `aws resource-groups update-group-query`
- boto3: `update_group_query` (client `resource-groups`)
- IAM actions: `resource-groups:UpdateGroupQuery`

Request (`UpdateGroupQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | body | no | length 1..300; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}$`; deprecated: This field is deprecated, use Group instead. | Don't use this parameter. Use `Group` instead. |
| `Group` | string | body | no | length 1..1600; pattern `^[a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26}\|arn:aws(-[a-z]+)*:resource-groups:[a-z]{2}(-[a-z]+)+-\d{1}:[0-9]{12}:group/([a-zA-Z0-9_\.-]{1,300}\|[a-zA-Z0-9_\.-]{1,150}/[a-z0-9]{26})$` | The name or the Amazon resource name (ARN) of the resource group to query. |
| `ResourceQuery` | [ResourceQuery](shapes-1.md#resourcequery) | body | yes |  | The resource query to determine which Amazon Web Services resources are members of this resource group.<br>Note:<br>A resource group can contain either a `Configuration` or a `ResourceQuery`, but not both. |

Response (`UpdateGroupQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupQuery` | [GroupQuery](shapes-1.md#groupquery) | body |  | The updated resource query associated with the resource group after the update. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`MethodNotAllowedException`](shapes-1.md#methodnotallowedexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resource-groups/service/2017-11-27/resource-groups-2017-11-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `DeleteGroup`: `GroupName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use Group instead.").
- Deprecated: input members of the operation `GetGroup`: `GroupName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use Group instead.").
- Deprecated: input members of the operation `GetGroupQuery`: `GroupName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use Group instead.").
- Deprecated: input members of the operation `ListGroupResources`: `GroupName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use Group instead.").
- Deprecated: output members of the operation `ListGroupResources`: `ResourceIdentifiers` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use Resources instead.").
- Deprecated: output members of the operation `ListGroups`: `Groups` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use GroupIdentifiers instead.").
- Deprecated: input members of the operation `UpdateGroup`: `GroupName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use Group instead.").
- Deprecated: input members of the operation `UpdateGroupQuery`: `GroupName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use Group instead.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resource-groups.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/resource-groups/2017-11-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/resource-groups/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
