---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-cluster/service/2019-12-02/route53-recovery-cluster-2019-12-02.json
---

# Route53 Recovery Cluster operations (route53-recovery-cluster)

## Signature / Usage

Operations of `route53-recovery-cluster` (sdkId `Route53 Recovery Cluster`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetRoutingControlState`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: ToggleCustomerAPI.GetRoutingControlState
```

## Options / Props

### `GetRoutingControlState`

- Get the state for a routing control. A routing control is a simple on/off switch that you can use to route traffic to cells. When a routing control state is set to ON, traffic flows to a cell. When the state is set to OFF, traffic does not flow.<br>Before you can create a routing control, you must first create a cluster, and then host the control in a control panel on the cluster. For more information, see [Create routing control structures](https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.create.html) in the Amazon Route 53 Application Recovery Controller Developer Guide. You access one of the endpoints for the cluster to get or update the routing control state to redirect traffic for your application.<br>You must specify Regional endpoints when you work with API cluster operations to get or update routing control states in Route 53 ARC.<br>To see a code example for getting a routing control state, including accessing Regional cluster endpoints in sequence, see [API examples](https://docs.aws.amazon.com/r53recovery/latest/dg/service_code_examples_actions.html) in the Amazon Route 53 Application Recovery Controller Developer Guide.<br>Learn more about working with routing controls in the following topics in the Amazon Route 53 Application Recovery Controller Developer Guide:<br>- [Viewing and updating routing control states](https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.update.html)<br>- [Working with routing controls in Route 53 ARC](https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.html)
- HTTP: `POST /` with `X-Amz-Target: ToggleCustomerAPI.GetRoutingControlState`
- CLI: `aws route53-recovery-cluster get-routing-control-state`
- boto3: `get_routing_control_state` (client `route53-recovery-cluster`)
- IAM actions: `route53-recovery-cluster:GetRoutingControlState`

Request (`GetRoutingControlStateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoutingControlArn` | string | yes | length 1..255; pattern `^[A-Za-z0-9:.\/_-]*$` | The Amazon Resource Name (ARN) for the routing control that you want to get the state for. |

Response (`GetRoutingControlStateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RoutingControlArn` | string | length 1..255; pattern `^[A-Za-z0-9:.\/_-]*$` | The Amazon Resource Name (ARN) of the response. |
| `RoutingControlState` | [RoutingControlState](shapes-1.md#routingcontrolstate) |  | The state of the routing control. |
| `RoutingControlName` | string | length 1..64; pattern `^\S+$` | The routing control name. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EndpointTemporarilyUnavailableException`](shapes-1.md#endpointtemporarilyunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRoutingControls`

- List routing control names and Amazon Resource Names (ARNs), as well as the routing control state for each routing control, along with the control panel name and control panel ARN for the routing controls. If you specify a control panel ARN, this call lists the routing controls in the control panel. Otherwise, it lists all the routing controls in the cluster.<br>A routing control is a simple on/off switch in Route 53 ARC that you can use to route traffic to cells. When a routing control state is set to ON, traffic flows to a cell. When the state is set to OFF, traffic does not flow.<br>Before you can create a routing control, you must first create a cluster, and then host the control in a control panel on the cluster. For more information, see [Create routing control structures](https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.create.html) in the Amazon Route 53 Application Recovery Controller Developer Guide. You access one of the endpoints for the cluster to get or update the routing control state to redirect traffic for your application.<br>You must specify Regional endpoints when you work with API cluster operations to use this API operation to list routing controls in Route 53 ARC.<br>Learn more about working with routing controls in the following topics in the Amazon Route 53 Application Recovery Controller Developer Guide:<br>- [Viewing and updating routing control states](https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.update.html)<br>- [Working with routing controls in Route 53 ARC](https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.html)
- HTTP: `POST /` with `X-Amz-Target: ToggleCustomerAPI.ListRoutingControls`
- CLI: `aws route53-recovery-cluster list-routing-controls`
- boto3: `list_routing_controls` (client `route53-recovery-cluster`)
- IAM actions: `route53-recovery-cluster:ListRoutingControls`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RoutingControls`, pageSize `MaxResults`

Request (`ListRoutingControlsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ControlPanelArn` | string | no | length 1..255; pattern `^[A-Za-z0-9:.\/_-]*$` | The Amazon Resource Name (ARN) of the control panel of the routing controls to list. |
| `NextToken` | string | no | length 1..8096; pattern `^[\S]*$` | The token for the next set of results. You receive this token from a previous call. |
| `MaxResults` | integer | no | range 1.. | The number of routing controls objects that you want to return with this call. The default value is 500. |

Response (`ListRoutingControlsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RoutingControls` | list<[RoutingControl](shapes-1.md#routingcontrol)> |  | The list of routing controls. |
| `NextToken` | string | length 1..8096; pattern `^[\S]*$` | The token for the next set of results. You receive this token from a previous call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EndpointTemporarilyUnavailableException`](shapes-1.md#endpointtemporarilyunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRoutingControlState`

- Set the state of the routing control to reroute traffic. You can set the value to ON or OFF. When the state is ON, traffic flows to a cell. When the state is OFF, traffic does not flow.<br>With Route 53 ARC, you can add safety rules for routing controls, which are safeguards for routing control state updates that help prevent unexpected outcomes, like fail open traffic routing. However, there are scenarios when you might want to bypass the routing control safeguards that are enforced with safety rules that you've configured. For example, you might want to fail over quickly for disaster recovery, and one or more safety rules might be unexpectedly preventing you from updating a routing control state to reroute traffic. In a "break glass" scenario like this, you can override one or more safety rules to change a routing control state and fail over your application.<br>The `SafetyRulesToOverride` property enables you override one or more safety rules and update routing control states. For more information, see [Override safety rules to reroute traffic](https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.override-safety-rule.html) in the Amazon Route 53 Application Recovery Controller Developer Guide.<br>You must specify Regional endpoints when you work with API cluster operations to get or update routing control states in Route 53 ARC.<br>To see a code example for getting a routing control state, including accessing Regional cluster endpoints in sequence, see [API examples](https://docs.aws.amazon.com/r53recovery/latest/dg/service_code_examples_actions.html) in the Amazon Route 53 Application Recovery Controller Developer Guide.<br>- [Viewing and updating routing control states](https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.update.html)<br>- [Working with routing controls overall](https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.html)
- HTTP: `POST /` with `X-Amz-Target: ToggleCustomerAPI.UpdateRoutingControlState`
- CLI: `aws route53-recovery-cluster update-routing-control-state`
- boto3: `update_routing_control_state` (client `route53-recovery-cluster`)
- IAM actions: `route53-recovery-cluster:UpdateRoutingControlState`

Request (`UpdateRoutingControlStateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoutingControlArn` | string | yes | length 1..255; pattern `^[A-Za-z0-9:.\/_-]*$` | The Amazon Resource Name (ARN) for the routing control that you want to update the state for. |
| `RoutingControlState` | [RoutingControlState](shapes-1.md#routingcontrolstate) | yes |  | The state of the routing control. You can set the value to ON or OFF. |
| `SafetyRulesToOverride` | list<string> | no |  | The Amazon Resource Names (ARNs) for the safety rules that you want to override when you're updating the state of a routing control. You can override one safety rule or multiple safety rules by including one or more ARNs, separated by commas.<br>For more information, see [Override safety rules to reroute traffic](https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.override-safety-rule.html) in the Amazon Route 53 Application Recovery Controller Developer Guide. |

Response (`UpdateRoutingControlStateResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`EndpointTemporarilyUnavailableException`](shapes-1.md#endpointtemporarilyunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRoutingControlStates`

- Set multiple routing control states. You can set the value for each state to be ON or OFF. When the state is ON, traffic flows to a cell. When it's OFF, traffic does not flow.<br>With Route 53 ARC, you can add safety rules for routing controls, which are safeguards for routing control state updates that help prevent unexpected outcomes, like fail open traffic routing. However, there are scenarios when you might want to bypass the routing control safeguards that are enforced with safety rules that you've configured. For example, you might want to fail over quickly for disaster recovery, and one or more safety rules might be unexpectedly preventing you from updating a routing control state to reroute traffic. In a "break glass" scenario like this, you can override one or more safety rules to change a routing control state and fail over your application.<br>The `SafetyRulesToOverride` property enables you override one or more safety rules and update routing control states. For more information, see [Override safety rules to reroute traffic](https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.override-safety-rule.html) in the Amazon Route 53 Application Recovery Controller Developer Guide.<br>You must specify Regional endpoints when you work with API cluster operations to get or update routing control states in Route 53 ARC.<br>To see a code example for getting a routing control state, including accessing Regional cluster endpoints in sequence, see [API examples](https://docs.aws.amazon.com/r53recovery/latest/dg/service_code_examples_actions.html) in the Amazon Route 53 Application Recovery Controller Developer Guide.<br>- [Viewing and updating routing control states](https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.update.html)<br>- [Working with routing controls overall](https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.html)
- HTTP: `POST /` with `X-Amz-Target: ToggleCustomerAPI.UpdateRoutingControlStates`
- CLI: `aws route53-recovery-cluster update-routing-control-states`
- boto3: `update_routing_control_states` (client `route53-recovery-cluster`)
- IAM actions: `route53-recovery-cluster:UpdateRoutingControlStates`

Request (`UpdateRoutingControlStatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateRoutingControlStateEntries` | list<[UpdateRoutingControlStateEntry](shapes-1.md#updateroutingcontrolstateentry)> | yes |  | A set of routing control entries that you want to update. |
| `SafetyRulesToOverride` | list<string> | no |  | The Amazon Resource Names (ARNs) for the safety rules that you want to override when you're updating routing control states. You can override one safety rule or multiple safety rules by including one or more ARNs, separated by commas.<br>For more information, see [Override safety rules to reroute traffic](https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.override-safety-rule.html) in the Amazon Route 53 Application Recovery Controller Developer Guide. |

Response (`UpdateRoutingControlStatesResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`EndpointTemporarilyUnavailableException`](shapes-1.md#endpointtemporarilyunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-cluster/service/2019-12-02/route53-recovery-cluster-2019-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53-recovery-cluster.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/route53-recovery-cluster/2019-12-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-cluster/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
