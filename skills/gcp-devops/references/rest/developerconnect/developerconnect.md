---
source: https://developerconnect.googleapis.com/$discovery/rest?version=v1
---

# Developer Connect API REST API (developerconnect)

## Signature / Usage

Base URL: `https://developerconnect.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `developerconnect.projects.locations.accountConnectors.create`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+parent}/accountConnectors`
- Creates a new AccountConnector in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AccountConnector`; Response: `Operation`

### `developerconnect.projects.locations.accountConnectors.delete`

- Versions: v1
- `DELETE https://developerconnect.googleapis.com/v1/{+name}`
- Deletes a single AccountConnector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `developerconnect.projects.locations.accountConnectors.fetchUserRepositories`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+accountConnector}:fetchUserRepositories`
- FetchUserRepositories returns a list of UserRepos that are available for an account connector resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `FetchUserRepositoriesResponse`

### `developerconnect.projects.locations.accountConnectors.get`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}`
- Gets details of a single AccountConnector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AccountConnector`

### `developerconnect.projects.locations.accountConnectors.list`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+parent}/accountConnectors`
- Lists AccountConnectors in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAccountConnectorsResponse`

### `developerconnect.projects.locations.accountConnectors.patch`

- Versions: v1
- `PATCH https://developerconnect.googleapis.com/v1/{+name}`
- Updates the parameters of a single AccountConnector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AccountConnector`; Response: `Operation`

### `developerconnect.projects.locations.accountConnectors.users.delete`

- Versions: v1
- `DELETE https://developerconnect.googleapis.com/v1/{+name}`
- Deletes a single User.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `developerconnect.projects.locations.accountConnectors.users.deleteSelf`

- Versions: v1
- `DELETE https://developerconnect.googleapis.com/v1/{+name}/users:deleteSelf`
- Delete the User based on the user credentials.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `developerconnect.projects.locations.accountConnectors.users.fetchAccessToken`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+accountConnector}/users:fetchAccessToken`
- Fetches OAuth access token based on end user credentials.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `FetchAccessTokenRequest`; Response: `FetchAccessTokenResponse`

### `developerconnect.projects.locations.accountConnectors.users.fetchSelf`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}/users:fetchSelf`
- Fetch the User based on the user credentials.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `User`

### `developerconnect.projects.locations.accountConnectors.users.finishOAuthFlow`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+accountConnector}/users:finishOAuthFlow`
- Finishes OAuth flow for an account connector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `FinishOAuthResponse`

### `developerconnect.projects.locations.accountConnectors.users.list`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+parent}/users`
- Lists Users in the parent `projects/{projectsId}/locations/{locationsId}/accountConnectors/{accountConnectorsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListUsersResponse`

### `developerconnect.projects.locations.accountConnectors.users.startOAuthFlow`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+accountConnector}/users:startOAuthFlow`
- Starts OAuth flow for an account connector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `StartOAuthResponse`

### `developerconnect.projects.locations.connections.create`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+parent}/connections`
- Creates a new Connection in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: `Connection`; Response: `Operation`

### `developerconnect.projects.locations.connections.delete`

- Versions: v1
- `DELETE https://developerconnect.googleapis.com/v1/{+name}`
- Deletes a single Connection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `developerconnect.projects.locations.connections.fetchGitHubInstallations`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+connection}:fetchGitHubInstallations`
- FetchGitHubInstallations returns the list of GitHub Installations that are available to be added to a Connection. For github.com, only installations accessible to the authorizer token are returned. For GitHub Enterprise, all installations are returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `FetchGitHubInstallationsResponse`

### `developerconnect.projects.locations.connections.fetchLinkableGitRepositories`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+connection}:fetchLinkableGitRepositories`
- FetchLinkableGitRepositories returns a list of git repositories from an SCM that are available to be added to a Connection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `FetchLinkableGitRepositoriesResponse`

