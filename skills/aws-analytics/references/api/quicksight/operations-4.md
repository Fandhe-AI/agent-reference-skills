---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight operations (quicksight) (part 4/7)

## Signature / Usage

Operations of `quicksight` (sdkId `QuickSight`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DescribeTheme`, built from the `smithy.api#http` trait; no values or body.

```http
GET /accounts/{AwsAccountId}/themes/{ThemeId} HTTP/1.1
```

## Options / Props

### `DescribeTheme`

- Describes a theme.
- HTTP: `GET /accounts/{AwsAccountId}/themes/{ThemeId}` (success 200)
- CLI: `aws quicksight describe-theme`
- boto3: `describe_theme` (client `quicksight`)
- IAM actions: `quicksight:DescribeTheme`

Request (`DescribeThemeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | pattern `^(aws\|[0-9]{12})$` | The ID of the Amazon Web Services account that contains the theme that you're describing. |
| `ThemeId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the theme. |
| `VersionNumber` | long | query `version-number` | no | range 1.. | The version number for the version to describe. If a `VersionNumber` parameter value isn't provided, the latest version of the theme is described. |
| `AliasName` | string | query `alias-name` | no | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The alias of the theme that you want to describe. If you name a specific alias, you describe the version that the alias points to. You can specify the latest version of the theme by providing the keyword `$LATEST` in the `AliasName` parameter. The keyword `$PUBLISHED` doesn't apply to themes. |

Response (`DescribeThemeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Theme` | [Theme](shapes-12.md#theme) | body |  | The information about the theme that you are describing. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeThemeAlias`

- Describes the alias for a theme.
- HTTP: `GET /accounts/{AwsAccountId}/themes/{ThemeId}/aliases/{AliasName}` (success 200)
- CLI: `aws quicksight describe-theme-alias`
- boto3: `describe_theme_alias` (client `quicksight`)
- IAM actions: `quicksight:DescribeThemeAlias`

Request (`DescribeThemeAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the theme alias that you're describing. |
| `ThemeId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the theme. |
| `AliasName` | string | uri | yes | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The name of the theme alias that you want to describe. |

Response (`DescribeThemeAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ThemeAlias` | [ThemeAlias](shapes-8.md#themealias) | body |  | Information about the theme alias. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeThemePermissions`

- Describes the read and write permissions for a theme.
- HTTP: `GET /accounts/{AwsAccountId}/themes/{ThemeId}/permissions` (success 200)
- CLI: `aws quicksight describe-theme-permissions`
- boto3: `describe_theme_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeThemePermissions`

Request (`DescribeThemePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the theme that you're describing. |
| `ThemeId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the theme that you want to describe permissions for. |

Response (`DescribeThemePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ThemeId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID for the theme. |
| `ThemeArn` | string | body |  | The Amazon Resource Name (ARN) of the theme. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 0..100 | A list of resource permissions set on the theme. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeTopic`

- Describes a topic.
- HTTP: `GET /accounts/{AwsAccountId}/topics/{TopicId}` (success 200)
- CLI: `aws quicksight describe-topic`
- boto3: `describe_topic` (client `quicksight`)
- IAM actions: `quicksight:DescribeTopic`

Request (`DescribeTopicRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |

Response (`DescribeTopicResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Topic` | [TopicDetails](shapes-9.md#topicdetails) | body |  | The definition of a topic. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `CustomInstructions` | [CustomInstructions](shapes-2.md#custominstructions) | body |  | Custom instructions for the topic. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeTopicPermissions`

- Describes the permissions of a topic.
- HTTP: `GET /accounts/{AwsAccountId}/topics/{TopicId}/permissions` (success 200)
- CLI: `aws quicksight describe-topic-permissions`
- boto3: `describe_topic_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeTopicPermissions`

Request (`DescribeTopicPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topic that you want described. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |

Response (`DescribeTopicPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | A list of resource permissions that are configured to the topic. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeTopicPermissionsV2`

- Describes the permissions of a topic.
- HTTP: `GET /accounts/{AwsAccountId}/topicsV2/{TopicId}/permissions` (success 200)
- CLI: `aws quicksight describe-topic-permissions-v2`
- boto3: `describe_topic_permissions_v2` (client `quicksight`)
- IAM actions: `quicksight:DescribeTopicPermissions`

Request (`DescribeTopicPermissionsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topic that you want described. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |

Response (`DescribeTopicPermissionsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | A list of resource permissions that are configured to the topic. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeTopicRefresh`

- Describes the status of a topic refresh.
- HTTP: `GET /accounts/{AwsAccountId}/topics/{TopicId}/refresh/{RefreshId}` (success 200)
- CLI: `aws quicksight describe-topic-refresh`
- boto3: `describe_topic_refresh` (client `quicksight`)
- IAM actions: `quicksight:DescribeTopicRefresh`

Request (`DescribeTopicRefreshRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topic whose refresh you want to describe. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `RefreshId` | string | uri | yes |  | The ID of the refresh, which is performed when the topic is created or updated. |

Response (`DescribeTopicRefreshResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RefreshDetails` | [TopicRefreshDetails](shapes-9.md#topicrefreshdetails) | body |  | Details of the refresh, which is performed when the topic is created or updated. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeTopicRefreshSchedule`

- Deletes a topic refresh schedule.
- HTTP: `GET /accounts/{AwsAccountId}/topics/{TopicId}/schedules/{DatasetId}` (success 200)
- CLI: `aws quicksight describe-topic-refresh-schedule`
- boto3: `describe_topic_refresh_schedule` (client `quicksight`)
- IAM actions: `quicksight:DescribeTopicRefreshSchedule`

Request (`DescribeTopicRefreshScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that contains the refresh schedule that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `DatasetId` | string | uri | yes |  | The ID of the dataset. |

Response (`DescribeTopicRefreshScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that contains the refresh schedule that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `DatasetArn` | string | body |  | The Amazon Resource Name (ARN) of the dataset. |
| `RefreshSchedule` | [TopicRefreshSchedule](shapes-9.md#topicrefreshschedule) | body |  | The definition of a refresh schedule. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeTopicV2`

- Describes a Q topic.
- HTTP: `GET /accounts/{AwsAccountId}/topicsV2/{TopicId}` (success 200)
- CLI: `aws quicksight describe-topic-v2`
- boto3: `describe_topic_v2` (client `quicksight`)
- IAM actions: `quicksight:DescribeTopic`
- Read-only

Request (`DescribeTopicV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topic that you want to describe. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |

Response (`DescribeTopicV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Topic` | [TopicV2Details](shapes-9.md#topicv2details) | body |  | The definition of a topic. |
| `CustomInstructions` | [CustomInstructions](shapes-2.md#custominstructions) | body |  |  |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeUser`

- Returns information about a user, given the user name.
- HTTP: `GET /accounts/{AwsAccountId}/namespaces/{Namespace}/users/{UserName}` (success 200)
- CLI: `aws quicksight describe-user`
- boto3: `describe_user` (client `quicksight`)
- IAM actions: `quicksight:DescribeUser`

Request (`DescribeUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `UserName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The name of the user that you want to describe. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the user is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace. Currently, you should set this to `default`. |

Response (`DescribeUserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `User` | [User](shapes-10.md#user) | body |  | The user name. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeVPCConnection`

- Describes a VPC connection.
- HTTP: `GET /accounts/{AwsAccountId}/vpc-connections/{VPCConnectionId}` (success 200)
- CLI: `aws quicksight describe-vpc-connection`
- boto3: `describe_vpc_connection` (client `quicksight`)
- IAM actions: `quicksight:DescribeVPCConnection`

Request (`DescribeVPCConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID of the account that contains the VPC connection that you want described. |
| `VPCConnectionId` | string | uri | yes | length 1..1000 | The ID of the VPC connection that you're creating. This ID is a unique identifier for each Amazon Web Services Region in an Amazon Web Services account. |

Response (`DescribeVPCConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VPCConnection` | [VPCConnection](shapes-10.md#vpcconnection) | body |  | A response object that provides information for the specified VPC connection. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | body | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `GenerateEmbedUrlForAnonymousUser`

- Generates an embed URL that you can use to embed an Quick dashboard or visual in your website, without having to register any reader users. Before you use this action, make sure that you have configured the dashboards and permissions.<br>The following rules apply to the generated URL:<br>- It contains a temporary bearer token. It is valid for 5 minutes after it is generated. Once redeemed within this period, it cannot be re-used again.<br>- The URL validity period should not be confused with the actual session lifetime that can be customized using the `[SessionLifetimeInMinutes](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_GenerateEmbedUrlForAnonymousUser.html#QS-GenerateEmbedUrlForAnonymousUser-request-SessionLifetimeInMinutes)` parameter. The resulting user session is valid for 15 minutes (minimum) to 10 hours (maximum). The default session duration is 10 hours.<br>- You are charged only when the URL is used or there is interaction with Quick.<br>For more information, see [Embedded Analytics](https://docs.aws.amazon.com/quicksight/latest/user/embedded-analytics.html) in the Quick User Guide.<br>For more information about the high-level steps for embedding and for an interactive demo of the ways you can customize embedding, visit the [Quick Developer Portal](https://docs.aws.amazon.com/quicksight/latest/user/quicksight-dev-portal.html).
- HTTP: `POST /accounts/{AwsAccountId}/embed-url/anonymous-user` (success 200)
- CLI: `aws quicksight generate-embed-url-for-anonymous-user`
- boto3: `generate_embed_url_for_anonymous_user` (client `quicksight`)
- IAM actions: `quicksight:GenerateEmbedUrlForAnonymousUser`

Request (`GenerateEmbedUrlForAnonymousUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the dashboard that you're embedding. |
| `SessionLifetimeInMinutes` | long | body | no | range 15..600 | How many minutes the session is valid. The session lifetime must be in [15-600] minutes range. |
| `Namespace` | string | body | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The Amazon Quick Sight namespace that the anonymous user virtually belongs to. If you are not using an Quick custom namespace, set this to `default`. |
| `SessionTags` | list<[SessionTag](shapes-7.md#sessiontag)> | body | no | length 1..50 | Session tags are user-specified strings that identify a session in your application. You can use these tags to implement row-level security (RLS) controls. Before you use the `SessionTags` parameter, make sure that you have configured the relevant datasets using the `DataSet$RowLevelPermissionTagConfiguration` parameter so that session tags can be used to provide row-level security.<br>When using `SessionTags` in `GenerateEmbedUrlForAnonymousUser`,<br>- Treat `SessionTags` as security credentials. Do not expose `SessionTags` to end users or client-side code.<br>- Implement server-side controls. Ensure that `SessionTags` are set exclusively by your trusted backend services, not by parameters that end users can modify.<br>- Protect `SessionTags` from enumeration. Ensure that users in one tenant cannot discover or guess sessionTag values belonging to other tenants.<br>- Review your architecture. If downstream customers or partners are allowed to call the `GenerateEmbedUrlForAnonymousUser` API directly, evaluate whether those parties could specify sessionTag values for tenants they should not access.<br>Besides, these are not the tags used for the Amazon Web Services resource tagging feature. For more information, see [Using Row-Level Security (RLS) with Tags](https://docs.aws.amazon.com/quicksight/latest/user/quicksight-dev-rls-tags.html) in the Quick User Guide. |
| `AuthorizedResourceArns` | list<string> | body | yes |  | The Amazon Resource Names (ARNs) for the Quick Sight resources that the user is authorized to access during the lifetime of the session.<br>If you choose `Dashboard` embedding experience, pass the list of dashboard ARNs in the account that you want the user to be able to view.<br>If you want to make changes to the theme of your embedded content, pass a list of theme ARNs that the anonymous users need access to.<br>Currently, you can pass up to 25 theme ARNs in each API call. |
| `ExperienceConfiguration` | [AnonymousUserEmbeddingExperienceConfiguration](shapes-7.md#anonymoususerembeddingexperienceconfiguration) | body | yes |  | The configuration of the experience that you are embedding. |
| `AllowedDomains` | list<string> | body | no |  | The domains that you want to add to the allow list for access to the generated URL that is then embedded. This optional parameter overrides the static domains that are configured in the Manage Quick Sight menu in the Amazon Quick Sight console. Instead, it allows only the domains that you include in this parameter. You can list up to three domains or subdomains in each API call.<br>To include all subdomains under a specific domain to the allow list, use `*`. For example, `https://*.sapp.amazon.com` includes all subdomains under `https://sapp.amazon.com`. |

Response (`GenerateEmbedUrlForAnonymousUserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EmbedUrl` | string | body | sensitive | The embed URL for the dashboard. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `AnonymousUserArn` | string | body |  | The Amazon Resource Name (ARN) to use for the anonymous Quick user. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`SessionLifetimeInMinutesInvalidException`](shapes-7.md#sessionlifetimeinminutesinvalidexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedPricingPlanException`](shapes-9.md#unsupportedpricingplanexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `GenerateEmbedUrlForRegisteredUser`

- Generates an embed URL that you can use to embed an Quick experience in your website. This action can be used for any type of user registered in an Quick account. Before you use this action, make sure that you have configured the relevant Quick resource and permissions.<br>The following rules apply to the generated URL:<br>- It contains a temporary bearer token. It is valid for 5 minutes after it is generated. Once redeemed within this period, it cannot be re-used again.<br>- The URL validity period should not be confused with the actual session lifetime that can be customized using the `[SessionLifetimeInMinutes](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_GenerateEmbedUrlForRegisteredUser.html#QS-GenerateEmbedUrlForRegisteredUser-request-SessionLifetimeInMinutes)` parameter.<br>The resulting user session is valid for 15 minutes (minimum) to 10 hours (maximum). The default session duration is 10 hours.<br>- You are charged only when the URL is used or there is interaction with Quick.<br>For more information, see [Embedded Analytics](https://docs.aws.amazon.com/quicksight/latest/user/embedded-analytics.html) in the Quick User Guide.<br>For more information about the high-level steps for embedding and for an interactive demo of the ways you can customize embedding, visit the [Quick Developer Portal](https://docs.aws.amazon.com/quicksight/latest/user/quicksight-dev-portal.html).
- HTTP: `POST /accounts/{AwsAccountId}/embed-url/registered-user` (success 200)
- CLI: `aws quicksight generate-embed-url-for-registered-user`
- boto3: `generate_embed_url_for_registered_user` (client `quicksight`)
- IAM actions: `quicksight:GenerateEmbedUrlForRegisteredUser`

Request (`GenerateEmbedUrlForRegisteredUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the dashboard that you're embedding. |
| `SessionLifetimeInMinutes` | long | body | no | range 15..600 | How many minutes the session is valid. The session lifetime must be in [15-600] minutes range. |
| `UserArn` | string | body | yes |  | The Amazon Resource Name for the registered user. |
| `ExperienceConfiguration` | [RegisteredUserEmbeddingExperienceConfiguration](shapes-8.md#registereduserembeddingexperienceconfiguration) | body | yes |  | The experience that you want to embed. For registered users, you can embed Quick dashboards, Amazon Quick Sight visuals, the Amazon Quick Sight Q search bar, the Amazon Quick Sight Generative Q&A experience, or the entire Amazon Quick Sight console. |
| `AllowedDomains` | list<string> | body | no |  | The domains that you want to add to the allow list for access to the generated URL that is then embedded. This optional parameter overrides the static domains that are configured in the Manage Quick Sight menu in the Amazon Quick Sight console. Instead, it allows only the domains that you include in this parameter. You can list up to three domains or subdomains in each API call.<br>To include all subdomains under a specific domain to the allow list, use `*`. For example, `https://*.sapp.amazon.com` includes all subdomains under `https://sapp.amazon.com`. |

Response (`GenerateEmbedUrlForRegisteredUserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EmbedUrl` | string | body | sensitive | The embed URL for the Amazon Quick Sight dashboard, visual, Q search bar, Generative Q&A experience, or console. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`QuickSightUserNotFoundException`](shapes-6.md#quicksightusernotfoundexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`SessionLifetimeInMinutesInvalidException`](shapes-7.md#sessionlifetimeinminutesinvalidexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedPricingPlanException`](shapes-9.md#unsupportedpricingplanexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `GenerateEmbedUrlForRegisteredUserWithIdentity`

- Generates an embed URL that you can use to embed an Amazon Quick Sight experience in your website. This action can be used for any type of user that is registered in an Amazon Quick Sight account that uses IAM Identity Center for authentication. This API requires [identity-enhanced IAM Role sessions](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overview.html#types-identity-enhanced-iam-role-sessions) for the authenticated user that the API call is being made for.<br>This API uses [trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation.html) to ensure that an end user is authenticated and receives the embed URL that is specific to that user. The IAM Identity Center application that the user has logged into needs to have [trusted Identity Propagation enabled for Amazon Quick Sight](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-using-customermanagedapps-specify-trusted-apps.html) with the scope value set to `quicksight:read`. Before you use this action, make sure that you have configured the relevant Amazon Quick Sight resource and permissions.
- HTTP: `POST /accounts/{AwsAccountId}/embed-url/registered-user-with-identity` (success 200)
- CLI: `aws quicksight generate-embed-url-for-registered-user-with-identity`
- boto3: `generate_embed_url_for_registered_user_with_identity` (client `quicksight`)
- IAM actions: `quicksight:GenerateEmbedUrlForRegisteredUserWithIdentity`

Request (`GenerateEmbedUrlForRegisteredUserWithIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services registered user. |
| `SessionLifetimeInMinutes` | long | body | no | range 15..600 | The validity of the session in minutes. |
| `ExperienceConfiguration` | [RegisteredUserEmbeddingExperienceConfiguration](shapes-8.md#registereduserembeddingexperienceconfiguration) | body | yes |  |  |
| `AllowedDomains` | list<string> | body | no |  | A list of domains to be allowed to generate the embed URL. |

Response (`GenerateEmbedUrlForRegisteredUserWithIdentityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EmbedUrl` | string | body | sensitive | The generated embed URL for the registered user. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`QuickSightUserNotFoundException`](shapes-6.md#quicksightusernotfoundexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`SessionLifetimeInMinutesInvalidException`](shapes-7.md#sessionlifetimeinminutesinvalidexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedPricingPlanException`](shapes-9.md#unsupportedpricingplanexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `GetDashboardEmbedUrl`

- Generates a temporary session URL and authorization code(bearer token) that you can use to embed an Amazon Quick Sight read-only dashboard in your website or application. Before you use this command, make sure that you have configured the dashboards and permissions.<br>Currently, you can use `GetDashboardEmbedURL` only from the server, not from the user's browser. The following rules apply to the generated URL:<br>- They must be used together.<br>- They can be used one time only.<br>- They are valid for 5 minutes after you run this command.<br>- You are charged only when the URL is used or there is interaction with Quick.<br>- The resulting user session is valid for 15 minutes (default) up to 10 hours (maximum). You can use the optional `SessionLifetimeInMinutes` parameter to customize session duration.<br>For more information, see [Embedding Analytics Using GetDashboardEmbedUrl](https://docs.aws.amazon.com/quicksight/latest/user/embedded-analytics-deprecated.html) in the Quick User Guide.<br>For more information about the high-level steps for embedding and for an interactive demo of the ways you can customize embedding, visit the [Quick Developer Portal](https://docs.aws.amazon.com/quicksight/latest/user/quicksight-dev-portal.html).
- HTTP: `GET /accounts/{AwsAccountId}/dashboards/{DashboardId}/embed-url` (success 200)
- CLI: `aws quicksight get-dashboard-embed-url`
- boto3: `get_dashboard_embed_url` (client `quicksight`)
- IAM actions: `quicksight:GetAnonymousUserEmbedUrl`, `quicksight:GetAuthCode`, `quicksight:GetDashboardEmbedUrl`

Request (`GetDashboardEmbedUrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the dashboard that you're embedding. |
| `DashboardId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard, also added to the Identity and Access Management (IAM) policy. |
| `IdentityType` | [EmbeddingIdentityType](shapes-3.md#embeddingidentitytype) | query `creds-type` | yes |  | The authentication method that the user uses to sign in. |
| `SessionLifetimeInMinutes` | long | query `session-lifetime` | no | range 15..600 | How many minutes the session is valid. The session lifetime must be 15-600 minutes. |
| `UndoRedoDisabled` | boolean | query `undo-redo-disabled` | no | model default `false` | Remove the undo/redo button on the embedded dashboard. The default is FALSE, which enables the undo/redo button. |
| `ResetDisabled` | boolean | query `reset-disabled` | no | model default `false` | Remove the reset button on the embedded dashboard. The default is FALSE, which enables the reset button. |
| `StatePersistenceEnabled` | boolean | query `state-persistence-enabled` | no | model default `false` | Adds persistence of state for the user session in an embedded dashboard. Persistence applies to the sheet and the parameter settings. These are control settings that the dashboard subscriber (Amazon Quick Sight reader) chooses while viewing the dashboard. If this is set to `TRUE`, the settings are the same when the subscriber reopens the same dashboard URL. The state is stored in Amazon Quick Sight, not in a browser cookie. If this is set to FALSE, the state of the user session is not persisted. The default is `FALSE`. |
| `UserArn` | string | query `user-arn` | no |  | The Quick user's Amazon Resource Name (ARN), for use with `QUICKSIGHT` identity type. You can use this for any Quick users in your account (readers, authors, or admins) authenticated as one of the following:<br>- Active Directory (AD) users or group members<br>- Invited nonfederated users<br>- IAM users and IAM role-based sessions authenticated through Federated Single Sign-On using SAML, OpenID Connect, or IAM federation.<br>Omit this parameter for users in the third group – IAM users and IAM role-based sessions. |
| `Namespace` | string | query `namespace` | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The Amazon Quick Sight namespace that contains the dashboard IDs in this request. If you're not using a custom namespace, set `Namespace = default`. |
| `AdditionalDashboardIds` | list<string> | query `additional-dashboard-ids` | no | length 1..20 | A list of one or more dashboard IDs that you want anonymous users to have tempporary access to. Currently, the `IdentityType` parameter must be set to `ANONYMOUS` because other identity types authenticate as Quick or IAM users. For example, if you set "`--dashboard-id dash_id1 --dashboard-id dash_id2 dash_id3 identity-type ANONYMOUS`", the session can access all three dashboards. |

Response (`GetDashboardEmbedUrlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EmbedUrl` | string | body | sensitive | A single-use URL that you can put into your server-side webpage to embed your dashboard. This URL is valid for 5 minutes. The API operation provides the URL with an `auth_code` value that enables one (and only one) sign-on to a user session that is valid for 10 hours. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DomainNotWhitelistedException`](shapes-3.md#domainnotwhitelistedexception), [`IdentityTypeNotSupportedException`](shapes-4.md#identitytypenotsupportedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`QuickSightUserNotFoundException`](shapes-6.md#quicksightusernotfoundexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`SessionLifetimeInMinutesInvalidException`](shapes-7.md#sessionlifetimeinminutesinvalidexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedPricingPlanException`](shapes-9.md#unsupportedpricingplanexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `GetFlowMetadata`

- Retrieves the metadata of a flow, not including its definition specifying the steps.
- HTTP: `GET /accounts/{AwsAccountId}/flows/{FlowId}/metadata` (success 200)
- CLI: `aws quicksight get-flow-metadata`
- boto3: `get_flow_metadata` (client `quicksight`)
- IAM actions: `quicksight:GetFlowMetadata`
- Read-only

Request (`GetFlowMetadataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the flow that you are getting metadata for. |
| `FlowId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the flow. |

Response (`GetFlowMetadataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the flow. |
| `FlowId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the flow. |
| `Name` | string | body | length 1..128 | A display name for the flow. |
| `Description` | string | body | length 0..1024 | The description for the flow. |
| `PublishState` | [FlowPublishState](shapes-4.md#flowpublishstate) | body |  | The publish state for the flow. Valid values are `DRAFT`, `PUBLISHED`, or `PENDING_APPROVAL`. |
| `UserCount` | integer | body | model default `0` | The number of users who have used the flow. |
| `RunCount` | integer | body | model default `0` | The number of runs done for the flow. |
| `CreatedTime` | timestamp | body |  | The time this flow was created. |
| `LastUpdatedTime` | timestamp | body |  | The last time this flow was modified. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `GetFlowPermissions`

- Get permissions for a flow.
- HTTP: `GET /accounts/{AwsAccountId}/flows/{FlowId}/permissions` (success 200)
- CLI: `aws quicksight get-flow-permissions`
- boto3: `get_flow_permissions` (client `quicksight`)
- IAM actions: `quicksight:GetFlowPermissions`
- Read-only

Request (`GetFlowPermissionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the flow that you are getting permissions for. |
| `FlowId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the flow to get permissions from. |

Response (`GetFlowPermissionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the flow you are getting permissions against. |
| `FlowId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the flow with permissions. |
| `Permissions` | list<[Permission](shapes-5.md#permission)> | body |  | A structure that contains the permissions for the flow. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `GetIdentityContext`

- Retrieves the identity context for a Quick Sight user in a specified namespace, allowing you to obtain identity tokens that can be used with identity-enhanced IAM role sessions to call identity-aware APIs.<br>Currently, you can call the following APIs with identity-enhanced Credentials<br>- [StartDashboardSnapshotJob](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_StartDashboardSnapshotJob.html)<br>- [DescribeDashboardSnapshotJob](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_DescribeDashboardSnapshotJob.html)<br>- [DescribeDashboardSnapshotJobResult](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_DescribeDashboardSnapshotJobResult.html)<br>Supported Authentication Methods<br>This API supports Quick Sight native users, IAM federated users, and Active Directory users. For Quick Sight users authenticated by Amazon Web Services Identity Center, see [Identity Center documentation on identity-enhanced IAM role sessions](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-identity-enhanced-iam-role-sessions.html).<br>Supported Regions<br>The GetIdentityContext API works only in regions that support at least one of these identity types:<br>- Amazon Quick Sight native identity<br>- IAM federated identity<br>- Active Directory<br>To use this API successfully, call it in the same region where your user's identity resides. For example, if your user's identity is in us-east-1, make the API call in us-east-1. For more information about managing identities in Amazon Quick Sight, see [Identity and access management in Amazon Quick Sight](https://docs.aws.amazon.com/quicksight/latest/userguide/identity.html) in the Amazon Quick Sight User Guide.<br>Getting Identity-Enhanced Credentials<br>To obtain identity-enhanced credentials, follow these steps:<br>- Call the GetIdentityContext API to retrieve an identity token for the specified user.<br>- Use the identity token with the [STS AssumeRole API](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) to obtain identity-enhanced IAM role session credentials.<br>Usage with STS AssumeRole<br>The identity token returned by this API should be used with the STS AssumeRole API to obtain credentials for an identity-enhanced IAM role session. When calling AssumeRole, include the identity token in the `ProvidedContexts` parameter with `ProviderArn` set to `arn:aws:iam::aws:contextProvider/QuickSight` and `ContextAssertion` set to the identity token received from this API.<br>The assumed role must allow the `sts:SetContext` action in addition to `sts:AssumeRole` in its trust relationship policy. The trust policy should include both actions for the principal that will be assuming the role.
- HTTP: `POST /accounts/{AwsAccountId}/identity-context` (success 200)
- CLI: `aws quicksight get-identity-context`
- boto3: `get_identity_context` (client `quicksight`)
- IAM actions: `quicksight:GetIdentityContext`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `sts:SetContext`, `sts:AssumeRole`

Request (`GetIdentityContextRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the user whose identity context you want to retrieve is in. Currently, you use the ID for the Amazon Web Services account that contains your Quick Sight account. |
| `UserIdentifier` | [UserIdentifier](shapes-9.md#useridentifier) | body | yes |  | The identifier for the user whose identity context you want to retrieve. |
| `Namespace` | string | body | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace of the user that you want to get identity context for. This parameter is required when the UserIdentifier is specified using Email or UserName. |
| `SessionExpiresAt` | timestamp | body | no |  | The timestamp at which the session will expire. |
| `ContextRegion` | string | body | no | pattern `^[a-z]+-[a-z]+-[0-9]{1}$` | The region in which the context is to be used. Use this parameter to obtain an identity context for cross-region use.<br>The specified region must meet the following conditions:<br>- The region must be in the same Amazon Web Services partition as the region you are calling from. Cross-partition requests are not supported. For example, you cannot specify a region in the `aws-cn` partition when calling from a region in the `aws` partition.<br>- It must be a valid Amazon QuickSight supported region.<br>- The calling customer account must be enabled in the specified context region.<br>- This parameter is not supported when calling from an opt-in region. |

Response (`GetIdentityContextResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Context` | string | body |  | The identity context information for the user. This is an identity token that should be used as the ContextAssertion parameter in the [STS AssumeRole API](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) call to obtain identity enhanced Amazon Web Services credentials. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `GetPolicyAssignment`

- Describes the policy of the specified type that an Amazon Quick Sight principal has. If the principal has no policy of that type, the response contains no policy details.
- HTTP: `GET /governance-policy-mgmt/accounts/{AccountId}/policy-assignments` (success 200)
- CLI: `aws quicksight get-policy-assignment`
- boto3: `get_policy_assignment` (client `quicksight`)
- IAM actions: `quicksight:GetPolicyAssignment`
- Read-only

Request (`GetPolicyAssignmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the principal. |
| `PolicyType` | [PolicyType](shapes-6.md#policytype) | query `PolicyType` | yes |  | The type of policy to describe. Choose one of the following values:<br>- `LIMITS_PROFILE` – A limits profile that sets resource usage limits.<br>- `CUSTOM_PERMISSIONS` – A custom permissions profile that restricts the capabilities available to a principal. |
| `PrincipalArn` | string | query `PrincipalArn` | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the user, group, or account. |

Response (`GetPolicyAssignmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | body | length 1..2048; pattern `^arn:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]*:[0-9]{12}:[\x21-\x7e]+$` | The ARN of the policy that the principal has. The response doesn't include this value if the principal has no policy of the requested type. |
| `PolicyName` | string | body | length 1..256 | The display name of the assigned policy. This value is absent if the policy has no name or the name can't be retrieved. |
| `UpdatedAt` | timestamp | body |  | The date and time that the assignment was last updated. |
| `Revision` | long | body | range 1.. | The current revision of the assignment. Pass this value in a later `PutPolicyAssignment` or `DeletePolicyAssignment` request to make sure that the assignment hasn't changed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-10.md#validationexception)

### `GetSessionEmbedUrl`

- Generates a session URL and authorization code that you can use to embed the Amazon Amazon Quick Sight console in your web server code. Use `GetSessionEmbedUrl` where you want to provide an authoring portal that allows users to create data sources, datasets, analyses, and dashboards. The users who access an embedded Amazon Quick Sight console need belong to the author or admin security cohort. If you want to restrict permissions to some of these features, add a custom permissions profile to the user with the `[UpdateUser](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_UpdateUser.html)` API operation. Use `[RegisterUser](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_RegisterUser.html)` API operation to add a new user with a custom permission profile attached. For more information, see the following sections in the Quick User Guide:<br>- [Embedding Analytics](https://docs.aws.amazon.com/quicksight/latest/user/embedded-analytics.html)<br>- [Customizing Access to the Quick Console](https://docs.aws.amazon.com/quicksight/latest/user/customizing-permissions-to-the-quicksight-console.html)
- HTTP: `GET /accounts/{AwsAccountId}/session-embed-url` (success 200)
- CLI: `aws quicksight get-session-embed-url`
- boto3: `get_session_embed_url` (client `quicksight`)
- IAM actions: `quicksight:GetAuthCode`, `quicksight:GetSessionEmbedUrl`

Request (`GetSessionEmbedUrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account associated with your Amazon Quick Sight subscription. |
| `EntryPoint` | string | query `entry-point` | no | length 1..1000 | The URL you use to access the embedded session. The entry point URL is constrained to the following paths:<br>- `/start`<br>- `/start/analyses`<br>- `/start/dashboards`<br>- `/start/favorites`<br>- `/dashboards/DashboardId` - where `DashboardId` is the actual ID key from the Amazon Quick Sight console URL of the dashboard<br>- `/analyses/AnalysisId` - where `AnalysisId` is the actual ID key from the Amazon Quick Sight console URL of the analysis |
| `SessionLifetimeInMinutes` | long | query `session-lifetime` | no | range 15..600 | How many minutes the session is valid. The session lifetime must be 15-600 minutes. |
| `UserArn` | string | query `user-arn` | no |  | The Quick user's Amazon Resource Name (ARN), for use with `QUICKSIGHT` identity type. You can use this for any type of Quick users in your account (readers, authors, or admins). They need to be authenticated as one of the following:<br>- Active Directory (AD) users or group members<br>- Invited nonfederated users<br>- IAM users and IAM role-based sessions authenticated through Federated Single Sign-On using SAML, OpenID Connect, or IAM federation<br>Omit this parameter for users in the third group, IAM users and IAM role-based sessions. |

Response (`GetSessionEmbedUrlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EmbedUrl` | string | body | sensitive | A single-use URL that you can put into your server-side web page to embed your Quick session. This URL is valid for 5 minutes. The API operation provides the URL with an `auth_code` value that enables one (and only one) sign-on to a user session that is valid for 10 hours. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`QuickSightUserNotFoundException`](shapes-6.md#quicksightusernotfoundexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`SessionLifetimeInMinutesInvalidException`](shapes-7.md#sessionlifetimeinminutesinvalidexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListAccessControlApplications`

- Lists the access control applications in a Quick Sight account in the current Amazon Web Services Region. You can filter the results by namespace. Quick Sight paginates the results. To retrieve additional results, use the `NextToken` parameter.
- HTTP: `GET /accounts/{AwsAccountId}/access-control-applications` (success 200)
- CLI: `aws quicksight list-access-control-applications`
- boto3: `list_access_control_applications` (client `quicksight`)
- IAM actions: `quicksight:ListAccessControlApplications`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AccessControlApplications`, pageSize `MaxResults`
- Read-only

Request (`ListAccessControlApplicationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight account. |
| `Namespace` | string | query `namespace` | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace to filter by. If you don't specify a namespace, access control applications in all namespaces are returned. |
| `MaxResults` | integer | query `max-results` | no | range 1..100; model default `100` | The maximum number of results to return. The default is 100. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |

Response (`ListAccessControlApplicationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `AccessControlApplications` | list<[AccessControlApplicationSummary](shapes-6.md#accesscontrolapplicationsummary)> | body |  | A list of access control application summaries. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListActionConnectors`

- Lists all action connectors in the specified Amazon Web Services account. Returns summary information for each connector including its name, type, creation time, and status.
- HTTP: `GET /accounts/{AwsAccountId}/action-connectors` (success 200)
- CLI: `aws quicksight list-action-connectors`
- boto3: `list_action_connectors` (client `quicksight`)
- IAM actions: `quicksight:ListActionConnectors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ActionConnectorSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListActionConnectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID for which to list action connectors. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of action connectors to return in a single response. Valid range is 1 to 100. |
| `NextToken` | string | query `next-token` | no |  | A pagination token to retrieve the next set of results. Use the token returned from a previous call to continue listing action connectors. |

Response (`ListActionConnectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ActionConnectorSummaries` | list<[ActionConnectorSummary](shapes-6.md#actionconnectorsummary)> | body |  | A list of action connector summaries containing basic information about each connector. |
| `NextToken` | string | body |  | A pagination token to retrieve the next set of results. If null, there are no more results to retrieve. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status code of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListAgents`

- Lists all agents in an Amazon QuickSight account.
- HTTP: `GET /accounts/{AwsAccountId}/agents` (success 200)
- CLI: `aws quicksight list-agents`
- boto3: `list_agents` (client `quicksight`)
- IAM actions: `quicksight:ListAgents`
- Read-only

Request (`ListAgentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the agents. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |

Response (`ListAgentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `AgentSummaries` | list<[AgentSummary](shapes-1.md#agentsummary)> | body |  | A list of agent summaries. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListAnalyses`

- Lists Amazon Quick Sight analyses that exist in the specified Amazon Web Services account.
- HTTP: `GET /accounts/{AwsAccountId}/analyses` (success 200)
- CLI: `aws quicksight list-analyses`
- boto3: `list_analyses` (client `quicksight`)
- IAM actions: `quicksight:ListAnalyses`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AnalysisSummaryList`, pageSize `MaxResults`

Request (`ListAnalysesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the analyses. |
| `NextToken` | string | query `next-token` | no |  | A pagination token that can be used in a subsequent request. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return. |

Response (`ListAnalysesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AnalysisSummaryList` | list<[AnalysisSummary](shapes-6.md#analysissummary)> | body | length 0..100 | Metadata describing each of the analyses that are listed. |
| `NextToken` | string | body |  | A pagination token that can be used in a subsequent request. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListApprovalPolicies`

- Lists all approval policies in the specified Quick Sight account. The results are paginated. If the response includes a `NextToken` value, pass it in a subsequent call to retrieve the next set of results.
- HTTP: `GET /governance/approvalworkflows/policies` (success 200)
- CLI: `aws quicksight list-approval-policies`
- boto3: `list_approval_policies` (client `quicksight`)
- IAM actions: `quicksight:ListApprovalPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Policies`, pageSize `MaxResults`
- Read-only

Request (`ListApprovalPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `next-token` | no | length 1..4096 | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return in a single call. If you don't specify a value, the service returns a default number of results. Use the `NextToken` value in the response to retrieve additional results. |

Response (`ListApprovalPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policies` | list<[ApprovalPolicy](shapes-4.md#approvalpolicy)> | body |  | The list of approval policies. |
| `NextToken` | string | body | length 1..4096 | The token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListApps`

- Lists the apps in an Amazon Web Services account. Results are paginated; use the `NextToken` parameter to retrieve additional results.
- HTTP: `GET /accounts/{AwsAccountId}/apps` (success 200)
- CLI: `aws quicksight list-apps`
- boto3: `list_apps` (client `quicksight`)
- IAM actions: `quicksight:ListApps`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AppSummaryList`, pageSize `MaxResults`
- Read-only

Request (`ListAppsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the apps. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return in a single request. Valid range is 1 to 100. If you don't specify a value, the default is 20. |
| `NextToken` | string | query `next-token` | no | length 1..800 | The token for the next set of results, or null if there are no more results. |

Response (`ListAppsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppSummaryList` | list<[AppSummary](shapes-1.md#appsummary)> | body |  | A list of app summaries. |
| `NextToken` | string | body | length 1..800 | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterException`](shapes-5.md#invalidparameterexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListAssetBundleExportJobs`

- Lists all asset bundle export jobs that have been taken place in the last 14 days. Jobs created more than 14 days ago are deleted forever and are not returned. If you are using the same job ID for multiple jobs, `ListAssetBundleExportJobs` only returns the most recent job that uses the repeated job ID.
- HTTP: `GET /accounts/{AwsAccountId}/asset-bundle-export-jobs` (success 200)
- CLI: `aws quicksight list-asset-bundle-export-jobs`
- boto3: `list_asset_bundle_export_jobs` (client `quicksight`)
- IAM actions: `quicksight:ListAssetBundleExportJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AssetBundleExportJobSummaryList`, pageSize `MaxResults`

Request (`ListAssetBundleExportJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that the export jobs were executed in. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListAssetBundleExportJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AssetBundleExportJobSummaryList` | list<[AssetBundleExportJobSummary](shapes-1.md#assetbundleexportjobsummary)> | body |  | A list of export job summaries. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body | pattern `\S` | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListAssetBundleImportJobs`

- Lists all asset bundle import jobs that have taken place in the last 14 days. Jobs created more than 14 days ago are deleted forever and are not returned. If you are using the same job ID for multiple jobs, `ListAssetBundleImportJobs` only returns the most recent job that uses the repeated job ID.
- HTTP: `GET /accounts/{AwsAccountId}/asset-bundle-import-jobs` (success 200)
- CLI: `aws quicksight list-asset-bundle-import-jobs`
- boto3: `list_asset_bundle_import_jobs` (client `quicksight`)
- IAM actions: `quicksight:ListAssetBundleImportJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AssetBundleImportJobSummaryList`, pageSize `MaxResults`

Request (`ListAssetBundleImportJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that the import jobs were executed in. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListAssetBundleImportJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AssetBundleImportJobSummaryList` | list<[AssetBundleImportJobSummary](shapes-1.md#assetbundleimportjobsummary)> | body |  | A list of import job summaries. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body | pattern `\S` | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListBrands`

- Lists all brands in an Quick Sight account.
- HTTP: `GET /accounts/{AwsAccountId}/brands` (success 200)
- CLI: `aws quicksight list-brands`
- boto3: `list_brands` (client `quicksight`)
- IAM actions: `quicksight:ListBrands`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Brands`, pageSize `MaxResults`
- Read-only

Request (`ListBrandsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the brands that you want to list. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned in a single request. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |

Response (`ListBrandsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `Brands` | list<[BrandSummary](shapes-2.md#brandsummary)> | body |  | A list of all brands in your Amazon Web Services account. This structure provides basic information about each brand. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-5.md#internalserverexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListCustomPermissions`

- Returns a list of all the custom permissions profiles.
- HTTP: `GET /accounts/{AwsAccountId}/custom-permissions` (success 200)
- CLI: `aws quicksight list-custom-permissions`
- boto3: `list_custom_permissions` (client `quicksight`)
- IAM actions: `quicksight:ListCustomPermissions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CustomPermissionsList`, pageSize `MaxResults`

Request (`ListCustomPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the custom permissions profiles that you want to list. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |

Response (`ListCustomPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `CustomPermissionsList` | list<[CustomPermissions](shapes-4.md#custompermissions)> | body |  | A list of custom permissions profiles. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListDashboardVersions`

- Lists all the versions of the dashboards in the Amazon Quick Sight subscription.
- HTTP: `GET /accounts/{AwsAccountId}/dashboards/{DashboardId}/versions` (success 200)
- CLI: `aws quicksight list-dashboard-versions`
- boto3: `list_dashboard_versions` (client `quicksight`)
- IAM actions: `quicksight:ListDashboardVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DashboardVersionSummaryList`, pageSize `MaxResults`

Request (`ListDashboardVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the dashboard that you're listing versions for. |
| `DashboardId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListDashboardVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DashboardVersionSummaryList` | list<[DashboardVersionSummary](shapes-6.md#dashboardversionsummary)> | body | length 0..100 | A structure that contains information about each version of the dashboard. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListDashboards`

- Lists dashboards in an Amazon Web Services account.
- HTTP: `GET /accounts/{AwsAccountId}/dashboards` (success 200)
- CLI: `aws quicksight list-dashboards`
- boto3: `list_dashboards` (client `quicksight`)
- IAM actions: `quicksight:ListDashboards`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DashboardSummaryList`, pageSize `MaxResults`

Request (`ListDashboardsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the dashboards that you're listing. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListDashboardsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DashboardSummaryList` | list<[DashboardSummary](shapes-3.md#dashboardsummary)> | body | length 0..100 | A structure that contains all of the dashboards in your Amazon Web Services account. This structure provides basic information about the dashboards. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListDataSets`

- Lists all of the datasets belonging to the current Amazon Web Services account in an Amazon Web Services Region.<br>The permissions resource is `arn:aws:quicksight:region:aws-account-id:dataset/*`.
- HTTP: `GET /accounts/{AwsAccountId}/data-sets` (success 200)
- CLI: `aws quicksight list-data-sets`
- boto3: `list_data_sets` (client `quicksight`)
- IAM actions: `quicksight:ListDataSets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DataSetSummaries`, pageSize `MaxResults`

Request (`ListDataSetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListDataSetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSetSummaries` | list<[DataSetSummary](shapes-8.md#datasetsummary)> | body |  | The list of dataset summaries. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListDataSources`

- Lists data sources in current Amazon Web Services Region that belong to this Amazon Web Services account.
- HTTP: `GET /accounts/{AwsAccountId}/data-sources` (success 200)
- CLI: `aws quicksight list-data-sources`
- boto3: `list_data_sources` (client `quicksight`)
- IAM actions: `quicksight:ListDataSources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DataSources`, pageSize `MaxResults`

Request (`ListDataSourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListDataSourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSources` | list<[DataSource](shapes-12.md#datasource)> | body |  | A list of data sources. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListDlpSettings`

- Lists all DLP settings in an Amazon Web Services account.
- HTTP: `GET /accounts/{AwsAccountId}/data-loss-prevention/settings` (success 200)
- CLI: `aws quicksight list-dlp-settings`
- boto3: `list_dlp_settings` (client `quicksight`)
- IAM actions: `quicksight:ListDlpSettings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DlpSettingSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListDlpSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the DLP settings that you want to list. |
| `NextToken` | string | query `next-token` | no | length 1..4096 | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return per request. |

Response (`ListDlpSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DlpSettingSummaries` | list<[DlpSettingSummary](shapes-3.md#dlpsettingsummary)> | body | length 0..10 | A list of `DlpSettingSummary` objects for the DLP settings in the account. The list is empty if no DLP settings have been configured. |
| `NextToken` | string | body | length 1..4096 | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListFlows`

- Lists flows in an Amazon Web Services account.
- HTTP: `GET /accounts/{AwsAccountId}/flows` (success 200)
- CLI: `aws quicksight list-flows`
- boto3: `list_flows` (client `quicksight`)
- IAM actions: `quicksight:ListFlows`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FlowSummaryList`, pageSize `MaxResults`
- Read-only

Request (`ListFlowsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the flow list that you are getting. |
| `NextToken` | string | query `next-token` | no |  | The token to request the next set of results, or null if you want to retrieve the first set. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListFlowsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FlowSummaryList` | list<[FlowSummary](shapes-4.md#flowsummary)> | body |  | A structure that contains all of the flows in your Amazon Web Services account. This structure provides basic information about the flows. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListFolderMembers`

- List all assets (`DASHBOARD`, `ANALYSIS`, and `DATASET`) in a folder.
- HTTP: `GET /accounts/{AwsAccountId}/folders/{FolderId}/members` (success 200)
- CLI: `aws quicksight list-folder-members`
- boto3: `list_folder_members` (client `quicksight`)
- IAM actions: `quicksight:ListFolderMembers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FolderMemberList`, pageSize `MaxResults`

Request (`ListFolderMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the folder. |
| `FolderId` | string | uri | yes | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListFolderMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `FolderMemberList` | list<[MemberIdArnPair](shapes-5.md#memberidarnpair)> | body | length 0..100 | A structure that contains all of the folder members (dashboards, analyses, and datasets) in the folder. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListFolders`

- Lists all folders in an account.
- HTTP: `GET /accounts/{AwsAccountId}/folders` (success 200)
- CLI: `aws quicksight list-folders`
- boto3: `list_folders` (client `quicksight`)
- IAM actions: `quicksight:ListFolders`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FolderSummaryList`, pageSize `MaxResults`

Request (`ListFoldersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the folder. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListFoldersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `FolderSummaryList` | list<[FolderSummary](shapes-7.md#foldersummary)> | body | length 0..100 | A structure that contains all of the folders in the Amazon Web Services account. This structure provides basic information about the folders. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListFoldersForResource`

- List all folders that a resource is a member of.
- HTTP: `GET /accounts/{AwsAccountId}/resource/{ResourceArn}/folders` (success 200)
- CLI: `aws quicksight list-folders-for-resource`
- boto3: `list_folders_for_resource` (client `quicksight`)
- IAM actions: `quicksight:ListFoldersForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Folders`, pageSize `MaxResults`

Request (`ListFoldersForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the resource. |
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) the resource whose folders you need to list. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListFoldersForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `Folders` | list<string> | body | length 0..20 | A list that contains the Amazon Resource Names (ARNs) of all folders that the resource is a member of. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListGroupMemberships`

- Lists member users in a group.
- HTTP: `GET /accounts/{AwsAccountId}/namespaces/{Namespace}/groups/{GroupName}/members` (success 200)
- CLI: `aws quicksight list-group-memberships`
- boto3: `list_group_memberships` (client `quicksight`)
- IAM actions: `quicksight:ListGroupMemberships`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `GroupMemberList`, pageSize `MaxResults`

Request (`ListGroupMembershipsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The name of the group that you want to see a membership list of. |
| `NextToken` | string | query `next-token` | no |  | A pagination token that can be used in a subsequent request. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return from this request. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the group is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace of the group that you want a list of users from. |

Response (`ListGroupMembershipsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupMemberList` | list<[GroupMember](shapes-4.md#groupmember)> | body |  | The list of the members of the group. |
| `NextToken` | string | body |  | A pagination token that can be used in a subsequent request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListGroups`

- Lists all user groups in Amazon Quick Sight.
- HTTP: `GET /accounts/{AwsAccountId}/namespaces/{Namespace}/groups` (success 200)
- CLI: `aws quicksight list-groups`
- boto3: `list_groups` (client `quicksight`)
- IAM actions: `quicksight:ListGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `GroupList`, pageSize `MaxResults`

Request (`ListGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the group is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `NextToken` | string | query `next-token` | no |  | A pagination token that can be used in a subsequent request. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that you want a list of groups from. |

Response (`ListGroupsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupList` | list<[Group](shapes-4.md#group)> | body |  | The list of the groups. |
| `NextToken` | string | body |  | A pagination token that can be used in a subsequent request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListIAMPolicyAssignments`

- Lists the IAM policy assignments in the current Amazon Quick Sight account.
- HTTP: `GET /accounts/{AwsAccountId}/namespaces/{Namespace}/v2/iam-policy-assignments` (success 200)
- CLI: `aws quicksight list-iam-policy-assignments`
- boto3: `list_iam_policy_assignments` (client `quicksight`)
- IAM actions: `quicksight:ListIAMPolicyAssignments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IAMPolicyAssignments`, pageSize `MaxResults`

Request (`ListIAMPolicyAssignmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains these IAM policy assignments. |
| `AssignmentStatus` | [AssignmentStatus](shapes-1.md#assignmentstatus) | query `assignment-status` | no |  | The status of the assignments. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace for the assignments. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListIAMPolicyAssignmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IAMPolicyAssignments` | list<[IAMPolicyAssignmentSummary](shapes-4.md#iampolicyassignmentsummary)> | body |  | Information describing the IAM policy assignments. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListIAMPolicyAssignmentsForUser`

- Lists all of the IAM policy assignments, including the Amazon Resource Names (ARNs), for the IAM policies assigned to the specified user and group, or groups that the user belongs to.
- HTTP: `GET /accounts/{AwsAccountId}/namespaces/{Namespace}/users/{UserName}/iam-policy-assignments` (success 200)
- CLI: `aws quicksight list-iam-policy-assignments-for-user`
- boto3: `list_iam_policy_assignments_for_user` (client `quicksight`)
- IAM actions: `quicksight:ListIAMPolicyAssignmentsForUser`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ActiveAssignments`, pageSize `MaxResults`

Request (`ListIAMPolicyAssignmentsForUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the assignments. |
| `UserName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The name of the user. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace of the assignment. |

Response (`ListIAMPolicyAssignmentsForUserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ActiveAssignments` | list<[ActiveIAMPolicyAssignment](shapes-1.md#activeiampolicyassignment)> | body |  | The active assignments for this user. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentUpdatingException`](shapes-2.md#concurrentupdatingexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListIdentityPropagationConfigs`

- Lists all services and authorized targets that the Quick Sight IAM Identity Center application can access.<br>This operation is only supported for Quick Sight accounts that use IAM Identity Center.
- HTTP: `GET /accounts/{AwsAccountId}/identity-propagation-config` (success 200)
- CLI: `aws quicksight list-identity-propagation-configs`
- boto3: `list_identity_propagation_configs` (client `quicksight`)
- IAM actions: `quicksight:ListIdentityPropagationConfigs`

Request (`ListIdentityPropagationConfigsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contain the identity propagation configurations of. |
| `MaxResults` | integer | query `max-results` | no | range 1..10 | The maximum number of results to be returned. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |

Response (`ListIdentityPropagationConfigsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Services` | list<[AuthorizedTargetsByService](shapes-7.md#authorizedtargetsbyservice)> | body |  | A list of services and their authorized targets that the Quick Sight IAM Identity Center application can access. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListInboundConnectorApplicationAssociations`

- Lists the access control applications that are associated with an inbound connector. Quick Sight paginates the results. To retrieve additional results, use the `NextToken` parameter.
- HTTP: `GET /accounts/{AwsAccountId}/inbound-connectors/{InboundConnectorId}/associations` (success 200)
- CLI: `aws quicksight list-inbound-connector-application-associations`
- boto3: `list_inbound_connector_application_associations` (client `quicksight`)
- IAM actions: `quicksight:ListInboundConnectorApplicationAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ApplicationAssociations`, pageSize `MaxResults`
- Read-only

Request (`ListInboundConnectorApplicationAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight account. |
| `InboundConnectorId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the inbound connector. |
| `MaxResults` | integer | query `max-results` | no | range 1..100; model default `100` | The maximum number of results to return. The default is 100. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |

Response (`ListInboundConnectorApplicationAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `ApplicationAssociations` | list<[InboundConnectorApplicationAssociationSummary](shapes-4.md#inboundconnectorapplicationassociationsummary)> | body | length 0..100 | A list of the access control applications that are associated with the inbound connector. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListInboundConnectors`

- Lists the inbound connectors in a Quick Sight account. You can filter the results by connector type. Quick Sight paginates the results. To retrieve additional results, use the `NextToken` parameter.
- HTTP: `GET /accounts/{AwsAccountId}/inbound-connectors` (success 200)
- CLI: `aws quicksight list-inbound-connectors`
- boto3: `list_inbound_connectors` (client `quicksight`)
- IAM actions: `quicksight:ListInboundConnectors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InboundConnectorSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListInboundConnectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight account. |
| `MaxResults` | integer | query `max-results` | no | range 1..100; model default `100` | The maximum number of results to return. The default is 100. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `Type` | list<[InboundConnectorType](shapes-4.md#inboundconnectortype)> | query `type` | no | length 1..1 | The inbound connector type to filter by. |

Response (`ListInboundConnectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `InboundConnectorSummaries` | list<[InboundConnectorSummary](shapes-4.md#inboundconnectorsummary)> | body |  | A list of inbound connector summaries. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListIngestions`

- Lists the history of SPICE ingestions for a dataset. Limited to 5 TPS per user and 25 TPS per account.
- HTTP: `GET /accounts/{AwsAccountId}/data-sets/{DataSetId}/ingestions` (success 200)
- CLI: `aws quicksight list-ingestions`
- boto3: `list_ingestions` (client `quicksight`)
- IAM actions: `quicksight:ListIngestions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Ingestions`, pageSize `MaxResults`

Request (`ListIngestionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSetId` | string | uri | yes |  | The ID of the dataset used in the ingestion. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListIngestionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Ingestions` | list<[Ingestion](shapes-6.md#ingestion)> | body |  | A list of the ingestions. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListKnowledgeBaseRefreshSchedules`

- Lists the refresh schedules for an Amazon Quick Sight knowledge base. Currently, a knowledge base can have only one refresh schedule, so the list contains at most one schedule. Results are paginated. To retrieve the next page of results, use the `NextToken` value from the previous response.
- HTTP: `GET /v1/accounts/{AwsAccountId}/knowledge-bases/{KnowledgeBaseId}/kb-refresh-schedules` (success 200)
- CLI: `aws quicksight list-knowledge-base-refresh-schedules`
- boto3: `list_knowledge_base_refresh_schedules` (client `quicksight`)
- IAM actions: `quicksight:ListKnowledgeBaseRefreshSchedules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ScheduleSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListKnowledgeBaseRefreshSchedulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]*$` | The ID of the Amazon Web Services account that contains the knowledge base. |
| `KnowledgeBaseId` | string | uri | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |
| `NextToken` | string | query `next-token` | no | length 1..800 | The token for the next set of results. If you don't specify a value, the request returns the first page of results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return in a single page. Valid values are 1 through 100. If you don't specify a value, the default is 25. |

Response (`ListKnowledgeBaseRefreshSchedulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ScheduleSummaries` | list<[KnowledgeBaseRefreshScheduleSummary](shapes-7.md#knowledgebaserefreshschedulesummary)> | body |  | A list of refresh schedules for the knowledge base. |
| `KnowledgeBaseArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the knowledge base that the schedules apply to. |
| `NextToken` | string | body | length 1..800 | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code |  | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListKnowledgeBases`

- Lists all knowledge bases in an Amazon QuickSight account.
- HTTP: `GET /v1/accounts/{AwsAccountId}/knowledge-bases` (success 200)
- CLI: `aws quicksight list-knowledge-bases`
- boto3: `list_knowledge_bases` (client `quicksight`)
- IAM actions: `quicksight:ListKnowledgeBases`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `KnowledgeBaseSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListKnowledgeBasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]*$` | The ID of the Amazon Web Services account that contains the knowledge base. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return. |
| `NextToken` | string | query `next-token` | no | length 1..800 | The token for the next set of results, or null if there are no more results. |

Response (`ListKnowledgeBasesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KnowledgeBaseSummaries` | list<[KnowledgeBaseSummary](shapes-5.md#knowledgebasesummary)> | body |  | A list of knowledge base summaries. |
| `NextToken` | string | body | length 1..800 | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code |  | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListLimitsProfiles`

- Lists all limits profiles in an Amazon Quick Sight account. Results are paginated. Use the `maxResults` parameter to limit the number of results returned in a single call, and use the `nextToken` parameter to retrieve the next page of results.
- HTTP: `GET /governance/limits/accounts/{accountId}/profiles` (success 200)
- CLI: `aws quicksight list-limits-profiles`
- boto3: `list_limits_profiles` (client `quicksight`)
- IAM actions: `quicksight:ListLimitsProfiles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `profiles`, pageSize `maxResults`
- Read-only

Request (`ListLimitsProfilesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the limits profiles. |
| `resourceType` | [ResourceType](shapes-6.md#resourcetype) | query `resourceType` | no |  | An optional filter that limits the results to profiles that contain the specified resource type. If you don't specify a value, the operation returns all profiles. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. If you don't specify a value, the service uses the default maximum. |
| `nextToken` | string | query `nextToken` | no |  | The token for the next set of results, or null if there are no more results. |

Response (`ListLimitsProfilesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profiles` | list<[LimitsProfile](shapes-6.md#limitsprofile)> | body |  | A list of limits profiles. |
| `nextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListNamespaces`

- Lists the namespaces for the specified Amazon Web Services account. This operation doesn't list deleted namespaces.
- HTTP: `GET /accounts/{AwsAccountId}/namespaces` (success 200)
- CLI: `aws quicksight list-namespaces`
- boto3: `list_namespaces` (client `quicksight`)
- IAM actions: `quicksight:ListNamespaces`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Namespaces`, pageSize `MaxResults`

Request (`ListNamespacesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the Quick Sight namespaces that you want to list. |
| `NextToken` | string | query `next-token` | no |  | A unique pagination token that can be used in a subsequent request. You will receive a pagination token in the response body of a previous `ListNameSpaces` API call if there is more data that can be returned. To receive the data, make another `ListNamespaces` API call with the returned token to retrieve the next page of data. Each token is valid for 24 hours. If you try to make a `ListNamespaces` API call with an expired token, you will receive a `HTTP 400 InvalidNextTokenException` error. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return. |

Response (`ListNamespacesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Namespaces` | list<[NamespaceInfoV2](shapes-5.md#namespaceinfov2)> | body |  | The information about the namespaces in this Amazon Web Services account. The response includes the namespace ARN, name, Amazon Web Services Region, notification email address, creation status, and identity store. |
| `NextToken` | string | body |  | A unique pagination token that can be used in a subsequent request. Receiving `NextToken` in your response inticates that there is more data that can be returned. To receive the data, make another `ListNamespaces` API call with the returned token to retrieve the next page of data. Each token is valid for 24 hours. If you try to make a `ListNamespaces` API call with an expired token, you will receive a `HTTP 400 InvalidNextTokenException` error. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_quicksight.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/quicksight/2018-04-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/quicksight/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
