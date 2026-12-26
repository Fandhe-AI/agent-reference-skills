---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service operations (sagemaker) (part 8/9)

## Signature / Usage

Operations of `sagemaker` (sdkId `SageMaker`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListUserProfiles`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: SageMaker.ListUserProfiles
```

## Options / Props

### `ListUserProfiles`

- Lists user profiles.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListUserProfiles`
- CLI: `aws sagemaker list-user-profiles`
- boto3: `list_user_profiles` (client `sagemaker`)
- IAM actions: `sagemaker:ListUserProfiles`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `UserProfiles`, pageSize `MaxResults`

Request (`ListUserProfilesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |
| `MaxResults` | integer | no | range 1..100 | This parameter defines the maximum number of results that can be return in a single response. The `MaxResults` parameter is an upper bound, not a target. If there are more results available than the value specified, a `NextToken` is provided in the response. The `NextToken` indicates that the user should get the next set of results by providing this token as a part of a subsequent call. The default value for `MaxResults` is 10. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for the results. The default is Ascending. |
| `SortBy` | [UserProfileSortKey](shapes-11.md#userprofilesortkey) | no |  | The parameter by which to sort the results. The default is CreationTime. |
| `DomainIdEquals` | string | no | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | A parameter by which to filter the results. |
| `UserProfileNameContains` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A parameter by which to filter the results. |

Response (`ListUserProfilesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserProfiles` | list<[UserProfileDetails](shapes-11.md#userprofiledetails)> |  | The list of user profiles. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results. |

### `ListWorkforces`

- Use this operation to list all private and vendor workforces in an Amazon Web Services Region. Note that you can only have one private workforce per Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListWorkforces`
- CLI: `aws sagemaker list-workforces`
- boto3: `list_workforces` (client `sagemaker`)
- IAM actions: `sagemaker:ListWorkforces`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Workforces`, pageSize `MaxResults`

Request (`ListWorkforcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SortBy` | [ListWorkforcesSortByOptions](shapes-5.md#listworkforcessortbyoptions) | no |  | Sort workforces using the workforce name or creation date. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | Sort workforces in ascending or descending order. |
| `NameContains` | string | no | length 1..63; pattern `^[a-zA-Z0-9]([a-zA-Z0-9\-]){0,62}$` | A filter you can use to search for workforces using part of the workforce name. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | A token to resume pagination. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of workforces returned in the response. |

Response (`ListWorkforcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Workforces` | list<[Workforce](shapes-12.md#workforce)> |  | A list containing information about your workforce. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token to resume pagination. |

### `ListWorkteams`

- Gets a list of private work teams that you have defined in a region. The list may be empty if no work team satisfies the filter specified in the `NameContains` parameter.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ListWorkteams`
- CLI: `aws sagemaker list-workteams`
- boto3: `list_workteams` (client `sagemaker`)
- IAM actions: `sagemaker:ListWorkteams`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Workteams`, pageSize `MaxResults`

Request (`ListWorkteamsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SortBy` | [ListWorkteamsSortByOptions](shapes-5.md#listworkteamssortbyoptions) | no |  | The field to sort results by. The default is `CreationTime`. |
| `SortOrder` | [SortOrder](shapes-9.md#sortorder) | no |  | The sort order for results. The default is `Ascending`. |
| `NameContains` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A string in the work team's name. This filter returns only work teams whose name contains the specified string. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the result of the previous `ListWorkteams` request was truncated, the response includes a `NextToken`. To retrieve the next set of labeling jobs, use the token in the next request. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of work teams to return in each page of the response. |

Response (`ListWorkteamsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Workteams` | list<[Workteam](shapes-12.md#workteam)> |  | An array of `Workteam` objects, each describing a work team. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, Amazon SageMaker returns this token. To retrieve the next set of work teams, use it in the subsequent request. |

### `MoveClusterNodes`

- Moves running nodes from one instance group to another instance group. The target instance group can be in the same HyperPod cluster or in a different HyperPod cluster in the same account and Region. The underlying instances aren't terminated.<br>Each node keeps its instance ID, its `NodeLogicalId`, its network interfaces and IP addresses, and its capacity. The node then joins the target instance group with the target's configuration and lifecycle scripts.<br>Important:<br>The move replaces the node's root Amazon Elastic Block Store (Amazon EBS) volume and secondary EBS volume, which deletes any data stored on them. Back up any data that you need before you move the node.<br>Specify the nodes to move with exactly one of `NodeIds`, `NodeLogicalIds`, or `InstanceCount`. The operation is asynchronous and returns after it accepts the nodes for the move. While a node moves, its status is `DetachInProgress` and then `AttachInProgress`. The node appears in the source cluster while it detaches. After HyperPod hands the node off to the target instance group, the node appears in the target cluster. To track the node, call `DescribeClusterNode` or `ListClusterNodes` on the source or target cluster.<br>Note:<br>Both clusters must be `InService`, use Amazon EKS orchestration, and use `Continuous` as the `NodeProvisioningMode`.<br>The source and target instance groups must also use compatible configurations.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.MoveClusterNodes`
- CLI: `aws sagemaker move-cluster-nodes`
- boto3: `move_cluster_nodes` (client `sagemaker`)
- IAM actions: `sagemaker:BatchAddClusterNodes`, `sagemaker:BatchDeleteClusterNodes`, `sagemaker:MoveClusterNodesFrom`, `sagemaker:MoveClusterNodesTo`

Request (`MoveClusterNodesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the HyperPod cluster that the nodes are moved from. |
| `SourceInstanceGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the instance group in the source cluster that the nodes are moved from. |
| `TargetClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the HyperPod cluster that the nodes are moved to. The target cluster must be in the same account and Region as the source cluster, and can be the same cluster as the source. |
| `TargetInstanceGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the instance group in the target cluster that the nodes are moved to. If the target cluster is the same as the source cluster, the target instance group must be different from the source instance group. |
| `InstanceCount` | integer | no | range 1..50 | The number of nodes to move, from 1 to 50. HyperPod selects the nodes from the source instance group. If fewer than this number of nodes are eligible to move, the request fails and no nodes are moved. Specify exactly one of `NodeIds`, `NodeLogicalIds`, or `InstanceCount`. |
| `NodeIds` | list<string> | no | length 1..50 | A list of instance IDs of the nodes to move. You can specify up to 50 instance IDs. Each node is evaluated separately, so some nodes can be moved while others fail. The request fails if moving the eligible nodes would reduce the source instance group below its minimum instance count. Specify exactly one of `NodeIds`, `NodeLogicalIds`, or `InstanceCount`. |
| `NodeLogicalIds` | list<string> | no | length 1..50 | A list of `NodeLogicalIds` of the nodes to move. You can specify up to 50 `NodeLogicalIds`. Each node is evaluated separately, so some nodes can be moved while others fail. The request fails if moving the eligible nodes would reduce the source instance group below its minimum instance count. Specify exactly one of `NodeIds`, `NodeLogicalIds`, or `InstanceCount`. |
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry the request with the same client token and the same parameters within 8 hours, the service returns the original response. It doesn't start a new move. If you reuse a client token with different parameters, the request fails. |

Response (`MoveClusterNodesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<string> | length 1..50 | This list contains the instance IDs of the nodes that were accepted for the move. The response includes this list when you specify `NodeIds` or `InstanceCount`. |
| `Failed` | list<[MoveClusterNodesError](shapes-6.md#moveclusternodeserror)> | length 1..50 | The instance IDs that could not be moved, each with an error code and message. The response includes this list when you specify `NodeIds`. If none of the specified nodes can be moved, the request fails and no nodes are moved. |
| `SuccessfulNodeLogicalIds` | list<string> | length 1..50 | The `NodeLogicalIds` of the nodes that were accepted for the move. The response includes this list when you specify `NodeLogicalIds`. |
| `FailedNodeLogicalIds` | list<[MoveClusterNodeLogicalIdsError](shapes-6.md#moveclusternodelogicalidserror)> | length 1..50 | The `NodeLogicalIds` that could not be moved, each with an error code and message. The response includes this list when you specify `NodeLogicalIds`. If none of the specified nodes can be moved, the request fails and no nodes are moved. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `PutEndpointPolicy`

- Attaches a resource-based policy to an endpoint. With an endpoint policy, you can allow other Amazon Web Services accounts to send requests to your endpoint, or to inference components on it, through an inference router. The policy that you specify replaces the endpoint's existing policy, if it has one.<br>You can't attach a policy to an endpoint whose status is `Deleting` or `Failed`. SageMaker AI rejects a policy that doesn't follow the endpoint policy rules. For information about the policy rules, see [Use destinations in other accounts](https://docs.aws.amazon.com/sagemaker/latest/dg/inference-router-cross-account.html).<br>Policy changes typically take effect within 30 seconds, and can take up to 5 minutes. If you delete the endpoint, its policy is also deleted, and a new endpoint with the same name has no policy.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.PutEndpointPolicy`
- CLI: `aws sagemaker put-endpoint-policy`
- boto3: `put_endpoint_policy` (client `sagemaker`)
- IAM actions: `sagemaker:PutEndpointPolicy`

Request (`PutEndpointPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint. The endpoint must be in your account and in the current Amazon Web Services Region. |
| `ResourcePolicy` | string | yes | length 1..20480; pattern `.*(?:[ \r\n\t].*)*` | The endpoint policy, as a JSON policy document. The policy can contain only ASCII characters. For information about the policy rules, see [Use destinations in other accounts](https://docs.aws.amazon.com/sagemaker/latest/dg/inference-router-cross-account.html). |

Response (`PutEndpointPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint/` | The Amazon Resource Name (ARN) of the endpoint. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `PutModelPackageGroupPolicy`

- Adds a resouce policy to control access to a model group. For information about resoure policies, see [Identity-based policies and resource-based policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_identity-vs-resource.html) in the Amazon Web Services Identity and Access Management User Guide..
- HTTP: `POST /` with `X-Amz-Target: SageMaker.PutModelPackageGroupPolicy`
- CLI: `aws sagemaker put-model-package-group-policy`
- boto3: `put_model_package_group_policy` (client `sagemaker`)
- IAM actions: `sagemaker:PutModelPackageGroupPolicy`

Request (`PutModelPackageGroupPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model group to add a resource policy to. |
| `ResourcePolicy` | string | yes | length 1..20480; pattern `.*` | The resource policy for the model group. |

Response (`PutModelPackageGroupPolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelPackageGroupArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package-group/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model package group. |

Errors: [`ConflictException`](shapes-3.md#conflictexception)

### `QueryLineage`

- Use this action to inspect your lineage and discover relationships between entities. For more information, see [Querying Lineage Entities](https://docs.aws.amazon.com/sagemaker/latest/dg/querying-lineage-entities.html) in the Amazon SageMaker Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.QueryLineage`
- CLI: `aws sagemaker query-lineage`
- boto3: `query_lineage` (client `sagemaker`)
- IAM actions: `sagemaker:QueryLineage`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`QueryLineageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartArns` | list<string> | no | length 0..1 | A list of resource Amazon Resource Name (ARN) that represent the starting point for your lineage query. |
| `Direction` | [Direction](shapes-3.md#direction) | no |  | Associations between lineage entities have a direction. This parameter determines the direction from the StartArn(s) that the query traverses. |
| `IncludeEdges` | boolean | no |  | Setting this value to `True` retrieves not only the entities of interest but also the [Associations](https://docs.aws.amazon.com/sagemaker/latest/dg/lineage-tracking-entities.html) and lineage entities on the path. Set to `False` to only return lineage entities that match your query. |
| `IncludeSource` | boolean | no |  | Set to `True` to include the `Source` of each lineage entity in the response. The default is `False`. |
| `Filters` | [QueryFilters](shapes-8.md#queryfilters) | no |  | A set of filtering parameters that allow you to specify which entities should be returned.<br>- Properties - Key-value pairs to match on the lineage entities' properties.<br>- LineageTypes - A set of lineage entity types to match on. For example: `TrialComponent`, `Artifact`, or `Context`.<br>- CreatedBefore - Filter entities created before this date.<br>- ModifiedBefore - Filter entities modified before this date.<br>- ModifiedAfter - Filter entities modified after this date. |
| `MaxDepth` | integer | no | range ..10 | The maximum depth in lineage relationships from the `StartArns` that are traversed. Depth is a measure of the number of `Associations` from the `StartArn` entity to the matched results. |
| `MaxResults` | integer | no | range ..50 | Limits the number of vertices in the results. Use the `NextToken` in a response to to retrieve the next page of results. |
| `NextToken` | string | no | length 0..8192 | Limits the number of vertices in the request. Use the `NextToken` in a response to to retrieve the next page of results. |

Response (`QueryLineageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Vertices` | list<[Vertex](shapes-11.md#vertex)> |  | A list of vertices connected to the start entity(ies) in the lineage graph. |
| `Edges` | list<[Edge](shapes-3.md#edge)> |  | A list of edges that connect vertices in the response. |
| `NextToken` | string | length 0..8192 | Limits the number of vertices in the response. Use the `NextToken` in a response to to retrieve the next page of results. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `RegisterDevices`

- Register devices.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.RegisterDevices`
- CLI: `aws sagemaker register-devices`
- boto3: `register_devices` (client `sagemaker`)
- IAM actions: `sagemaker:RegisterDevices`

Request (`RegisterDevicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceFleetName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the fleet. |
| `Devices` | list<[Device](shapes-3.md#device)> | yes |  | A list of devices to register with SageMaker Edge Manager. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | The tags associated with devices. |

Response: none

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `RemoveInferenceGateway`

- Removes an in-cluster inference gateway from a global inference gateway. This operation is asynchronous: the in-cluster inference gateway moves to the `REMOVING` status, and then no longer appears in `ListInferenceGateways`. If the in-cluster inference gateway isn't in the global inference gateway, the operation succeeds and returns no status. The operation returns `ResourceNotFound` only if the global inference gateway doesn't exist. The operation fails with `ConflictException` while another operation is in progress on the global inference gateway. It fails with `ValidationException` if the in-cluster inference gateway is the last one, because a global inference gateway must have at least one.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.RemoveInferenceGateway`
- CLI: `aws sagemaker remove-inference-gateway`
- boto3: `remove_inference_gateway` (client `sagemaker`)
- IAM actions: `sagemaker:RemoveInferenceGateway`
- Idempotent

Request (`RemoveInferenceGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..2048 | The name, Amazon Resource Name (ARN), or ID of the global inference gateway. |
| `ClusterArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster that runs the in-cluster inference gateway. |
| `Namespace` | string | yes | length 1..63; pattern `^[a-z0-9]([-a-z0-9]*[a-z0-9])?$` | The Kubernetes namespace of the in-cluster inference gateway. |
| `Name` | string | yes | length 1..253; pattern `^[a-z0-9]([-a-z0-9.]*[a-z0-9])?$` | The name of the `InferenceGatewayConfig` resource that defines the in-cluster inference gateway. |

Response (`RemoveInferenceGatewayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:global-inference-gateway/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the global inference gateway. |
| `Id` | string | length 12..12; pattern `^[a-z0-9]{12}$` | The ID of the global inference gateway. |
| `Name` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the global inference gateway. |
| `Gateway` | [GlobalInferenceGatewayMember](shapes-4.md#globalinferencegatewaymember) |  | The in-cluster inference gateway that you removed. |
| `Status` | [GlobalInferenceGatewayMemberStatus](shapes-4.md#globalinferencegatewaymemberstatus) |  | The status of the in-cluster inference gateway in the global inference gateway. This value is absent if the in-cluster inference gateway wasn't in the global inference gateway. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `RenderUiTemplate`

- Renders the UI template so that you can preview the worker's experience.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.RenderUiTemplate`
- CLI: `aws sagemaker render-ui-template`
- boto3: `render_ui_template` (client `sagemaker`)
- IAM actions: `sagemaker:RenderUiTemplate`, `iam:PassRole`

Request (`RenderUiTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UiTemplate` | [UiTemplate](shapes-11.md#uitemplate) | no |  | A `Template` object containing the worker UI template to render. |
| `Task` | [RenderableTask](shapes-8.md#renderabletask) | yes |  | A `RenderableTask` object containing a representative task to render. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) that has access to the S3 objects that are used by the template. |
| `HumanTaskUiArn` | string | no | length 0..1024; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:human-task-ui/` | The `HumanTaskUiArn` of the worker UI that you want to render. Do not provide a `HumanTaskUiArn` if you use the `UiTemplate` parameter.<br>See a list of available Human Ui Amazon Resource Names (ARNs) in [UiConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UiConfig.html). |

Response (`RenderUiTemplateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RenderedContent` | string |  | A Liquid template that renders the HTML for the worker UI. |
| `Errors` | list<[RenderingError](shapes-8.md#renderingerror)> |  | A list of one or more `RenderingError` objects if any were encountered while rendering the template. If there were no errors, the list is empty. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `RetryPipelineExecution`

- Retry the execution of the pipeline.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.RetryPipelineExecution`
- CLI: `aws sagemaker retry-pipeline-execution`
- boto3: `retry_pipeline_execution` (client `sagemaker`)
- IAM actions: `sagemaker:RetryPipelineExecution`

Request (`RetryPipelineExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineExecutionArn` | string | yes | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |
| `ClientRequestToken` | string | yes | length 32..128 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the operation. An idempotent operation completes no more than once. |
| `ParallelismConfiguration` | [ParallelismConfiguration](shapes-7.md#parallelismconfiguration) | no |  | This configuration, if specified, overrides the parallelism configuration of the parent pipeline. |

Response (`RetryPipelineExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineExecutionArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `Search`

- Finds SageMaker resources that match a search query. Matching resources are returned as a list of `SearchRecord` objects in the response. You can sort the search results by any resource property in a ascending or descending order.<br>You can query against the following value types: numeric, text, Boolean, and timestamp.<br>Note:<br>The Search API may provide access to otherwise restricted data. See [Amazon SageMaker API Permissions: Actions, Permissions, and Resources Reference](https://docs.aws.amazon.com/sagemaker/latest/dg/api-permissions-reference.html) for more information.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.Search`
- CLI: `aws sagemaker search`
- boto3: `search` (client `sagemaker`)
- IAM actions: `sagemaker:Search`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Results`, pageSize `MaxResults`

Request (`SearchRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Resource` | [ResourceType](shapes-9.md#resourcetype) | yes |  | The name of the SageMaker resource to search for. |
| `SearchExpression` | [SearchExpression](shapes-9.md#searchexpression) | no |  | A Boolean conditional statement. Resources must satisfy this condition to be included in search results. You must provide at least one subexpression, filter, or nested filter. The maximum number of recursive `SubExpressions`, `NestedFilters`, and `Filters` that can be included in a `SearchExpression` object is 50. |
| `SortBy` | string | no | length 1..255; pattern `^.+$` | The name of the resource property used to sort the `SearchResults`. The default is `LastModifiedTime`. |
| `SortOrder` | [SearchSortOrder](shapes-9.md#searchsortorder) | no |  | How `SearchResults` are ordered. Valid values are `Ascending` or `Descending`. The default is `Descending`. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If more than `MaxResults` resources match the specified `SearchExpression`, the response includes a `NextToken`. The `NextToken` can be passed to the next `SearchRequest` to continue retrieving results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return. |
| `CrossAccountFilterOption` | [CrossAccountFilterOption](shapes-3.md#crossaccountfilteroption) | no |  | A cross account filter option. When the value is `"CrossAccount"` the search results will only include resources made discoverable to you from other accounts. When the value is `"SameAccount"` or `null` the search results will only include resources from your account. Default is `null`. For more information on searching for resources made discoverable to your account, see [Search discoverable resources](https://docs.aws.amazon.com/sagemaker/latest/dg/feature-store-cross-account-discoverability-use.html) in the SageMaker Developer Guide. The maximum number of `ResourceCatalog`s viewable is 1000. |
| `VisibilityConditions` | list<[VisibilityConditions](shapes-11.md#visibilityconditions)> | no | length 1..5 | Limits the results of your search request to the resources that you can access. |

Response (`SearchResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Results` | list<[SearchRecord](shapes-12.md#searchrecord)> |  | A list of `SearchRecord` objects. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the result of the previous `Search` request was truncated, the response includes a NextToken. To retrieve the next set of results, use the token in the next request. |
| `TotalHits` | [TotalHits](shapes-10.md#totalhits) |  | The total number of matching results. |

### `SearchTrainingPlanOfferings`

- Searches for available training plan offerings based on specified criteria.<br>- Users search for available plan offerings based on their requirements (e.g., instance type, count, start time, duration).<br>- And then, they create a plan that best matches their needs using the ID of the plan offering they want to use.<br>For more information about how to reserve GPU capacity for your SageMaker training jobs or SageMaker HyperPod clusters using Amazon SageMaker Training Plan , see `[CreateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingPlan.html)`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.SearchTrainingPlanOfferings`
- CLI: `aws sagemaker search-training-plan-offerings`
- boto3: `search_training_plan_offerings` (client `sagemaker`)
- IAM actions: `sagemaker:SearchTrainingPlanOfferings`

Request (`SearchTrainingPlanOfferingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [ReservedCapacityInstanceType](shapes-8.md#reservedcapacityinstancetype) | no |  | The type of instance you want to search for in the available training plan offerings. This field allows you to filter the search results based on the specific compute resources you require for your SageMaker training jobs or SageMaker HyperPod clusters. When searching for training plan offerings, specifying the instance type helps you find Reserved Instances that match your computational needs. |
| `InstanceCount` | integer | no | range 0..256 | The number of instances you want to reserve in the training plan offerings. This allows you to specify the quantity of compute resources needed for your SageMaker training jobs or SageMaker HyperPod clusters, helping you find reserved capacity offerings that match your requirements. |
| `UltraServerType` | string | no | length 1..64; pattern `^ml.[a-z0-9\-.]+$` | The type of UltraServer to search for, such as ml.u-p6e-gb200x72. |
| `UltraServerCount` | integer | no | range 1.. | The number of UltraServers to search for. |
| `StartTimeAfter` | timestamp | no |  | A filter to search for training plan offerings with a start time after a specified date. |
| `EndTimeBefore` | timestamp | no |  | A filter to search for reserved capacity offerings with an end time before a specified date. |
| `DurationHours` | long | no | range 1..87600 | The desired duration in hours for the training plan offerings. |
| `TargetResources` | list<[SageMakerResourceName](shapes-9.md#sagemakerresourcename)> | no | length 1.. | The target resources (e.g., SageMaker Training Jobs, SageMaker HyperPod, SageMaker Endpoints, Studio apps) to search for in the offerings.<br>You buy a training plan for one target resource. After you buy it, you can associate the plan with other target resources by using [UpdateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateTrainingPlan.html).<br>- SageMaker training jobs use the capacity to schedule and run training jobs.<br>- HyperPod clusters use the capacity to provide compute resources to a cluster's instance group.<br>- SageMaker endpoints use the capacity to provide compute resources for model deployment.<br>- Studio apps use the capacity to launch JupyterLab and Code Editor apps.<br>SageMaker searches for offerings for the first target resource in the list. Each offering's `EligibleResources` lists the target resources that you can associate with a plan bought from that offering. |
| `TrainingPlanArn` | string | no |  | The Amazon Resource Name (ARN); of an existing training plan to search for extension offerings. When specified, the API returns extension offerings that can be used to extend the specified training plan. |

Response (`SearchTrainingPlanOfferingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrainingPlanOfferings` | list<[TrainingPlanOffering](shapes-10.md#trainingplanoffering)> | length 0.. | A list of training plan offerings that match the search criteria. |
| `TrainingPlanExtensionOfferings` | list<[TrainingPlanExtensionOffering](shapes-10.md#trainingplanextensionoffering)> | length 0.. | A list of extension offerings available for the specified training plan. These offerings can be used with the `[ExtendTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ExtendTrainingPlan.html)` API to extend an existing training plan. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `SendPipelineExecutionStepFailure`

- Notifies the pipeline that the execution of a callback step failed, along with a message describing why. When a callback step is run, the pipeline generates a callback token and includes the token in a message sent to Amazon Simple Queue Service (Amazon SQS).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.SendPipelineExecutionStepFailure`
- CLI: `aws sagemaker send-pipeline-execution-step-failure`
- boto3: `send_pipeline_execution_step_failure` (client `sagemaker`)
- IAM actions: `sagemaker:SendPipelineExecutionStepFailure`

Request (`SendPipelineExecutionStepFailureRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallbackToken` | string | yes | length 10..10; pattern `^[a-zA-Z0-9]+$` | The pipeline generated token from the Amazon SQS queue. |
| `FailureReason` | string | no | length 0..256 | A message describing why the step failed. |
| `ClientRequestToken` | string | no | length 32..128 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the operation. An idempotent operation completes no more than one time. |

Response (`SendPipelineExecutionStepFailureResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineExecutionArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `SendPipelineExecutionStepSuccess`

- Notifies the pipeline that the execution of a callback step succeeded and provides a list of the step's output parameters. When a callback step is run, the pipeline generates a callback token and includes the token in a message sent to Amazon Simple Queue Service (Amazon SQS).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.SendPipelineExecutionStepSuccess`
- CLI: `aws sagemaker send-pipeline-execution-step-success`
- boto3: `send_pipeline_execution_step_success` (client `sagemaker`)
- IAM actions: `sagemaker:SendPipelineExecutionStepSuccess`

Request (`SendPipelineExecutionStepSuccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallbackToken` | string | yes | length 10..10; pattern `^[a-zA-Z0-9]+$` | The pipeline generated token from the Amazon SQS queue. |
| `OutputParameters` | list<[OutputParameter](shapes-7.md#outputparameter)> | no | length 0..50 | A list of the output parameters of the callback step. |
| `ClientRequestToken` | string | no | length 32..128 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the operation. An idempotent operation completes no more than one time. |

Response (`SendPipelineExecutionStepSuccessResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineExecutionArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StartClusterHealthCheck`

- Start deep health checks for a SageMaker HyperPod cluster. You can use [DescribeClusterNode](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeClusterNode.html) API to track progress of the deep health checks. The unhealthy nodes will be automatically rebooted or replaced. Please see [Resilience-related Kubernetes labels by SageMaker HyperPod](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod-eks-resiliency-node-labels.html) for details.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StartClusterHealthCheck`
- CLI: `aws sagemaker start-cluster-health-check`
- boto3: `start_cluster_health_check` (client `sagemaker`)
- IAM actions: `sagemaker:StartClusterHealthCheck`

Request (`StartClusterHealthCheckRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | The string name or the Amazon Resource Name (ARN) of the SageMaker HyperPod cluster. |
| `DeepHealthCheckConfigurations` | list<[InstanceGroupHealthCheckConfiguration](shapes-5.md#instancegrouphealthcheckconfiguration)> | yes | length 1..99 | A list of configurations containing instance group names, EC2 instance IDs, and deep health checks to perform. |

Response (`StartClusterHealthCheckResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster on which the deep health checks were initiated. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StartEdgeDeploymentStage`

- Starts a stage in an edge deployment plan.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StartEdgeDeploymentStage`
- CLI: `aws sagemaker start-edge-deployment-stage`
- boto3: `start_edge_deployment_stage` (client `sagemaker`)
- IAM actions: `sagemaker:StartEdgeDeploymentStage`

Request (`StartEdgeDeploymentStageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgeDeploymentPlanName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the edge deployment plan to start. |
| `StageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the stage to start. |

Response: none

### `StartInferenceExperiment`

- Starts an inference experiment.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StartInferenceExperiment`
- CLI: `aws sagemaker start-inference-experiment`
- boto3: `start_inference_experiment` (client `sagemaker`)
- IAM actions: `sagemaker:StartInferenceExperiment`

Request (`StartInferenceExperimentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the inference experiment to start. |

Response (`StartInferenceExperimentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceExperimentArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:inference-experiment/` | The ARN of the started inference experiment to start. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StartMlflowTrackingServer`

- Programmatically start an MLflow Tracking Server.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StartMlflowTrackingServer`
- CLI: `aws sagemaker start-mlflow-tracking-server`
- boto3: `start_mlflow_tracking_server` (client `sagemaker`)
- IAM actions: `sagemaker:StartMlflowTrackingServer`

Request (`StartMlflowTrackingServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrackingServerName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the tracking server to start. |

Response (`StartMlflowTrackingServerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrackingServerArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-tracking-server/` | The ARN of the started tracking server. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StartMonitoringSchedule`

- Starts a previously stopped monitoring schedule.<br>Note:<br>By default, when you successfully create a new schedule, the status of a monitoring schedule is `scheduled`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StartMonitoringSchedule`
- CLI: `aws sagemaker start-monitoring-schedule`
- boto3: `start_monitoring_schedule` (client `sagemaker`)
- IAM actions: `sagemaker:StartMonitoringSchedule`

Request (`StartMonitoringScheduleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringScheduleName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the schedule to start. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StartNotebookInstance`

- Launches an ML compute instance with the latest version of the libraries and attaches your ML storage volume. After configuring the notebook instance, SageMaker AI sets the notebook instance status to `InService`. A notebook instance's status must be `InService` before you can connect to your Jupyter notebook.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StartNotebookInstance`
- CLI: `aws sagemaker start-notebook-instance`
- boto3: `start_notebook_instance` (client `sagemaker`)
- IAM actions: `sagemaker:StartNotebookInstance`

Request (`StartNotebookInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookInstanceName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the notebook instance to start. |

Response: none

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `StartPipelineExecution`

- Starts a pipeline execution.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StartPipelineExecution`
- CLI: `aws sagemaker start-pipeline-execution`
- boto3: `start_pipeline_execution` (client `sagemaker`)
- IAM actions: `sagemaker:StartPipelineExecution`

Request (`StartPipelineExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineName` | string | yes | length 1..2048; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/.*)?([a-zA-Z0-9](-*[a-zA-Z0-9]){0,255})$` | The name or Amazon Resource Name (ARN) of the pipeline. |
| `PipelineExecutionDisplayName` | string | no | length 1..82; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,81}$` | The display name of the pipeline execution. |
| `PipelineParameters` | list<[Parameter](shapes-7.md#parameter)> | no | length 0..200 | Contains a list of pipeline parameters. This list can be empty. |
| `PipelineExecutionDescription` | string | no | length 0..3072; pattern `.*` | The description of the pipeline execution. |
| `ClientRequestToken` | string | yes | length 32..128 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the operation. An idempotent operation completes no more than once. |
| `ParallelismConfiguration` | [ParallelismConfiguration](shapes-7.md#parallelismconfiguration) | no |  | This configuration, if specified, overrides the parallelism configuration of the parent pipeline for this specific run. |
| `SelectiveExecutionConfig` | [SelectiveExecutionConfig](shapes-9.md#selectiveexecutionconfig) | no |  | The selective execution configuration applied to the pipeline run. |
| `PipelineVersionId` | long | no | range 1.. | The ID of the pipeline version to start execution from. You can't specify this with `PipelineVersionAlias`. |
| `MlflowExperimentName` | string | no | length 1..256; pattern `.*` | The MLflow experiment name of the pipeline execution. |
| `PipelineVersionAlias` | string | no | length 1..128; pattern `^[a-zA-Z0-9._\-]{1,128}$` | The alias of the pipeline version to start the execution from. You can't specify this with `PipelineVersionId`. If no version of the pipeline has this alias, the request fails with a `ResourceNotFound` error. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that the execution uses. You must specify this parameter when you start an execution of a pipeline that Amazon Web Services manages. You can't specify it for a pipeline that you create, because its executions use the pipeline's role. |

Response (`StartPipelineExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineExecutionArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StartSession`

- Initiates a remote connection session between a local integrated development environments (IDEs) and a remote SageMaker space.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StartSession`
- CLI: `aws sagemaker start-session`
- boto3: `start_session` (client `sagemaker`)
- IAM actions: `sagemaker:StartSession`

Request (`StartSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdentifier` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:.*\/` | The Amazon Resource Name (ARN) of the resource to which the remote connection will be established. For example, this identifies the specific ARN space application you want to connect to from your local IDE. |

Response (`StartSessionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SessionId` | string | length 1..256 | A unique identifier for the established remote connection session. |
| `StreamUrl` | string |  | A WebSocket URL used to establish a SSH connection between the local IDE and remote SageMaker space. |
| `TokenValue` | string | length 0..1024 | An encrypted token value containing session and caller information. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopAIBenchmarkJob`

- Stops a running AI benchmark job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopAIBenchmarkJob`
- CLI: `aws sagemaker stop-ai-benchmark-job`
- boto3: `stop_ai_benchmark_job` (client `sagemaker`)
- IAM actions: `sagemaker:StopAIBenchmarkJob`

Request (`StopAIBenchmarkJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AIBenchmarkJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI benchmark job to stop. |

Response (`StopAIBenchmarkJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AIBenchmarkJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:ai-benchmark-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the stopped benchmark job. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopAIRecommendationJob`

- Stops a running AI recommendation job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopAIRecommendationJob`
- CLI: `aws sagemaker stop-ai-recommendation-job`
- boto3: `stop_ai_recommendation_job` (client `sagemaker`)
- IAM actions: `sagemaker:StopAIRecommendationJob`

Request (`StopAIRecommendationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AIRecommendationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI recommendation job to stop. |

Response (`StopAIRecommendationJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AIRecommendationJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:ai-recommendation-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the stopped recommendation job. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopAutoMLJob`

- A method for forcing a running job to shut down.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopAutoMLJob`
- CLI: `aws sagemaker stop-auto-ml-job`
- boto3: `stop_auto_ml_job` (client `sagemaker`)
- IAM actions: `sagemaker:StopAutoMLJob`

Request (`StopAutoMLJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoMLJobName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the object you are requesting. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopCompilationJob`

- Stops a model compilation job.<br>To stop a job, Amazon SageMaker AI sends the algorithm the SIGTERM signal. This gracefully shuts the job down. If the job hasn't stopped, it sends the SIGKILL signal.<br>When it receives a `StopCompilationJob` request, Amazon SageMaker AI changes the `CompilationJobStatus` of the job to `Stopping`. After Amazon SageMaker stops the job, it sets the `CompilationJobStatus` to `Stopped`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopCompilationJob`
- CLI: `aws sagemaker stop-compilation-job`
- boto3: `stop_compilation_job` (client `sagemaker`)
- IAM actions: `sagemaker:StopCompilationJob`

Request (`StopCompilationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompilationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model compilation job to stop. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopEdgeDeploymentStage`

- Stops a stage in an edge deployment plan.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopEdgeDeploymentStage`
- CLI: `aws sagemaker stop-edge-deployment-stage`
- boto3: `stop_edge_deployment_stage` (client `sagemaker`)
- IAM actions: `sagemaker:StopEdgeDeploymentStage`

Request (`StopEdgeDeploymentStageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgeDeploymentPlanName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the edge deployment plan to stop. |
| `StageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the stage to stop. |

Response: none

### `StopEdgePackagingJob`

- Request to stop an edge packaging job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopEdgePackagingJob`
- CLI: `aws sagemaker stop-edge-packaging-job`
- boto3: `stop_edge_packaging_job` (client `sagemaker`)
- IAM actions: `sagemaker:StopEdgePackagingJob`

Request (`StopEdgePackagingJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgePackagingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the edge packaging job. |

Response: none

### `StopHyperParameterTuningJob`

- Stops a running hyperparameter tuning job and all running training jobs that the tuning job launched.<br>All model artifacts output from the training jobs are stored in Amazon Simple Storage Service (Amazon S3). All data that the training jobs write to Amazon CloudWatch Logs are still available in CloudWatch. After the tuning job moves to the `Stopped` state, it releases all reserved resources for the tuning job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopHyperParameterTuningJob`
- CLI: `aws sagemaker stop-hyper-parameter-tuning-job`
- boto3: `stop_hyper_parameter_tuning_job` (client `sagemaker`)
- IAM actions: `sagemaker:StopHyperParameterTuningJob`

Request (`StopHyperParameterTuningJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HyperParameterTuningJobName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the tuning job to stop. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopInferenceExperiment`

- Stops an inference experiment.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopInferenceExperiment`
- CLI: `aws sagemaker stop-inference-experiment`
- boto3: `stop_inference_experiment` (client `sagemaker`)
- IAM actions: `sagemaker:StopInferenceExperiment`

Request (`StopInferenceExperimentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the inference experiment to stop. |
| `ModelVariantActions` | map<string, [ModelVariantAction](shapes-6.md#modelvariantaction)> | yes | length 1..2 | Array of key-value pairs, with names of variants mapped to actions. The possible actions are the following:<br>- `Promote` - Promote the shadow variant to a production variant<br>- `Remove` - Delete the variant<br>- `Retain` - Keep the variant as it is |
| `DesiredModelVariants` | list<[ModelVariantConfig](shapes-8.md#modelvariantconfig)> | no | length 1..2 | An array of `ModelVariantConfig` objects. There is one for each variant that you want to deploy after the inference experiment stops. Each `ModelVariantConfig` describes the infrastructure configuration for deploying the corresponding variant. |
| `DesiredState` | [InferenceExperimentStopDesiredState](shapes-5.md#inferenceexperimentstopdesiredstate) | no |  | The desired state of the experiment after stopping. The possible states are the following:<br>- `Completed`: The experiment completed successfully<br>- `Cancelled`: The experiment was canceled |
| `Reason` | string | no | length 0..1024; pattern `.*` | The reason for stopping the experiment. |

Response (`StopInferenceExperimentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceExperimentArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:inference-experiment/` | The ARN of the stopped inference experiment. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopInferenceRecommendationsJob`

- Stops an Inference Recommender job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopInferenceRecommendationsJob`
- CLI: `aws sagemaker stop-inference-recommendations-job`
- boto3: `stop_inference_recommendations_job` (client `sagemaker`)
- IAM actions: `sagemaker:StopInferenceRecommendationsJob`

Request (`StopInferenceRecommendationsJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The name of the job you want to stop. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopJob`

- Stops a running job. When you call `StopJob`, Amazon SageMaker sets the job status to `Stopping`. After the job stops, the status changes to `Stopped`. Partial results may be available in the output location if the job was in progress. To delete a stopped job, call `DeleteJob`.<br>The following operations are related to `StopJob`:<br>- `CreateJob`<br>- `DescribeJob`<br>- `DeleteJob`
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopJob`
- CLI: `aws sagemaker stop-job`
- boto3: `stop_job` (client `sagemaker`)
- IAM actions: `sagemaker:StopJob`

Request (`StopJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the job to stop. |
| `JobCategory` | [JobCategory](shapes-5.md#jobcategory) | yes |  | The category of the job to stop. |

Response (`StopJobResponse`):

(no members)

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopLabelingJob`

- Stops a running labeling job. A job that is stopped cannot be restarted. Any results obtained before the job is stopped are placed in the Amazon S3 output bucket.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopLabelingJob`
- CLI: `aws sagemaker stop-labeling-job`
- boto3: `stop_labeling_job` (client `sagemaker`)
- IAM actions: `sagemaker:StopLabelingJob`

Request (`StopLabelingJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the labeling job to stop. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopMlflowTrackingServer`

- Programmatically stop an MLflow Tracking Server.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopMlflowTrackingServer`
- CLI: `aws sagemaker stop-mlflow-tracking-server`
- boto3: `stop_mlflow_tracking_server` (client `sagemaker`)
- IAM actions: `sagemaker:StopMlflowTrackingServer`

Request (`StopMlflowTrackingServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrackingServerName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the tracking server to stop. |

Response (`StopMlflowTrackingServerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrackingServerArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-tracking-server/` | The ARN of the stopped tracking server. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopMonitoringSchedule`

- Stops a previously started monitoring schedule.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopMonitoringSchedule`
- CLI: `aws sagemaker stop-monitoring-schedule`
- boto3: `stop_monitoring_schedule` (client `sagemaker`)
- IAM actions: `sagemaker:StopMonitoringSchedule`

Request (`StopMonitoringScheduleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringScheduleName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the schedule to stop. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopNotebookInstance`

- Terminates the ML compute instance. Before terminating the instance, SageMaker AI disconnects the ML storage volume from it. SageMaker AI preserves the ML storage volume. SageMaker AI stops charging you for the ML compute instance when you call `StopNotebookInstance`.<br>To access data on the ML storage volume for a notebook instance that has been terminated, call the `StartNotebookInstance` API. `StartNotebookInstance` launches another ML compute instance, configures it, and attaches the preserved ML storage volume so you can continue your work.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopNotebookInstance`
- CLI: `aws sagemaker stop-notebook-instance`
- boto3: `stop_notebook_instance` (client `sagemaker`)
- IAM actions: `sagemaker:StopNotebookInstance`

Request (`StopNotebookInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookInstanceName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the notebook instance to terminate. |

Response: none

### `StopOptimizationJob`

- Ends a running inference optimization job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopOptimizationJob`
- CLI: `aws sagemaker stop-optimization-job`
- boto3: `stop_optimization_job` (client `sagemaker`)
- IAM actions: `sagemaker:StopOptimizationJob`

Request (`StopOptimizationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptimizationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name that you assigned to the optimization job. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopPipelineExecution`

- Stops a pipeline execution.<br>Callback Step<br>A pipeline execution won't stop while a callback step is running. When you call `StopPipelineExecution` on a pipeline execution with a running callback step, SageMaker Pipelines sends an additional Amazon SQS message to the specified SQS queue. The body of the SQS message contains a "Status" field which is set to "Stopping".<br>You should add logic to your Amazon SQS message consumer to take any needed action (for example, resource cleanup) upon receipt of the message followed by a call to `SendPipelineExecutionStepSuccess` or `SendPipelineExecutionStepFailure`.<br>Only when SageMaker Pipelines receives one of these calls will it stop the pipeline execution.<br>Lambda Step<br>A pipeline execution can't be stopped while a lambda step is running because the Lambda function invoked by the lambda step can't be stopped. If you attempt to stop the execution while the Lambda function is running, the pipeline waits for the Lambda function to finish or until the timeout is hit, whichever occurs first, and then stops. If the Lambda function finishes, the pipeline execution status is `Stopped`. If the timeout is hit the pipeline execution status is `Failed`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopPipelineExecution`
- CLI: `aws sagemaker stop-pipeline-execution`
- boto3: `stop_pipeline_execution` (client `sagemaker`)
- IAM actions: `sagemaker:StopPipelineExecution`

Request (`StopPipelineExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineExecutionArn` | string | yes | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |
| `ClientRequestToken` | string | yes | length 32..128 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the operation. An idempotent operation completes no more than once. |

Response (`StopPipelineExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineExecutionArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopProcessingJob`

- Stops a processing job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopProcessingJob`
- CLI: `aws sagemaker stop-processing-job`
- boto3: `stop_processing_job` (client `sagemaker`)
- IAM actions: `sagemaker:StopProcessingJob`

Request (`StopProcessingJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcessingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the processing job to stop. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopTrainingJob`

- Stops a training job. To stop a job, SageMaker sends the algorithm the `SIGTERM` signal, which delays job termination for 120 seconds. Algorithms might use this 120-second window to save the model artifacts, so the results of the training is not lost.<br>When it receives a `StopTrainingJob` request, SageMaker changes the status of the job to `Stopping`. After SageMaker stops the job, it sets the status to `Stopped`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopTrainingJob`
- CLI: `aws sagemaker stop-training-job`
- boto3: `stop_training_job` (client `sagemaker`)
- IAM actions: `sagemaker:StopTrainingJob`

Request (`StopTrainingJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the training job to stop. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopTrainingSession`

- Stops a running training session and sets the session status to `Stopping`. After the session stops, the status changes to `Stopped`. To delete a stopped session, use the `DeleteTrainingSession` operation.<br>The following operations are related to `StopTrainingSession`:<br>- `CreateTrainingSession`<br>- `DescribeTrainingSession`<br>- `DeleteTrainingSession`
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopTrainingSession`
- CLI: `aws sagemaker stop-training-session`
- boto3: `stop_training_session` (client `sagemaker`)
- IAM actions: `sagemaker:StopTrainingSession`

Request (`StopTrainingSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingSessionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the training session to stop. |

Response (`StopTrainingSessionResponse`):

(no members)

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `StopTransformJob`

- Stops a batch transform job.<br>When Amazon SageMaker receives a `StopTransformJob` request, the status of the job changes to `Stopping`. After Amazon SageMaker stops the job, the status is set to `Stopped`. When you stop a batch transform job before it is completed, Amazon SageMaker doesn't store the job's output in Amazon S3.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.StopTransformJob`
- CLI: `aws sagemaker stop-transform-job`
- boto3: `stop_transform_job` (client `sagemaker`)
- IAM actions: `sagemaker:StopTransformJob`

Request (`StopTransformJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the batch transform job to stop. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateAction`

- Updates an action.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateAction`
- CLI: `aws sagemaker update-action`
- boto3: `update_action` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateAction`

Request (`UpdateActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the action to update. |
| `Description` | string | no | length 0..3072; pattern `.*` | The new description for the action. |
| `Status` | [ActionStatus](shapes-1.md#actionstatus) | no |  | The new status for the action. |
| `Properties` | map<string, string> | no | length 0..30 | The new list of properties. Overwrites the current property list. |
| `PropertiesToRemove` | list<string> | no |  | A list of properties to remove. |

Response (`UpdateActionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ActionArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:action/` | The Amazon Resource Name (ARN) of the action. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateAppImageConfig`

- Updates the properties of an AppImageConfig.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateAppImageConfig`
- CLI: `aws sagemaker update-app-image-config`
- boto3: `update_app_image_config` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateAppImageConfig`

Request (`UpdateAppImageConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppImageConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AppImageConfig to update. |
| `KernelGatewayImageConfig` | [KernelGatewayImageConfig](shapes-5.md#kernelgatewayimageconfig) | no |  | The new KernelGateway app to run on the image. |
| `JupyterLabAppImageConfig` | [JupyterLabAppImageConfig](shapes-5.md#jupyterlabappimageconfig) | no |  | The JupyterLab app running on the image. |
| `CodeEditorAppImageConfig` | [CodeEditorAppImageConfig](shapes-4.md#codeeditorappimageconfig) | no |  | The Code Editor app running on the image. |

Response (`UpdateAppImageConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AppImageConfigArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:app-image-config/` | The ARN for the AppImageConfig. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateArtifact`

- Updates an artifact.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateArtifact`
- CLI: `aws sagemaker update-artifact`
- boto3: `update_artifact` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateArtifact`

Request (`UpdateArtifactRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArtifactArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:artifact/` | The Amazon Resource Name (ARN) of the artifact to update. |
| `ArtifactName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The new name for the artifact. |
| `Properties` | map<string, string> | no | length 0..30 | The new list of properties. Overwrites the current property list. |
| `PropertiesToRemove` | list<string> | no |  | A list of properties to remove. |

Response (`UpdateArtifactResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ArtifactArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:artifact/` | The Amazon Resource Name (ARN) of the artifact. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateCluster`

- Updates a SageMaker HyperPod cluster.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateCluster`
- CLI: `aws sagemaker update-cluster`
- boto3: `update_cluster` (client `sagemaker`)
- IAM actions: `sagemaker:BatchAddClusterNodes`, `sagemaker:BatchDeleteClusterNodes`, `sagemaker:UpdateCluster`, `sagemaker:UpdateClusterSoftware`, `iam:PassRole`

Request (`UpdateClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | Specify the name of the SageMaker HyperPod cluster you want to update. |
| `InstanceGroups` | list<[ClusterInstanceGroupSpecification](shapes-12.md#clusterinstancegroupspecification)> | no | length 1..100 | Specify the instance groups to update. |
| `RestrictedInstanceGroups` | list<[ClusterRestrictedInstanceGroupSpecification](shapes-12.md#clusterrestrictedinstancegroupspecification)> | no | length 1..100 | The specialized instance groups for training models like Amazon Nova to be created in the SageMaker HyperPod cluster. |
| `RestrictedInstanceGroupsConfig` | [ClusterRestrictedInstanceGroupsConfig](shapes-4.md#clusterrestrictedinstancegroupsconfig) | no |  | The configuration for the restricted instance groups (RIG) in the SageMaker HyperPod cluster. |
| `TieredStorageConfig` | [ClusterTieredStorageConfig](shapes-3.md#clustertieredstorageconfig) | no |  | Updates the configuration for managed tier checkpointing on the HyperPod cluster. For example, you can enable or disable the feature and modify the percentage of cluster memory allocated for checkpoint storage. |
| `NodeRecovery` | [ClusterNodeRecovery](shapes-3.md#clusternoderecovery) | no |  | The node recovery mode to be applied to the SageMaker HyperPod cluster. |
| `InstanceGroupsToDelete` | list<string> | no | length 0..100 | Specify the names of the instance groups to delete. Use a single `,` as the separator between multiple names. |
| `NodeProvisioningMode` | [ClusterNodeProvisioningMode](shapes-3.md#clusternodeprovisioningmode) | no |  | Determines how instance provisioning is handled during cluster operations. In `Continuous` mode, the cluster provisions available instances incrementally and retries until the target count is reached. The cluster becomes operational once cluster-level resources are ready. Use `CurrentCount` and `TargetCount` in `DescribeCluster` to track provisioning progress. |
| `ClusterRole` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that HyperPod assumes for cluster autoscaling operations. Cannot be updated while autoscaling is enabled. |
| `AutoScaling` | [ClusterAutoScalingConfig](shapes-2.md#clusterautoscalingconfig) | no |  | Updates the autoscaling configuration for the cluster. Use to enable or disable automatic node scaling. |
| `Orchestrator` | [ClusterOrchestrator](shapes-3.md#clusterorchestrator) | no |  |  |

Response (`UpdateClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the updated SageMaker HyperPod cluster. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateClusterExtension`

- Updates the configuration or the version of an extension installed on a SageMaker HyperPod cluster. SageMaker HyperPod applies the change to every node in the cluster. You can change the configuration, the version, or both in one request.<br>- Configuration: You can change settings by sending `ConfigurationValues`. Settings that you include are changed. Settings that you omit keep their current values. A setting with the value `null` is removed and returns to its default value.<br>- Version: You can update to a later version. You can't update to an earlier version. To use an earlier version, delete the extension and create it again with that version.<br>To retry the operation on nodes where it failed, fix the cause that `DescribeClusterExtension` reports in `Health`, and then send an `UpdateClusterExtension` request that doesn't change the version or the configuration.<br>You can't update an extension while it is being deleted.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateClusterExtension`
- CLI: `aws sagemaker update-cluster-extension`
- boto3: `update_cluster_extension` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateClusterExtension`

Request (`UpdateClusterExtensionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster on which the extension is installed. |
| `ExtensionArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:extension/(sagemaker\|eks\|pcs)-[a-z0-9-]+/[a-z0-9-]+/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the extension to update. |
| `ExtensionVersion` | string | no | length 1..64; pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The version to update the extension to, in `MAJOR.MINOR.PATCH` format. The version must be later than the extension's current version. If you omit this parameter, the extension keeps its current version. |
| `ConfigurationValues` | string | no | length 1..10240 | The configuration changes to apply, as a JSON object serialized as a string. Settings that you include are changed, settings that you omit are unchanged, and a setting with the value `null` returns to its default value. The resulting configuration must be valid for the target extension version. If you omit `ConfigurationValues`, the configuration is unchanged. |
| `ClientToken` | string | no | length ..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide so that the request is idempotent. If you send the same update more than once, SageMaker HyperPod applies it once and doesn't return an error. |

Response (`UpdateClusterExtensionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExtensionArn` | string | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:extension/(sagemaker\|eks\|pcs)-[a-z0-9-]+/[a-z0-9-]+/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the extension that is being updated. To track the update, call `DescribeClusterExtension`. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateClusterSchedulerConfig`

- Update the cluster policy configuration.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateClusterSchedulerConfig`
- CLI: `aws sagemaker update-cluster-scheduler-config`
- boto3: `update_cluster_scheduler_config` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateClusterSchedulerConfig`

Request (`UpdateClusterSchedulerConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSchedulerConfigId` | string | yes | length 0..12; pattern `^[a-z0-9]{12}$` | ID of the cluster policy. |
| `TargetVersion` | integer | yes |  | Target version. |
| `SchedulerConfig` | [SchedulerConfig](shapes-9.md#schedulerconfig) | no |  | Cluster policy configuration. |
| `Description` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | Description of the cluster policy. |

Response (`UpdateClusterSchedulerConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterSchedulerConfigArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:cluster-scheduler-config/[a-z0-9]{12}$` | ARN of the cluster policy. |
| `ClusterSchedulerConfigVersion` | integer |  | Version of the cluster policy. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateClusterSoftware`

- Updates the platform software of a SageMaker HyperPod cluster for security patching. To learn how to use this API, see [Update the SageMaker HyperPod platform software of a cluster](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod-operate.html#sagemaker-hyperpod-operate-cli-command-update-cluster-software).<br>Important:<br>The `UpgradeClusterSoftware` API call may impact your SageMaker HyperPod cluster uptime and availability. Plan accordingly to mitigate potential disruptions to your workloads.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateClusterSoftware`
- CLI: `aws sagemaker update-cluster-software`
- boto3: `update_cluster_software` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateClusterSoftware`

Request (`UpdateClusterSoftwareRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | Specify the name or the Amazon Resource Name (ARN) of the SageMaker HyperPod cluster you want to update for security patching. |
| `InstanceGroups` | list<[UpdateClusterSoftwareInstanceGroupSpecification](shapes-11.md#updateclustersoftwareinstancegroupspecification)> | no | length 1..100 | The array of instance groups for which to update AMI versions. |
| `DeploymentConfig` | [DeploymentConfiguration](shapes-9.md#deploymentconfiguration) | no |  | The configuration to use when updating the AMI versions. |
| `ImageId` | string | no | length 7..21; pattern `^(ami-[0-9a-fA-F]{8,17}\|default)$` | When configuring your HyperPod cluster, you can specify an image ID using one of the following options:<br>- `HyperPodPublicAmiId`: Use a HyperPod public AMI<br>- `CustomAmiId`: Use your custom AMI<br>- `default`: Use the default latest system image<br>If you choose to use a custom AMI (`CustomAmiId`), ensure it meets the following requirements:<br>- Encryption: The custom AMI must be unencrypted.<br>- Ownership: The custom AMI must be owned by the same Amazon Web Services account that is creating the HyperPod cluster.<br>- Volume support: Only the primary AMI snapshot volume is supported; additional AMI volumes are not supported.<br>When updating the instance group's AMI through the `UpdateClusterSoftware` operation, if an instance group uses a custom AMI, you must provide an `ImageId` or use the default as input. Note that if you don't specify an instance group in your `UpdateClusterSoftware` request, then all of the instance groups are patched with the specified image. |

Response (`UpdateClusterSoftwareResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster being updated for security patching. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateCodeRepository`

- Updates the specified Git repository with the specified values.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateCodeRepository`
- CLI: `aws sagemaker update-code-repository`
- boto3: `update_code_repository` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateCodeRepository`

Request (`UpdateCodeRepositoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeRepositoryName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the Git repository to update. |
| `GitConfig` | [GitConfigForUpdate](shapes-4.md#gitconfigforupdate) | no |  | The configuration of the git repository, including the URL and the Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that contains the credentials used to access the repository. The secret must have a staging label of `AWSCURRENT` and must be in the following format:<br>`{"username": UserName, "password": Password}` |

Response (`UpdateCodeRepositoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CodeRepositoryArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:code-repository/[\S]{1,2048}$` | The ARN of the Git repository. |

Errors: [`ConflictException`](shapes-3.md#conflictexception)

### `UpdateComputeQuota`

- Update the compute allocation definition.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateComputeQuota`
- CLI: `aws sagemaker update-compute-quota`
- boto3: `update_compute_quota` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateComputeQuota`

Request (`UpdateComputeQuotaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputeQuotaId` | string | yes | pattern `^[a-z0-9]{12}$` | ID of the compute allocation definition. |
| `TargetVersion` | integer | yes |  | Target version. |
| `ComputeQuotaConfig` | [ComputeQuotaConfig](shapes-8.md#computequotaconfig) | no |  | Configuration of the compute allocation definition. This includes the resource sharing option, and the setting to preempt low priority tasks. |
| `ComputeQuotaTarget` | [ComputeQuotaTarget](shapes-3.md#computequotatarget) | no |  | The target entity to allocate compute resources to. |
| `ActivationState` | [ActivationState](shapes-1.md#activationstate) | no |  | The state of the compute allocation being described. Use to enable or disable compute allocation.<br>Default is `Enabled`. |
| `Description` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | Description of the compute allocation definition. |

Response (`UpdateComputeQuotaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ComputeQuotaArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:compute-quota/[a-z0-9]{12}$` | ARN of the compute allocation definition. |
| `ComputeQuotaVersion` | integer |  | Version of the compute allocation definition. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateContext`

- Updates a context.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateContext`
- CLI: `aws sagemaker update-context`
- boto3: `update_context` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateContext`

Request (`UpdateContextRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContextName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,119}$` | The name of the context to update. |
| `Description` | string | no | length 0..3072; pattern `.*` | The new description for the context. |
| `Properties` | map<string, string> | no | length 0..30 | The new list of properties. Overwrites the current property list. |
| `PropertiesToRemove` | list<string> | no |  | A list of properties to remove. |

Response (`UpdateContextResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContextArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:context/` | The Amazon Resource Name (ARN) of the context. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateDeviceFleet`

- Updates a fleet of devices.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateDeviceFleet`
- CLI: `aws sagemaker update-device-fleet`
- boto3: `update_device_fleet` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateDeviceFleet`

Request (`UpdateDeviceFleetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceFleetName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the fleet. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the device. |
| `Description` | string | no | length 1..800; pattern `^[-a-zA-Z0-9_.,;:! ]*$` | Description of the fleet. |
| `OutputConfig` | [EdgeOutputConfig](shapes-3.md#edgeoutputconfig) | yes |  | Output configuration for storing sample data collected by the fleet. |
| `EnableIotRoleAlias` | boolean | no |  | Whether to create an Amazon Web Services IoT Role Alias during device fleet creation. The name of the role alias generated will match this pattern: "SageMakerEdge-{DeviceFleetName}".<br>For example, if your device fleet is called "demo-fleet", the name of the role alias will be "SageMakerEdge-demo-fleet". |

Response: none

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse)

### `UpdateDevices`

- Updates one or more devices in a fleet.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateDevices`
- CLI: `aws sagemaker update-devices`
- boto3: `update_devices` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateDevices`

Request (`UpdateDevicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceFleetName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the fleet the devices belong to. |
| `Devices` | list<[Device](shapes-3.md#device)> | yes |  | List of devices to register with Edge Manager agent. |

Response: none

### `UpdateDomain`

- Updates the default settings for new user profiles in the domain.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateDomain`
- CLI: `aws sagemaker update-domain`
- boto3: `update_domain` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateDomain`, `iam:PassRole`

Request (`UpdateDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The ID of the domain to be updated. |
| `DefaultUserSettings` | [UserSettings](shapes-12.md#usersettings) | no |  | A collection of settings. |
| `DomainSettingsForUpdate` | [DomainSettingsForUpdate](shapes-11.md#domainsettingsforupdate) | no |  | A collection of `DomainSettings` configuration values to update. |
| `AppSecurityGroupManagement` | [AppSecurityGroupManagement](shapes-1.md#appsecuritygroupmanagement) | no |  | The entity that creates and manages the required security groups for inter-app communication in `VPCOnly` mode. Required when `CreateDomain.AppNetworkAccessType` is `VPCOnly` and `DomainSettings.RStudioServerProDomainSettings.DomainExecutionRoleArn` is provided. If setting up the domain for use with RStudio, this value must be set to `Service`. |
| `DefaultSpaceSettings` | [DefaultSpaceSettings](shapes-9.md#defaultspacesettings) | no |  | The default settings for shared spaces that users create in the domain. |
| `SubnetIds` | list<string> | no | length 1..16 | The VPC subnets that Studio uses for communication.<br>If removing subnets, ensure there are no apps in the `InService`, `Pending`, or `Deleting` state. |
| `AppNetworkAccessType` | [AppNetworkAccessType](shapes-1.md#appnetworkaccesstype) | no |  | Specifies the VPC used for non-EFS traffic.<br>- `PublicInternetOnly` - Non-EFS traffic is through a VPC managed by Amazon SageMaker AI, which allows direct internet access.<br>- `VpcOnly` - All Studio traffic is through the specified VPC and subnets.<br>This configuration can only be modified if there are no apps in the `InService`, `Pending`, or `Deleting` state. The configuration cannot be updated if `DomainSettings.RStudioServerProDomainSettings.DomainExecutionRoleArn` is already set or `DomainSettings.RStudioServerProDomainSettings.DomainExecutionRoleArn` is provided as part of the same request. |
| `TagPropagation` | [TagPropagation](shapes-10.md#tagpropagation) | no |  | Indicates whether custom tag propagation is supported for the domain. Defaults to `DISABLED`. |
| `HomeEfsFileSystemCreation` | [HomeEfsFileSystemCreation](shapes-4.md#homeefsfilesystemcreation) | no |  | Indicates whether to create a home EFS file system for the domain. You can change from `Disabled` to `Enabled` to provision EFS on demand, but you cannot change from `Enabled` to `Disabled`. |
| `VpcId` | string | no | length 0..32; pattern `^[-0-9a-zA-Z]+$` | The identifier for the VPC used by the domain for network communication. Use this field only when adding VPC configuration to a SageMaker AI domain used in Amazon SageMaker Unified Studio that was created without VPC settings. SageMaker AI doesn't automatically apply VPC updates to existing applications. Stop and restart your applications to apply the changes. |

Response (`UpdateDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:domain/` | The Amazon Resource Name (ARN) of the domain. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateEndpoint`

- Deploys the `EndpointConfig` specified in the request to a new fleet of instances. SageMaker shifts endpoint traffic to the new instances with the updated endpoint configuration and then deletes the old instances using the previous `EndpointConfig` (there is no availability loss). For more information about how to control the update and traffic shifting process, see [Update models in production](https://docs.aws.amazon.com/sagemaker/latest/dg/deployment-guardrails.html).<br>When SageMaker receives the request, it sets the endpoint status to `Updating`. After updating the endpoint, it sets the status to `InService`. To check the status of an endpoint, use the [DescribeEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeEndpoint.html) API.<br>Note:<br>You must not delete an `EndpointConfig` in use by an endpoint that is live or while the `UpdateEndpoint` or `CreateEndpoint` operations are being performed on the endpoint. To update an endpoint, you must create a new `EndpointConfig`.<br>If you delete the `EndpointConfig` of an endpoint that is active or being created or updated you may lose visibility into the instance type the endpoint is using. The endpoint must be deleted in order to stop incurring charges.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateEndpoint`
- CLI: `aws sagemaker update-endpoint`
- boto3: `update_endpoint` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateEndpoint`

Request (`UpdateEndpointInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint whose configuration you want to update. |
| `EndpointConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the new endpoint configuration. |
| `RetainAllVariantProperties` | boolean | no |  | When updating endpoint resources, enables or disables the retention of [variant properties](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_VariantProperty.html), such as the instance count or the variant weight. To retain the variant properties of an endpoint when updating it, set `RetainAllVariantProperties` to `true`. To use the variant properties specified in a new `EndpointConfig` call when updating an endpoint, set `RetainAllVariantProperties` to `false`. The default is `false`. |
| `ExcludeRetainedVariantProperties` | list<[VariantProperty](shapes-11.md#variantproperty)> | no | length 0..3 | When you are updating endpoint resources with `RetainAllVariantProperties`, whose value is set to `true`, `ExcludeRetainedVariantProperties` specifies the list of type [VariantProperty](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_VariantProperty.html) to override with the values provided by `EndpointConfig`. If you don't specify a value for `ExcludeRetainedVariantProperties`, no variant properties are overridden. |
| `DeploymentConfig` | [DeploymentConfig](shapes-10.md#deploymentconfig) | no |  | The deployment configuration for an endpoint, which contains the desired deployment strategy and rollback configurations. |
| `RetainDeploymentConfig` | boolean | no |  | Specifies whether to reuse the last deployment configuration. The default value is false (the configuration is not reused). |

Response (`UpdateEndpointOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint/` | The Amazon Resource Name (ARN) of the endpoint. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `UpdateEndpointWeightsAndCapacities`

- Updates variant weight of one or more variants associated with an existing endpoint, or capacity of one variant associated with an existing endpoint. When it receives the request, SageMaker sets the endpoint status to `Updating`. After updating the endpoint, it sets the status to `InService`. To check the status of an endpoint, use the [DescribeEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeEndpoint.html) API.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateEndpointWeightsAndCapacities`
- CLI: `aws sagemaker update-endpoint-weights-and-capacities`
- boto3: `update_endpoint_weights_and_capacities` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateEndpointWeightsAndCapacities`

Request (`UpdateEndpointWeightsAndCapacitiesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of an existing SageMaker endpoint. |
| `DesiredWeightsAndCapacities` | list<[DesiredWeightAndCapacity](shapes-8.md#desiredweightandcapacity)> | yes | length 1.. | An object that provides new capacity and weight values for a variant. |

Response (`UpdateEndpointWeightsAndCapacitiesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint/` | The Amazon Resource Name (ARN) of the updated endpoint. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `UpdateExperiment`

- Adds, updates, or removes the description of an experiment. Updates the display name of an experiment.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateExperiment`
- CLI: `aws sagemaker update-experiment`
- boto3: `update_experiment` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateExperiment`

Request (`UpdateExperimentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExperimentName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment to update. |
| `DisplayName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment as displayed. The name doesn't need to be unique. If `DisplayName` isn't specified, `ExperimentName` is displayed. |
| `Description` | string | no | length 0..3072; pattern `.*` | The description of the experiment. |

Response (`UpdateExperimentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExperimentArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment/` | The Amazon Resource Name (ARN) of the experiment. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateFeatureGroup`

- Updates the feature group by either adding features or updating the online store configuration. Use one of the following request parameters at a time while using the `UpdateFeatureGroup` API.<br>You can add features for your feature group using the `FeatureAdditions` request parameter. Features cannot be removed from a feature group.<br>You can update the online store configuration by using the `OnlineStoreConfig` request parameter. If a `TtlDuration` is specified, the default `TtlDuration` applies for all records added to the feature group after the feature group is updated. If a record level `TtlDuration` exists from using the `PutRecord` API, the record level `TtlDuration` applies to that record instead of the default `TtlDuration`. To remove the default `TtlDuration` from an existing feature group, use the `UpdateFeatureGroup` API and set the `TtlDuration` `Unit` and `Value` to `null`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateFeatureGroup`
- CLI: `aws sagemaker update-feature-group`
- boto3: `update_feature_group` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateFeatureGroup`

Request (`UpdateFeatureGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureGroupName` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group\/)?([a-zA-Z0-9]([_-]*[a-zA-Z0-9]){0,63})$` | The name or Amazon Resource Name (ARN) of the feature group that you're updating. |
| `FeatureAdditions` | list<[FeatureDefinition](shapes-11.md#featuredefinition)> | no | length 1..100 | Updates the feature group. Updating a feature group is an asynchronous operation. When you get an HTTP 200 response, you've made a valid request. It takes some time after you've made a valid request for Feature Store to update the feature group. |
| `OnlineStoreConfig` | [OnlineStoreConfigUpdate](shapes-11.md#onlinestoreconfigupdate) | no |  | Updates the feature group online store configuration. |
| `ThroughputConfig` | [ThroughputConfigUpdate](shapes-10.md#throughputconfigupdate) | no |  |  |

Response (`UpdateFeatureGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FeatureGroupArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group/` | The Amazon Resource Number (ARN) of the feature group that you're updating. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateFeatureMetadata`

- Updates the description and parameters of the feature group.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateFeatureMetadata`
- CLI: `aws sagemaker update-feature-metadata`
- boto3: `update_feature_metadata` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateFeatureMetadata`

Request (`UpdateFeatureMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureGroupName` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group\/)?([a-zA-Z0-9]([_-]*[a-zA-Z0-9]){0,63})$` | The name or Amazon Resource Name (ARN) of the feature group containing the feature that you're updating. |
| `FeatureName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63}$` | The name of the feature that you're updating. |
| `Description` | string | no | length 0..255; pattern `.*` | A description that you can write to better describe the feature. |
| `ParameterAdditions` | list<[FeatureParameter](shapes-4.md#featureparameter)> | no | length 0..25 | A list of key-value pairs that you can add to better describe the feature. |
| `ParameterRemovals` | list<string> | no | length 0..25 | A list of parameter keys that you can specify to remove parameters that describe your feature. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateGlobalInferenceGateway`

- Updates the routing configuration of a global inference gateway. To add or remove in-cluster inference gateways, use `AddInferenceGateway` and `RemoveInferenceGateway`. This operation is asynchronous: the global inference gateway moves to the `UPDATING` status. The operation fails with `ConflictException` while another operation is in progress on the global inference gateway.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateGlobalInferenceGateway`
- CLI: `aws sagemaker update-global-inference-gateway`
- boto3: `update_global_inference_gateway` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateGlobalInferenceGateway`
- Idempotent

Request (`UpdateGlobalInferenceGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..2048 | The name, Amazon Resource Name (ARN), or ID of the global inference gateway to update. |
| `Routing` | [GlobalInferenceGatewayRouting](shapes-4.md#globalinferencegatewayrouting) | yes |  | The new routing configuration of the global inference gateway. |

Response (`UpdateGlobalInferenceGatewayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:global-inference-gateway/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the global inference gateway. |
| `Id` | string | length 12..12; pattern `^[a-z0-9]{12}$` | The ID of the global inference gateway. |
| `Name` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the global inference gateway. |
| `Status` | [GlobalInferenceGatewayStatus](shapes-4.md#globalinferencegatewaystatus) |  | The status of the global inference gateway. |
| `Routing` | [GlobalInferenceGatewayRouting](shapes-4.md#globalinferencegatewayrouting) |  | The routing configuration that you specified in the request. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `RegisterDevices`: `sagemaker:RegisterDevices` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_RegisterDevices.html) | `StartEdgeDeploymentStage`: `sagemaker:StartEdgeDeploymentStage` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_StartEdgeDeploymentStage.html) | `StopEdgeDeploymentStage`: `sagemaker:StopEdgeDeploymentStage` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_StopEdgeDeploymentStage.html) | `StopEdgePackagingJob`: `sagemaker:StopEdgePackagingJob` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_StopEdgePackagingJob.html) | `UpdateDeviceFleet`: `sagemaker:UpdateDeviceFleet` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateDeviceFleet.html) | `UpdateDevices`: `sagemaker:UpdateDevices` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateDevices.html).
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/sagemaker/2017-07-24/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