### `developerconnect.projects.locations.connections.get`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}`
- Gets details of a single Connection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Connection`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.addPullRequestComment`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+name}:addPullRequestComment`
- Add a comment to a Pull Request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: `AddGitRepositoryLinkPullRequestCommentRequest`; Response: `PullRequestComment`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.addPullRequestReviewComment`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+name}:addPullRequestReviewComment`
- Add a review comment (inline on diff) to a Pull Request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: `AddGitRepositoryLinkPullRequestReviewCommentRequest`; Response: `PullRequestReviewComment`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.create`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+parent}/gitRepositoryLinks`
- Creates a GitRepositoryLink. Upon linking a Git Repository, Developer Connect will configure the Git Repository to send webhook events to Developer Connect. Connections that use Firebase GitHub Application will have events forwarded to the Firebase service. Connections that use Gemini Code Assist will have events forwarded to Gemini Code Assist service. All other Connections will have events forwarded to Cloud Build.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: `GitRepositoryLink`; Response: `Operation`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.delete`

- Versions: v1
- `DELETE https://developerconnect.googleapis.com/v1/{+name}`
- Deletes a single GitRepositoryLink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.diffCommit`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}:diffCommit`
- Diff commits for a GitRepositoryLink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-only`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: —; Response: `DiffGitRepositoryLinkCommitResponse`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchCommit`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}:fetchCommit`
- Fetch Commit details from a Git repository link.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-only`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: —; Response: `FetchGitRepositoryLinkCommitResponse`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchCommitList`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}:fetchCommitList`
- Fetch a list of Commits from a Git repository link.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-only`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: —; Response: `FetchGitRepositoryLinkCommitListResponse`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchFileBlame`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}:fetchFileBlame`
- Fetches blame information for a file or line range in a file.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-only`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: —; Response: `FetchGitRepositoryLinkFileBlameResponse`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchGitRefs`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+gitRepositoryLink}:fetchGitRefs`
- Fetch the list of branches or tags for a given repository.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `FetchGitRefsResponse`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchPullRequest`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}:fetchPullRequest`
- Fetch Pull Request details from a Git repository link.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-only`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: —; Response: `PullRequest`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchPullRequestList`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}:fetchPullRequestList`
- Fetches a list of Pull Requests from the remote repository.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-only`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: —; Response: `FetchGitRepositoryLinkPullRequestListResponse`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchReadToken`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+gitRepositoryLink}:fetchReadToken`
- Fetches read token of a given gitRepositoryLink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `FetchReadTokenRequest`; Response: `FetchReadTokenResponse`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchReadWriteToken`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+gitRepositoryLink}:fetchReadWriteToken`
- Fetches read/write token of a given gitRepositoryLink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `FetchReadWriteTokenRequest`; Response: `FetchReadWriteTokenResponse`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.get`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}`
- Gets details of a single GitRepositoryLink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GitRepositoryLink`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.list`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+parent}/gitRepositoryLinks`
- Lists GitRepositoryLinks in the parent `projects/{projectsId}/locations/{locationsId}/connections/{connectionsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-only`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: —; Response: `ListGitRepositoryLinksResponse`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.modifyPullRequest`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+name}:modifyPullRequest`
- Modifies a Pull Request in the remote SCM repository associated with a GitRepositoryLink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: `ModifyGitRepositoryLinkPullRequestRequest`; Response: `PullRequest`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.openPullRequest`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+name}:openPullRequest`
- Opens a Pull Request in the remote SCM repository associated with a GitRepositoryLink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: `OpenGitRepositoryLinkPullRequestRequest`; Response: `PullRequest`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.processBitbucketCloudWebhook`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+name}:processBitbucketCloudWebhook`
- ProcessBitbucketCloudWebhook is called by the external Bitbucket Cloud instances for notifying events.
- Request: `ProcessBitbucketCloudWebhookRequest`; Response: `Empty`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.processBitbucketDataCenterWebhook`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+name}:processBitbucketDataCenterWebhook`
- ProcessBitbucketDataCenterWebhook is called by the external Bitbucket Data Center instances for notifying events.
- Request: `ProcessBitbucketDataCenterWebhookRequest`; Response: `Empty`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.processGitLabEnterpriseWebhook`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+name}:processGitLabEnterpriseWebhook`
- ProcessGitLabEnterpriseWebhook is called by the external GitLab Enterprise instances for notifying events.
- Request: `ProcessGitLabEnterpriseWebhookRequest`; Response: `Empty`

### `developerconnect.projects.locations.connections.gitRepositoryLinks.processGitLabWebhook`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+name}:processGitLabWebhook`
- ProcessGitLabWebhook is called by the GitLab.com for notifying events.
- Request: `ProcessGitLabWebhookRequest`; Response: `Empty`

