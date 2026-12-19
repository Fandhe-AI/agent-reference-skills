---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight operations (quicksight) (part 5/7)

## Signature / Usage

Operations of `quicksight` (sdkId `QuickSight`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListOAuthClientApplications`, built from the `smithy.api#http` trait; no values or body.

```http
GET /accounts/{AwsAccountId}/oauth-client-applications HTTP/1.1
```

## Options / Props

### `ListOAuthClientApplications`

- Lists all OAuthClientApplications in the current Amazon Web Services Region that belong to this Amazon Web Services account.
- HTTP: `GET /accounts/{AwsAccountId}/oauth-client-applications` (success 200)
- CLI: `aws quicksight list-o-auth-client-applications`
- boto3: `list_o_auth_client_applications` (client `quicksight`)
- IAM actions: `quicksight:ListOAuthClientApplications`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `OAuthClientApplications`, pageSize `MaxResults`

Request (`ListOAuthClientApplicationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `NextToken` | string | query `next-token` | no |  | A pagination token that can be used in a subsequent request. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return. |

Response (`ListOAuthClientApplicationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OAuthClientApplications` | list<[OAuthClientApplicationSummary](shapes-12.md#oauthclientapplicationsummary)> | body |  | A list of OAuthClientApplication summaries. |
| `NextToken` | string | body |  | A pagination token that can be used in a subsequent request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListPrincipalsForPolicy`

- Lists the Amazon Quick Sight principals that have a governance policy. This operation returns paginated results. A page can contain fewer results than `MaxResults`, or none, and still include a `NextToken`. Continue to call the operation until the response doesn't include a `NextToken`. We recommend that you use pagination to make sure that the operation returns quickly and successfully.<br>Results are eventually consistent and might not reflect recent changes. If the policy has no assignments, the response contains an empty `Principals` list. If the policy doesn't exist, the request fails with a `ResourceNotFoundException`.
- HTTP: `GET /governance-policy-mgmt/accounts/{AccountId}/policy-assignments/by-policy` (success 200)
- CLI: `aws quicksight list-principals-for-policy`
- boto3: `list_principals_for_policy` (client `quicksight`)
- IAM actions: `quicksight:ListPrincipalsForPolicy`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Principals`, pageSize `MaxResults`
- Read-only

Request (`ListPrincipalsForPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the policy. |
| `PolicyArn` | string | query `PolicyArn` | yes | length 1..2048; pattern `^arn:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]*:[0-9]{12}:[\x21-\x7e]+$` | The ARN of the policy. |
| `PrincipalType` | [PrincipalType](shapes-6.md#principaltype) | query `PrincipalType` | no |  | An optional filter that limits the results to principals of the specified type. If you don't specify a value, the operation returns principals of all types. You can specify one of the following values:<br>- `USER` – An Amazon Quick Sight user.<br>- `GROUP` – An Amazon Quick Sight group.<br>- `ACCOUNT` – The Amazon Quick Sight account. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range is 1–100. If you don't specify a value, the operation returns up to 100 results. |
| `NextToken` | string | query `NextToken` | no | length 1..2048 | The token returned by a previous call. Use it to get the next page of results. |

Response (`ListPrincipalsForPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Principals` | list<[PolicyPrincipal](shapes-6.md#policyprincipal)> | body |  | A list of principals that the policy is assigned to. |
| `NextToken` | string | body | length 1..2048 | The token for the next page of results. This value is absent if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-10.md#validationexception)

### `ListRefreshSchedules`

- Lists the refresh schedules of a dataset. Each dataset can have up to 5 schedules.
- HTTP: `GET /accounts/{AwsAccountId}/data-sets/{DataSetId}/refresh-schedules` (success 200)
- CLI: `aws quicksight list-refresh-schedules`
- boto3: `list_refresh_schedules` (client `quicksight`)
- IAM actions: `quicksight:ListRefreshSchedules`

Request (`ListRefreshSchedulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSetId` | string | uri | yes |  | The ID of the dataset. |

Response (`ListRefreshSchedulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RefreshSchedules` | list<[RefreshSchedule](shapes-7.md#refreshschedule)> | body |  | The list of refresh schedules for the dataset. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListRoleMemberships`

- Lists all groups that are associated with a role.
- HTTP: `GET /accounts/{AwsAccountId}/namespaces/{Namespace}/roles/{Role}/members` (success 200)
- CLI: `aws quicksight list-role-memberships`
- boto3: `list_role_memberships` (client `quicksight`)
- IAM actions: `quicksight:GetGroupMapping`, `quicksight:ListRoleMemberships`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MembersList`, pageSize `MaxResults`

Request (`ListRoleMembershipsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Role` | [Role](shapes-6.md#role) | uri | yes |  | The name of the role. |
| `NextToken` | string | query `next-token` | no |  | A pagination token that can be used in a subsequent request. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that you want to create a group in. The Amazon Web Services account ID that you provide must be the same Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that includes the role. |

Response (`ListRoleMembershipsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MembersList` | list<string> | body |  | The list of groups associated with a role |
| `NextToken` | string | body |  | A pagination token that can be used in a subsequent request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListSelfUpgrades`

- Lists all self-upgrade requests for a Quick account.
- HTTP: `GET /accounts/{AwsAccountId}/namespaces/{Namespace}/self-upgrade-requests` (success 200)
- CLI: `aws quicksight list-self-upgrades`
- boto3: `list_self_upgrades` (client `quicksight`)
- IAM actions: `quicksight:ListSelfUpgrades`

Request (`ListSelfUpgradesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the self-upgrade requests. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The Quick namespace for the self-upgrade requests. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return. |

Response (`ListSelfUpgradesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SelfUpgradeRequestDetails` | list<[SelfUpgradeRequestDetail](shapes-10.md#selfupgraderequestdetail)> | body |  | A list of self-upgrade request details. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListSpaceResources`

- Lists the resources in an Amazon QuickSight space.
- HTTP: `GET /v1/accounts/{AwsAccountId}/spaces/{SpaceId}/resources` (success 200)
- CLI: `aws quicksight list-space-resources`
- boto3: `list_space_resources` (client `quicksight`)
- IAM actions: `quicksight:ListSpaceResources`
- Read-only

Request (`ListSpaceResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the space. |
| `SpaceId` | string | uri | yes | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space that you want to list resources for. |

Response (`ListSpaceResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space. |
| `spaceArn` | string | body | length 0..512; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the space. |
| `SpaceResources` | list<[SpaceResourceSummary](shapes-8.md#spaceresourcesummary)> | body |  | A list of resource summaries in the space. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListSpaces`

- Lists all Amazon QuickSight spaces in an Amazon Web Services account.
- HTTP: `GET /v1/accounts/{AwsAccountId}/spaces` (success 200)
- CLI: `aws quicksight list-spaces`
- boto3: `list_spaces` (client `quicksight`)
- IAM actions: `quicksight:ListSpaces`
- Read-only

Request (`ListSpacesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the spaces. |
| `NextToken` | string | query `next-token` | no | length 1..800 | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..500 | The maximum number of results to return. |

Response (`ListSpacesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space. |
| `spaceArn` | string | body | length 0..512; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the space. |
| `SpaceSummaries` | list<[SpaceSummary](shapes-8.md#spacesummary)> | body |  | A list of space summaries. |
| `NextToken` | string | body | length 1..800 | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListTagsForResource`

- Lists the tags assigned to a resource.
- HTTP: `GET /resources/{ResourceArn}/tags` (success 200)
- CLI: `aws quicksight list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `quicksight`)
- IAM actions: `quicksight:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource that you want a list of tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | length 1..200 | Contains a map of the key-value pairs for the resource tag or tags assigned to the resource. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListTemplateAliases`

- Lists all the aliases of a template.
- HTTP: `GET /accounts/{AwsAccountId}/templates/{TemplateId}/aliases` (success 200)
- CLI: `aws quicksight list-template-aliases`
- boto3: `list_template_aliases` (client `quicksight`)
- IAM actions: `quicksight:ListTemplateAliases`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TemplateAliasList`, pageSize `MaxResults`

Request (`ListTemplateAliasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the template aliases that you're listing. |
| `TemplateId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the template. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-result` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListTemplateAliasesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateAliasList` | list<[TemplateAlias](shapes-8.md#templatealias)> | body | length 0..100 | A structure containing the list of the template's aliases. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |

Errors: [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListTemplateVersions`

- Lists all the versions of the templates in the current Amazon Quick Sight account.
- HTTP: `GET /accounts/{AwsAccountId}/templates/{TemplateId}/versions` (success 200)
- CLI: `aws quicksight list-template-versions`
- boto3: `list_template_versions` (client `quicksight`)
- IAM actions: `quicksight:ListTemplateVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TemplateVersionSummaryList`, pageSize `MaxResults`

Request (`ListTemplateVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the templates that you're listing. |
| `TemplateId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the template. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListTemplateVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateVersionSummaryList` | list<[TemplateVersionSummary](shapes-8.md#templateversionsummary)> | body | length 0..100 | A structure containing a list of all the versions of the specified template. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListTemplates`

- Lists all the templates in the current Amazon Quick Sight account.
- HTTP: `GET /accounts/{AwsAccountId}/templates` (success 200)
- CLI: `aws quicksight list-templates`
- boto3: `list_templates` (client `quicksight`)
- IAM actions: `quicksight:ListTemplates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TemplateSummaryList`, pageSize `MaxResults`

Request (`ListTemplatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the templates that you're listing. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-result` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListTemplatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateSummaryList` | list<[TemplateSummary](shapes-8.md#templatesummary)> | body | length 0..100 | A structure containing information about the templates in the list. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListThemeAliases`

- Lists all the aliases of a theme.
- HTTP: `GET /accounts/{AwsAccountId}/themes/{ThemeId}/aliases` (success 200)
- CLI: `aws quicksight list-theme-aliases`
- boto3: `list_theme_aliases` (client `quicksight`)
- IAM actions: `quicksight:ListThemeAliases`

Request (`ListThemeAliasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the theme aliases that you're listing. |
| `ThemeId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the theme. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-result` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListThemeAliasesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ThemeAliasList` | list<[ThemeAlias](shapes-8.md#themealias)> | body | length 0..100 | A structure containing the list of the theme's aliases. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListThemeVersions`

- Lists all the versions of the themes in the current Amazon Web Services account.
- HTTP: `GET /accounts/{AwsAccountId}/themes/{ThemeId}/versions` (success 200)
- CLI: `aws quicksight list-theme-versions`
- boto3: `list_theme_versions` (client `quicksight`)
- IAM actions: `quicksight:ListThemeVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ThemeVersionSummaryList`, pageSize `MaxResults`

Request (`ListThemeVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the themes that you're listing. |
| `ThemeId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the theme. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListThemeVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ThemeVersionSummaryList` | list<[ThemeVersionSummary](shapes-8.md#themeversionsummary)> | body | length 0..100 | A structure containing a list of all the versions of the specified theme. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListThemes`

- Lists all the themes in the current Amazon Web Services account.
- HTTP: `GET /accounts/{AwsAccountId}/themes` (success 200)
- CLI: `aws quicksight list-themes`
- boto3: `list_themes` (client `quicksight`)
- IAM actions: `quicksight:ListThemes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ThemeSummaryList`, pageSize `MaxResults`

Request (`ListThemesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the themes that you're listing. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |
| `Type` | [ThemeType](shapes-8.md#themetype) | query `type` | no |  | The type of themes that you want to list. Valid options include the following:<br>- `ALL (default)`- Display all existing themes.<br>- `CUSTOM` - Display only the themes created by people using Amazon Quick Sight.<br>- `QUICKSIGHT` - Display only the starting themes defined by Quick Sight. |

Response (`ListThemesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ThemeSummaryList` | list<[ThemeSummary](shapes-8.md#themesummary)> | body | length 0..100 | Information about the themes in the list. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `ListTopicRefreshSchedules`

- Lists all of the refresh schedules for a topic.
- HTTP: `GET /accounts/{AwsAccountId}/topics/{TopicId}/schedules` (success 200)
- CLI: `aws quicksight list-topic-refresh-schedules`
- boto3: `list_topic_refresh_schedules` (client `quicksight`)
- IAM actions: `quicksight:ListTopicRefreshSchedules`

Request (`ListTopicRefreshSchedulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topic whose refresh schedule you want described. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID for the topic that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |

Response (`ListTopicRefreshSchedulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID for the topic that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `RefreshSchedules` | list<[TopicRefreshScheduleSummary](shapes-9.md#topicrefreshschedulesummary)> | body |  | The list of topic refresh schedules. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListTopicReviewedAnswers`

- Lists all reviewed answers for a Q Topic.
- HTTP: `GET /accounts/{AwsAccountId}/topics/{TopicId}/reviewed-answers` (success 200)
- CLI: `aws quicksight list-topic-reviewed-answers`
- boto3: `list_topic_reviewed_answers` (client `quicksight`)
- IAM actions: `quicksight:ListTopicReviewedAnswers`

Request (`ListTopicReviewedAnswersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that containd the reviewed answers that you want listed. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID for the topic that contains the reviewed answer that you want to list. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |

Response (`ListTopicReviewedAnswersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID for the topic that contains the reviewed answer that you want to list. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `Answers` | list<[TopicReviewedAnswer](shapes-12.md#topicreviewedanswer)> | body |  | The definition of all Answers in the topic. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListTopics`

- Lists all of the topics within an account.
- HTTP: `GET /accounts/{AwsAccountId}/topics` (success 200)
- CLI: `aws quicksight list-topics`
- boto3: `list_topics` (client `quicksight`)
- IAM actions: `quicksight:ListTopics`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTopicsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topics that you want to list. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListTopicsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicsSummaries` | list<[TopicSummary](shapes-9.md#topicsummary)> | body |  | A list of topic summaries. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListTopicsV2`

- Lists all of the Q topics in the specified Amazon Web Services account in an Amazon Web Services Region.
- HTTP: `GET /accounts/{AwsAccountId}/topicsV2` (success 200)
- CLI: `aws quicksight list-topics-v2`
- boto3: `list_topics_v2` (client `quicksight`)
- IAM actions: `quicksight:ListTopics`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TopicSummaryList`, pageSize `MaxResults`

Request (`ListTopicsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topics that you want to list. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListTopicsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicSummaryList` | list<[TopicV2Summary](shapes-9.md#topicv2summary)> | body |  | A list of topic summaries. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListUserGroups`

- Lists the Amazon Quick Sight groups that an Amazon Quick Sight user is a member of.
- HTTP: `GET /accounts/{AwsAccountId}/namespaces/{Namespace}/users/{UserName}/groups` (success 200)
- CLI: `aws quicksight list-user-groups`
- boto3: `list_user_groups` (client `quicksight`)
- IAM actions: `quicksight:ListUserGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `GroupList`, pageSize `MaxResults`

Request (`ListUserGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `UserName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The Amazon Quick Sight user name that you want to list group memberships for. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID that the user is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace. Currently, you should set this to `default`. |
| `NextToken` | string | query `next-token` | no |  | A pagination token that can be used in a subsequent request. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return from this request. |

Response (`ListUserGroupsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupList` | list<[Group](shapes-4.md#group)> | body |  | The list of groups the user is a member of. |
| `NextToken` | string | body |  | A pagination token that can be used in a subsequent request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListUsers`

- Returns a list of all of the Amazon Quick Sight users belonging to this account.
- HTTP: `GET /accounts/{AwsAccountId}/namespaces/{Namespace}/users` (success 200)
- CLI: `aws quicksight list-users`
- boto3: `list_users` (client `quicksight`)
- IAM actions: `quicksight:ListUsers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `UserList`, pageSize `MaxResults`

Request (`ListUsersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the user is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `NextToken` | string | query `next-token` | no |  | A pagination token that can be used in a subsequent request. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return from this request. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace. Currently, you should set this to `default`. |

Response (`ListUsersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UserList` | list<[User](shapes-10.md#user)> | body |  | The list of users. |
| `NextToken` | string | body |  | A pagination token that can be used in a subsequent request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListUsersIndexCapacity`

- Lists per-user index capacity consumption for an account.
- HTTP: `POST /accounts/{awsAccountId}/quick-index/user-capacity` (success 200)
- CLI: `aws quicksight list-users-index-capacity`
- boto3: `list_users_index_capacity` (client `quicksight`)
- IAM actions: `quicksight:ListUsersIndexCapacity`

Request (`ListUsersIndexCapacityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `awsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the index capacity data. |
| `namespace` | string | body | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace to scope the user search to. Required when the userNameOrEmail filter is present. |
| `filters` | list<[UserIndexCapacityFilter](shapes-9.md#userindexcapacityfilter)> | body | no |  | Filters to apply. Only one filter is supported per request. The userNameOrEmail and totalCapacityBytes filters are mutually exclusive. |
| `sortBy` | [UserIndexCapacitySortBy](shapes-9.md#userindexcapacitysortby) | body | no |  | The field to sort results by. |
| `sortOrder` | [UserIndexCapacitySortOrder](shapes-9.md#userindexcapacitysortorder) | body | no |  | The sort order for results. Defaults to DESC if not specified. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of results to return per page. |
| `nextToken` | string | body | no |  | The token for the next set of results, received from a previous call. |

Response (`ListUsersIndexCapacityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `users` | list<[UserIndexCapacity](shapes-9.md#userindexcapacity)> | body |  | The list of users with their index capacity metrics. |
| `nextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `requestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `ListVPCConnections`

- Lists all of the VPC connections in the current set Amazon Web Services Region of an Amazon Web Services account.
- HTTP: `GET /accounts/{AwsAccountId}/vpc-connections` (success 200)
- CLI: `aws quicksight list-vpc-connections`
- boto3: `list_vpc_connections` (client `quicksight`)
- IAM actions: `quicksight:ListVPCConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListVPCConnectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID of the account that contains the VPC connections that you want to list. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`ListVPCConnectionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VPCConnectionSummaries` | list<[VPCConnectionSummary](shapes-10.md#vpcconnectionsummary)> | body |  | A `VPCConnectionSummaries` object that returns a summary of VPC connection objects. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `PredictQAResults`

- Predicts existing visuals or generates new visuals to answer a given query.<br>This API uses [trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation.html) to ensure that an end user is authenticated and receives the embed URL that is specific to that user. The IAM Identity Center application that the user has logged into needs to have [trusted Identity Propagation enabled for Quick](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-using-customermanagedapps-specify-trusted-apps.html) with the scope value set to `quicksight:read`. Before you use this action, make sure that you have configured the relevant Quick resource and permissions.<br>We recommend enabling the `QSearchStatus` API to unlock the full potential of `PredictQnA`. When `QSearchStatus` is enabled, it first checks the specified dashboard for any existing visuals that match the question. If no matching visuals are found, `PredictQnA` uses generative Q&A to provide an answer. To update the `QSearchStatus`, see [UpdateQuickSightQSearchConfiguration](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_UpdateQuickSightQSearchConfiguration.html).
- HTTP: `POST /accounts/{AwsAccountId}/qa/predict` (success 200)
- CLI: `aws quicksight predict-qa-results`
- boto3: `predict_qa_results` (client `quicksight`)
- IAM actions: `quicksight:PredictQAResults`

Request (`PredictQAResultsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that the user wants to execute Predict QA results in. |
| `QueryText` | string | body | yes | length 1..1024; sensitive | The query text to be used to predict QA results. |
| `IncludeQuickSightQIndex` | [IncludeQuickSightQIndex](shapes-4.md#includequicksightqindex) | body | no |  | Indicates whether Q indicies are included or excluded. |
| `IncludeGeneratedAnswer` | [IncludeGeneratedAnswer](shapes-4.md#includegeneratedanswer) | body | no |  | Indicates whether generated answers are included or excluded. |
| `MaxTopicsToConsider` | integer | body | no | range 1..4 | The number of maximum topics to be considered to predict QA results. |

Response (`PredictQAResultsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PrimaryResult` | [QAResult](shapes-6.md#qaresult) | body |  | The primary visual response. |
| `AdditionalResults` | list<[QAResult](shapes-6.md#qaresult)> | body |  | Additional visual responses. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `PutDataSetRefreshProperties`

- Creates or updates the dataset refresh properties for the dataset.
- HTTP: `PUT /accounts/{AwsAccountId}/data-sets/{DataSetId}/refresh-properties` (success 200)
- CLI: `aws quicksight put-data-set-refresh-properties`
- boto3: `put_data_set_refresh_properties` (client `quicksight`)
- IAM actions: `quicksight:PutDataSetRefreshProperties`

Request (`PutDataSetRefreshPropertiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSetId` | string | uri | yes |  | The ID of the dataset. |
| `DataSetRefreshProperties` | [DataSetRefreshProperties](shapes-6.md#datasetrefreshproperties) | body | yes |  | The dataset refresh properties. |

Response (`PutDataSetRefreshPropertiesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `PutPolicyAssignment`

- Assigns a governance policy to an Amazon Quick Sight principal. A principal can have one policy of each policy type. If the principal already has a policy of the same type, this operation replaces it.<br>To make the change conditional, specify `ExistingPolicyArn`, `Revision`, or both. If the current assignment doesn't match, the request fails with a `ConflictException` and makes no change. If the principal already has the specified policy, the request succeeds and makes no change.
- HTTP: `PUT /governance-policy-mgmt/accounts/{AccountId}/policy-assignments` (success 200)
- CLI: `aws quicksight put-policy-assignment`
- boto3: `put_policy_assignment` (client `quicksight`)
- IAM actions: `quicksight:PutPolicyAssignment`
- Idempotent

Request (`PutPolicyAssignmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the policy and the principal. |
| `PolicyArn` | string | body | yes | length 1..2048; pattern `^arn:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]*:[0-9]{12}:[\x21-\x7e]+$` | The Amazon Resource Name (ARN) of the policy to assign. |
| `PrincipalArn` | string | body | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the user, group, or account to assign the policy to. |
| `ExistingPolicyArn` | string | body | no | length 1..2048; pattern `^arn:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]*:[0-9]{12}:[\x21-\x7e]+$` | The ARN of the policy that you expect the principal to have before this request. If the principal has a different policy of the same type, or no policy of that type, the request fails with a `ConflictException` and makes no change. If you don't specify a value, the operation doesn't check the existing assignment. |
| `Revision` | long | body | no | range 1.. | The revision of the assignment from your most recent read. If the assignment has changed since that revision, the request fails with a `ConflictException`. If you don't specify a value, the operation doesn't check the revision. |

Response (`PutPolicyAssignmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | body | length 1..2048; pattern `^arn:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]*:[0-9]{12}:[\x21-\x7e]+$` | The ARN of the policy that is now assigned to the principal. |
| `ReplacedPolicyArn` | string | body | length 1..2048; pattern `^arn:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]*:[0-9]{12}:[\x21-\x7e]+$` | The ARN of the policy that this request replaced. This value is absent if the principal had no policy of this type before the request. |
| `Revision` | long | body | range 1.. | The revision of the assignment after this request. Use this value in later requests to detect concurrent changes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-10.md#validationexception)

### `RegisterUser`

- Creates an Amazon Quick Sight user whose identity is associated with the Identity and Access Management (IAM) identity or role specified in the request. When you register a new user from the Quick Sight API, Quick Sight generates a registration URL. The user accesses this registration URL to create their account. Quick Sight doesn't send a registration email to users who are registered from the Quick Sight API. If you want new users to receive a registration email, then add those users in the Quick Sight console. For more information on registering a new user in the Quick Sight console, see [Inviting users to access Quick Sight](https://docs.aws.amazon.com/quicksight/latest/user/managing-users.html#inviting-users).
- HTTP: `POST /accounts/{AwsAccountId}/namespaces/{Namespace}/users` (success 200)
- CLI: `aws quicksight register-user`
- boto3: `register_user` (client `quicksight`)
- IAM actions: `quicksight:RegisterUser`, `quicksight:TagResource`

Request (`RegisterUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityType` | [IdentityType](shapes-4.md#identitytype) | body | yes |  | The identity type that your Quick Sight account uses to manage the identity of users. |
| `Email` | string | body | yes |  | The email address of the user that you want to register. |
| `UserRole` | [UserRole](shapes-9.md#userrole) | body | yes |  | The Amazon Quick Sight role for the user. The user role can be one of the following:<br>- `READER`: A user who has read-only access to dashboards.<br>- `AUTHOR`: A user who can create data sources, datasets, analyses, and dashboards.<br>- `ADMIN`: A user who is an author, who can also manage Amazon Quick Sight settings.<br>- `READER_PRO`: Reader Pro adds Generative BI capabilities to the Reader role. Reader Pros have access to Amazon Q in Quick Sight, can build stories with Amazon Q, and can generate executive summaries from dashboards.<br>- `AUTHOR_PRO`: Author Pro adds Generative BI capabilities to the Author role. Author Pros can author dashboards with natural language with Amazon Q, build stories with Amazon Q, create Topics for Q&A, and generate executive summaries from dashboards.<br>- `ADMIN_PRO`: Admin Pros are Author Pros who can also manage Amazon Quick Sight administrative settings. Admin Pro users are billed at Author Pro pricing.<br>- `RESTRICTED_READER`: This role isn't currently available for use.<br>- `RESTRICTED_AUTHOR`: This role isn't currently available for use. |
| `IamArn` | string | body | no |  | The ARN of the IAM user or role that you are registering with Amazon Quick Sight. |
| `SessionName` | string | body | no | length 2..64; pattern `^[\w+=.@-]*$` | You need to use this parameter only when you register one or more users using an assumed IAM role. You don't need to provide the session name for other scenarios, for example when you are registering an IAM user or an Amazon Quick Sight user. You can register multiple users using the same IAM role if each user has a different session name. For more information on assuming IAM roles, see [`assume-role`](https://docs.aws.amazon.com/cli/latest/reference/sts/assume-role.html) in the CLI Reference. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the user is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace. Currently, you should set this to `default`. |
| `UserName` | string | body | no | length 1..; pattern `^[\u0020-\u00FF]+$` | The Amazon Quick Sight user name that you want to create for the user you are registering. |
| `CustomPermissionsName` | string | body | no | length 1..64; pattern `^[a-zA-Z0-9+=,.@_-]+$` | (Enterprise edition only) The name of the custom permissions profile that you want to assign to this user. Customized permissions allows you to control a user's access by restricting access the following operations:<br>- Create and update data sources<br>- Create and update datasets<br>- Create and update email reports<br>- Subscribe to email reports<br>To add custom permissions to an existing user, use `[UpdateUser](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_UpdateUser.html)` instead.<br>A set of custom permissions includes any combination of these restrictions. Currently, you need to create the profile names for custom permission sets by using the Quick Sight console. Then, you use the `RegisterUser` API operation to assign the named set of permissions to a Quick Sight user.<br>Quick Sight custom permissions are applied through IAM policies. Therefore, they override the permissions typically granted by assigning Quick Sight users to one of the default security cohorts in Quick Sight (admin, author, reader, admin pro, author pro, reader pro).<br>This feature is available only to Quick Sight Enterprise edition subscriptions. |
| `ExternalLoginFederationProviderType` | string | body | no |  | The type of supported external login provider that provides identity to let a user federate into Amazon Quick Sight with an associated Identity and Access Management(IAM) role. The type of supported external login provider can be one of the following.<br>- `COGNITO`: Amazon Cognito. The provider URL is cognito-identity.amazonaws.com. When choosing the `COGNITO` provider type, don’t use the "CustomFederationProviderUrl" parameter which is only needed when the external provider is custom.<br>- `CUSTOM_OIDC`: Custom OpenID Connect (OIDC) provider. When choosing `CUSTOM_OIDC` type, use the `CustomFederationProviderUrl` parameter to provide the custom OIDC provider URL. |
| `CustomFederationProviderUrl` | string | body | no |  | The URL of the custom OpenID Connect (OIDC) provider that provides identity to let a user federate into Quick Sight with an associated Identity and Access Management(IAM) role. This parameter should only be used when `ExternalLoginFederationProviderType` parameter is set to `CUSTOM_OIDC`. |
| `ExternalLoginId` | string | body | no |  | The identity ID for a user in the external login provider. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | no | length 1..200 | The tags to associate with the user. |

Response (`RegisterUserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `User` | [User](shapes-10.md#user) | body |  | The user's user name. |
| `UserInvitationUrl` | string | body |  | The URL the user visits to complete registration and provide a password. This is returned only for users with an identity type of `QUICKSIGHT`. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `RestoreAnalysis`

- Restores an analysis.
- HTTP: `POST /accounts/{AwsAccountId}/restore/analyses/{AnalysisId}` (success 200)
- CLI: `aws quicksight restore-analysis`
- boto3: `restore_analysis` (client `quicksight`)
- IAM actions: `quicksight:CreateFolderMembership`, `quicksight:ListFoldersForResource`, `quicksight:RestoreAnalysis`

Request (`RestoreAnalysisRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the analysis. |
| `AnalysisId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the analysis that you're restoring. |
| `RestoreToFolders` | boolean | query `restore-to-folders` | no | model default `false` | A boolean value that determines if the analysis will be restored to folders that it previously resided in. A `True` value restores analysis back to all folders that it previously resided in. A `False` value restores the analysis but does not restore the analysis back to all previously resided folders. Restoring a restricted analysis requires this parameter to be set to `True`. |

Response (`RestoreAnalysisResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the analysis that you're restoring. |
| `AnalysisId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the analysis that you're restoring. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `RestorationFailedFolderArns` | list<string> | body | length 0..1 | A list of folder arns thatthe analysis failed to be restored to. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `SearchActionConnectors`

- Searches for action connectors in the specified Amazon Web Services account using filters. You can search by connector name, type, or user permissions.
- HTTP: `POST /accounts/{AwsAccountId}/search/action-connectors` (success 200)
- CLI: `aws quicksight search-action-connectors`
- boto3: `search_action_connectors` (client `quicksight`)
- IAM actions: `quicksight:SearchActionConnectors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ActionConnectorSummaries`, pageSize `MaxResults`
- Read-only

Request (`SearchActionConnectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID in which to search for action connectors. |
| `MaxResults` | integer | query `max-results` | no | range 0..100; model default `0` | The maximum number of action connectors to return in a single response. Valid range is 1 to 100. |
| `NextToken` | string | query `next-token` | no |  | A pagination token to retrieve the next set of results. Use the token returned from a previous call to continue searching. |
| `Filters` | list<[ActionConnectorSearchFilter](shapes-3.md#actionconnectorsearchfilter)> | body | yes | length 0..1 | The search filters to apply. You can filter by connector name, type, or user permissions. Maximum of one filter is supported. |

Response (`SearchActionConnectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | A pagination token to retrieve the next set of results. If null, there are no more results to retrieve. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status code of the request. |
| `ActionConnectorSummaries` | list<[ActionConnectorSummary](shapes-6.md#actionconnectorsummary)> | body |  | A list of action connector summaries that match the search criteria. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `SearchAgents`

- Searches for agents based on specified filters.
- HTTP: `POST /accounts/{AwsAccountId}/search/agents` (success 200)
- CLI: `aws quicksight search-agents`
- boto3: `search_agents` (client `quicksight`)
- IAM actions: `quicksight:SearchAgents`
- Read-only

Request (`SearchAgentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the agents. |
| `Filters` | list<[AgentSearchFilter](shapes-2.md#agentsearchfilter)> | body | yes | length 1..1 | The filters to apply when searching agents. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return. |
| `NextToken` | string | query `next-token` | no |  | The token for the next set of results, or null if there are no more results. |

Response (`SearchAgentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AgentSummaries` | list<[AgentSummary](shapes-1.md#agentsummary)> | body |  | A list of agent summaries. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `SearchAnalyses`

- Searches for analyses that belong to the user specified in the filter.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not reflect very recent updates and changes.
- HTTP: `POST /accounts/{AwsAccountId}/search/analyses` (success 200)
- CLI: `aws quicksight search-analyses`
- boto3: `search_analyses` (client `quicksight`)
- IAM actions: `quicksight:SearchAnalyses`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AnalysisSummaryList`, pageSize `MaxResults`

Request (`SearchAnalysesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the analyses that you're searching for. |
| `Filters` | list<[AnalysisSearchFilter](shapes-3.md#analysissearchfilter)> | body | yes | length 1..1 | The structure for the search filters that you want to apply to your search. |
| `NextToken` | string | body | no |  | A pagination token that can be used in a subsequent request. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return. |

Response (`SearchAnalysesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AnalysisSummaryList` | list<[AnalysisSummary](shapes-6.md#analysissummary)> | body | length 0..100 | Metadata describing the analyses that you searched for. |
| `NextToken` | string | body |  | A pagination token that can be used in a subsequent request. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `SearchApps`

- Searches for apps in an Amazon Web Services account using the specified filters. This operation is eventually consistent; the results might not reflect very recent updates. Results are paginated; use the `NextToken` parameter to retrieve additional results.
- HTTP: `POST /accounts/{AwsAccountId}/search/apps` (success 200)
- CLI: `aws quicksight search-apps`
- boto3: `search_apps` (client `quicksight`)
- IAM actions: `quicksight:SearchApps`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AppSummaryList`, pageSize `MaxResults`

Request (`SearchAppsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the apps to search. |
| `Filters` | list<[SearchAppsFilter](shapes-7.md#searchappsfilter)> | body | yes |  | The filters to apply to the search. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return in a single request. Valid range is 1 to 100. If you don't specify a value, the default is 20. |
| `NextToken` | string | body | no | length 1..800 | The token for the next set of results, or null if there are no more results. |

Response (`SearchAppsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppSummaryList` | list<[AppSummary](shapes-1.md#appsummary)> | body |  | A list of app summaries that match the search criteria. |
| `NextToken` | string | body | length 1..800 | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterException`](shapes-5.md#invalidparameterexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `SearchDashboards`

- Searches for dashboards that belong to a user.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not reflect very recent updates and changes.
- HTTP: `POST /accounts/{AwsAccountId}/search/dashboards` (success 200)
- CLI: `aws quicksight search-dashboards`
- boto3: `search_dashboards` (client `quicksight`)
- IAM actions: `quicksight:SearchDashboards`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DashboardSummaryList`, pageSize `MaxResults`

Request (`SearchDashboardsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the user whose dashboards you're searching for. |
| `Filters` | list<[DashboardSearchFilter](shapes-3.md#dashboardsearchfilter)> | body | yes | length 1..1 | The filters to apply to the search. Currently, you can search only by user name, for example, `"Filters": [ { "Name": "QUICKSIGHT_USER", "Operator": "StringEquals", "Value": "arn:aws:quicksight:us-east-1:1:user/default/UserName1" } ]` |
| `NextToken` | string | body | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`SearchDashboardsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DashboardSummaryList` | list<[DashboardSummary](shapes-3.md#dashboardsummary)> | body | length 0..100 | The list of dashboards owned by the user specified in `Filters` in your request. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `SearchDataSets`

- Use the `SearchDataSets` operation to search for datasets that belong to an account.
- HTTP: `POST /accounts/{AwsAccountId}/search/data-sets` (success 200)
- CLI: `aws quicksight search-data-sets`
- boto3: `search_data_sets` (client `quicksight`)
- IAM actions: `quicksight:SearchDataSets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DataSetSummaries`, pageSize `MaxResults`

Request (`SearchDataSetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `Filters` | list<[DataSetSearchFilter](shapes-3.md#datasetsearchfilter)> | body | yes | length 1..1 | The filters to apply to the search. |
| `NextToken` | string | body | no |  | A pagination token that can be used in a subsequent request. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`SearchDataSetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSetSummaries` | list<[DataSetSummary](shapes-8.md#datasetsummary)> | body |  | A `DataSetSummaries` object that returns a summary of a dataset. |
| `NextToken` | string | body |  | A pagination token that can be used in a subsequent request. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `SearchDataSources`

- Use the `SearchDataSources` operation to search for data sources that belong to an account.
- HTTP: `POST /accounts/{AwsAccountId}/search/data-sources` (success 200)
- CLI: `aws quicksight search-data-sources`
- boto3: `search_data_sources` (client `quicksight`)
- IAM actions: `quicksight:SearchDataSources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DataSourceSummaries`, pageSize `MaxResults`

Request (`SearchDataSourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `Filters` | list<[DataSourceSearchFilter](shapes-3.md#datasourcesearchfilter)> | body | yes | length 1..1 | The filters to apply to the search. |
| `NextToken` | string | body | no |  | A pagination token that can be used in a subsequent request. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`SearchDataSourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSourceSummaries` | list<[DataSourceSummary](shapes-3.md#datasourcesummary)> | body |  | A `DataSourceSummaries` object that returns a summary of a data source. |
| `NextToken` | string | body |  | A pagination token that can be used in a subsequent request. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `SearchFlows`

- Search for the flows in an Amazon Web Services account.
- HTTP: `POST /accounts/{AwsAccountId}/flows/searchFlows` (success 200)
- CLI: `aws quicksight search-flows`
- boto3: `search_flows` (client `quicksight`)
- IAM actions: `quicksight:SearchFlows`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FlowSummaryList`, pageSize `MaxResults`
- Read-only

Request (`SearchFlowsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account where you are searching for flows from. |
| `Filters` | list<[SearchFlowsFilter](shapes-7.md#searchflowsfilter)> | body | yes |  | The filters applied to the search when searching for flows in the Amazon Web Services account. |
| `NextToken` | string | body | no |  | The token to request the next set of results, or null if you want to retrieve the first set. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`SearchFlowsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FlowSummaryList` | list<[FlowSummary](shapes-4.md#flowsummary)> | body |  | The list of flows found against the search. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `SearchFolders`

- Searches the subfolders in a folder.
- HTTP: `POST /accounts/{AwsAccountId}/search/folders` (success 200)
- CLI: `aws quicksight search-folders`
- boto3: `search_folders` (client `quicksight`)
- IAM actions: `quicksight:SearchFolders`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FolderSummaryList`, pageSize `MaxResults`

Request (`SearchFoldersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the folder. |
| `Filters` | list<[FolderSearchFilter](shapes-4.md#foldersearchfilter)> | body | yes | length 0..100 | The filters to apply to the search. Currently, you can search only by the parent folder ARN. For example, `"Filters": [ { "Name": "PARENT_FOLDER_ARN", "Operator": "StringEquals", "Value": "arn:aws:quicksight:us-east-1:1:folder/folderId" } ]`. |
| `NextToken` | string | body | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`SearchFoldersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `FolderSummaryList` | list<[FolderSummary](shapes-7.md#foldersummary)> | body | length 0..100 | A structure that contains all of the folders in the Amazon Web Services account. This structure provides basic information about the folders. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `SearchGroups`

- Use the `SearchGroups` operation to search groups in a specified Quick Sight namespace using the supplied filters.
- HTTP: `POST /accounts/{AwsAccountId}/namespaces/{Namespace}/groups-search` (success 200)
- CLI: `aws quicksight search-groups`
- boto3: `search_groups` (client `quicksight`)
- IAM actions: `quicksight:SearchGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `GroupList`, pageSize `MaxResults`

Request (`SearchGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the group is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `NextToken` | string | query `next-token` | no |  | A pagination token that can be used in a subsequent request. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to return from this request. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that you want to search. |
| `Filters` | list<[GroupSearchFilter](shapes-4.md#groupsearchfilter)> | body | yes | length 1..1 | The structure for the search filters that you want to apply to your search. |

Response (`SearchGroupsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupList` | list<[Group](shapes-4.md#group)> | body |  | A list of groups in a specified namespace that match the filters you set in your `SearchGroups` request. |
| `NextToken` | string | body |  | A pagination token that can be used in a subsequent request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `SearchKnowledgeBases`

- Searches for a subset of knowledge bases based on specified filters.
- HTTP: `POST /v1/accounts/{AwsAccountId}/search/knowledge-bases` (success 200)
- CLI: `aws quicksight search-knowledge-bases`
- boto3: `search_knowledge_bases` (client `quicksight`)
- IAM actions: `quicksight:SearchKnowledgeBases`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `KnowledgeBaseSummaries`, pageSize `MaxResults`
- Read-only

Request (`SearchKnowledgeBasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]*$` | The ID of the Amazon Web Services account that contains the knowledge base. |
| `NextToken` | string | body | no | length 1..800 | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return. |
| `Filters` | list<[KnowledgeBaseSearchFilter](shapes-5.md#knowledgebasesearchfilter)> | body | no | length 1..6 | The filters to apply when searching knowledge bases. |
| `SortBy` | [KnowledgeBaseSortBy](shapes-7.md#knowledgebasesortby) | body | no |  | The sort configuration for the search results. |

Response (`SearchKnowledgeBasesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KnowledgeBaseSummaries` | list<[KnowledgeBaseSummary](shapes-5.md#knowledgebasesummary)> | body |  | A list of knowledge base summaries. |
| `NextToken` | string | body | length 1..800 | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code |  | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `SearchSpaces`

- Searches for Amazon QuickSight spaces that match the specified filters.
- HTTP: `POST /v1/accounts/{AwsAccountId}/search/spaces` (success 200)
- CLI: `aws quicksight search-spaces`
- boto3: `search_spaces` (client `quicksight`)
- IAM actions: `quicksight:SearchSpaces`
- Read-only

Request (`SearchSpacesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the spaces. |
| `NextToken` | string | body | no | length 1..800 | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | body | no | range 1..500; model default `100` | The maximum number of results to return. |
| `Filters` | list<[SpaceQuicksightSearchFilter](shapes-8.md#spacequicksightsearchfilter)> | body | yes | length 1..2 | The filters to apply to the search. |

Response (`SearchSpacesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space. |
| `spaceArn` | string | body | length 0..512; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the space. |
| `SpaceSummaries` | list<[SpaceSummary](shapes-8.md#spacesummary)> | body |  | A list of space summaries that match the search criteria. |
| `NextToken` | string | body | length 1..800 | The token for the next set of results, or null if there are no more results. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `SearchTopics`

- Searches for any Q topic that exists in an Quick account.
- HTTP: `POST /accounts/{AwsAccountId}/search/topics` (success 200)
- CLI: `aws quicksight search-topics`
- boto3: `search_topics` (client `quicksight`)
- IAM actions: `quicksight:SearchTopics`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TopicSummaryList`, pageSize `MaxResults`

Request (`SearchTopicsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topic that you want to find. |
| `Filters` | list<[TopicSearchFilter](shapes-9.md#topicsearchfilter)> | body | yes | length 1..1 | The filters that you want to use to search for the topic. |
| `NextToken` | string | body | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`SearchTopicsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicSummaryList` | list<[TopicSummary](shapes-9.md#topicsummary)> | body |  | A list of topic summaries that is returned by the search topic request. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `SearchTopicsV2`

- Searches for any Q topic that exists in an Amazon Web Services account.
- HTTP: `POST /accounts/{AwsAccountId}/search/topicsV2` (success 200)
- CLI: `aws quicksight search-topics-v2`
- boto3: `search_topics_v2` (client `quicksight`)
- IAM actions: `quicksight:SearchTopics`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TopicSummaryList`, pageSize `MaxResults`

Request (`SearchTopicsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topic that you want to search. |
| `Filters` | list<[TopicSearchFilter](shapes-9.md#topicsearchfilter)> | body | yes | length 1..1 | The filters that you want to use to search for the topic. |
| `NextToken` | string | body | no |  | The token for the next set of results, or null if there are no more results. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to be returned per request. |

Response (`SearchTopicsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicSummaryList` | list<[TopicV2Summary](shapes-9.md#topicv2summary)> | body |  | A list of topic summaries that is returned by the search topic request. |
| `NextToken` | string | body |  | The token for the next set of results, or null if there are no more results. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `StartAssetBundleExportJob`

- Starts an Asset Bundle export job.<br>An Asset Bundle export job exports specified Amazon Quick Sight assets. You can also choose to export any asset dependencies in the same job. Export jobs run asynchronously and can be polled with a `DescribeAssetBundleExportJob` API call. When a job is successfully completed, a download URL that contains the exported assets is returned. The URL is valid for 5 minutes and can be refreshed with a `DescribeAssetBundleExportJob` API call. Each Amazon Quick Sight account can run up to 5 export jobs concurrently.<br>The API caller must have the necessary permissions in their IAM role to access each resource before the resources can be exported.
- HTTP: `POST /accounts/{AwsAccountId}/asset-bundle-export-jobs/export` (success 200)
- CLI: `aws quicksight start-asset-bundle-export-job`
- boto3: `start_asset_bundle_export_job` (client `quicksight`)
- IAM actions: `quicksight:StartAssetBundleExportJob`

Request (`StartAssetBundleExportJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account to export assets from. |
| `AssetBundleExportJobId` | string | body | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the job. This ID is unique while the job is running. After the job is completed, you can reuse this ID for another job. |
| `ResourceArns` | list<string> | body | yes | length 1..100 | An array of resource ARNs to export. The following resources are supported.<br>- `Analysis`<br>- `Dashboard`<br>- `DataSet`<br>- `DataSource`<br>- `RefreshSchedule`<br>- `Theme`<br>- `VPCConnection`<br>The API caller must have the necessary permissions in their IAM role to access each resource before the resources can be exported. |
| `IncludeAllDependencies` | boolean | body | no | model default `false` | A Boolean that determines whether all dependencies of each resource ARN are recursively exported with the job. For example, say you provided a Dashboard ARN to the `ResourceArns` parameter. If you set `IncludeAllDependencies` to `TRUE`, any theme, dataset, and data source resource that is a dependency of the dashboard is also exported. |
| `ExportFormat` | [AssetBundleExportFormat](shapes-1.md#assetbundleexportformat) | body | yes |  | The export data format. |
| `CloudFormationOverridePropertyConfiguration` | [AssetBundleCloudFormationOverridePropertyConfiguration](shapes-1.md#assetbundlecloudformationoverridepropertyconfiguration) | body | no |  | An optional collection of structures that generate CloudFormation parameters to override the existing resource property values when the resource is exported to a new CloudFormation template.<br>Use this field if the `ExportFormat` field of a `StartAssetBundleExportJobRequest` API call is set to `CLOUDFORMATION_JSON`. |
| `IncludePermissions` | boolean | body | no | model default `false` | A Boolean that determines whether all permissions for each resource ARN are exported with the job. If you set `IncludePermissions` to `TRUE`, any permissions associated with each resource are exported. |
| `IncludeTags` | boolean | body | no | model default `false` | A Boolean that determines whether all tags for each resource ARN are exported with the job. If you set `IncludeTags` to `TRUE`, any tags associated with each resource are exported. |
| `ValidationStrategy` | [AssetBundleExportJobValidationStrategy](shapes-1.md#assetbundleexportjobvalidationstrategy) | body | no |  | An optional parameter that determines which validation strategy to use for the export job. If `StrictModeForAllResources` is set to `TRUE`, strict validation for every error is enforced. If it is set to `FALSE`, validation is skipped for specific UI errors that are shown as warnings. The default value for `StrictModeForAllResources` is `FALSE`. |
| `IncludeFolderMemberships` | boolean | body | no | model default `false` | A Boolean that determines if the exported asset carries over information about the folders that the asset is a member of. |
| `IncludeFolderMembers` | [IncludeFolderMembers](shapes-4.md#includefoldermembers) | body | no |  | A setting that indicates whether you want to include folder assets. You can also use this setting to recusrsively include all subfolders of an exported folder. |

Response (`StartAssetBundleExportJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the export job. |
| `AssetBundleExportJobId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the job. This ID is unique while the job is running. After the job is completed, you can reuse this ID for another job. |
| `RequestId` | string | body | pattern `\S` | The Amazon Web Services response ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `StartAssetBundleImportJob`

- Starts an Asset Bundle import job.<br>An Asset Bundle import job imports specified Amazon Quick Sight assets into an Amazon Quick Sight account. You can also choose to import a naming prefix and specified configuration overrides. The assets that are contained in the bundle file that you provide are used to create or update a new or existing asset in your Amazon Quick Sight account. Each Amazon Quick Sight account can run up to 5 import jobs concurrently.<br>The API caller must have the necessary `"create"`, `"describe"`, and `"update"` permissions in their IAM role to access each resource type that is contained in the bundle file before the resources can be imported.
- HTTP: `POST /accounts/{AwsAccountId}/asset-bundle-import-jobs/import` (success 200)
- CLI: `aws quicksight start-asset-bundle-import-job`
- boto3: `start_asset_bundle_import_job` (client `quicksight`)
- IAM actions: `quicksight:StartAssetBundleImportJob`

Request (`StartAssetBundleImportJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account to import assets into. |
| `AssetBundleImportJobId` | string | body | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the job. This ID is unique while the job is running. After the job is completed, you can reuse this ID for another job. |
| `AssetBundleImportSource` | [AssetBundleImportSource](shapes-1.md#assetbundleimportsource) | body | yes |  | The source of the asset bundle zip file that contains the data that you want to import. The file must be in `QUICKSIGHT_JSON` format. |
| `OverrideParameters` | [AssetBundleImportJobOverrideParameters](shapes-12.md#assetbundleimportjoboverrideparameters) | body | no |  | Optional overrides that are applied to the resource configuration before import. |
| `FailureAction` | [AssetBundleImportFailureAction](shapes-1.md#assetbundleimportfailureaction) | body | no |  | The failure action for the import job.<br>If you choose `ROLLBACK`, failed import jobs will attempt to undo any asset changes caused by the failed job.<br>If you choose `DO_NOTHING`, failed import jobs will not attempt to roll back any asset changes caused by the failed job, possibly keeping the Amazon Quick Sight account in an inconsistent state. |
| `OverridePermissions` | [AssetBundleImportJobOverridePermissions](shapes-1.md#assetbundleimportjoboverridepermissions) | body | no |  | Optional permission overrides that are applied to the resource configuration before import. |
| `OverrideTags` | [AssetBundleImportJobOverrideTags](shapes-8.md#assetbundleimportjoboverridetags) | body | no |  | Optional tag overrides that are applied to the resource configuration before import. |
| `OverrideValidationStrategy` | [AssetBundleImportJobOverrideValidationStrategy](shapes-1.md#assetbundleimportjoboverridevalidationstrategy) | body | no |  | An optional validation strategy override for all analyses and dashboards that is applied to the resource configuration before import. |

Response (`StartAssetBundleImportJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the import job. |
| `AssetBundleImportJobId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the job. This ID is unique while the job is running. After the job is completed, you can reuse this ID for another job. |
| `RequestId` | string | body | pattern `\S` | The Amazon Web Services response ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `StartAutomationJob`

- Starts a new job for a specified automation. The job runs the automation with the provided input payload.
- HTTP: `POST /accounts/{AwsAccountId}/automation-groups/{AutomationGroupId}/automations/{AutomationId}/jobs` (success 200)
- CLI: `aws quicksight start-automation-job`
- boto3: `start_automation_job` (client `quicksight`)
- IAM actions: `quicksight:StartAutomationJob`

Request (`StartAutomationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the automation. |
| `AutomationGroupId` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-([0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}$` | The ID of the automation group that contains the automation to run. |
| `AutomationId` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-([0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}$` | The ID of the automation to run. |
| `InputPayload` | string | body | no | length 1..7000000; pattern `^[\s\S]*[{\[].*[}\]]\s*$`; sensitive | The input payload for the automation job, provided as a JSON string. |

Response (`StartAutomationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the automation job. |
| `JobId` | string | body | pattern `^[0-9a-fA-F]{8}-([0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}$` | The ID of the automation job that was started. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `StartDashboardSnapshotJob`

- Starts an asynchronous job that generates a snapshot of a dashboard's output. You can request one or several of the following format configurations in each API call.<br>- 1 PDF<br>- 1 Excel workbook that includes up to 5 table or pivot table visuals<br>- 5 CSVs from table or pivot table visuals<br>Note:<br>Exporting CSV, Excel, or Pixel Perfect PDF reports requires Pixel Perfect Report Add-on.<br>The status of a submitted job can be polled with the `DescribeDashboardSnapshotJob` API. When you call the `DescribeDashboardSnapshotJob` API, check the `JobStatus` field in the response. Once the job reaches a `COMPLETED` or `FAILED` status, use the `DescribeDashboardSnapshotJobResult` API to obtain the URLs for the generated files. If the job fails, the `DescribeDashboardSnapshotJobResult` API returns detailed information about the error that occurred.<br>StartDashboardSnapshotJob API throttling<br>Quick Sight utilizes API throttling to create a more consistent user experience within a time span for customers when they call the `StartDashboardSnapshotJob`. By default, 12 jobs can run simlutaneously in one Amazon Web Services account and users can submit up 10 API requests per second before an account is throttled. If an overwhelming number of API requests are made by the same user in a short period of time, Quick Sight throttles the API calls to maintin an optimal experience and reliability for all Quick Sight users.<br>Common throttling scenarios<br>The following list provides information about the most commin throttling scenarios that can occur.<br>- A large number of `SnapshotExport` API jobs are running simultaneously on an Amazon Web Services account. When a new `StartDashboardSnapshotJob` is created and there are already 12 jobs with the `RUNNING` status, the new job request fails and returns a `LimitExceededException` error. Wait for a current job to comlpete before you resubmit the new job.<br>- A large number of API requests are submitted on an Amazon Web Services account. When a user makes more than 10 API calls to the Quick Sight API in one second, a `ThrottlingException` is returned.<br>If your use case requires a higher throttling limit, contact your account admin or [Amazon Web ServicesSupport](http://aws.amazon.com/contact-us/) to explore options to tailor a more optimal expereince for your account.<br>Best practices to handle throttling<br>If your use case projects high levels of API traffic, try to reduce the degree of frequency and parallelism of API calls as much as you can to avoid throttling. You can also perform a timing test to calculate an estimate for the total processing time of your projected load that stays within the throttling limits of the Quick Sight APIs. For example, if your projected traffic is 100 snapshot jobs before 12:00 PM per day, start 12 jobs in parallel and measure the amount of time it takes to proccess all 12 jobs. Once you obtain the result, multiply the duration by 9, for example `(12 minutes * 9 = 108 minutes)`. Use the new result to determine the latest time at which the jobs need to be started to meet your target deadline.<br>The time that it takes to process a job can be impacted by the following factors:<br>- The dataset type (Direct Query or SPICE).<br>- The size of the dataset.<br>- The complexity of the calculated fields that are used in the dashboard.<br>- The number of visuals that are on a sheet.<br>- The types of visuals that are on the sheet.<br>- The number of formats and snapshots that are requested in the job configuration.<br>- The size of the generated snapshots.<br>Registered user support<br>You can generate snapshots for registered Quick Sight users by using the Snapshot Job APIs with [identity-enhanced IAM role session credentials](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-identity-enhanced-iam-role-sessions.html). This approach allows you to create snapshots on behalf of specific Quick Sight users while respecting their row-level security (RLS), column-level security (CLS), dynamic default parameters and dashboard parameter/filter settings.<br>To generate snapshots for registered Quick Sight users, you need to:<br>- Obtain identity-enhanced IAM role session credentials from Amazon Web Services Security Token Service (STS).<br>- Use these credentials to call the Snapshot Job APIs.<br>Identity-enhanced credentials are credentials that contain information about the end user (e.g., registered Quick Sight user).<br>If your Quick Sight users are backed by [Amazon Web Services Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html), then you need to set up a [trusted token issuer](https://docs.aws.amazon.com/singlesignon/latest/userguide/setuptrustedtokenissuer.html). Then, getting identity-enhanced IAM credentials for a Quick Sight user will look like the following:<br>- Authenticate user with your OIDC compliant Identity Provider. You should get auth tokens back.<br>- Use the OIDC API, [CreateTokenWithIAM](https://docs.aws.amazon.com/singlesignon/latest/OIDCAPIReference/API_CreateTokenWithIAM.html), to exchange auth tokens to IAM tokens. One of the resulted tokens will be identity token.<br>- Call STS AssumeRole API as you normally would, but provide an extra `ProvidedContexts` parameter in the API request. The list of contexts must have a single trusted context assertion. The `ProviderArn` should be `arn:aws:iam::aws:contextProvider/IdentityCenter` while `ContextAssertion` will be the identity token you received in response from CreateTokenWithIAM<br>For more details, see [IdC documentation on Identity-enhanced IAM role sessions](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-identity-enhanced-iam-role-sessions.html).<br>To obtain Identity-enhanced credentials for Quick Sight native users, IAM federated users, or Active Directory users, follow the steps below:<br>- Call Quick Sight [GetIdentityContext API](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_GetIdentityContext.html) to get identity token.<br>- Call STS AssumeRole API as you normally would, but provide extra `ProvidedContexts` parameter in the API request. The list of contexts must have a single trusted context assertion. The `ProviderArn` should be `arn:aws:iam::aws:contextProvider/QuickSight` while `ContextAssertion` will be the identity token you received in response from GetIdentityContext<br>After obtaining the identity-enhanced IAM role session credentials, you can use them to start a job, describe the job and describe job result. You can use the same credentials as long as they haven't expired. All API requests made with these credentials are considered to be made by the impersonated Quick Sight user.<br>Important:<br>When using identity-enhanced session credentials, set the UserConfiguration request attribute to null. Otherwise, the request will be invalid.<br>Possible error scenarios<br>The request fails with an Access Denied error in the following scenarios:<br>- The credentials have expired.<br>- The impersonated Quick Sight user doesn't have access to the specified dashboard.<br>- The impersonated Quick Sight user is restricted from exporting data in the selected formats. For more information about export restrictions, see [Customizing access to Amazon Quick Sight capabilities](https://docs.aws.amazon.com/quicksuite/latest/userguide/create-custom-permisions-profile.html).
- HTTP: `POST /accounts/{AwsAccountId}/dashboards/{DashboardId}/snapshot-jobs` (success 200)
- CLI: `aws quicksight start-dashboard-snapshot-job`
- boto3: `start_dashboard_snapshot_job` (client `quicksight`)
- IAM actions: `quicksight:StartDashboardSnapshotJob`

Request (`StartDashboardSnapshotJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that the dashboard snapshot job is executed in. |
| `DashboardId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the dashboard that you want to start a snapshot job for. |
| `SnapshotJobId` | string | body | yes | length 1..512; pattern `^[\w\-]+$` | An ID for the dashboard snapshot job. This ID is unique to the dashboard while the job is running. This ID can be used to poll the status of a job with a `DescribeDashboardSnapshotJob` while the job runs. You can reuse this ID for another job 24 hours after the current job is completed. |
| `UserConfiguration` | [SnapshotUserConfiguration](shapes-7.md#snapshotuserconfiguration) | body | no |  | A structure that contains information about the users that the dashboard snapshot is generated for. The users can be either anonymous users or registered users. Anonymous users cannot be used together with registered users.<br>Important:<br>When using identity-enhanced session credentials, set the UserConfiguration request attribute to null. Otherwise, the request will be invalid. |
| `SnapshotConfiguration` | [SnapshotConfiguration](shapes-8.md#snapshotconfiguration) | body | yes |  | A structure that describes the configuration of the dashboard snapshot. |

Response (`StartDashboardSnapshotJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the dashboard snapshot job. |
| `SnapshotJobId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the job. The job ID is set when you start a new job with a `StartDashboardSnapshotJob` API call. |
| `RequestId` | string | body | pattern `\S` | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedPricingPlanException`](shapes-9.md#unsupportedpricingplanexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `StartDashboardSnapshotJobSchedule`

- Starts an asynchronous job that runs an existing dashboard schedule and sends the dashboard snapshot through email.<br>Only one job can run simultaneously in a given schedule. Repeated requests are skipped with a `202` HTTP status code.<br>For more information, see [Scheduling and sending Amazon Quick Sight reports by email](https://docs.aws.amazon.com/quicksight/latest/user/sending-reports.html) and [Configuring email report settings for a Amazon Quick Sight dashboard](https://docs.aws.amazon.com/quicksight/latest/user/email-reports-from-dashboard.html) in the Amazon Quick Sight User Guide.
- HTTP: `POST /accounts/{AwsAccountId}/dashboards/{DashboardId}/schedules/{ScheduleId}` (success 200)
- CLI: `aws quicksight start-dashboard-snapshot-job-schedule`
- boto3: `start_dashboard_snapshot_job_schedule` (client `quicksight`)
- IAM actions: `quicksight:StartDashboardSnapshotJobSchedule`

Request (`StartDashboardSnapshotJobScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that the dashboard snapshot job is executed in. |
| `DashboardId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the dashboard that you want to start a snapshot job schedule for. |
| `ScheduleId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the schedule that you want to start a snapshot job schedule for. The schedule ID can be found in the Amazon Quick Sight console in the Schedules pane of the dashboard that the schedule is configured for. |

Response (`StartDashboardSnapshotJobScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body | pattern `\S` | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `TagResource`

- Assigns one or more tags (key-value pairs) to the specified Amazon Quick Sight resource.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions, by granting a user permission to access or change only resources with certain tag values. You can use the `TagResource` operation with a resource that already has tags. If you specify a new tag key for the resource, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value that you specify replaces the previous value for that tag.<br>You can associate as many as 50 tags with a resource. Amazon Quick Sight supports tagging on data set, data source, dashboard, template, topic, and user.<br>Tagging for Amazon Quick Sight works in a similar way to tagging for other Amazon Web Services services, except for the following:<br>- Tags are used to track costs for users in Amazon Quick Sight. You can't tag other resources that Amazon Quick Sight costs are based on, such as storage capacoty (SPICE), session usage, alert consumption, or reporting units.<br>- Amazon Quick Sight doesn't currently support the tag editor for Resource Groups.
- HTTP: `POST /resources/{ResourceArn}/tags` (success 200)
- CLI: `aws quicksight tag-resource`
- boto3: `tag_resource` (client `quicksight`)
- IAM actions: `quicksight:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource that you want to tag. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | body | yes | length 1..200 | Contains a map of the key-value pairs for the resource tag or tags assigned to the resource. |

Response (`TagResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UntagResource`

- Removes a tag or tags from a resource.
- HTTP: `DELETE /resources/{ResourceArn}/tags` (success 200)
- CLI: `aws quicksight untag-resource`
- boto3: `untag_resource` (client `quicksight`)
- IAM actions: `quicksight:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource that you want to untag. |
| `TagKeys` | list<string> | query `keys` | yes | length 1..200 | The keys of the key-value pairs for the resource tag or tags assigned to the resource. |

Response (`UntagResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateAccessControlApplication`

- Updates an access control application. You can change its name, description, status, IdP settings such as the client ID and issuer URL, and its Quick Sight authentication settings such as redirect URIs.<br>You can't change the `IdpAuthorizingType`, the `QuickAuthenticationType`, or the trusted token issuer after the application is created. To manage client secrets, use `CreateAccessControlApplicationSecret`, `UpdateAccessControlApplicationSecret`, and `DeleteAccessControlApplicationSecret`.
- HTTP: `PATCH /accounts/{AwsAccountId}/access-control-applications/{ApplicationId}` (success 200)
- CLI: `aws quicksight update-access-control-application`
- boto3: `update_access_control_application` (client `quicksight`)
- IAM actions: `quicksight:UpdateAccessControlApplication`
- Idempotent

Request (`UpdateAccessControlApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight account. |
| `ApplicationId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the access control application. |
| `Name` | string | body | no | length 1..128 | The new name of the access control application. |
| `Description` | string | body | no | length 1..256; pattern `^[A-Za-z0-9 _.,!?\-]*$` | The new description of the access control application. |
| `IdpAuthorizingConfiguration` | [IdpAuthorizingConfigUpdateInput](shapes-4.md#idpauthorizingconfigupdateinput) | body | no |  | The identity provider settings to update, such as the client ID and issuer URL. You can't change the `IdpAuthorizingType` or the trusted token issuer. To manage client secrets, use the client secret operations. |
| `QuickAuthenticationConfiguration` | [QuickAuthenticationConfigInput](shapes-6.md#quickauthenticationconfiginput) | body | no |  | The Quick Sight authentication settings to update, such as redirect URIs. You can't change the `QuickAuthenticationType`. |
| `Status` | [AccessControlApplicationStatus](shapes-1.md#accesscontrolapplicationstatus) | body | no |  | The new status of the access control application. |

Response (`UpdateAccessControlApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `ApplicationId` | string | body |  | The ID of the access control application. |
| `Arn` | string | body |  | The ARN of the access control application. |
| `AccessControlApplicationStatus` | [AccessControlApplicationStatus](shapes-1.md#accesscontrolapplicationstatus) | body |  | The status of the access control application. |
| `LastUpdatedTime` | timestamp | body |  | The time when the access control application was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateAccessControlApplicationSecret`

- Updates the Amazon Web Services Secrets Manager secret ARNs of an IdP-provided client secret. You can add, replace, or remove the ARN for a Region, but you can't remove the last remaining Region. To remove it, delete the client secret.
- HTTP: `PUT /accounts/{AwsAccountId}/access-control-applications/{ApplicationId}/client-secrets/{ClientSecretId}` (success 200)
- CLI: `aws quicksight update-access-control-application-secret`
- boto3: `update_access_control_application_secret` (client `quicksight`)
- IAM actions: `quicksight:UpdateAccessControlApplicationSecret`
- Idempotent

Request (`UpdateAccessControlApplicationSecretRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight account. |
| `ApplicationId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the access control application. |
| `ClientSecretId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the client secret. |
| `UpdateRegionalSecretManagerArns` | map<string, string> | body | no | length 1..10 | The Region ARNs to add or replace. The Region in each ARN must match its key. |
| `RemoveRegionalSecretManagerArns` | list<string> | body | no | length 0..10 | The Regions whose ARNs to remove. You can't remove the last remaining Region. To remove it, delete the client secret instead. |

Response (`UpdateAccessControlApplicationSecretResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `ClientSecretId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the client secret. |
| `UpdatedAt` | timestamp | body |  | The time when the client secret was updated. |
| `RegionalSecretManagerArns` | map<string, string> | body | length 1..10 | The Region ARNs of the client secret after the update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_quicksight.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/quicksight/2018-04-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/quicksight/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
