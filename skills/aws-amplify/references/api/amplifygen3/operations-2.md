---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/amplifygen3/service/2025-09-18/amplifygen3-2025-09-18.json
---

# AWS Amplify Gen 3 operations (amplifygen3) (part 2/2)

## Signature / Usage

Operations of `amplifygen3` (sdkId `AmplifyGen3`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListEnvironments`, built from the `smithy.api#http` trait; no values or body.

```http
GET /apps/{AppName}/environments HTTP/1.1
```

## Options / Props

### `ListEnvironments`

- Returns a list of the environments for a Gen 3 app.
- HTTP: `GET /apps/{AppName}/environments`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_environments` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListEnvironments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Environments`, pageSize `MaxResults`
- Read-only

Request (`ListEnvironmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |

Response (`ListEnvironmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Environments` | list<[EnvironmentSummary](shapes-2.md#environmentsummary)> | body |  | The environments. |
| `NextToken` | string | body | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListGitBranches`

- Lists the branches of a repository. The AWS Management Console uses this operation to show the branches that you can choose from when you create an app.
- HTTP: `GET /git-connections/git-branches`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_git_branches` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListGitBranches`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Branches`, pageSize `MaxResults`
- Read-only

Request (`ListGitBranchesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Provider` | [GitProvider](shapes-1.md#gitprovider) | query `provider` | yes |  | The Git provider. |
| `Owner` | string | query `owner` | yes | length 1..255 | The account that the Git connection is for. The value depends on the provider:<br>- For GitHub, specify the user or organization name.<br>- For GitLab, specify the user name.<br>To get this value, call ListGitConnections. |
| `RepositoryName` | string | query `repositoryName` | no | length 1..255 | The name of the repository, which is the last segment of RepositoryPath. |
| `RepositoryPath` | string | query `repositoryPath` | yes | length 1..1024 | The full path of the repository in the Git provider, for example my-org/my-app. GitLab paths can include subgroups, for example my-group/subgroup/my-app. To get this value, call ListRepositories. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`ListGitBranchesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Branches` | list<[GitBranchSummary](shapes-1.md#gitbranchsummary)> | body |  | The branches of the repository. |
| `NextToken` | string | body | length 1..2000 | The token to use in the next request to get the next page of results. This value is absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`GitConnectionDisconnectedException`](shapes-1.md#gitconnectiondisconnectedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListGitConnections`

- Lists the GitHub and GitLab accounts that are connected to your AWS account in this Region.
- HTTP: `GET /git-connections/connections`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_git_connections` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListGitConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `GitConnections`, pageSize `MaxResults`
- Read-only

Request (`ListGitConnectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`ListGitConnectionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GitConnections` | list<[GitConnectionSummary](shapes-1.md#gitconnectionsummary)> | body |  | The connected Git provider accounts. |
| `NextToken` | string | body | length 1..2000 | The token to use in the next request to get the next page of results. This value is absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListIntegrationConfigurations`

- Returns a list of the integration configurations in the account.
- HTTP: `GET /integration-configurations`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_integration_configurations` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListIntegrationConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IntegrationConfigurations`, pageSize `MaxResults`
- Read-only

Request (`ListIntegrationConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`ListIntegrationConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IntegrationConfigurations` | list<[IntegrationConfigurationSummary](shapes-2.md#integrationconfigurationsummary)> | body |  | The integration configurations. |
| `NextToken` | string | body | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListIntegrationConnections`

- Returns a list of the integration connections.
- HTTP: `GET /integration-connections`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_integration_connections` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListIntegrationConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IntegrationConnections`, pageSize `MaxResults`
- Read-only

Request (`ListIntegrationConnectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IntegrationArn` | string | query `integrationArn` | no | length 1..2048 | The Amazon Resource Name (ARN) of the integration. |
| `EnvironmentArn` | string | query `environmentArn` | no | length 1..512 | The Amazon Resource Name (ARN) of the environment. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`ListIntegrationConnectionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IntegrationConnections` | list<[IntegrationConnectionSummary](shapes-1.md#integrationconnectionsummary)> | body |  | The integration connections. |
| `NextToken` | string | body | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListIntegrationTypes`

- Returns a list of the available integrations.
- HTTP: `GET /integration-types`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_integration_types` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListIntegrationTypes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IntegrationTypes`, pageSize `MaxResults`
- Read-only

Request (`ListIntegrationTypesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of integration types to return in one page. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | A pagination token returned from a previous request. |

Response (`ListIntegrationTypesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IntegrationTypes` | list<[IntegrationType](shapes-1.md#integrationtype)> | body |  | The available integration types. |
| `NextToken` | string | body | length 1..2000 | A pagination token to retrieve the next page of results. Absent on the last page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListNetworkConnectors`

- Returns a list of the network connectors.
- HTTP: `GET /network-connectors`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_network_connectors` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListNetworkConnectors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NetworkConnectors`, pageSize `MaxResults`
- Read-only

Request (`ListNetworkConnectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StatusFilter` | [NetworkConnectorStatus](shapes-1.md#networkconnectorstatus) | query `status` | no |  | Filters the results to network connectors with the specified status. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`ListNetworkConnectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkConnectors` | list<[NetworkConnectorSummary](shapes-1.md#networkconnectorsummary)> | body |  | The network connectors. |
| `NextToken` | string | body | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPlanViolations`

- List the violations preventing an account to change flat rate plans. An empty list means the account already fits the target plan. If you allow the ListPlanViolations permission for your account, any requestor can see all project names that violate a downgrade from all Regions.
- HTTP: `GET /violations`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_plan_violations` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListPlanViolations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Violations`, pageSize `MaxResults`
- Read-only

Request (`ListPlanViolationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TargetPlan` | [PlanTier](shapes-1.md#plantier) | query `targetPlan` | yes |  | The plan to check the account's resources against. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of violations to return in one page. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | A pagination token returned from a previous request. |

Response (`ListPlanViolationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Violations` | list<[PlanViolation](shapes-2.md#planviolation)> | body | length ..20 | The reasons the account's resources do not fit the target plan. Empty when the account fits the target plan |
| `NextToken` | string | body | length 1..2000 | A pagination token to retrieve the next page of results. Absent on the last page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListRepositories`

- Lists the repositories that a Git connection can access. For GitHub, these are the repositories that you granted to the app installation. For GitLab, these are the projects that you're a member of, with the most recently active first. The AWS Management Console uses this operation to show the repositories that you can choose from when you create an app.
- HTTP: `GET /git-connections/repositories`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_repositories` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListRepositories`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Repositories`, pageSize `MaxResults`
- Read-only

Request (`ListRepositoriesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Provider` | [GitProvider](shapes-1.md#gitprovider) | query `provider` | yes |  | The Git provider. |
| `Owner` | string | query `owner` | yes | length 1..255 | The account that the Git connection is for. The value depends on the provider:<br>- For GitHub, specify the user or organization name.<br>- For GitLab, specify the user name.<br>To get this value, call ListGitConnections. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`ListRepositoriesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Repositories` | list<[RepositorySummary](shapes-2.md#repositorysummary)> | body |  | The repositories that the connection can access. |
| `NextToken` | string | body | length 1..2000 | The token to use in the next request to get the next page of results. This value is absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`GitConnectionDisconnectedException`](shapes-1.md#gitconnectiondisconnectedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListSourceUploads`

- Returns a list of the source uploads in the account.
- HTTP: `GET /source-uploads`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_source_uploads` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListSourceUploads`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SourceUploads`, pageSize `MaxResults`
- Read-only

Request (`ListSourceUploadsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Response (`ListSourceUploadsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SourceUploads` | list<[SourceUploadSummary](shapes-2.md#sourceuploadsummary)> | body |  | The source uploads. |
| `NextToken` | string | body | length 1..2000 | The pagination token returned in a previous response, used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTagsForResource`

- Returns the tags for an Amplify resource.
- HTTP: `GET /tags/{resourceArn}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_tags_for_resource` (client `amplifygen3`)
- IAM actions: `amplifygen3:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..512 | The Amazon Resource Name (ARN) of the resource to list the tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | The tags for the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutEnvironmentVariables`

- Updates environment variables for an environment of a Gen 3 app.
- HTTP: `PUT /apps/{AppName}/environments/{EnvironmentName}/environment-variables`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `put_environment_variables` (client `amplifygen3`)
- IAM actions: `amplifygen3:PutEnvironmentVariables`
- Idempotent

Request (`PutEnvironmentVariablesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `EnvironmentVariables` | list<[EnvironmentVariableInput](shapes-1.md#environmentvariableinput)> | body | yes | length 1.. | The environment variables. |

Response (`PutEnvironmentVariablesResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutIdentityProviderConfig`

- Updates the identity provider configuration for a Gen 3 app.
- HTTP: `PUT /apps/{AppName}/identity-provider-config`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `put_identity_provider_config` (client `amplifygen3`)
- IAM actions: `amplifygen3:PutIdentityProviderConfig`
- Idempotent

Request (`PutIdentityProviderConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `IdentityProviderName` | string | body | yes | length 1..64; pattern `^[a-zA-Z][a-zA-Z0-9_-]*$` | The name of the identity provider. |
| `IdentityProviderConfig` | [IdentityProviderConfigRequest](shapes-1.md#identityproviderconfigrequest) | body | yes |  | The identity provider configuration. |
| `ClientToken` | string | body | no | length 1..64 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`PutIdentityProviderConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [IdentityProviderStatus](shapes-1.md#identityproviderstatus) | body |  | The status of the identity provider configuration. |
| `StatusReason` | string | body |  | The reason for the status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ResetCache`

- Removes cached content for a deployment of an environment by cache tag.
- HTTP: `POST /runtime/reset-cache` (success 202)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `reset_cache` (client `amplifygen3`)
- IAM actions: `amplifygen3:ResetCache`
- Idempotent

Request (`ResetCacheInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | body | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | body | yes | length 1..40 | The name of the environment. |
| `DeploymentId` | string | body | yes | length 10..10; pattern `^[a-z0-9]{10}$` | The ID of the deployment. |
| `CacheTags` | list<string> | body | yes | length 1..128 | The cache tags that identify the content to remove. |

Response (`ResetCacheOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RestoreBranch`

- Restores the data of the production branch to a point in time in a new branch of the Production environment. The production branch isn't changed, and no deployment uses the new branch. The name of the new branch is production- followed by the restore time in seconds since the epoch. The restore runs asynchronously. To connect to the new branch, call GetBranch with the returned branch ARN until it returns a DatabaseConnection. When you no longer need the branch, delete it with DeleteBranch. A request to restore to the same time as an earlier request returns the branch that the earlier request created.
- HTTP: `POST /branches/restore`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `restore_branch` (client `amplifygen3`)
- IAM actions: `amplifygen3:RestoreBranch`
- Idempotent

Request (`RestoreBranchRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BranchArn` | string | body | yes | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The Amazon Resource Name (ARN) of the production branch of the Production environment. Other branches can't be restored. |
| `RestoreToTime` | timestamp | body | yes |  | The point in time to restore the production branch to. The time must be within the window that GetRestoreWindow returns and can't be in the future. Fractions of a second are ignored. |

Response (`RestoreBranchResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BranchArn` | string | body | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The Amazon Resource Name (ARN) of the new branch that contains the restored data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ResumeBackend`

- Resumes the paused backend of an app by restoring its database from a snapshot. The resume runs asynchronously. Call GetApp until the backend status is READY. You can resume only a backend that is PAUSED or PAUSING. For any other status, the request fails with a ConflictException. The operation isn't idempotent: repeating the request after the backend is RESUMING or READY fails with a ConflictException. A backend that was paused because a database reached its storage limit can't be resumed until the plan covers the size of the database or the database is deleted. A backend that used its plan's monthly allowance can't be resumed until the plan is upgraded or the allowance resets at the start of the next month (UTC). In both cases, the request fails with a ConflictException. If the account already has the maximum number of backends and the resume needs a new backend, the request fails with a ServiceQuotaExceededException.
- HTTP: `POST /apps/{AppName}/backend/resume`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `resume_backend` (client `amplifygen3`)
- IAM actions: `amplifygen3:ResumeBackend`

Request (`ResumeBackendRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |

Response (`ResumeBackendResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [BackendStatus](shapes-1.md#backendstatus) | body |  | The status of the backend after the request. The status is RESUMING, or PAUSING if a pause is still in progress. In that case, the resume starts after the pause finishes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RevokeApiKey`

- Revokes an API key for a branch. A revoked key has a status of INACTIVE and is rejected. You can't reactivate a revoked key, and Amplify doesn't create a replacement key. Revoking a key that is already revoked succeeds and leaves the key INACTIVE.
- HTTP: `POST /branches/api-keys/{ApiKeyId}/revoke`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `revoke_api_key` (client `amplifygen3`)
- IAM actions: `amplifygen3:RevokeApiKey`
- Idempotent

Request (`RevokeApiKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BranchArn` | string | body | yes | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The Amazon Resource Name (ARN) of the branch that the API key belongs to. |
| `ApiKeyId` | string | uri | yes | length 1..64 | The ID of the API key to revoke. |

Response (`RevokeApiKeyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApiKeyId` | string | body | length 1..64 | The ID of the API key that was revoked. |
| `Status` | [ApiKeyStatus](shapes-1.md#apikeystatus) | body |  | The status of the API key after the request. The status is always INACTIVE. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RotateIdentityProviderSecret`

- Rotates the client secret for the identity provider configuration of a Gen 3 app.
- HTTP: `PATCH /apps/{AppName}/identity-provider-config/secret`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `rotate_identity_provider_secret` (client `amplifygen3`)
- IAM actions: `amplifygen3:RotateIdentityProviderSecret`
- Idempotent

Request (`RotateIdentityProviderSecretRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `ClientSecret` | string | body | yes | length 1..4096; sensitive | The new client secret for the identity provider. |

Response (`RotateIdentityProviderSecretResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartAuthorizationFlow`

- Starts connecting a GitHub or GitLab account to your AWS account. The returned URL opens the Git provider page where you sign in and grant access. The AWS Management Console uses this operation when you connect a Git provider account.
- HTTP: `POST /git-connections/authorization/start`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `start_authorization_flow` (client `amplifygen3`)
- IAM actions: `amplifygen3:StartAuthorizationFlow`

Request (`StartAuthorizationFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Provider` | [GitProvider](shapes-1.md#gitprovider) | body | yes |  | The Git provider. |
| `RedirectUrl` | string | body | yes |  | The AWS Management Console page to return to after authorization completes. |

Response (`StartAuthorizationFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GitProviderAuthorizationUrl` | string | body |  | The Git provider page where you sign in and grant access. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartCacheRevalidation`

- Revalidates cached content for a deployment of an environment by cache tag.
- HTTP: `POST /runtime/start-cache-revalidation` (success 202)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `start_cache_revalidation` (client `amplifygen3`)
- IAM actions: `amplifygen3:StartCacheRevalidation`
- Idempotent

Request (`StartCacheRevalidationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | body | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | body | yes | length 1..40 | The name of the environment. |
| `DeploymentId` | string | body | yes | length 10..10; pattern `^[a-z0-9]{10}$` | The ID of the deployment. |
| `CacheTags` | list<string> | body | yes | length 1..128 | The cache tags that identify the content to revalidate. |
| `ExpirationPeriodSeconds` | integer | body | no | range 0..31536000 | The period, in seconds, after which the revalidated content expires. |

Response (`StartCacheRevalidationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `TagResource`

- Adds tags to an Amplify resource.
- HTTP: `POST /tags/{resourceArn}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `tag_resource` (client `amplifygen3`)
- IAM actions: `amplifygen3:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..512 | The Amazon Resource Name (ARN) of the resource to tag. |
| `Tags` | map<string, string> | body | yes |  | The tags to add to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UntagResource`

- Removes tags from an Amplify resource.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `untag_resource` (client `amplifygen3`)
- IAM actions: `amplifygen3:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..512 | The Amazon Resource Name (ARN) of the resource to remove tags from. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | The keys of the tags to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAccessControl`

- Updates the access control configuration for an environment of a Gen 3 app.
- HTTP: `PATCH /apps/{AppName}/environments/{EnvironmentName}/access-control`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_access_control` (client `amplifygen3`)
- IAM actions: `amplifygen3:UpdateAccessControl`
- Idempotent

Request (`UpdateAccessControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `Scope` | [AccessControlScope](shapes-1.md#accesscontrolscope) | body | no |  | The scope that the access control configuration applies to. |
| `Rule` | [AccessControlRule](shapes-1.md#accesscontrolrule) | body | no |  | The rule that determines which users are granted access. |
| `ClientToken` | string | body | no | length 1..64 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`UpdateAccessControlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [AccessControlStatus](shapes-1.md#accesscontrolstatus) | body |  | The status of the access control configuration. |
| `StatusReason` | string | body |  | The reason for the status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAliasRouting`

- Updates the traffic routing for an alias of an environment.
- HTTP: `PATCH /apps/{AppName}/environments/{EnvironmentName}/aliases/{AliasName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_alias_routing` (client `amplifygen3`)
- IAM actions: `amplifygen3:UpdateAliasRouting`

Request (`UpdateAliasRoutingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `AliasName` | string | uri | yes | length 2..128; pattern `^[a-z0-9][a-z0-9-]*[a-z0-9]$` | The name of the alias. |
| `RoutingConfig` | list<[RoutingConfigEntry](shapes-2.md#routingconfigentry)> | body | yes | length 1..1 | The traffic routing configuration to apply to the alias. |
| `GradualRolloutConfig` | [GradualRolloutConfig](shapes-2.md#gradualrolloutconfig) | body | no |  | The gradual rollout settings to apply to the alias. |

Response (`UpdateAliasRoutingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GradualRolloutState` | [GradualRolloutState](shapes-2.md#gradualrolloutstate) | body |  | The current state of the gradual rollout. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateApp`

- Updates a Gen 3 app.
- HTTP: `PATCH /apps/{AppName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_app` (client `amplifygen3`)
- IAM actions: `amplifygen3:UpdateApp`

Request (`UpdateAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `SourceConfig` | [AppUpdateSourceConfigRequest](shapes-1.md#appupdatesourceconfigrequest) | body | no |  | The source configuration for the app. |
| `Web` | [AppUpdateWebConfigRequest](shapes-1.md#appupdatewebconfigrequest) | body | no |  | The web hosting settings for the app. |
| `Backend` | [AppBackendRequest](shapes-1.md#appbackendrequest) | body | no |  | The backend settings for the app. Specify this to add a backend to an app that doesn't have one. For an app that already has a backend, you can change only the migrations directory. Omit this to leave the backend unchanged. |

Response (`UpdateAppResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateDomainAssociation`

- Updates a domain association for a Gen 3 app.
- HTTP: `PATCH /apps/{AppName}/domains/{DomainName}` (success 202)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_domain_association` (client `amplifygen3`)
- IAM actions: `amplifygen3:UpdateDomainAssociation`
- Idempotent

Request (`UpdateDomainAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `DomainName` | string | uri | yes | length 4..64; pattern `^([a-z0-9]([a-z0-9-]*[a-z0-9])?\.){1,31}[a-z]{2,}$` | The fully qualified domain name. |
| `Routing` | [Routing](shapes-2.md#routing) | body | no |  | The routing configuration for the domain. |

Response (`UpdateDomainAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainStatus` | [DomainAssociationStatus](shapes-1.md#domainassociationstatus) | body |  | The status of the domain association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateEnvironment`

- Updates an environment for a Gen 3 app.
- HTTP: `PATCH /apps/{AppName}/environments/{EnvironmentName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_environment` (client `amplifygen3`)
- IAM actions: `amplifygen3:UpdateEnvironment`, `iam:PassRole`

Request (`UpdateEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AppName` | string | uri | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | uri | yes | length 1..40 | The name of the environment. |
| `EnvironmentRoleArn` | string | body | no | length 20..2048 | The Amazon Resource Name (ARN) of the IAM role for the environment. |
| `EnvironmentRolePermissionMode` | [EnvironmentRolePermissionMode](shapes-1.md#environmentrolepermissionmode) | body | no |  | The permission mode for the environment's IAM role. |
| `SourceConfig` | [EnvironmentUpdateSourceConfigRequest](shapes-1.md#environmentupdatesourceconfigrequest) | body | no |  | The source configuration for the environment. |
| `WafLogConfigs` | list<[WafLogConfigRequest](shapes-2.md#waflogconfigrequest)> | body | no | length 1..1 | A list of the environment's AWS WAF log configurations. |
| `GradualRolloutConfig` | [GradualRolloutConfig](shapes-2.md#gradualrolloutconfig) | body | no |  | The gradual rollout settings. |
| `Web` | [EnvironmentUpdateWebConfigRequest](shapes-2.md#environmentupdatewebconfigrequest) | body | no |  | The web hosting settings for the environment. |
| `Backend` | [EnvironmentUpdateBackendRequest](shapes-1.md#environmentupdatebackendrequest) | body | no |  | The backend settings for the environment. You can specify Auth and Database only when the app has a backend. An app without a backend can specify this only to turn off backend log delivery. If you omit a member, that setting is unchanged. |
| `NetworkConfig` | [EnvironmentUpdateNetworkConfigRequest](shapes-1.md#environmentupdatenetworkconfigrequest) | body | no |  | The VPC network configuration for the environment. |

Response (`UpdateEnvironmentResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateIntegrationConfiguration`

- Updates an integration configuration.
- HTTP: `PATCH /integration-configurations/{IntegrationName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_integration_configuration` (client `amplifygen3`)
- IAM actions: `amplifygen3:UpdateIntegrationConfiguration`

Request (`UpdateIntegrationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IntegrationName` | string | uri | yes | length 1..140; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the integration. |
| `IntegrationTypeId` | string | body | no | length 1..256 | The ID of the integration type. |
| `ResourceConfiguration` | [ResourceConfiguration](shapes-2.md#resourceconfiguration) | body | no |  | The resource configuration for the integration. |
| `EnvironmentVariables` | list<[IntegrationEnvironmentVariableInput](shapes-1.md#integrationenvironmentvariableinput)> | body | no | length ..50 | The environment variables. |
| `RemoveEnvironmentVariableKeys` | list<string> | body | no | length ..50 | The keys of the environment variables to remove. |

Response (`UpdateIntegrationConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateNetworkConnector`

- Updates a network connector.
- HTTP: `PATCH /network-connectors/{NetworkConnectorName}`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_network_connector` (client `amplifygen3`)
- IAM actions: `amplifygen3:UpdateNetworkConnector`, `iam:PassRole`
- Idempotent

Request (`UpdateNetworkConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NetworkConnectorName` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the network connector. |
| `SubnetIds` | list<string> | body | no | length 1..16 | The IDs of the subnets. |
| `SecurityGroupIds` | list<string> | body | no | length 1..5 | The IDs of the security groups. |
| `NetworkConnectorRoleArn` | string | body | no | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role for the network connector. |

Response (`UpdateNetworkConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [NetworkConnectorStatus](shapes-1.md#networkconnectorstatus) | body |  | The status of the network connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/amplifygen3/service/2025-09-18/amplifygen3-2025-09-18.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifygen3.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/amplifygen3/2025-09-18/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
