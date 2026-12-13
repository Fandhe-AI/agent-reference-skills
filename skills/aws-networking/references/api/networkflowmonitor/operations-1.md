---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkflowmonitor/service/2023-04-19/networkflowmonitor-2023-04-19.json
---

# Network Flow Monitor operations (networkflowmonitor)

## Signature / Usage

Operations of `networkflowmonitor` (sdkId `NetworkFlowMonitor`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateMonitor`, built from the `smithy.api#http` trait; no values or body.

```http
POST /monitors HTTP/1.1
```

## Options / Props

### `CreateMonitor`

- Create a monitor for specific network flows between local and remote resources, so that you can monitor network performance for one or several of your workloads. For each monitor, Network Flow Monitor publishes detailed end-to-end performance metrics and a network health indicator (NHI) that informs you whether there were Amazon Web Services network issues for one or more of the network flows tracked by a monitor, during a time period that you choose.
- HTTP: `POST /monitors`
- CLI: `aws networkflowmonitor create-monitor`
- boto3: `create_monitor` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:CreateMonitor`, `networkflowmonitor:TagResource`
- Idempotent

Request (`CreateMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | body | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `localResources` | list<[MonitorLocalResource](shapes-1.md#monitorlocalresource)> | body | yes | length 1.. | The local resources to monitor. A local resource in a workload is the location of the host, or hosts, where the Network Flow Monitor agent is installed. For example, if a workload consists of an interaction between a web service and a backend database (for example, Amazon Dynamo DB), the subnet with the EC2 instance that hosts the web service, which also runs the agent, is the local resource.<br>Be aware that all local resources must belong to the current Region. |
| `remoteResources` | list<[MonitorRemoteResource](shapes-1.md#monitorremoteresource)> | body | no |  | The remote resources to monitor. A remote resource is the other endpoint in the bi-directional flow of a workload, with a local resource. For example, Amazon Dynamo DB can be a remote resource.<br>When you specify remote resources, be aware that specific combinations of resources are allowed and others are not, including the following constraints:<br>- All remote resources that you specify must all belong to a single Region.<br>- If you specify Amazon Web Services services as remote resources, any other remote resources that you specify must be in the current Region.<br>- When you specify a remote resource for another Region, you can only specify the `Region` resource type. You cannot specify a subnet, VPC, or Availability Zone in another Region.<br>- If you leave the `RemoteResources` parameter empty, the monitor will include all network flows that terminate in the current Region. |
| `scopeArn` | string | body | yes | length 20..2048; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the scope for the monitor. |
| `clientToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique, case-sensitive string of up to 64 ASCII characters that you specify to make an idempotent API request. Don't reuse the same client token for other API requests. |
| `tags` | map<string, string> | body | no | length 0..200 | The tags for a monitor. You can add a maximum of 200 tags. |

Response (`CreateMonitorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `monitorArn` | string | body | length 20..512; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the monitor. |
| `monitorName` | string | body | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `monitorStatus` | [MonitorStatus](shapes-1.md#monitorstatus) | body |  | The status of a monitor. The status can be one of the following<br>- `PENDING`: The monitor is in the process of being created.<br>- `ACTIVE`: The monitor is active.<br>- `INACTIVE`: The monitor is inactive.<br>- `ERROR`: Monitor creation failed due to an error.<br>- `DELETING`: The monitor is in the process of being deleted. |
| `localResources` | list<[MonitorLocalResource](shapes-1.md#monitorlocalresource)> | body |  | The local resources to monitor. A local resource in a workload is the location of hosts where the Network Flow Monitor agent is installed. |
| `remoteResources` | list<[MonitorRemoteResource](shapes-1.md#monitorremoteresource)> | body |  | The remote resources to monitor. A remote resource is the other endpoint specified for the network flow of a workload, with a local resource. For example, Amazon Dynamo DB can be a remote resource. |
| `createdAt` | timestamp | body |  | The date and time when the monitor was created. |
| `modifiedAt` | timestamp | body |  | The last date and time that the monitor was modified. |
| `tags` | map<string, string> | body | length 0..200 | The tags for a monitor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreatePerformanceMonitor`

- Create a performance monitor to monitor the traffic of the Amazon Virtual Private Clouds (VPCs) that you specify as targets, to determine whether the Amazon Web Services network is causing issues for your workloads. With a performance monitor, you can identify network degradation across paths between Availability Zones and across Amazon Web Services Regions.
- HTTP: `POST /performance-monitors` (success 201)
- CLI: `aws networkflowmonitor create-performance-monitor`
- boto3: `create_performance_monitor` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:CreatePerformanceMonitor`, `networkflowmonitor:TagResource`
- Idempotent

Request (`CreatePerformanceMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | body | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the performance monitor. |
| `scopeArn` | string | body | no | length 20..2048; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the scope for the performance monitor. |
| `targets` | list<[PerformanceMonitorTarget](shapes-1.md#performancemonitortarget)> | body | yes | length 1..100 | The resources to monitor. Each target identifies a resource, currently a VPC, for which you can track network performance. For a VPC, specify the VPC ARN. |
| `clientToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique, case-sensitive string of up to 64 ASCII characters that you specify to make an idempotent API request. If the token matches a previous request, the service ignores the request without returning an error. Don't reuse the same client token for other API requests. |
| `tags` | map<string, string> | body | no | length 0..200 | The tags for a performance monitor. You can add a maximum of 200 tags. |

Response (`CreatePerformanceMonitorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `monitorArn` | string | body | length 20..512; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the performance monitor. |
| `monitorName` | string | body | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the performance monitor. |
| `monitorStatus` | [MonitorStatus](shapes-1.md#monitorstatus) | body |  | The status of a performance monitor. The status can be one of the following<br>- `PENDING`: The performance monitor is in the process of being created.<br>- `ACTIVE`: The performance monitor is active.<br>- `INACTIVE`: The performance monitor is inactive.<br>- `ERROR`: The performance monitor can't be created or updated.<br>- `DELETING`: The performance monitor is in the process of being deleted. |
| `monitorType` | [PerformanceMonitorType](shapes-1.md#performancemonitortype) | body |  | The type of resource that you monitor determines the type of the performance monitor. |
| `targets` | list<[PerformanceMonitorTarget](shapes-1.md#performancemonitortarget)> | body |  | The resources that the performance monitor tracks network performance for. |
| `createdAt` | timestamp | body |  | The date and time when the performance monitor was created. |
| `modifiedAt` | timestamp | body |  | The date and time when the performance monitor was last modified. |
| `tags` | map<string, string> | body | length 0..200 | The tags for a performance monitor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateScope`

- In Network Flow Monitor, you specify a scope for the service to generate metrics for. By using the scope, Network Flow Monitor can generate a topology of all the resources to measure performance metrics for. When you create a scope, you enable permissions for Network Flow Monitor.<br>A scope is a Region-account pair or multiple Region-account pairs. Network Flow Monitor uses your scope to determine all the resources (the topology) where Network Flow Monitor will gather network flow performance metrics for you. To provide performance metrics, Network Flow Monitor uses the data that is sent by the Network Flow Monitor agents you install on the resources.<br>To define the Region-account pairs for your scope, the Network Flow Monitor API uses the following constucts, which allow for future flexibility in defining scopes:<br>- Targets, which are arrays of targetResources.<br>- Target resources, which are Region-targetIdentifier pairs.<br>- Target identifiers, made up of a targetID (currently always an account ID) and a targetType (currently always an account).
- HTTP: `POST /scopes`
- CLI: `aws networkflowmonitor create-scope`
- boto3: `create_scope` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:CreateScope`, `networkflowmonitor:TagResource`
- Idempotent

Request (`CreateScopeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targets` | list<[TargetResource](shapes-1.md#targetresource)> | body | yes | length 1..1000 | The targets to define the scope to be monitored. A target is an array of targetResources, which are currently Region-account pairs, defined by targetResource constructs. |
| `clientToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique, case-sensitive string of up to 64 ASCII characters that you specify to make an idempotent API request. Don't reuse the same client token for other API requests. |
| `tags` | map<string, string> | body | no | length 0..200 | The tags for a scope. You can add a maximum of 200 tags. |

Response (`CreateScopeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scopeId` | string | body |  | The identifier for the scope that includes the resources you want to get metrics for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account. |
| `status` | [ScopeStatus](shapes-1.md#scopestatus) | body |  | The status for a scope. The status can be one of the following: `SUCCEEDED`, `IN_PROGRESS`, `FAILED`, `DEACTIVATING`, or `DEACTIVATED`.<br>A status of `DEACTIVATING` means that you've requested a scope to be deactivated and Network Flow Monitor is in the process of deactivating the scope. A status of `DEACTIVATED` means that the deactivating process is complete. |
| `scopeArn` | string | body | length 20..2048; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the scope. |
| `tags` | map<string, string> | body | length 0..200 | The tags for a scope. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteMonitor`

- Deletes a monitor in Network Flow Monitor.
- HTTP: `DELETE /monitors/{monitorName}`
- CLI: `aws networkflowmonitor delete-monitor`
- boto3: `delete_monitor` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:DeleteMonitor`
- Idempotent

Request (`DeleteMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor to delete. |

Response (`DeleteMonitorOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePerformanceMonitor`

- Delete a performance monitor. Network Flow Monitor stops tracking network performance for the resources that the monitor included.
- HTTP: `DELETE /performance-monitors/{monitorName}` (success 204)
- CLI: `aws networkflowmonitor delete-performance-monitor`
- boto3: `delete_performance_monitor` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:DeletePerformanceMonitor`
- Idempotent

Request (`DeletePerformanceMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the performance monitor. |

Response (`DeletePerformanceMonitorOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteScope`

- Deletes a scope that has been defined.
- HTTP: `DELETE /scopes/{scopeId}`
- CLI: `aws networkflowmonitor delete-scope`
- boto3: `delete_scope` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:DeleteScope`
- Idempotent

Request (`DeleteScopeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeId` | string | uri | yes |  | The identifier for the scope that includes the resources you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account. |

Response (`DeleteScopeOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMonitor`

- Gets information about a monitor in Network Flow Monitor based on a monitor name. The information returned includes the Amazon Resource Name (ARN), create time, modified time, resources included in the monitor, and status information.
- HTTP: `GET /monitors/{monitorName}`
- CLI: `aws networkflowmonitor get-monitor`
- boto3: `get_monitor` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:GetMonitor`
- Read-only

Request (`GetMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |

Response (`GetMonitorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `monitorArn` | string | body | length 20..512; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the monitor. |
| `monitorName` | string | body | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `monitorStatus` | [MonitorStatus](shapes-1.md#monitorstatus) | body |  | The status of a monitor. The status can be one of the following<br>- `PENDING`: The monitor is in the process of being created.<br>- `ACTIVE`: The monitor is active.<br>- `INACTIVE`: The monitor is inactive.<br>- `ERROR`: Monitor creation failed due to an error.<br>- `DELETING`: The monitor is in the process of being deleted. |
| `localResources` | list<[MonitorLocalResource](shapes-1.md#monitorlocalresource)> | body |  | The local resources to monitor. A local resource in a workload is the location of the hosts where the Network Flow Monitor agent is installed. |
| `remoteResources` | list<[MonitorRemoteResource](shapes-1.md#monitorremoteresource)> | body |  | The remote resources to monitor. A remote resource is the other endpoint specified for the network flow of a workload, with a local resource. For example, Amazon Dynamo DB can be a remote resource. |
| `createdAt` | timestamp | body |  | The date and time when the monitor was created. |
| `modifiedAt` | timestamp | body |  | The date and time when the monitor was last modified. |
| `tags` | map<string, string> | body | length 0..200 | The tags for a monitor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMonitorScopeSuggestions`

- Returns the accounts that are sending traffic to, or receiving traffic from, resources in a monitor, but that aren't included in the monitoring scope for the monitor. By adding the suggested accounts to your scope, you enable Network Flow Monitor to resolve the network paths for that traffic.
- HTTP: `GET /monitor-scope-suggestions`
- CLI: `aws networkflowmonitor get-monitor-scope-suggestions`
- boto3: `get_monitor_scope_suggestions` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:GetMonitorScopeSuggestions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `accountsToAdd`
- Read-only

Request (`GetMonitorScopeSuggestionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorArn` | string | query `monitorArn` | yes | length 20..512; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the monitor that you want to return scope suggestions for. |
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The number of query results that you want to return with this call. |
| `nextToken` | string | query `nextToken` | no |  | The token for the next set of results. You receive this token from a previous call. |

Response (`GetMonitorScopeSuggestionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [ScopeCoverageStatus](shapes-1.md#scopecoveragestatus) | body |  | The coverage status of the monitoring scope for the monitor. The status can be one of the following<br>- `COMPLETE`: The scope includes every account that sends traffic to, or receives traffic from, resources in the monitor.<br>- `INCOMPLETE`: There are accounts that you can add to the scope.<br>- `PENDING`: Network Flow Monitor is determining the coverage of the scope.<br>- `STALE`: The coverage of the scope was last determined too long ago to be current. |
| `accountsToAdd` | list<[AccountToAdd](shapes-1.md#accounttoadd)> | body |  | The accounts that you can add to the monitoring scope, so that Network Flow Monitor can resolve the network paths for traffic to and from resources in those accounts. |
| `nextToken` | string | body |  | The token for the next set of results. You receive this token from a previous call. |
| `updatedAt` | timestamp | body |  | The date and time when Network Flow Monitor last determined the coverage of the monitoring scope. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPerformanceMonitor`

- Returns information about a performance monitor, including the resources that it monitors, its status, and the tags for the monitor.
- HTTP: `GET /performance-monitors/{monitorName}`
- CLI: `aws networkflowmonitor get-performance-monitor`
- boto3: `get_performance_monitor` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:GetPerformanceMonitor`
- Read-only

Request (`GetPerformanceMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the performance monitor. |

Response (`GetPerformanceMonitorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `monitorArn` | string | body | length 20..512; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the performance monitor. |
| `monitorName` | string | body | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the performance monitor. |
| `monitorStatus` | [MonitorStatus](shapes-1.md#monitorstatus) | body |  | The status of a performance monitor. The status can be one of the following<br>- `PENDING`: The performance monitor is in the process of being created.<br>- `ACTIVE`: The performance monitor is active.<br>- `INACTIVE`: The performance monitor is inactive.<br>- `ERROR`: The performance monitor can't be created or updated.<br>- `DELETING`: The performance monitor is in the process of being deleted. |
| `monitorType` | [PerformanceMonitorType](shapes-1.md#performancemonitortype) | body |  | The type of resource that you monitor determines the type of the performance monitor. |
| `targets` | list<[PerformanceMonitorTarget](shapes-1.md#performancemonitortarget)> | body |  | The resources that the performance monitor tracks network performance for. |
| `createdAt` | timestamp | body |  | The date and time when the performance monitor was created. |
| `modifiedAt` | timestamp | body |  | The date and time when the performance monitor was last modified. |
| `tags` | map<string, string> | body | length 0..200 | The tags for a performance monitor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetQueryResultsMonitorTopContributors`

- Return the data for a query with the Network Flow Monitor query interface. You specify the query that you want to return results for by providing a query ID and a monitor name. This query returns the top contributors for a specific monitor.<br>Create a query ID for this call by calling the corresponding API call to start the query, `StartQueryMonitorTopContributors`. Use the scope ID that was returned for your account by `CreateScope`.<br>Top contributors in Network Flow Monitor are network flows with the highest values for a specific metric type. Top contributors can be across all workload insights, for a given scope, or for a specific monitor. Use the applicable call for the top contributors that you want to be returned.
- HTTP: `GET /monitors/{monitorName}/topContributorsQueries/{queryId}/results`
- CLI: `aws networkflowmonitor get-query-results-monitor-top-contributors`
- boto3: `get_query_results_monitor_top_contributors` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:GetQueryResultsMonitorTopContributors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `topContributors`
- Read-only

Request (`GetQueryResultsMonitorTopContributorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `queryId` | string | uri | yes |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to create a query. |
| `nextToken` | string | query `nextToken` | no |  | The token for the next set of results. You receive this token from a previous call. |
| `maxResults` | integer | query `maxResults` | no |  | The number of query results that you want to return with this call. |

Response (`GetQueryResultsMonitorTopContributorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `unit` | [MetricUnit](shapes-1.md#metricunit) | body |  | The units for a metric returned by the query. |
| `topContributors` | list<[MonitorTopContributorsRow](shapes-1.md#monitortopcontributorsrow)> | body |  | The top contributor network flows overall for a specific metric type, for example, the number of retransmissions. |
| `nextToken` | string | body |  | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetQueryResultsPerformanceMonitor`

- Returns the results of a query for the Network Flow Monitor query interface, for a specified query ID and performance monitor. This call returns the top paths for a performance monitor.<br>Create a query with [StartQueryPerformanceMonitor](https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_StartQueryPerformanceMonitor.html), and then use the query ID with this call to return the results.
- HTTP: `GET /performance-monitors/{monitorName}/queries/{queryId}/results`
- CLI: `aws networkflowmonitor get-query-results-performance-monitor`
- boto3: `get_query_results_performance_monitor` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:GetQueryResultsPerformanceMonitor`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `data`
- Read-only

Request (`GetQueryResultsPerformanceMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the performance monitor. |
| `queryId` | string | uri | yes |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to start a query. |
| `nextToken` | string | query `nextToken` | no |  | The token for the next set of results. You receive this token from a previous call. |
| `maxResults` | integer | query `maxResults` | no | range 1..500 | The number of query results that you want to return with this call. |

Response (`GetQueryResultsPerformanceMonitorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `fields` | list<[QueryField](shapes-1.md#queryfield)> | body |  | The columns that the query returns, in the order that the values for each row appear in `data`. |
| `data` | list<list<string>> | body |  | The results of the query. Each row contains the values for the columns that `fields` describes, in the same order. |
| `nextToken` | string | body |  | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetQueryResultsWorkloadInsightsTopContributors`

- Return the data for a query with the Network Flow Monitor query interface. You specify the query that you want to return results for by providing a query ID and a monitor name.<br>This query returns the top contributors for a scope for workload insights. Workload insights provide a high level view of network flow performance data collected by agents. To return the data for the top contributors, see `GetQueryResultsWorkloadInsightsTopContributorsData`.<br>Create a query ID for this call by calling the corresponding API call to start the query, `StartQueryWorkloadInsightsTopContributors`. Use the scope ID that was returned for your account by `CreateScope`.<br>Top contributors in Network Flow Monitor are network flows with the highest values for a specific metric type. Top contributors can be across all workload insights, for a given scope, or for a specific monitor. Use the applicable call for the top contributors that you want to be returned.
- HTTP: `GET /workloadInsights/{scopeId}/topContributorsQueries/{queryId}/results`
- CLI: `aws networkflowmonitor get-query-results-workload-insights-top-contributors`
- boto3: `get_query_results_workload_insights_top_contributors` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:GetQueryResultsWorkloadInsightsTopContributors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `topContributors`
- Read-only

Request (`GetQueryResultsWorkloadInsightsTopContributorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeId` | string | uri | yes |  | The identifier for the scope that includes the resources you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account. |
| `queryId` | string | uri | yes |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to create a query. |
| `nextToken` | string | query `nextToken` | no |  | The token for the next set of results. You receive this token from a previous call. |
| `maxResults` | integer | query `maxResults` | no |  | The number of query results that you want to return with this call. |

Response (`GetQueryResultsWorkloadInsightsTopContributorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `topContributors` | list<[WorkloadInsightsTopContributorsRow](shapes-1.md#workloadinsightstopcontributorsrow)> | body |  | The top contributor network flows overall for a specific metric type, for example, the number of retransmissions. |
| `nextToken` | string | body |  | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetQueryResultsWorkloadInsightsTopContributorsData`

- Return the data for a query with the Network Flow Monitor query interface. Specify the query that you want to return results for by providing a query ID and a scope ID.<br>This query returns the data for top contributors for workload insights for a specific scope. Workload insights provide a high level view of network flow performance data collected by agents for a scope. To return just the top contributors, see `GetQueryResultsWorkloadInsightsTopContributors`.<br>Create a query ID for this call by calling the corresponding API call to start the query, `StartQueryWorkloadInsightsTopContributorsData`. Use the scope ID that was returned for your account by `CreateScope`.<br>Top contributors in Network Flow Monitor are network flows with the highest values for a specific metric type. Top contributors can be across all workload insights, for a given scope, or for a specific monitor. Use the applicable call for the top contributors that you want to be returned.<br>The top contributor network flows overall are for a specific metric type, for example, the number of retransmissions.
- HTTP: `GET /workloadInsights/{scopeId}/topContributorsDataQueries/{queryId}/results`
- CLI: `aws networkflowmonitor get-query-results-workload-insights-top-contributors-data`
- boto3: `get_query_results_workload_insights_top_contributors_data` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:GetQueryResultsWorkloadInsightsTopContributorsData`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `datapoints`
- Read-only

Request (`GetQueryResultsWorkloadInsightsTopContributorsDataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeId` | string | uri | yes |  | The identifier for the scope that includes the resources you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account. |
| `queryId` | string | uri | yes |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to create a query. |
| `nextToken` | string | query `nextToken` | no |  | The token for the next set of results. You receive this token from a previous call. |
| `maxResults` | integer | query `maxResults` | no |  | The number of query results that you want to return with this call. |

Response (`GetQueryResultsWorkloadInsightsTopContributorsDataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `unit` | [MetricUnit](shapes-1.md#metricunit) | body |  | The units for a metric returned by the query. |
| `datapoints` | list<[WorkloadInsightsTopContributorsDataPoint](shapes-1.md#workloadinsightstopcontributorsdatapoint)> | body |  | The datapoints returned by the query. |
| `nextToken` | string | body |  | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetQueryStatusMonitorTopContributors`

- Returns the current status of a query for the Network Flow Monitor query interface, for a specified query ID and monitor. This call returns the query status for the top contributors for a monitor.<br>When you create a query, use this call to check the status of the query to make sure that it has has `SUCCEEDED` before you review the results. Use the same query ID that you used for the corresponding API call to start (create) the query, `StartQueryMonitorTopContributors`.<br>When you run a query, use this call to check the status of the query to make sure that the query has `SUCCEEDED` before you review the results.
- HTTP: `GET /monitors/{monitorName}/topContributorsQueries/{queryId}/status`
- CLI: `aws networkflowmonitor get-query-status-monitor-top-contributors`
- boto3: `get_query_status_monitor_top_contributors` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:GetQueryStatusMonitorTopContributors`
- Read-only

Request (`GetQueryStatusMonitorTopContributorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `queryId` | string | uri | yes |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to start a query. |

Response (`GetQueryStatusMonitorTopContributorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [QueryStatus](shapes-1.md#querystatus) | body |  | When you run a query, use this call to check the status of the query to make sure that the query has `SUCCEEDED` before you review the results.<br>- `QUEUED`: The query is scheduled to run.<br>- `RUNNING`: The query is in progress but not complete.<br>- `SUCCEEDED`: The query completed sucessfully.<br>- `FAILED`: The query failed due to an error.<br>- `CANCELED`: The query was canceled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetQueryStatusPerformanceMonitor`

- Returns the current status of a query for the Network Flow Monitor query interface, for a specified query ID and performance monitor. This call returns the query status for the top paths for a performance monitor.<br>When you run a query, use this call to check the status of the query to make sure that the query has `SUCCEEDED` before you review the results. Use the same query ID that you used for the corresponding API call to start (create) the query, `StartQueryPerformanceMonitor`.
- HTTP: `GET /performance-monitors/{monitorName}/queries/{queryId}/status`
- CLI: `aws networkflowmonitor get-query-status-performance-monitor`
- boto3: `get_query_status_performance_monitor` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:GetQueryStatusPerformanceMonitor`
- Read-only

Request (`GetQueryStatusPerformanceMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the performance monitor. |
| `queryId` | string | uri | yes |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to start a query. |

Response (`GetQueryStatusPerformanceMonitorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [QueryStatus](shapes-1.md#querystatus) | body |  | When you run a query, use this call to check the status of the query to make sure that the query has `SUCCEEDED` before you review the results.<br>- `QUEUED`: The query is scheduled to run.<br>- `RUNNING`: The query is in progress but not complete.<br>- `SUCCEEDED`: The query completed successfully.<br>- `FAILED`: The query failed due to an error.<br>- `CANCELED`: The query was canceled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetQueryStatusWorkloadInsightsTopContributors`

- Return the data for a query with the Network Flow Monitor query interface. Specify the query that you want to return results for by providing a query ID and a monitor name. This query returns the top contributors for workload insights.<br>When you start a query, use this call to check the status of the query to make sure that it has has `SUCCEEDED` before you review the results. Use the same query ID that you used for the corresponding API call to start the query, `StartQueryWorkloadInsightsTopContributors`.<br>Top contributors in Network Flow Monitor are network flows with the highest values for a specific metric type. Top contributors can be across all workload insights, for a given scope, or for a specific monitor. Use the applicable call for the top contributors that you want to be returned.
- HTTP: `GET /workloadInsights/{scopeId}/topContributorsQueries/{queryId}/status`
- CLI: `aws networkflowmonitor get-query-status-workload-insights-top-contributors`
- boto3: `get_query_status_workload_insights_top_contributors` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:GetQueryStatusWorkloadInsightsTopContributors`
- Read-only

Request (`GetQueryStatusWorkloadInsightsTopContributorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeId` | string | uri | yes |  | The identifier for the scope that includes the resources you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account. |
| `queryId` | string | uri | yes |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to start a query. |

Response (`GetQueryStatusWorkloadInsightsTopContributorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [QueryStatus](shapes-1.md#querystatus) | body |  | When you run a query, use this call to check the status of the query to make sure that the query has `SUCCEEDED` before you review the results.<br>- `QUEUED`: The query is scheduled to run.<br>- `RUNNING`: The query is in progress but not complete.<br>- `SUCCEEDED`: The query completed sucessfully.<br>- `FAILED`: The query failed due to an error.<br>- `CANCELED`: The query was canceled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetQueryStatusWorkloadInsightsTopContributorsData`

- Returns the current status of a query for the Network Flow Monitor query interface, for a specified query ID and monitor. This call returns the query status for the top contributors data for workload insights.<br>When you start a query, use this call to check the status of the query to make sure that it has has `SUCCEEDED` before you review the results. Use the same query ID that you used for the corresponding API call to start the query, `StartQueryWorkloadInsightsTopContributorsData`.<br>Top contributors in Network Flow Monitor are network flows with the highest values for a specific metric type. Top contributors can be across all workload insights, for a given scope, or for a specific monitor. Use the applicable call for the top contributors that you want to be returned.<br>The top contributor network flows overall are for a specific metric type, for example, the number of retransmissions.
- HTTP: `GET /workloadInsights/{scopeId}/topContributorsDataQueries/{queryId}/status`
- CLI: `aws networkflowmonitor get-query-status-workload-insights-top-contributors-data`
- boto3: `get_query_status_workload_insights_top_contributors_data` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:GetQueryStatusWorkloadInsightsTopContributorsData`
- Read-only

Request (`GetQueryStatusWorkloadInsightsTopContributorsDataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeId` | string | uri | yes |  | The identifier for the scope that includes the resources you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account. A scope ID is returned from a `CreateScope` API call. |
| `queryId` | string | uri | yes |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to start a query. |

Response (`GetQueryStatusWorkloadInsightsTopContributorsDataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [QueryStatus](shapes-1.md#querystatus) | body |  | The status of a query for top contributors data.<br>- `QUEUED`: The query is scheduled to run.<br>- `RUNNING`: The query is in progress but not complete.<br>- `SUCCEEDED`: The query completed sucessfully.<br>- `FAILED`: The query failed due to an error.<br>- `CANCELED`: The query was canceled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetScope`

- Gets information about a scope, including the name, status, tags, and target details. The scope in Network Flow Monitor is an account.
- HTTP: `GET /scopes/{scopeId}`
- CLI: `aws networkflowmonitor get-scope`
- boto3: `get_scope` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:GetScope`
- Read-only

Request (`GetScopeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeId` | string | uri | yes | length 1.. | The identifier for the scope that includes the resources you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account. A scope ID is returned from a `CreateScope` API call. |

Response (`GetScopeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scopeId` | string | body |  | The identifier for the scope that includes the resources you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account. A scope ID is returned from a `CreateScope` API call. |
| `status` | [ScopeStatus](shapes-1.md#scopestatus) | body |  | The status for a scope. The status can be one of the following: `SUCCEEDED`, `IN_PROGRESS`, `FAILED`, `DEACTIVATING`, or `DEACTIVATED`.<br>A status of `DEACTIVATING` means that you've requested a scope to be deactivated and Network Flow Monitor is in the process of deactivating the scope. A status of `DEACTIVATED` means that the deactivating process is complete. |
| `scopeArn` | string | body | length 20..2048; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the scope. |
| `targets` | list<[TargetResource](shapes-1.md#targetresource)> | body |  | The targets to define the scope to be monitored. A target is an array of targetResources, which are currently Region-account pairs, defined by targetResource constructs. |
| `tags` | map<string, string> | body | length 0..200 | The tags for a scope. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListMonitors`

- List all monitors in an account. Optionally, you can list only monitors that have a specific status, by using the `STATUS` parameter.
- HTTP: `GET /monitors`
- CLI: `aws networkflowmonitor list-monitors`
- boto3: `list_monitors` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:ListMonitors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `monitors`
- Read-only

Request (`ListMonitorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | The token for the next set of results. You receive this token from a previous call. |
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The number of query results that you want to return with this call. |
| `monitorStatus` | [MonitorStatus](shapes-1.md#monitorstatus) | query `monitorStatus` | no |  | The status of a monitor. The status can be one of the following<br>- `PENDING`: The monitor is in the process of being created.<br>- `ACTIVE`: The monitor is active.<br>- `INACTIVE`: The monitor is inactive.<br>- `ERROR`: Monitor creation failed due to an error.<br>- `DELETING`: The monitor is in the process of being deleted. |

Response (`ListMonitorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `monitors` | list<[MonitorSummary](shapes-1.md#monitorsummary)> | body |  | The monitors that are in an account. |
| `nextToken` | string | body |  | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPerformanceMonitors`

- Returns a list of the performance monitors in an account. You can optionally return only the monitors that have a specific status or type.<br>Results are paginated. Use the `nextToken` parameter to return additional results.
- HTTP: `GET /performance-monitors`
- CLI: `aws networkflowmonitor list-performance-monitors`
- boto3: `list_performance_monitors` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:ListPerformanceMonitors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `monitors`
- Read-only

Request (`ListPerformanceMonitorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | The token for the next set of results. You receive this token from a previous call. |
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The number of performance monitors that you want to return with this call. If you don't specify a value, the default is 25. |
| `monitorStatus` | [MonitorStatus](shapes-1.md#monitorstatus) | query `monitorStatus` | no |  | The status of the performance monitors that you want to return. If you don't specify a status, Network Flow Monitor returns performance monitors with any status. |
| `monitorType` | [PerformanceMonitorType](shapes-1.md#performancemonitortype) | query `monitorType` | no |  | The type of the performance monitors that you want to return. If you don't specify a type, Network Flow Monitor returns performance monitors of any type. |

Response (`ListPerformanceMonitorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `monitors` | list<[PerformanceMonitorSummary](shapes-1.md#performancemonitorsummary)> | body |  | The performance monitors in the account. |
| `nextToken` | string | body |  | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListScopes`

- List all the scopes for an account.
- HTTP: `GET /scopes`
- CLI: `aws networkflowmonitor list-scopes`
- boto3: `list_scopes` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:ListScopes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `scopes`
- Read-only

Request (`ListScopesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | The token for the next set of results. You receive this token from a previous call. |
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The number of query results that you want to return with this call. |

Response (`ListScopesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scopes` | list<[ScopeSummary](shapes-1.md#scopesummary)> | body |  | The scopes returned by the call. |
| `nextToken` | string | body |  | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns all the tags for a resource.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws networkflowmonitor list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..200 | The tags for a resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartQueryMonitorTopContributors`

- Create a query that you can use with the Network Flow Monitor query interface to return the top contributors for a monitor. Specify the monitor that you want to create the query for.<br>The call returns a query ID that you can use with [GetQueryResultsMonitorTopContributors](https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_GetQueryResultsMonitorTopContributors.html) to run the query and return the top contributors for a specific monitor.<br>Top contributors in Network Flow Monitor are network flows with the highest values for a specific metric type. Top contributors can be across all workload insights, for a given scope, or for a specific monitor. Use the applicable APIs for the top contributors that you want to be returned.
- HTTP: `POST /monitors/{monitorName}/topContributorsQueries`
- CLI: `aws networkflowmonitor start-query-monitor-top-contributors`
- boto3: `start_query_monitor_top_contributors` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:StartQueryMonitorTopContributors`

Request (`StartQueryMonitorTopContributorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `startTime` | timestamp | body | yes |  | The timestamp that is the date and time that is the beginning of the period that you want to retrieve results for with your query. |
| `endTime` | timestamp | body | yes |  | The timestamp that is the date and time end of the period that you want to retrieve results for with your query. |
| `metricName` | [MonitorMetric](shapes-1.md#monitormetric) | body | yes |  | The metric that you want to query top contributors for. That is, you can specify a metric with this call and return the top contributor network flows, for that type of metric, for a monitor and (optionally) within a specific category, such as network flows between Availability Zones. |
| `destinationCategory` | [DestinationCategory](shapes-1.md#destinationcategory) | body | yes |  | The category that you want to query top contributors for, for a specific monitor. Destination categories can be one of the following:<br>- `INTRA_AZ`: Top contributor network flows within a single Availability Zone<br>- `INTER_AZ`: Top contributor network flows between Availability Zones<br>- `INTER_REGION`: Top contributor network flows between Regions (to the edge of another Region)<br>- `INTER_VPC`: Top contributor network flows between VPCs<br>- `AMAZON_S3`: Top contributor network flows to or from Amazon S3<br>- `AMAZON_DYNAMODB`: Top contributor network flows to or from Amazon Dynamo DB<br>- `UNCLASSIFIED`: Top contributor network flows that do not have a bucket classification |
| `limit` | integer | body | no | range 1..500 | The maximum number of top contributors to return. |

Response (`StartQueryMonitorTopContributorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `queryId` | string | body |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to start a query. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartQueryPerformanceMonitor`

- Create a query that you can use with the Network Flow Monitor query interface to return the top paths for a performance monitor. Specify the performance monitor that you want to create the query for.<br>The call returns a query ID that you can use with [GetQueryResultsPerformanceMonitor](https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_GetQueryResultsPerformanceMonitor.html) to return the results of the query.<br>Top paths in Network Flow Monitor are the network paths used by the traffic for the resources that a performance monitor tracks, ranked by impact score and then by traffic volume. Each path includes the traffic and round-trip time for the path, together with a breakdown of the subnet pairs that the path includes.
- HTTP: `POST /performance-monitors/{monitorName}/queries`
- CLI: `aws networkflowmonitor start-query-performance-monitor`
- boto3: `start_query_performance_monitor` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:StartQueryPerformanceMonitor`

Request (`StartQueryPerformanceMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the performance monitor. |
| `startTime` | timestamp | body | yes |  | The timestamp that is the date and time that is the beginning of the period that you want to retrieve results for with your query. |
| `endTime` | timestamp | body | yes |  | The timestamp that is the date and time end of the period that you want to retrieve results for with your query. |
| `queryType` | [PerformanceMonitorQueryType](shapes-1.md#performancemonitorquerytype) | body | yes |  | The type of query that you want to create. Specify `TOP_PATHS` to return the top paths for the performance monitor. |
| `filterParameters` | list<[FilterParameter](shapes-1.md#filterparameter)> | body | no | length 0..10 | The filters for the query, to return a subset of the top paths. For a `TOP_PATHS` query, you can filter on the following fields:<br>- `local_az_id`: The Availability Zone ID of the local end of a path<br>- `remote_az_id`: The Availability Zone ID of the remote end of a path<br>- `impact_level`: The impact level of a path<br>When you filter on `impact_level`, Network Flow Monitor compares the filter with the most severe impact level for the path over the time period of the query, and the traffic and round-trip time that Network Flow Monitor returns for each path still cover the full time period. Paths that have no impact data don't match an `impact_level` filter, including a `NOT_EQUALS` filter. Network Flow Monitor doesn't filter the subnet pairs within a path by impact level. |
| `limit` | integer | body | no | range 1..500 | The maximum number of top paths that you want the query to return. |

Response (`StartQueryPerformanceMonitorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `queryId` | string | body |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to start a query. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartQueryWorkloadInsightsTopContributors`

- Create a query with the Network Flow Monitor query interface that you can run to return workload insights top contributors. Specify the scope that you want to create a query for.<br>The call returns a query ID that you can use with [GetQueryResultsWorkloadInsightsTopContributors](https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_GetQueryResultsWorkloadInsightsTopContributors.html) to run the query and return the top contributors for the workload insights for a scope.<br>Top contributors in Network Flow Monitor are network flows with the highest values for a specific metric type. Top contributors can be across all workload insights, for a given scope, or for a specific monitor. Use the applicable APIs for the top contributors that you want to be returned.
- HTTP: `POST /workloadInsights/{scopeId}/topContributorsQueries`
- CLI: `aws networkflowmonitor start-query-workload-insights-top-contributors`
- boto3: `start_query_workload_insights_top_contributors` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:StartQueryWorkloadInsightsTopContributors`
- Read-only

Request (`StartQueryWorkloadInsightsTopContributorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeId` | string | uri | yes |  | The identifier for the scope that includes the resources you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account. A scope ID is returned from a `CreateScope` API call. |
| `startTime` | timestamp | body | yes |  | The timestamp that is the date and time that is the beginning of the period that you want to retrieve results for with your query. |
| `endTime` | timestamp | body | yes |  | The timestamp that is the date and time end of the period that you want to retrieve results for with your query. |
| `metricName` | [WorkloadInsightsMetric](shapes-1.md#workloadinsightsmetric) | body | yes |  | The metric that you want to query top contributors for. That is, you can specify this metric to return the top contributor network flows, for this type of metric, for a monitor and (optionally) within a specific category, such as network flows between Availability Zones. |
| `destinationCategory` | [DestinationCategory](shapes-1.md#destinationcategory) | body | yes |  | The destination category for a top contributors row. Destination categories can be one of the following:<br>- `INTRA_AZ`: Top contributor network flows within a single Availability Zone<br>- `INTER_AZ`: Top contributor network flows between Availability Zones<br>- `INTER_REGION`: Top contributor network flows between Regions (to the edge of another Region)<br>- `INTER_VPC`: Top contributor network flows between VPCs<br>- `AWS_SERVICES`: Top contributor network flows to or from Amazon Web Services services<br>- `UNCLASSIFIED`: Top contributor network flows that do not have a bucket classification |
| `limit` | integer | body | no | range 1..500 | The maximum number of top contributors to return. |

Response (`StartQueryWorkloadInsightsTopContributorsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `queryId` | string | body |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to start a query. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartQueryWorkloadInsightsTopContributorsData`

- Create a query with the Network Flow Monitor query interface that you can run to return data for workload insights top contributors. Specify the scope that you want to create a query for.<br>The call returns a query ID that you can use with [GetQueryResultsWorkloadInsightsTopContributorsData](https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_GetQueryResultsWorkloadInsightsTopContributorsData.html) to run the query and return the data for the top contributors for the workload insights for a scope.<br>Top contributors in Network Flow Monitor are network flows with the highest values for a specific metric type. Top contributors can be across all workload insights, for a given scope, or for a specific monitor. Use the applicable call for the top contributors that you want to be returned.
- HTTP: `POST /workloadInsights/{scopeId}/topContributorsDataQueries`
- CLI: `aws networkflowmonitor start-query-workload-insights-top-contributors-data`
- boto3: `start_query_workload_insights_top_contributors_data` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:StartQueryWorkloadInsightsTopContributorsData`
- Read-only

Request (`StartQueryWorkloadInsightsTopContributorsDataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeId` | string | uri | yes |  | The identifier for the scope that includes the resources you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account. |
| `startTime` | timestamp | body | yes |  | The timestamp that is the date and time that is the beginning of the period that you want to retrieve results for with your query. |
| `endTime` | timestamp | body | yes |  | The timestamp that is the date and time end of the period that you want to retrieve results for with your query. |
| `metricName` | [WorkloadInsightsMetric](shapes-1.md#workloadinsightsmetric) | body | yes |  | The metric that you want to query top contributors for. That is, you can specify this metric to return the top contributor network flows, for this type of metric, for a monitor and (optionally) within a specific category, such as network flows between Availability Zones. |
| `destinationCategory` | [DestinationCategory](shapes-1.md#destinationcategory) | body | yes |  | The destination category for a top contributors. Destination categories can be one of the following:<br>- `INTRA_AZ`: Top contributor network flows within a single Availability Zone<br>- `INTER_AZ`: Top contributor network flows between Availability Zones<br>- `INTER_REGION`: Top contributor network flows between Regions (to the edge of another Region)<br>- `INTER_VPC`: Top contributor network flows between VPCs<br>- `AWS_SERVICES`: Top contributor network flows to or from Amazon Web Services services<br>- `UNCLASSIFIED`: Top contributor network flows that do not have a bucket classification |

Response (`StartQueryWorkloadInsightsTopContributorsDataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `queryId` | string | body |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to start a query. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopQueryMonitorTopContributors`

- Stop a top contributors query for a monitor. Specify the query that you want to stop by providing a query ID and a monitor name.<br>Top contributors in Network Flow Monitor are network flows with the highest values for a specific metric type. Top contributors can be across all workload insights, for a given scope, or for a specific monitor. Use the applicable call for the top contributors that you want to be returned.
- HTTP: `DELETE /monitors/{monitorName}/topContributorsQueries/{queryId}`
- CLI: `aws networkflowmonitor stop-query-monitor-top-contributors`
- boto3: `stop_query_monitor_top_contributors` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:StopQueryMonitorTopContributors`
- Idempotent

Request (`StopQueryMonitorTopContributorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `queryId` | string | uri | yes |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to create a query. |

Response (`StopQueryMonitorTopContributorsOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopQueryPerformanceMonitor`

- Stop a query for the Network Flow Monitor query interface, for a specified query ID and performance monitor. Use the same query ID that you used for the corresponding API call to start the query, `StartQueryPerformanceMonitor`.
- HTTP: `DELETE /performance-monitors/{monitorName}/queries/{queryId}`
- CLI: `aws networkflowmonitor stop-query-performance-monitor`
- boto3: `stop_query_performance_monitor` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:StopQueryPerformanceMonitor`
- Idempotent

Request (`StopQueryPerformanceMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the performance monitor. |
| `queryId` | string | uri | yes |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to start a query. |

Response (`StopQueryPerformanceMonitorOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopQueryWorkloadInsightsTopContributors`

- Stop a top contributors query for workload insights. Specify the query that you want to stop by providing a query ID and a scope ID.<br>Top contributors in Network Flow Monitor are network flows with the highest values for a specific metric type. Top contributors can be across all workload insights, for a given scope, or for a specific monitor. Use the applicable call for the top contributors that you want to be returned.
- HTTP: `DELETE /workloadInsights/{scopeId}/topContributorsQueries/{queryId}`
- CLI: `aws networkflowmonitor stop-query-workload-insights-top-contributors`
- boto3: `stop_query_workload_insights_top_contributors` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:StopQueryWorkloadInsightsTopContributors`
- Read-only

Request (`StopQueryWorkloadInsightsTopContributorsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeId` | string | uri | yes |  | The identifier for the scope that includes the resources you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account. |
| `queryId` | string | uri | yes |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to create a query. |

Response (`StopQueryWorkloadInsightsTopContributorsOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopQueryWorkloadInsightsTopContributorsData`

- Stop a top contributors data query for workload insights. Specify the query that you want to stop by providing a query ID and a scope ID.<br>Top contributors in Network Flow Monitor are network flows with the highest values for a specific metric type. Top contributors can be across all workload insights, for a given scope, or for a specific monitor. Use the applicable call for the top contributors that you want to be returned.
- HTTP: `DELETE /workloadInsights/{scopeId}/topContributorsDataQueries/{queryId}`
- CLI: `aws networkflowmonitor stop-query-workload-insights-top-contributors-data`
- boto3: `stop_query_workload_insights_top_contributors_data` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:StopQueryWorkloadInsightsTopContributorsData`
- Read-only

Request (`StopQueryWorkloadInsightsTopContributorsDataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeId` | string | uri | yes |  | The identifier for the scope that includes the resources you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account. |
| `queryId` | string | uri | yes |  | The identifier for the query. A query ID is an internally-generated identifier for a specific query returned from an API call to create a query. |

Response (`StopQueryWorkloadInsightsTopContributorsDataOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds a tag to a resource.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws networkflowmonitor tag-resource`
- boto3: `tag_resource` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:TagResource`
- Idempotent

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the resource. |
| `tags` | map<string, string> | body | yes | length 0..200 | The tags for a resource. |

Response (`TagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes a tag from a resource.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws networkflowmonitor untag-resource`
- boto3: `untag_resource` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the resource. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | Keys that you specified when you tagged a resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateMonitor`

- Update a monitor to add or remove local or remote resources.
- HTTP: `PATCH /monitors/{monitorName}`
- CLI: `aws networkflowmonitor update-monitor`
- boto3: `update_monitor` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:UpdateMonitor`
- Idempotent

Request (`UpdateMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `localResourcesToAdd` | list<[MonitorLocalResource](shapes-1.md#monitorlocalresource)> | body | no |  | Additional local resources to specify network flows for a monitor, as an array of resources with identifiers and types. A local resource in a workload is the location of hosts where the Network Flow Monitor agent is installed. |
| `localResourcesToRemove` | list<[MonitorLocalResource](shapes-1.md#monitorlocalresource)> | body | no |  | The local resources to remove, as an array of resources with identifiers and types. |
| `remoteResourcesToAdd` | list<[MonitorRemoteResource](shapes-1.md#monitorremoteresource)> | body | no |  | The remote resources to add, as an array of resources with identifiers and types.<br>A remote resource is the other endpoint in the flow of a workload, with a local resource. For example, Amazon Dynamo DB can be a remote resource. |
| `remoteResourcesToRemove` | list<[MonitorRemoteResource](shapes-1.md#monitorremoteresource)> | body | no |  | The remote resources to remove, as an array of resources with identifiers and types.<br>A remote resource is the other endpoint specified for the network flow of a workload, with a local resource. For example, Amazon Dynamo DB can be a remote resource. |
| `clientToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique, case-sensitive string of up to 64 ASCII characters that you specify to make an idempotent API request. Don't reuse the same client token for other API requests. |

Response (`UpdateMonitorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `monitorArn` | string | body | length 20..512; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the monitor. |
| `monitorName` | string | body | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the monitor. |
| `monitorStatus` | [MonitorStatus](shapes-1.md#monitorstatus) | body |  | The status of a monitor. The status can be one of the following<br>- `PENDING`: The monitor is in the process of being created.<br>- `ACTIVE`: The monitor is active.<br>- `INACTIVE`: The monitor is inactive.<br>- `ERROR`: Monitor creation failed due to an error.<br>- `DELETING`: The monitor is in the process of being deleted. |
| `localResources` | list<[MonitorLocalResource](shapes-1.md#monitorlocalresource)> | body |  | The local resources to monitor. A local resource in a workload is the location of hosts where the Network Flow Monitor agent is installed. |
| `remoteResources` | list<[MonitorRemoteResource](shapes-1.md#monitorremoteresource)> | body |  | The remote resources updated for a monitor, as an array of resources with identifiers and types.<br>A remote resource is the other endpoint specified for the network flow of a workload, with a local resource. For example, Amazon Dynamo DB can be a remote resource. |
| `createdAt` | timestamp | body |  | The date and time when the monitor was created. |
| `modifiedAt` | timestamp | body |  | The last date and time that the monitor was modified. |
| `tags` | map<string, string> | body | length 0..200 | The tags for a monitor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdatePerformanceMonitor`

- Update a performance monitor, to add or remove the resources that the monitor tracks network performance for.
- HTTP: `PATCH /performance-monitors/{monitorName}`
- CLI: `aws networkflowmonitor update-performance-monitor`
- boto3: `update_performance_monitor` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:UpdatePerformanceMonitor`
- Idempotent

Request (`UpdatePerformanceMonitorInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `monitorName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the performance monitor. |
| `targetsToAdd` | list<[PerformanceMonitorTarget](shapes-1.md#performancemonitortarget)> | body | no | length ..100 | The resources to add to the performance monitor. |
| `targetsToRemove` | list<[PerformanceMonitorTarget](shapes-1.md#performancemonitortarget)> | body | no | length ..100 | The resources to remove from the performance monitor. |
| `clientToken` | string | body | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique, case-sensitive string of up to 64 ASCII characters that you specify to make an idempotent API request. If the token matches a previous request, the service ignores the request without returning an error. Don't reuse the same client token for other API requests. |

Response (`UpdatePerformanceMonitorOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `monitorArn` | string | body | length 20..512; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the performance monitor. |
| `monitorName` | string | body | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the performance monitor. |
| `monitorStatus` | [MonitorStatus](shapes-1.md#monitorstatus) | body |  | The status of a performance monitor. The status can be one of the following<br>- `PENDING`: The performance monitor is in the process of being created.<br>- `ACTIVE`: The performance monitor is active.<br>- `INACTIVE`: The performance monitor is inactive.<br>- `ERROR`: The performance monitor can't be created or updated.<br>- `DELETING`: The performance monitor is in the process of being deleted. |
| `monitorType` | [PerformanceMonitorType](shapes-1.md#performancemonitortype) | body |  | The type of resource that you monitor determines the type of the performance monitor. |
| `targets` | list<[PerformanceMonitorTarget](shapes-1.md#performancemonitortarget)> | body |  | The resources that the performance monitor tracks network performance for. |
| `createdAt` | timestamp | body |  | The date and time when the performance monitor was created. |
| `modifiedAt` | timestamp | body |  | The date and time when the performance monitor was last modified. |
| `tags` | map<string, string> | body | length 0..200 | The tags for a performance monitor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateScope`

- Update a scope to add or remove resources that you want to be available for Network Flow Monitor to generate metrics for, when you have active agents on those resources sending metrics reports to the Network Flow Monitor backend.
- HTTP: `PATCH /scopes/{scopeId}`
- CLI: `aws networkflowmonitor update-scope`
- boto3: `update_scope` (client `networkflowmonitor`)
- IAM actions: `networkflowmonitor:UpdateScope`
- Idempotent

Request (`UpdateScopeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeId` | string | uri | yes |  | The identifier for the scope that includes the resources you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account. |
| `resourcesToAdd` | list<[TargetResource](shapes-1.md#targetresource)> | body | no | length 1..1000 | A list of resources to add to a scope. |
| `resourcesToDelete` | list<[TargetResource](shapes-1.md#targetresource)> | body | no | length 1..1000 | A list of resources to delete from a scope. |

Response (`UpdateScopeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scopeId` | string | body |  | The identifier for the scope that includes the resources you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account. |
| `status` | [ScopeStatus](shapes-1.md#scopestatus) | body |  | The status for a scope. The status can be one of the following: `SUCCEEDED`, `IN_PROGRESS`, `FAILED`, `DEACTIVATING`, or `DEACTIVATED`.<br>A status of `DEACTIVATING` means that you've requested a scope to be deactivated and Network Flow Monitor is in the process of deactivating the scope. A status of `DEACTIVATED` means that the deactivating process is complete. |
| `scopeArn` | string | body | length 20..2048; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the scope. |
| `tags` | map<string, string> | body | length 0..200 | The tags for a scope. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/networkflowmonitor/service/2023-04-19/networkflowmonitor-2023-04-19.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkflowmonitor.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/networkflowmonitor/2023-04-19/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/networkflowmonitor/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