### `developerconnect.projects.locations.connections.list`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+parent}/connections`
- Lists Connections in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-only`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: —; Response: `ListConnectionsResponse`

### `developerconnect.projects.locations.connections.patch`

- Versions: v1
- `PATCH https://developerconnect.googleapis.com/v1/{+name}`
- Updates the parameters of a single Connection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Connection`; Response: `Operation`

### `developerconnect.projects.locations.connections.processGitHubEnterpriseWebhook`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+parent}/connections:processGitHubEnterpriseWebhook`
- ProcessGitHubEnterpriseWebhook is called by the external GitHub Enterprise instances for notifying events.
- Request: `ProcessGitHubEnterpriseWebhookRequest`; Response: `Empty`

### `developerconnect.projects.locations.get`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `developerconnect.projects.locations.insightsConfigs.create`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+parent}/insightsConfigs`
- Creates a new InsightsConfig in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `InsightsConfig`; Response: `Operation`

### `developerconnect.projects.locations.insightsConfigs.delete`

- Versions: v1
- `DELETE https://developerconnect.googleapis.com/v1/{+name}`
- Deletes a single Insight.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `developerconnect.projects.locations.insightsConfigs.deploymentEvents.get`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}`
- Gets a single Deployment Event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `DeploymentEvent`

### `developerconnect.projects.locations.insightsConfigs.deploymentEvents.list`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+parent}/deploymentEvents`
- Lists Deployment Events in a given insights config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListDeploymentEventsResponse`

### `developerconnect.projects.locations.insightsConfigs.get`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}`
- Gets details of a single Insight.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `InsightsConfig`

### `developerconnect.projects.locations.insightsConfigs.list`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+parent}/insightsConfigs`
- Lists InsightsConfigs in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListInsightsConfigsResponse`

### `developerconnect.projects.locations.insightsConfigs.patch`

- Versions: v1
- `PATCH https://developerconnect.googleapis.com/v1/{+name}`
- Updates the parameters of a single InsightsConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `InsightsConfig`; Response: `Operation`

### `developerconnect.projects.locations.list`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `developerconnect.projects.locations.operations.cancel`

- Versions: v1
- `POST https://developerconnect.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: `CancelOperationRequest`; Response: `Empty`

### `developerconnect.projects.locations.operations.delete`

- Versions: v1
- `DELETE https://developerconnect.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: —; Response: `Empty`

### `developerconnect.projects.locations.operations.get`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-only`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: —; Response: `Operation`

### `developerconnect.projects.locations.operations.list`

- Versions: v1
- `GET https://developerconnect.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/developerconnect.read-only`, `https://www.googleapis.com/auth/developerconnect.read-write`
- Request: —; Response: `ListOperationsResponse`

### Example request

