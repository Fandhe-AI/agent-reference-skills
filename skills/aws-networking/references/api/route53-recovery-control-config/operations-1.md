---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-control-config/service/2020-11-02/route53-recovery-control-config-2020-11-02.json
---

# AWS Route53 Recovery Control Config operations (route53-recovery-control-config)

## Signature / Usage

Operations of `route53-recovery-control-config` (sdkId `Route53 Recovery Control Config`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateCluster`, built from the `smithy.api#http` trait; no values or body.

```http
POST /cluster HTTP/1.1
```

## Options / Props

### `CreateCluster`

- Create a new cluster. A cluster is a set of redundant Regional endpoints against which you can run API calls to update or get the state of one or more routing controls. Each cluster has a name, status, Amazon Resource Name (ARN), and an array of the five cluster endpoints (one for each supported Amazon Web Services Region) that you can use with API calls to the cluster data plane.
- HTTP: `POST /cluster` (success 200)
- CLI: `aws route53-recovery-control-config create-cluster`
- boto3: `create_cluster` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:CreateCluster`, `route53-recovery-control-config:TagResource`

Request (`CreateClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientToken` | string | body | no | length 1..64; pattern `^\S+$` | A unique, case-sensitive string of up to 64 ASCII characters. To make an idempotent API request with an action, specify a client token in the request. |
| `ClusterName` | string | body | yes | length 1..64; pattern `^\S+$` | The name of the cluster. |
| `Tags` | map<string, string> | body | no |  | The tags associated with the cluster. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | body | no |  | The network type of the cluster. NetworkType can be one of the following: IPV4, DUALSTACK. |

Response (`CreateClusterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) | body |  | The cluster that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateControlPanel`

- Creates a new control panel. A control panel represents a group of routing controls that can be changed together in a single transaction. You can use a control panel to centrally view the operational status of applications across your organization, and trigger multi-app failovers in a single transaction, for example, to fail over an Availability Zone or Amazon Web Services Region.
- HTTP: `POST /controlpanel` (success 200)
- CLI: `aws route53-recovery-control-config create-control-panel`
- boto3: `create_control_panel` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:CreateControlPanel`, `route53-recovery-control-config:TagResource`

