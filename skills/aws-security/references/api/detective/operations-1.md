---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/detective/service/2018-10-26/detective-2018-10-26.json
---

# Amazon Detective operations (detective)

## Signature / Usage

Operations of `detective` (sdkId `Detective`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptInvitation`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /invitation HTTP/1.1
```

## Options / Props

### `AcceptInvitation`

- Accepts an invitation for the member account to contribute data to a behavior graph. This operation can only be called by an invited member account.<br>The request provides the ARN of behavior graph.<br>The member account status in the graph must be `INVITED`.
- HTTP: `PUT /invitation` (success 200)
- CLI: `aws detective accept-invitation`
- boto3: `accept_invitation` (client `detective`)
- IAM actions: `detective:AcceptInvitation`

Request (`AcceptInvitationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph that the member account is accepting the invitation for.<br>The member account status in the behavior graph must be `INVITED`. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchGetGraphMemberDatasources`

- Gets data source package information for the behavior graph.
- HTTP: `POST /graph/datasources/get` (success 200)
- CLI: `aws detective batch-get-graph-member-datasources`
- boto3: `batch_get_graph_member_datasources` (client `detective`)
- IAM actions: `detective:BatchGetGraphMemberDatasources`

Request (`BatchGetGraphMemberDatasourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph. |
| `AccountIds` | list<string> | body | yes | length 1..200 | The list of Amazon Web Services accounts to get data source package information on. |

Response (`BatchGetGraphMemberDatasourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MemberDatasources` | list<[MembershipDatasources](shapes-1.md#membershipdatasources)> | body |  | Details on the status of data source packages for members of the behavior graph. |
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-1.md#unprocessedaccount)> | body |  | Accounts that data source package information could not be retrieved for. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchGetMembershipDatasources`

- Gets information on the data source package history for an account.
- HTTP: `POST /membership/datasources/get` (success 200)
- CLI: `aws detective batch-get-membership-datasources`
- boto3: `batch_get_membership_datasources` (client `detective`)
- IAM actions: `detective:BatchGetMembershipDatasources`

Request (`BatchGetMembershipDatasourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArns` | list<string> | body | yes | length 1..50 | The ARN of the behavior graph. |

Response (`BatchGetMembershipDatasourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MembershipDatasources` | list<[MembershipDatasources](shapes-1.md#membershipdatasources)> | body |  | Details on the data source package history for an member of the behavior graph. |
| `UnprocessedGraphs` | list<[UnprocessedGraph](shapes-1.md#unprocessedgraph)> | body |  | Graphs that data source package information could not be retrieved for. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateGraph`

- Creates a new behavior graph for the calling account, and sets that account as the administrator account. This operation is called by the account that is enabling Detective.<br>The operation also enables Detective for the calling account in the currently selected Region. It returns the ARN of the new behavior graph.<br>`CreateGraph` triggers a process to create the corresponding data tables for the new behavior graph.<br>An account can only be the administrator account for one behavior graph within a Region. If the same account calls `CreateGraph` with the same administrator account, it always returns the same behavior graph ARN. It does not create a new behavior graph.
- HTTP: `POST /graph` (success 200)
- CLI: `aws detective create-graph`
- boto3: `create_graph` (client `detective`)
- IAM actions: `detective:CreateGraph`, `detective:TagResource`

Request (`CreateGraphRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Tags` | map<string, string> | body | no | length 1..50 | The tags to assign to the new behavior graph. You can add up to 50 tags. For each tag, you provide the tag key and the tag value. Each tag key can contain up to 128 characters. Each tag value can contain up to 256 characters. |

Response (`CreateGraphResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GraphArn` | string | body | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the new behavior graph. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `CreateMembers`

- `CreateMembers` is used to send invitations to accounts. For the organization behavior graph, the Detective administrator account uses `CreateMembers` to enable organization accounts as member accounts.<br>For invited accounts, `CreateMembers` sends a request to invite the specified Amazon Web Services accounts to be member accounts in the behavior graph. This operation can only be called by the administrator account for a behavior graph.<br>`CreateMembers` verifies the accounts and then invites the verified accounts. The administrator can optionally specify to not send invitation emails to the member accounts. This would be used when the administrator manages their member accounts centrally.<br>For organization accounts in the organization behavior graph, `CreateMembers` attempts to enable the accounts. The organization accounts do not receive invitations.<br>The request provides the behavior graph ARN and the list of accounts to invite or to enable.<br>The response separates the requested accounts into two lists:<br>- The accounts that `CreateMembers` was able to process. For invited accounts, includes member accounts that are being verified, that have passed verification and are to be invited, and that have failed verification. For organization accounts in the organization behavior graph, includes accounts that can be enabled and that cannot be enabled.<br>- The accounts that `CreateMembers` was unable to process. This list includes accounts that were already invited to be member accounts in the behavior graph.
- HTTP: `POST /graph/members` (success 200)
- CLI: `aws detective create-members`
- boto3: `create_members` (client `detective`)
- IAM actions: `detective:CreateMembers`

Request (`CreateMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph. |
| `Message` | string | body | no | length 1..1000; sensitive | Customized message text to include in the invitation email message to the invited member accounts. |
| `DisableEmailNotification` | boolean | body | no | model default `false` | if set to `true`, then the invited accounts do not receive email notifications. By default, this is set to `false`, and the invited accounts receive email notifications.<br>Organization accounts in the organization behavior graph do not receive email notifications. |
| `Accounts` | list<[Account](shapes-1.md#account)> | body | yes | length 1..50 | The list of Amazon Web Services accounts to invite or to enable. You can invite or enable up to 50 accounts at a time. For each invited account, the account list contains the account identifier and the Amazon Web Services account root user email address. For organization accounts in the organization behavior graph, the email address is not required. |

Response (`CreateMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Members` | list<[MemberDetail](shapes-1.md#memberdetail)> | body |  | The set of member account invitation or enablement requests that Detective was able to process. This includes accounts that are being verified, that failed verification, and that passed verification and are being sent an invitation or are being enabled. |
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-1.md#unprocessedaccount)> | body |  | The list of accounts for which Detective was unable to process the invitation or enablement request. For each account, the list provides the reason why the request could not be processed. The list includes accounts that are already member accounts in the behavior graph. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteGraph`

- Disables the specified behavior graph and queues it to be deleted. This operation removes the behavior graph from each member account's list of behavior graphs.<br>`DeleteGraph` can only be called by the administrator account for a behavior graph.
- HTTP: `POST /graph/removal` (success 200)
- CLI: `aws detective delete-graph`
- boto3: `delete_graph` (client `detective`)
- IAM actions: `detective:DeleteGraph`

Request (`DeleteGraphRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph to disable. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteMembers`

- Removes the specified member accounts from the behavior graph. The removed accounts no longer contribute data to the behavior graph. This operation can only be called by the administrator account for the behavior graph.<br>For invited accounts, the removed accounts are deleted from the list of accounts in the behavior graph. To restore the account, the administrator account must send another invitation.<br>For organization accounts in the organization behavior graph, the Detective administrator account can always enable the organization account again. Organization accounts that are not enabled as member accounts are not included in the `ListMembers` results for the organization behavior graph.<br>An administrator account cannot use `DeleteMembers` to remove their own account from the behavior graph. To disable a behavior graph, the administrator account uses the `DeleteGraph` API method.
- HTTP: `POST /graph/members/removal` (success 200)
- CLI: `aws detective delete-members`
- boto3: `delete_members` (client `detective`)
- IAM actions: `detective:DeleteMembers`

Request (`DeleteMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph to remove members from. |
| `AccountIds` | list<string> | body | yes | length 1..50 | The list of Amazon Web Services account identifiers for the member accounts to remove from the behavior graph. You can remove up to 50 member accounts at a time. |

Response (`DeleteMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccountIds` | list<string> | body | length 1..50 | The list of Amazon Web Services account identifiers for the member accounts that Detective successfully removed from the behavior graph. |
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-1.md#unprocessedaccount)> | body |  | The list of member accounts that Detective was not able to remove from the behavior graph. For each member account, provides the reason that the deletion could not be processed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeOrganizationConfiguration`

- Returns information about the configuration for the organization behavior graph. Currently indicates whether to automatically enable new organization accounts as member accounts.<br>Can only be called by the Detective administrator account for the organization.
- HTTP: `POST /orgs/describeOrganizationConfiguration` (success 200)
- CLI: `aws detective describe-organization-configuration`
- boto3: `describe_organization_configuration` (client `detective`)
- IAM actions: `detective:DescribeOrganizationConfiguration`

Request (`DescribeOrganizationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the organization behavior graph. |

Response (`DescribeOrganizationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AutoEnable` | boolean | body | model default `false` | Indicates whether to automatically enable new organization accounts as member accounts in the organization behavior graph. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisableOrganizationAdminAccount`

- Removes the Detective administrator account in the current Region. Deletes the organization behavior graph.<br>Can only be called by the organization management account.<br>Removing the Detective administrator account does not affect the delegated administrator account for Detective in Organizations.<br>To remove the delegated administrator account in Organizations, use the Organizations API. Removing the delegated administrator account also removes the Detective administrator account in all Regions, except for Regions where the Detective administrator account is the organization management account.
- HTTP: `POST /orgs/disableAdminAccount` (success 200)
- CLI: `aws detective disable-organization-admin-account`
- boto3: `disable_organization_admin_account` (client `detective`)
- IAM actions: `detective:DisableOrganizationAdminAccount`

Request: none

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateMembership`

- Removes the member account from the specified behavior graph. This operation can only be called by an invited member account that has the `ENABLED` status.<br>`DisassociateMembership` cannot be called by an organization account in the organization behavior graph. For the organization behavior graph, the Detective administrator account determines which organization accounts to enable or disable as member accounts.
- HTTP: `POST /membership/removal` (success 200)
- CLI: `aws detective disassociate-membership`
- boto3: `disassociate_membership` (client `detective`)
- IAM actions: `detective:DisassociateMembership`

Request (`DisassociateMembershipRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph to remove the member account from.<br>The member account's member status in the behavior graph must be `ENABLED`. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `EnableOrganizationAdminAccount`

- Designates the Detective administrator account for the organization in the current Region.<br>If the account does not have Detective enabled, then enables Detective for that account and creates a new behavior graph.<br>Can only be called by the organization management account.<br>If the organization has a delegated administrator account in Organizations, then the Detective administrator account must be either the delegated administrator account or the organization management account.<br>If the organization does not have a delegated administrator account in Organizations, then you can choose any account in the organization. If you choose an account other than the organization management account, Detective calls Organizations to make that account the delegated administrator account for Detective. The organization management account cannot be the delegated administrator account.
- HTTP: `POST /orgs/enableAdminAccount` (success 200)
- CLI: `aws detective enable-organization-admin-account`
- boto3: `enable_organization_admin_account` (client `detective`)
- IAM actions: `detective:EnableOrganizationAdminAccount`, `iam:CreateServiceLinkedRole`, `organizations:EnableAWSServiceAccess`, `organizations:RegisterDelegatedAdministrator`

Request (`EnableOrganizationAdminAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | body | yes | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account identifier of the account to designate as the Detective administrator account for the organization. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetInvestigation`

- Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with a high level of confidence) identify malicious activity or a security incident. `GetInvestigation` returns the investigation results of an investigation for a behavior graph.
- HTTP: `POST /investigations/getInvestigation` (success 200)
- CLI: `aws detective get-investigation`
- boto3: `get_investigation` (client `detective`)
- IAM actions: `detective:GetInvestigation`

Request (`GetInvestigationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The Amazon Resource Name (ARN) of the behavior graph. |
| `InvestigationId` | string | body | yes | length 21..21; pattern `^[0-9]+$` | The investigation ID of the investigation report. |

Response (`GetInvestigationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GraphArn` | string | body | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The Amazon Resource Name (ARN) of the behavior graph. |
| `InvestigationId` | string | body | length 21..21; pattern `^[0-9]+$` | The investigation ID of the investigation report. |
| `EntityArn` | string | body | pattern `^arn:` | The unique Amazon Resource Name (ARN). Detective supports IAM user ARNs and IAM role ARNs. |
| `EntityType` | [EntityType](shapes-1.md#entitytype) | body |  | Type of entity. For example, Amazon Web Services accounts, such as an IAM user and/or IAM role. |
| `CreatedTime` | timestamp | body |  | The creation time of the investigation report in UTC time stamp format. |
| `ScopeStartTime` | timestamp | body |  | The start date and time used to set the scope time within which you want to generate the investigation report. The value is an UTC ISO8601 formatted string. For example, `2021-08-18T16:35:56.284Z`. |
| `ScopeEndTime` | timestamp | body |  | The data and time when the investigation began. The value is an UTC ISO8601 formatted string. For example, `2021-08-18T16:35:56.284Z`. |
| `Status` | [Status](shapes-1.md#status) | body |  | The status based on the completion status of the investigation. |
| `Severity` | [Severity](shapes-1.md#severity) | body |  | The severity assigned is based on the likelihood and impact of the indicators of compromise discovered in the investigation. |
| `State` | [State](shapes-1.md#state) | body |  | The current state of the investigation. An archived investigation indicates that you have completed reviewing the investigation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMembers`

- Returns the membership details for specified member accounts for a behavior graph.
- HTTP: `POST /graph/members/get` (success 200)
- CLI: `aws detective get-members`
- boto3: `get_members` (client `detective`)
- IAM actions: `detective:GetMembers`

Request (`GetMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph for which to request the member details. |
| `AccountIds` | list<string> | body | yes | length 1..50 | The list of Amazon Web Services account identifiers for the member account for which to return member details. You can request details for up to 50 member accounts at a time.<br>You cannot use `GetMembers` to retrieve information about member accounts that were removed from the behavior graph. |

Response (`GetMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MemberDetails` | list<[MemberDetail](shapes-1.md#memberdetail)> | body |  | The member account details that Detective is returning in response to the request. |
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-1.md#unprocessedaccount)> | body |  | The requested member accounts for which Detective was unable to return member details.<br>For each account, provides the reason why the request could not be processed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDatasourcePackages`

- Lists data source packages in the behavior graph.
- HTTP: `POST /graph/datasources/list` (success 200)
- CLI: `aws detective list-datasource-packages`
- boto3: `list_datasource_packages` (client `detective`)
- IAM actions: `detective:ListDatasourcePackages`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDatasourcePackagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph. |
| `NextToken` | string | body | no | length 1..1024 | For requests to get the next page of results, the pagination token that was returned with the previous set of results. The initial request does not include a pagination token. |
| `MaxResults` | integer | body | no | range 1..200 | The maximum number of results to return. |

Response (`ListDatasourcePackagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DatasourcePackages` | map<[DatasourcePackage](shapes-1.md#datasourcepackage), [DatasourcePackageIngestDetail](shapes-1.md#datasourcepackageingestdetail)> | body |  | Details on the data source packages active in the behavior graph. |
| `NextToken` | string | body | length 1..1024 | For requests to get the next page of results, the pagination token that was returned with the previous set of results. The initial request does not include a pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListGraphs`

- Returns the list of behavior graphs that the calling account is an administrator account of. This operation can only be called by an administrator account.<br>Because an account can currently only be the administrator of one behavior graph within a Region, the results always contain a single behavior graph.
- HTTP: `POST /graphs/list` (success 200)
- CLI: `aws detective list-graphs`
- boto3: `list_graphs` (client `detective`)
- IAM actions: `detective:ListGraphs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListGraphsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no | length 1..1024 | For requests to get the next page of results, the pagination token that was returned with the previous set of results. The initial request does not include a pagination token. |
| `MaxResults` | integer | body | no | range 1..200 | The maximum number of graphs to return at a time. The total must be less than the overall limit on the number of results to return, which is currently 200. |

Response (`ListGraphsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GraphList` | list<[Graph](shapes-1.md#graph)> | body |  | A list of behavior graphs that the account is an administrator account for. |
| `NextToken` | string | body | length 1..1024 | If there are more behavior graphs remaining in the results, then this is the pagination token to use to request the next page of behavior graphs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListIndicators`

- Gets the indicators from an investigation. You can use the information from the indicators to determine if an IAM user and/or IAM role is involved in an unusual activity that could indicate malicious behavior and its impact.
- HTTP: `POST /investigations/listIndicators` (success 200)
- CLI: `aws detective list-indicators`
- boto3: `list_indicators` (client `detective`)
- IAM actions: `detective:ListIndicators`

Request (`ListIndicatorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The Amazon Resource Name (ARN) of the behavior graph. |
| `InvestigationId` | string | body | yes | length 21..21; pattern `^[0-9]+$` | The investigation ID of the investigation report. |
| `IndicatorType` | [IndicatorType](shapes-1.md#indicatortype) | body | no |  | For the list of indicators of compromise that are generated by Detective investigations, see [Detective investigations](https://docs.aws.amazon.com/detective/latest/userguide/detective-investigation-about.html). |
| `NextToken` | string | body | no | length 1..2048 | Lists if there are more results available. The value of nextToken is a unique pagination token for each page. Repeat the call using the returned token to retrieve the next page. Keep all other arguments unchanged.<br>Each pagination token expires after 24 hours. Using an expired pagination token will return a Validation Exception error. |
| `MaxResults` | integer | body | no | range 1..100 | Lists the maximum number of indicators in a page. |

Response (`ListIndicatorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GraphArn` | string | body | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The Amazon Resource Name (ARN) of the behavior graph. |
| `InvestigationId` | string | body | length 21..21; pattern `^[0-9]+$` | The investigation ID of the investigation report. |
| `NextToken` | string | body | length 1..2048 | Lists if there are more results available. The value of nextToken is a unique pagination token for each page. Repeat the call using the returned token to retrieve the next page. Keep all other arguments unchanged.<br>Each pagination token expires after 24 hours. Using an expired pagination token will return a Validation Exception error. |
| `Indicators` | list<[Indicator](shapes-1.md#indicator)> | body |  | Lists the indicators of compromise. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListInvestigations`

- Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with a high level of confidence) identify malicious activity or a security incident. `ListInvestigations` lists all active Detective investigations.
- HTTP: `POST /investigations/listInvestigations` (success 200)
- CLI: `aws detective list-investigations`
- boto3: `list_investigations` (client `detective`)
- IAM actions: `detective:ListInvestigations`

Request (`ListInvestigationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The Amazon Resource Name (ARN) of the behavior graph. |
| `NextToken` | string | body | no | length 1..2048 | Lists if there are more results available. The value of nextToken is a unique pagination token for each page. Repeat the call using the returned token to retrieve the next page. Keep all other arguments unchanged.<br>Each pagination token expires after 24 hours. Using an expired pagination token will return a Validation Exception error. |
| `MaxResults` | integer | body | no | range 1..100 | Lists the maximum number of investigations in a page. |
| `FilterCriteria` | [FilterCriteria](shapes-1.md#filtercriteria) | body | no |  | Filters the investigation results based on a criteria. |
| `SortCriteria` | [SortCriteria](shapes-1.md#sortcriteria) | body | no |  | Sorts the investigation results based on a criteria. |

Response (`ListInvestigationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InvestigationDetails` | list<[InvestigationDetail](shapes-1.md#investigationdetail)> | body |  | Lists the summary of uncommon behavior or malicious activity which indicates a compromise. |
| `NextToken` | string | body | length 1..2048 | Lists if there are more results available. The value of nextToken is a unique pagination token for each page. Repeat the call using the returned token to retrieve the next page. Keep all other arguments unchanged.<br>Each pagination token expires after 24 hours. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListInvitations`

- Retrieves the list of open and accepted behavior graph invitations for the member account. This operation can only be called by an invited member account.<br>Open invitations are invitations that the member account has not responded to.<br>The results do not include behavior graphs for which the member account declined the invitation. The results also do not include behavior graphs that the member account resigned from or was removed from.
- HTTP: `POST /invitations/list` (success 200)
- CLI: `aws detective list-invitations`
- boto3: `list_invitations` (client `detective`)
- IAM actions: `detective:ListInvitations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListInvitationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no | length 1..1024 | For requests to retrieve the next page of results, the pagination token that was returned with the previous page of results. The initial request does not include a pagination token. |
| `MaxResults` | integer | body | no | range 1..200 | The maximum number of behavior graph invitations to return in the response. The total must be less than the overall limit on the number of results to return, which is currently 200. |

Response (`ListInvitationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Invitations` | list<[MemberDetail](shapes-1.md#memberdetail)> | body |  | The list of behavior graphs for which the member account has open or accepted invitations. |
| `NextToken` | string | body | length 1..1024 | If there are more behavior graphs remaining in the results, then this is the pagination token to use to request the next page of behavior graphs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListMembers`

- Retrieves the list of member accounts for a behavior graph.<br>For invited accounts, the results do not include member accounts that were removed from the behavior graph.<br>For the organization behavior graph, the results do not include organization accounts that the Detective administrator account has not enabled as member accounts.
- HTTP: `POST /graph/members/list` (success 200)
- CLI: `aws detective list-members`
- boto3: `list_members` (client `detective`)
- IAM actions: `detective:ListMembers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph for which to retrieve the list of member accounts. |
| `NextToken` | string | body | no | length 1..1024 | For requests to retrieve the next page of member account results, the pagination token that was returned with the previous page of results. The initial request does not include a pagination token. |
| `MaxResults` | integer | body | no | range 1..200 | The maximum number of member accounts to include in the response. The total must be less than the overall limit on the number of results to return, which is currently 200. |

Response (`ListMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MemberDetails` | list<[MemberDetail](shapes-1.md#memberdetail)> | body |  | The list of member accounts in the behavior graph.<br>For invited accounts, the results include member accounts that did not pass verification and member accounts that have not yet accepted the invitation to the behavior graph. The results do not include member accounts that were removed from the behavior graph.<br>For the organization behavior graph, the results do not include organization accounts that the Detective administrator account has not enabled as member accounts. |
| `NextToken` | string | body | length 1..1024 | If there are more member accounts remaining in the results, then use this pagination token to request the next page of member accounts. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListOrganizationAdminAccounts`

- Returns information about the Detective administrator account for an organization. Can only be called by the organization management account.<br>ListOrganizationAdminAccounts is authorized on the `detective:ListOrganizationAdminAccount` identity-based action.
- HTTP: `POST /orgs/adminAccountslist` (success 200)
- CLI: `aws detective list-organization-admin-accounts`
- boto3: `list_organization_admin_accounts` (client `detective`)
- IAM actions: `detective:ListOrganizationAdminAccount`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListOrganizationAdminAccountsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no | length 1..1024 | For requests to get the next page of results, the pagination token that was returned with the previous set of results. The initial request does not include a pagination token. |
| `MaxResults` | integer | body | no | range 1..200 | The maximum number of results to return. |

Response (`ListOrganizationAdminAccountsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Administrators` | list<[Administrator](shapes-1.md#administrator)> | body |  | The list of Detective administrator accounts. |
| `NextToken` | string | body | length 1..1024 | If there are more accounts remaining in the results, then this is the pagination token to use to request the next page of accounts. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns the tag values that are assigned to a behavior graph.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws detective list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `detective`)
- IAM actions: `detective:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph for which to retrieve the tag values. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 1..50 | The tag values that are assigned to the behavior graph. The request returns up to 50 tag values. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `RejectInvitation`

- Rejects an invitation to contribute the account data to a behavior graph. This operation must be called by an invited member account that has the `INVITED` status.<br>`RejectInvitation` cannot be called by an organization account in the organization behavior graph. In the organization behavior graph, organization accounts do not receive an invitation.
- HTTP: `POST /invitation/removal` (success 200)
- CLI: `aws detective reject-invitation`
- boto3: `reject_invitation` (client `detective`)
- IAM actions: `detective:RejectInvitation`

Request (`RejectInvitationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph to reject the invitation to.<br>The member account's current member status in the behavior graph must be `INVITED`. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartInvestigation`

- Detective investigations lets you investigate IAM users and IAM roles using indicators of compromise. An indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with a high level of confidence) identify malicious activity or a security incident. `StartInvestigation` initiates an investigation on an entity in a behavior graph.
- HTTP: `POST /investigations/startInvestigation` (success 200)
- CLI: `aws detective start-investigation`
- boto3: `start_investigation` (client `detective`)
- IAM actions: `detective:StartInvestigation`

Request (`StartInvestigationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The Amazon Resource Name (ARN) of the behavior graph. |
| `EntityArn` | string | body | yes | pattern `^arn:` | The unique Amazon Resource Name (ARN) of the IAM user and IAM role. |
| `ScopeStartTime` | timestamp | body | yes |  | The data and time when the investigation began. The value is an UTC ISO8601 formatted string. For example, `2021-08-18T16:35:56.284Z`. |
| `ScopeEndTime` | timestamp | body | yes |  | The data and time when the investigation ended. The value is an UTC ISO8601 formatted string. For example, `2021-08-18T16:35:56.284Z`. |

Response (`StartInvestigationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InvestigationId` | string | body | length 21..21; pattern `^[0-9]+$` | The investigation ID of the investigation report. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartMonitoringMember`

- Sends a request to enable data ingest for a member account that has a status of `ACCEPTED_BUT_DISABLED`.<br>For valid member accounts, the status is updated as follows.<br>- If Detective enabled the member account, then the new status is `ENABLED`.<br>- If Detective cannot enable the member account, the status remains `ACCEPTED_BUT_DISABLED`.
- HTTP: `POST /graph/member/monitoringstate` (success 200)
- CLI: `aws detective start-monitoring-member`
- boto3: `start_monitoring_member` (client `detective`)
- IAM actions: `detective:StartMonitoringMember`

Request (`StartMonitoringMemberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph. |
| `AccountId` | string | body | yes | length 12..12; pattern `^[0-9]+$` | The account ID of the member account to try to enable.<br>The account must be an invited member account with a status of `ACCEPTED_BUT_DISABLED`. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Applies tag values to a behavior graph.
- HTTP: `POST /tags/{ResourceArn}` (success 204)
- CLI: `aws detective tag-resource`
- boto3: `tag_resource` (client `detective`)
- IAM actions: `detective:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph to assign the tags to. |
| `Tags` | map<string, string> | body | yes | length 1..50 | The tags to assign to the behavior graph. You can add up to 50 tags. For each tag, you provide the tag key and the tag value. Each tag key can contain up to 128 characters. Each tag value can contain up to 256 characters. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from a behavior graph.
- HTTP: `DELETE /tags/{ResourceArn}` (success 204)
- CLI: `aws detective untag-resource`
- boto3: `untag_resource` (client `detective`)
- IAM actions: `detective:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph to remove the tags from. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | The tag keys of the tags to remove from the behavior graph. You can remove up to 50 tags at a time. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateDatasourcePackages`

- Starts a data source package for the Detective behavior graph.
- HTTP: `POST /graph/datasources/update` (success 200)
- CLI: `aws detective update-datasource-packages`
- boto3: `update_datasource_packages` (client `detective`)
- IAM actions: `detective:UpdateDatasourcePackages`

Request (`UpdateDatasourcePackagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph. |
| `DatasourcePackages` | list<[DatasourcePackage](shapes-1.md#datasourcepackage)> | body | yes | length 1..25 | The data source package to start for the behavior graph. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateInvestigationState`

- Updates the state of an investigation.
- HTTP: `POST /investigations/updateInvestigationState` (success 200)
- CLI: `aws detective update-investigation-state`
- boto3: `update_investigation_state` (client `detective`)
- IAM actions: `detective:UpdateInvestigationState`

Request (`UpdateInvestigationStateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The Amazon Resource Name (ARN) of the behavior graph. |
| `InvestigationId` | string | body | yes | length 21..21; pattern `^[0-9]+$` | The investigation ID of the investigation report. |
| `State` | [State](shapes-1.md#state) | body | yes |  | The current state of the investigation. An archived investigation indicates you have completed reviewing the investigation. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateOrganizationConfiguration`

- Updates the configuration for the Organizations integration in the current Region. Can only be called by the Detective administrator account for the organization.
- HTTP: `POST /orgs/updateOrganizationConfiguration` (success 200)
- CLI: `aws detective update-organization-configuration`
- boto3: `update_organization_configuration` (client `detective`)
- IAM actions: `detective:UpdateOrganizationConfiguration`

Request (`UpdateOrganizationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GraphArn` | string | body | yes | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the organization behavior graph. |
| `AutoEnable` | boolean | body | no | model default `false` | Indicates whether to automatically enable new organization accounts as member accounts in the organization behavior graph. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/detective/service/2018-10-26/detective-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_detective.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/detective/2018-10-26/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/detective/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