Generated from the Discovery entry of `developerconnect.projects.locations.accountConnectors.fetchUserRepositories` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/accountConnectors/ACCOUNT_CONNECTOR:fetchUserRepositories HTTP/1.1
Host: developerconnect.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `developerconnect.projects.locations.accountConnectors.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Location resource name as the account_connector’s parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `accountConnectorId` | query | string | yes | Required. The ID to use for the AccountConnector, which will become the final component of the AccountConnector's resource name. Its format should adhere to https://google.aip.dev/122#resource-id-segments Names must be unique per-project per-location. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validate the request, but do not actually post it. |

### `developerconnect.projects.locations.accountConnectors.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/accountConnectors/{accountConnectorsId}`. |
| `etag` | query | string | no | Optional. The current etag of the AccountConnectorn. If an etag is provided and does not match the current etag of the AccountConnector, deletion will be blocked and an ABORTED error will be returned. |
| `force` | query | boolean | no | Optional. If set to true, any Users from this AccountConnector will also be deleted. (Otherwise, the request will only work if the AccountConnector has no Users.) |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validate the request, but do not actually post it. |

### `developerconnect.projects.locations.accountConnectors.fetchUserRepositories` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `accountConnector` | path | string | yes | Required. The name of the Account Connector resource in the format: `projects/*/locations/*/accountConnectors/*`. |
| `pageSize` | query | integer (int32) | no | Optional. Number of results to return in the list. Defaults to 20. |
| `pageToken` | query | string | no | Optional. Page start. In the REST JSON response the field is `nextPageToken` (`FetchUserRepositoriesResponse`); pass its value as `pageToken`. |
| `repository` | query | string | no | Optional. The name of the repository. When specified, only the UserRepository with this name will be returned if the repository is accessible under this Account Connector for the calling user. |

### `developerconnect.projects.locations.accountConnectors.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/accountConnectors/{accountConnectorsId}`. |

### `developerconnect.projects.locations.accountConnectors.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListAccountConnectorsRequest Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListAccountConnectorsResponse`); pass its value as `pageToken`. |

### `developerconnect.projects.locations.accountConnectors.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the accountConnector, in the format `projects/{project}/locations/{location}/accountConnectors/{account_connector_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/accountConnectors/{accountConnectorsId}`. |
| `allowMissing` | query | boolean | no | Optional. If set to true, and the accountConnector is not found a new accountConnector will be created. In this situation `update_mask` is ignored. The creation will succeed only if the input accountConnector has all the necessary |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to be updated. |
| `validateOnly` | query | boolean | no | Optional. If set, validate the request, but do not actually post it. |

### `developerconnect.projects.locations.accountConnectors.users.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/accountConnectors/{accountConnectorsId}/users/{usersId}`. |
| `etag` | query | string | no | Optional. This checksum is computed by the server based on the value of other fields, and may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validate the request, but do not actually post it. |

### `developerconnect.projects.locations.accountConnectors.users.deleteSelf` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the AccountConnector resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/accountConnectors/{accountConnectorsId}`. |

### `developerconnect.projects.locations.accountConnectors.users.fetchAccessToken` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `accountConnector` | path | string | yes | Required. The resource name of the AccountConnector in the format `projects/*/locations/*/accountConnectors/*`. |

### `developerconnect.projects.locations.accountConnectors.users.fetchSelf` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the AccountConnector resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/accountConnectors/{accountConnectorsId}`. |

### `developerconnect.projects.locations.accountConnectors.users.finishOAuthFlow` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `accountConnector` | path | string | yes | Required. The resource name of the AccountConnector in the format `projects/*/locations/*/accountConnectors/*`. |
| `googleOauthParams.scopes` | query | repeated string | conditional | Required. The scopes returned by Google OAuth flow. |
| `googleOauthParams.ticket` | query | string | conditional | Required. The ticket to be used for post processing the callback from Google OAuth flow. |
| `googleOauthParams.versionInfo` | query | string | no | Optional. The version info returned by Google OAuth flow. |
| `oauthParams.code` | query | string | conditional | Required. The code to be used for getting the token from SCM provider. |
| `oauthParams.ticket` | query | string | conditional | Required. The ticket to be used for post processing the callback from SCM provider. |

### `developerconnect.projects.locations.accountConnectors.users.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListUsersRequest Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/accountConnectors/{accountConnectorsId}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListUsersResponse`); pass its value as `pageToken`. |

### `developerconnect.projects.locations.accountConnectors.users.startOAuthFlow` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `accountConnector` | path | string | yes | Required. The resource name of the AccountConnector in the format `projects/*/locations/*/accountConnectors/*`. |

### `developerconnect.projects.locations.connections.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `connectionId` | query | string | yes | Required. The ID to use for the connection, which becomes the final component of the connection's resource name. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validate the request, but do not actually post it. |

### `developerconnect.projects.locations.connections.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connections/{connectionsId}`. |
| `etag` | query | string | no | Optional. The current etag of the Connection. If an etag is provided and does not match the current etag of the Connection, deletion will be blocked and an ABORTED error will be returned. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validate the request, but do not actually post it. |

### `developerconnect.projects.locations.connections.fetchGitHubInstallations` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `connection` | path | string | yes | Required. The resource name of the connection in the format `projects/*/locations/*/connections/*`. |

### `developerconnect.projects.locations.connections.fetchLinkableGitRepositories` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `connection` | path | string | yes | Required. The name of the Connection. Format: `projects/*/locations/*/connections/*`. |
| `pageSize` | query | integer (int32) | no | Optional. Number of results to return in the list. Defaults to 20. |
| `pageToken` | query | string | no | Optional. Page start. In the REST JSON response the field is `nextPageToken` (`FetchLinkableGitRepositoriesResponse`); pass its value as `pageToken`. |

### `developerconnect.projects.locations.connections.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connections/{connectionsId}`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.addPullRequestComment` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the GitRepositoryLink in the format `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.addPullRequestReviewComment` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the GitRepositoryLink in the format `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connections/{connectionsId}`. |
| `gitRepositoryLinkId` | query | string | yes | Required. The ID to use for the repository, which will become the final component of the repository's resource name. This ID should be unique in the connection. Allows alphanumeric characters and any of -.\_~%!$&'()\*+,;=@. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validate the request, but do not actually post it. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connections/{connectionsId}/gitRepositoryLinks/{gitRepositoryLinksId}`. |
| `etag` | query | string | no | Optional. This checksum is computed by the server based on the value of other fields, and may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validate the request, but do not actually post it. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.diffCommit` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the GitRepositoryLink in the format `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |
| `baseSha` | query | string | yes | Required. The base commit SHA or ref. |
| `headSha` | query | string | yes | Required. The head commit SHA or ref. |
| `pathFilters` | query | repeated string | no | Optional. Path patterns or exact paths to filter returned files. When `path_filters` is specified, `FileDiff.patch` is populated for all matching files (use `["**"]` to include patches for all changed files). When `path_filters` is omitted or empty, the full list of `FileDiff` is returned without patch diffs (`FileDiff.patch` is empty). |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchCommit` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the GitRepositoryLink in the format `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |
| `commitSha` | query | string | yes | Required. The commit SHA, or symbolic revision (for example, branch name, tag, or Git reference). |
| `pathFilters` | query | repeated string | no | Optional. Path patterns or exact paths to filter returned files (only applicable in `FULL` view). When `path_filters` is specified, `FileDiff.patch` is populated for all matching files (use `["**"]` to include patches for all changed files). When `path_filters` is omitted or empty, the full list of `FileDiff` is returned without patch diffs (`FileDiff.patch` is empty). |
| `view` | query | string enum | no | Optional. The level of commit details to return in the response. Defaults to `FULL` if unspecified. In `FULL` view, `files` metadata (paths and statuses) are returned; `path_filters` must also be specified to populate line patch hunks. Values: `COMMIT_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchCommitList` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the GitRepositoryLink in the format `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |
| `pageSize` | query | integer (int32) | no | Optional. Number of results to return in the list. Default is 50. Max is 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `FetchGitRepositoryLinkCommitList` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `FetchGitRepositoryLinkCommitList` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`FetchGitRepositoryLinkCommitListResponse`); pass its value as `pageToken`. |
| `ref` | query | string | no | Optional. The commit SHA, or symbolic revision (for example, branch name, tag, or Git reference) from which to start listing commits. |
| `view` | query | string enum | no | Optional. The level of commit details to return in the response. Only `BASIC` is supported; `FULL` returns `INVALID_ARGUMENT`. Defaults to `BASIC` if unspecified. Use `FetchGitRepositoryLinkCommit` to get file diffs for a single commit. Values: `COMMIT_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. `COMMIT_VIEW_UNSPECIFIED` defaults to `BASIC`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchFileBlame` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the GitRepositoryLink in the format `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |
| `firstLine` | query | integer (int32) | no | Optional. The 1-indexed starting line number of the range to blame (inclusive). If not specified, blame begins at line 1. |
| `lastLine` | query | integer (int32) | no | Optional. The 1-indexed ending line number of the range to blame (inclusive). If not specified, blame extends to the end of the file. |
| `path` | query | string | yes | Required. The file path within the repository. |
| `ref` | query | string | yes | Required. The SCM commit SHA, or symbolic revision (for example, branch name, tag) from which to fetch the blame. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchGitRefs` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `gitRepositoryLink` | path | string | yes | Required. The resource name of GitRepositoryLink in the format `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |
| `pageSize` | query | integer (int32) | no | Optional. Number of results to return in the list. Default to 20. |
| `pageToken` | query | string | no | Optional. Page start. In the REST JSON response the field is `nextPageToken` (`FetchGitRefsResponse`); pass its value as `pageToken`. |
| `refType` | query | string enum | yes | Required. Type of refs to fetch. Values: `REF_TYPE_UNSPECIFIED`, `TAG`, `BRANCH`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchPullRequest` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the GitRepositoryLink in the format `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |
| `pullRequestId` | query | string | yes | Required. The ID of the Pull Request. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchPullRequestList` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The GitRepositoryLink resource name in the format `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |
| `filter` | query | string | no | Optional. A filter expression that filters the pull requests returned in the response. Only a single equality comparison on `state` is supported, for example `state = "OPEN"`. Supported values are `OPEN`, `CLOSED`, and `MERGED`. `DECLINED` is only supported for SCM providers that support declining pull requests, and returns `INVALID_ARGUMENT` for GitHub, GitHub Enterprise, GitLab, and GitLab Enterprise. Other values or expressions return `INVALID_ARGUMENT`. Defaults to `state = "OPEN"` if unspecified. |
| `pageSize` | query | integer (int32) | no | Optional. Number of results to return in the list. Default is 20. Max is 100. A page may contain fewer than `page_size` results even when more results are available; use `next_page_token` to check for more pages. In the REST JSON response the field is `nextPageToken` (`FetchGitRepositoryLinkPullRequestListResponse`). |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `FetchGitRepositoryLinkPullRequestList` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`FetchGitRepositoryLinkPullRequestListResponse`); pass its value as `pageToken`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchReadToken` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `gitRepositoryLink` | path | string | yes | Required. The resource name of the gitRepositoryLink in the format `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.fetchReadWriteToken` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `gitRepositoryLink` | path | string | yes | Required. The resource name of the gitRepositoryLink in the format `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connections/{connectionsId}/gitRepositoryLinks/{gitRepositoryLinksId}`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListGitRepositoryLinksRequest. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connections/{connectionsId}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListGitRepositoryLinksResponse`); pass its value as `pageToken`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.modifyPullRequest` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The GitRepositoryLink resource name in the format `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.openPullRequest` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The GitRepositoryLink resource name in the format `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.processBitbucketCloudWebhook` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The GitRepositoryLink where the webhook will be received. Format: `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.processBitbucketDataCenterWebhook` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The GitRepositoryLink where the webhook will be received. Format: `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.processGitLabEnterpriseWebhook` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The GitRepositoryLink resource where the webhook will be received. Format: `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |

### `developerconnect.projects.locations.connections.gitRepositoryLinks.processGitLabWebhook` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The GitRepositoryLink resource where the webhook will be received. Format: `projects/*/locations/*/connections/*/gitRepositoryLinks/*`. |

### `developerconnect.projects.locations.connections.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListConnectionsRequest Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListConnectionsResponse`); pass its value as `pageToken`. |

### `developerconnect.projects.locations.connections.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the connection, in the format `projects/{project}/locations/{location}/connections/{connection_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connections/{connectionsId}`. |
| `allowMissing` | query | boolean | no | Optional. If set to true, and the connection is not found a new connection will be created. In this situation `update_mask` is ignored. The creation will succeed only if the input connection has all the necessary information (e.g a github_config with both user_oauth_token and installation_id properties). |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the Connection resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |
| `validateOnly` | query | boolean | no | Optional. If set, validate the request, but do not actually post it. |

### `developerconnect.projects.locations.connections.processGitHubEnterpriseWebhook` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project and location where the webhook will be received. Format: `projects/*/locations/*`. |

### `developerconnect.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `developerconnect.projects.locations.insightsConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `insightsConfigId` | query | string | yes | Required. ID of the requesting InsightsConfig. |
| `validateOnly` | query | boolean | no | Optional. If set, validate the request, but do not actually post it. |

### `developerconnect.projects.locations.insightsConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Value for parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/insightsConfigs/{insightsConfigsId}`. |
| `etag` | query | string | no | Optional. This checksum is computed by the server based on the value of other fields, and may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validate the request, but do not actually post it. |

### `developerconnect.projects.locations.insightsConfigs.deploymentEvents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the deployment event to retrieve. Format: projects/{project}/locations/{location}/insightsConfigs/{insights_config}/deploymentEvents/{uuid} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/insightsConfigs/{insightsConfigsId}/deploymentEvents/{deploymentEventsId}`. |

### `developerconnect.projects.locations.insightsConfigs.deploymentEvents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent insights config that owns this collection of deployment events. Format: projects/{project}/locations/{location}/insightsConfigs/{insights_config} |
| `filter` | query | string | no | Optional. Filter expression that matches a subset of the DeploymentEvents. https://google.aip.dev/160. |
| `orderBy` | query | string | no | Optional. Field to use to order the list of DeploymentEvents. Expects AIP-132 format "field_name asc" or "field_name desc", e.g. "deploy_time desc" Supported fields for ordering are: deploy_time, update_time. Currently, only sorting by a single field is supported. If this field is not provided, the list will be sorted by "deploy_time desc". For more details on the ordering syntax, see https://google.aip.dev/132#ordering. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of deployment events to return. The service may return fewer than this value. If unspecified, at most 50 deployment events will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListDeploymentEvents` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListDeploymentEvents` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListDeploymentEventsResponse`); pass its value as `pageToken`. |

### `developerconnect.projects.locations.insightsConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/insightsConfigs/{insightsConfigsId}`. |

### `developerconnect.projects.locations.insightsConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListInsightsConfigsRequest. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filtering results. See https://google.aip.dev/160 for more details. Filter string, adhering to the rules in https://google.aip.dev/160. List only InsightsConfigs matching the filter. If filter is empty, all InsightsConfigs are listed. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListInsightsConfigsResponse`); pass its value as `pageToken`. |

### `developerconnect.projects.locations.insightsConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the InsightsConfig. Format: projects/{project}/locations/{location}/insightsConfigs/{insightsConfig} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/insightsConfigs/{insightsConfigsId}`. |
| `allowMissing` | query | boolean | no | Optional. If set to true, and the insightsConfig is not found a new insightsConfig will be created. In this situation `update_mask` is ignored. The creation will succeed only if the input insightsConfig has all the necessary information (e.g a github_config with both user_oauth_token and installation_id properties). |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validate the request, but do not actually post it. |

### `developerconnect.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `developerconnect.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `developerconnect.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `developerconnect.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `developerconnect.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

## Notes

- Generated from the Discovery document(s) v1 of `developerconnect` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/developerconnect.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/developerconnect.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/developerconnect/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `developerconnect.projects.locations.accountConnectors.users.list` is "Lists Users in a given project, location, and account_connector.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/accountConnectors/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `developerconnect.projects.locations.connections.gitRepositoryLinks.list` is "Lists GitRepositoryLinks in a given project, location, and connection.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/connections/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Regional endpoints: the Discovery document (`developerconnect` v1, revision 20261202) also lists 45 endpoints of the form `https://developerconnect.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://developerconnect.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://developerconnect.africa-south1.rep.googleapis.com/`) and keep the path.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- The `view` parameter of `fetchCommit` says it defaults to `FULL` if unspecified; the enum text shared with the other `view` parameters (`COMMIT_VIEW_UNSPECIFIED` defaults to `BASIC`) is omitted there because it contradicts that description.
- Source: https://developerconnect.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