Request (`CreateControlPanelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientToken` | string | body | no | length 1..64; pattern `^\S+$` | A unique, case-sensitive string of up to 64 ASCII characters. To make an idempotent API request with an action, specify a client token in the request. |
| `ClusterArn` | string | body | yes | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the cluster for the control panel. |
| `ControlPanelName` | string | body | yes | length 1..64; pattern `^\S+$` | The name of the control panel. |
| `Tags` | map<string, string> | body | no |  | The tags associated with the control panel. |

Response (`CreateControlPanelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ControlPanel` | [ControlPanel](shapes-1.md#controlpanel) | body |  | Information about a control panel. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRoutingControl`

- Creates a new routing control.<br>A routing control has one of two states: ON and OFF. You can map the routing control state to the state of an Amazon Route 53 health check, which can be used to control traffic routing.<br>To get or update the routing control state, see the Recovery Cluster (data plane) API actions for Amazon Route 53 Application Recovery Controller.
- HTTP: `POST /routingcontrol` (success 200)
- CLI: `aws route53-recovery-control-config create-routing-control`
- boto3: `create_routing_control` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:CreateRoutingControl`

Request (`CreateRoutingControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientToken` | string | body | no | length 1..64; pattern `^\S+$` | A unique, case-sensitive string of up to 64 ASCII characters. To make an idempotent API request with an action, specify a client token in the request. |
| `ClusterArn` | string | body | yes | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the cluster that includes the routing control. |
| `ControlPanelArn` | string | body | no | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the control panel that includes the routing control. |
| `RoutingControlName` | string | body | yes | length 1..64; pattern `^\S+$` | The name of the routing control. |

Response (`CreateRoutingControlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RoutingControl` | [RoutingControl](shapes-1.md#routingcontrol) | body |  | The routing control that is created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateSafetyRule`

- Creates a safety rule in a control panel. Safety rules let you add safeguards around changing routing control states, and for enabling and disabling routing controls, to help prevent unexpected outcomes.<br>There are two types of safety rules: assertion rules and gating rules.<br>Assertion rule: An assertion rule enforces that, when you change a routing control state, that a certain criteria is met. For example, the criteria might be that at least one routing control state is On after the transaction so that traffic continues to flow to at least one cell for the application. This ensures that you avoid a fail-open scenario.<br>Gating rule: A gating rule lets you configure a gating routing control as an overall "on/off" switch for a group of routing controls. Or, you can configure more complex gating scenarios, for example by configuring multiple gating routing controls.<br>For more information, see [Safety rules](https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.safety-rules.html) in the Amazon Route 53 Application Recovery Controller Developer Guide.
- HTTP: `POST /safetyrule` (success 200)
- CLI: `aws route53-recovery-control-config create-safety-rule`
- boto3: `create_safety_rule` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:CreateSafetyRule`, `route53-recovery-control-config:TagResource`

Request (`CreateSafetyRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssertionRule` | [NewAssertionRule](shapes-1.md#newassertionrule) | body | no |  | The assertion rule requested. |
| `ClientToken` | string | body | no | length 1..64; pattern `^\S+$` | A unique, case-sensitive string of up to 64 ASCII characters. To make an idempotent API request with an action, specify a client token in the request. |
| `GatingRule` | [NewGatingRule](shapes-1.md#newgatingrule) | body | no |  | The gating rule requested. |
| `Tags` | map<string, string> | body | no |  | The tags associated with the safety rule. |

Response (`CreateSafetyRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AssertionRule` | [AssertionRule](shapes-1.md#assertionrule) | body |  | The assertion rule created. |
| `GatingRule` | [GatingRule](shapes-1.md#gatingrule) | body |  | The gating rule created. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCluster`

- Delete a cluster.
- HTTP: `DELETE /cluster/{ClusterArn}` (success 200)
- CLI: `aws route53-recovery-control-config delete-cluster`
- boto3: `delete_cluster` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:DeleteCluster`

Request (`DeleteClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster that you're deleting. |

Response (`DeleteClusterResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteControlPanel`

- Deletes a control panel.
- HTTP: `DELETE /controlpanel/{ControlPanelArn}` (success 200)
- CLI: `aws route53-recovery-control-config delete-control-panel`
- boto3: `delete_control_panel` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:DeleteControlPanel`

Request (`DeleteControlPanelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ControlPanelArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the control panel. |

Response (`DeleteControlPanelResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRoutingControl`

- Deletes a routing control.
- HTTP: `DELETE /routingcontrol/{RoutingControlArn}` (success 200)
- CLI: `aws route53-recovery-control-config delete-routing-control`
- boto3: `delete_routing_control` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:DeleteRoutingControl`

Request (`DeleteRoutingControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RoutingControlArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the routing control that you're deleting. |

Response (`DeleteRoutingControlResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteSafetyRule`

- Deletes a safety rule.<br>/>
- HTTP: `DELETE /safetyrule/{SafetyRuleArn}` (success 200)
- CLI: `aws route53-recovery-control-config delete-safety-rule`
- boto3: `delete_safety_rule` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:DeleteSafetyRule`

Request (`DeleteSafetyRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SafetyRuleArn` | string | uri | yes |  | The ARN of the safety rule. |

Response (`DeleteSafetyRuleResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeCluster`

- Display the details about a cluster. The response includes the cluster name, endpoints, status, and Amazon Resource Name (ARN).
- HTTP: `GET /cluster/{ClusterArn}` (success 200)
- CLI: `aws route53-recovery-control-config describe-cluster`
- boto3: `describe_cluster` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:DescribeCluster`

Request (`DescribeClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster. |

Response (`DescribeClusterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) | body |  | The cluster for the DescribeCluster request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeControlPanel`

- Displays details about a control panel.
- HTTP: `GET /controlpanel/{ControlPanelArn}` (success 200)
- CLI: `aws route53-recovery-control-config describe-control-panel`
- boto3: `describe_control_panel` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:DescribeControlPanel`

Request (`DescribeControlPanelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ControlPanelArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the control panel. |

Response (`DescribeControlPanelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ControlPanel` | [ControlPanel](shapes-1.md#controlpanel) | body |  | Information about the control panel. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeRoutingControl`

- Displays details about a routing control. A routing control has one of two states: ON and OFF. You can map the routing control state to the state of an Amazon Route 53 health check, which can be used to control routing.<br>To get or update the routing control state, see the Recovery Cluster (data plane) API actions for Amazon Route 53 Application Recovery Controller.
- HTTP: `GET /routingcontrol/{RoutingControlArn}` (success 200)
- CLI: `aws route53-recovery-control-config describe-routing-control`
- boto3: `describe_routing_control` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:DescribeRoutingControl`

Request (`DescribeRoutingControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RoutingControlArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the routing control. |

Response (`DescribeRoutingControlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RoutingControl` | [RoutingControl](shapes-1.md#routingcontrol) | body |  | Information about the routing control. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeSafetyRule`

- Returns information about a safety rule.
- HTTP: `GET /safetyrule/{SafetyRuleArn}` (success 200)
- CLI: `aws route53-recovery-control-config describe-safety-rule`
- boto3: `describe_safety_rule` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:DescribeSafetyRule`

Request (`DescribeSafetyRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SafetyRuleArn` | string | uri | yes |  | The ARN of the safety rule. |

Response (`DescribeSafetyRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AssertionRule` | [AssertionRule](shapes-1.md#assertionrule) | body |  | The assertion rule in the response. |
| `GatingRule` | [GatingRule](shapes-1.md#gatingrule) | body |  | The gating rule in the response. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourcePolicy`

- Get information about the resource policy for a cluster.
- HTTP: `GET /resourcePolicy/{ResourceArn}` (success 200)
- CLI: `aws route53-recovery-control-config get-resource-policy`
- boto3: `get_resource_policy` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:GetResourcePolicy`

Request (`GetResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource. |

Response (`GetResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | body | length 2..10240; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]+$` | The resource policy. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListAssociatedRoute53HealthChecks`

- Returns an array of all Amazon Route 53 health checks associated with a specific routing control.
- HTTP: `GET /routingcontrol/{RoutingControlArn}/associatedRoute53HealthChecks` (success 200)
- CLI: `aws route53-recovery-control-config list-associated-route53-health-checks`
- boto3: `list_associated_route53_health_checks` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:ListAssociatedRoute53HealthChecks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `HealthCheckIds`, pageSize `MaxResults`

Request (`ListAssociatedRoute53HealthChecksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `NextToken` | no |  | The token that identifies which batch of results you want to see. |
| `RoutingControlArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the routing control. |

Response (`ListAssociatedRoute53HealthChecksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HealthCheckIds` | list<string> | body |  | Identifiers for the health checks. |
| `NextToken` | string | body | length 1..8096; pattern `^[\S]*$` | Next token for listing health checks. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListClusters`

- Returns an array of all the clusters in an account.
- HTTP: `GET /cluster` (success 200)
- CLI: `aws route53-recovery-control-config list-clusters`
- boto3: `list_clusters` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:ListClusters`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Clusters`, pageSize `MaxResults`

Request (`ListClustersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `NextToken` | no |  | The token that identifies which batch of results you want to see. |

Response (`ListClustersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Clusters` | list<[Cluster](shapes-1.md#cluster)> | body |  | An array of the clusters in an account. |
| `NextToken` | string | body | length 1..8096; pattern `^[\S]*$` | The token that identifies which batch of results you want to see. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListControlPanels`

- Returns an array of control panels in an account or in a cluster.
- HTTP: `GET /controlpanels` (success 200)
- CLI: `aws route53-recovery-control-config list-control-panels`
- boto3: `list_control_panels` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:ListControlPanels`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ControlPanels`, pageSize `MaxResults`

Request (`ListControlPanelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | query `ClusterArn` | no |  | The Amazon Resource Name (ARN) of a cluster. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `NextToken` | no |  | The token that identifies which batch of results you want to see. |

Response (`ListControlPanelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ControlPanels` | list<[ControlPanel](shapes-1.md#controlpanel)> | body |  | The result of a successful ListControlPanel request. |
| `NextToken` | string | body | length 1..8096; pattern `^[\S]*$` | The token that identifies which batch of results you want to see. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRoutingControls`

- Returns an array of routing controls for a control panel. A routing control is an Amazon Route 53 Application Recovery Controller construct that has one of two states: ON and OFF. You can map the routing control state to the state of an Amazon Route 53 health check, which can be used to control routing.
- HTTP: `GET /controlpanel/{ControlPanelArn}/routingcontrols` (success 200)
- CLI: `aws route53-recovery-control-config list-routing-controls`
- boto3: `list_routing_controls` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:ListRoutingControls`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RoutingControls`, pageSize `MaxResults`

Request (`ListRoutingControlsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ControlPanelArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the control panel. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `NextToken` | no |  | The token that identifies which batch of results you want to see. |

Response (`ListRoutingControlsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 1..8096; pattern `^[\S]*$` | The token that identifies which batch of results you want to see. |
| `RoutingControls` | list<[RoutingControl](shapes-1.md#routingcontrol)> | body |  | An array of routing controls. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSafetyRules`

- List the safety rules (the assertion rules and gating rules) that you've defined for the routing controls in a control panel.
- HTTP: `GET /controlpanel/{ControlPanelArn}/safetyrules` (success 200)
- CLI: `aws route53-recovery-control-config list-safety-rules`
- boto3: `list_safety_rules` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:ListSafetyRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SafetyRules`, pageSize `MaxResults`

Request (`ListSafetyRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ControlPanelArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the control panel. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `NextToken` | no |  | The token that identifies which batch of results you want to see. |

Response (`ListSafetyRulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 1..8096; pattern `^[\S]*$` | The token that identifies which batch of results you want to see. |
| `SafetyRules` | list<[Rule](shapes-1.md#rule)> | body |  | The list of safety rules in a control panel. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags for a resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws route53-recovery-control-config list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) for the resource that's tagged. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | The tags associated with the resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds a tag to a resource.
- HTTP: `POST /tags/{ResourceArn}` (success 200)
- CLI: `aws route53-recovery-control-config tag-resource`
- boto3: `tag_resource` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) for the resource that's tagged. |
| `Tags` | map<string, string> | body | yes |  | The tags associated with the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes a tag from a resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 200)
- CLI: `aws route53-recovery-control-config untag-resource`
- boto3: `untag_resource` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) for the resource that's tagged. |
| `TagKeys` | list<string> | query `TagKeys` | yes |  | Keys for the tags to be removed. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateCluster`

- Updates an existing cluster. You can only update the network type of a cluster.
- HTTP: `PUT /cluster` (success 200)
- CLI: `aws route53-recovery-control-config update-cluster`
- boto3: `update_cluster` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:UpdateCluster`

Request (`UpdateClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | body | yes | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the cluster. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | body | yes |  | The network type of the cluster. NetworkType can be one of the following: IPV4, DUALSTACK. |

Response (`UpdateClusterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) | body |  | The cluster that was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateControlPanel`

- Updates a control panel. The only update you can make to a control panel is to change the name of the control panel.
- HTTP: `PUT /controlpanel` (success 200)
- CLI: `aws route53-recovery-control-config update-control-panel`
- boto3: `update_control_panel` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:UpdateControlPanel`

Request (`UpdateControlPanelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ControlPanelArn` | string | body | yes | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the control panel. |
| `ControlPanelName` | string | body | yes | length 1..64; pattern `^\S+$` | The name of the control panel. |

Response (`UpdateControlPanelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ControlPanel` | [ControlPanel](shapes-1.md#controlpanel) | body |  | The control panel to update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRoutingControl`

- Updates a routing control. You can only update the name of the routing control. To get or update the routing control state, see the Recovery Cluster (data plane) API actions for Amazon Route 53 Application Recovery Controller.
- HTTP: `PUT /routingcontrol` (success 200)
- CLI: `aws route53-recovery-control-config update-routing-control`
- boto3: `update_routing_control` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:UpdateRoutingControl`

Request (`UpdateRoutingControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RoutingControlArn` | string | body | yes | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the routing control. |
| `RoutingControlName` | string | body | yes | length 1..64; pattern `^\S+$` | The name of the routing control. |

Response (`UpdateRoutingControlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RoutingControl` | [RoutingControl](shapes-1.md#routingcontrol) | body |  | The routing control that was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateSafetyRule`

- Update a safety rule (an assertion rule or gating rule). You can only update the name and the waiting period for a safety rule. To make other updates, delete the safety rule and create a new one.
- HTTP: `PUT /safetyrule` (success 200)
- CLI: `aws route53-recovery-control-config update-safety-rule`
- boto3: `update_safety_rule` (client `route53-recovery-control-config`)
- IAM actions: `route53-recovery-control-config:UpdateSafetyRule`

Request (`UpdateSafetyRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssertionRuleUpdate` | [AssertionRuleUpdate](shapes-1.md#assertionruleupdate) | body | no |  | The assertion rule to update. |
| `GatingRuleUpdate` | [GatingRuleUpdate](shapes-1.md#gatingruleupdate) | body | no |  | The gating rule to update. |

Response (`UpdateSafetyRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AssertionRule` | [AssertionRule](shapes-1.md#assertionrule) | body |  | The assertion rule updated. |
| `GatingRule` | [GatingRule](shapes-1.md#gatingrule) | body |  | The gating rule updated. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-control-config/service/2020-11-02/route53-recovery-control-config-2020-11-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53-recovery-control-config.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/route53-recovery-control-config/2020-11-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-control-config/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
