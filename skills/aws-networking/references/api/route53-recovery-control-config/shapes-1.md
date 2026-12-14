---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-control-config/service/2020-11-02/route53-recovery-control-config-2020-11-02.json
---

# AWS Route53 Recovery Control Config data types (route53-recovery-control-config)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `route53-recovery-control-config`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-control-config/service/2020-11-02/route53-recovery-control-config-2020-11-02.json#L32-L49 (shape `AccessDeniedException`, lines 32-49 of the model file, verbatim):

```json
    "com.amazonaws.route53recoverycontrolconfig#AccessDeniedException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.route53recoverycontrolconfig#__string",
          "traits": {
            "smithy.api#clientOptional": {},
            "smithy.api#jsonName": "message",
            "smithy.api#required": {}
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>403 response - You do not have sufficient access to perform this action.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- 403 response - You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### AssertionRule

- Kind: structure
- An assertion rule enforces that, when you change a routing control state, that the criteria that you set in the rule configuration is met. Otherwise, the change to the routing control is not accepted. For example, the criteria might be that at least one routing control state is On after the transaction so that traffic continues to flow to at least one cell for the application. This ensures that you avoid a fail-open scenario.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssertedControls` | list<string> | yes |  | The routing controls that are part of transactions that are evaluated to determine if a request to change a routing control state is allowed. For example, you might include three routing controls, one for each of three Amazon Web Services Regions. |
| `ControlPanelArn` | string | yes | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the control panel. |
| `Name` | string | yes | length 1..64; pattern `^\S+$` | Name of the assertion rule. You can use any non-white space character in the name. |
| `RuleConfig` | [RuleConfig](shapes-1.md#ruleconfig) | yes |  | The criteria that you set for specific assertion routing controls (AssertedControls) that designate how many routing control states must be ON as the result of a transaction. For example, if you have three assertion routing controls, you might specify ATLEAST 2 for your rule configuration. This means that at least two assertion routing control states must be ON, so that at least two Amazon Web Services Regions have traffic flowing to them. |
| `SafetyRuleArn` | string | yes | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the assertion rule. |
| `Status` | [Status](shapes-1.md#status) | yes |  | The deployment status of an assertion rule. Status can be one of the following: PENDING, DEPLOYED, PENDING_DELETION. |
| `WaitPeriodMs` | integer | yes |  | An evaluation period, in milliseconds (ms), during which any request against the target routing controls will fail. This helps prevent "flapping" of state. The wait period is 5000 ms by default, but you can choose a custom value. |
| `Owner` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the assertion rule owner. |

### AssertionRuleUpdate

- Kind: structure
- An update to an assertion rule. You can update the name or the evaluation period (wait period). If you don't specify one of the items to update, the item is unchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^\S+$` | The name of the assertion rule. You can use any non-white space character in the name. |
| `SafetyRuleArn` | string | yes | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the assertion rule. |
| `WaitPeriodMs` | integer | yes |  | An evaluation period, in milliseconds (ms), during which any request against the target routing controls will fail. This helps prevent "flapping" of state. The wait period is 5000 ms by default, but you can choose a custom value. |

### Cluster

- Kind: structure
- A set of five redundant Regional endpoints against which you can execute API calls to update or get the state of routing controls. You can host multiple control panels and routing controls on one cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | no | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the cluster. |
| `ClusterEndpoints` | list<[ClusterEndpoint](shapes-1.md#clusterendpoint)> | no |  | Endpoints for a cluster. Specify one of these endpoints when you want to set or retrieve a routing control state in the cluster.<br>To get or update the routing control state, see the Amazon Route 53 Application Recovery Controller Routing Control Actions. |
| `Name` | string | no | length 1..64; pattern `^\S+$` | The name of the cluster. |
| `Status` | [Status](shapes-1.md#status) | no |  | Deployment status of a resource. Status can be one of the following: PENDING, DEPLOYED, PENDING_DELETION. |
| `Owner` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the cluster owner. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The network type of the cluster. NetworkType can be one of the following: IPV4, DUALSTACK. |

### ClusterEndpoint

- Kind: structure
- A cluster endpoint. Specify an endpoint when you want to set or retrieve a routing control state in the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Endpoint` | string | no | length 1..128; pattern `^[A-Za-z0-9:.\/_-]*$` | A cluster endpoint. Specify an endpoint and Amazon Web Services Region when you want to set or retrieve a routing control state in the cluster.<br>To get or update the routing control state, see the Amazon Route 53 Application Recovery Controller Routing Control Actions. |
| `Region` | string | no | length 1..32; pattern `^\S+$` | The Amazon Web Services Region for a cluster endpoint. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- 409 response - ConflictException. You might be using a predefined variable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### ControlPanel

- Kind: structure
- A control panel represents a group of routing controls that can be changed together in a single transaction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | no | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the cluster that includes the control panel. |
| `ControlPanelArn` | string | no | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the control panel. |
| `DefaultControlPanel` | boolean | no |  | A flag that Amazon Route 53 Application Recovery Controller sets to true to designate the default control panel for a cluster. When you create a cluster, Amazon Route 53 Application Recovery Controller creates a control panel, and sets this flag for that control panel. If you create a control panel yourself, this flag is set to false. |
| `Name` | string | no | length 1..64; pattern `^\S+$` | The name of the control panel. You can use any non-white space character in the name. |
| `RoutingControlCount` | integer | no |  | The number of routing controls in the control panel. |
| `Status` | [Status](shapes-1.md#status) | no |  | The deployment status of control panel. Status can be one of the following: PENDING, DEPLOYED, PENDING_DELETION. |
| `Owner` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the control panel owner. |

### GatingRule

- Kind: structure
- A gating rule verifies that a gating routing control or set of gating routing controls, evaluates as true, based on a rule configuration that you specify, which allows a set of routing control state changes to complete.<br>For example, if you specify one gating routing control and you set the Type in the rule configuration to OR, that indicates that you must set the gating routing control to On for the rule to evaluate as true; that is, for the gating control "switch" to be "On". When you do that, then you can update the routing control states for the target routing controls that you specify in the gating rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ControlPanelArn` | string | yes | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the control panel. |
| `GatingControls` | list<string> | yes |  | An array of gating routing control Amazon Resource Names (ARNs). For a simple "on/off" switch, specify the ARN for one routing control. The gating routing controls are evaluated by the rule configuration that you specify to determine if the target routing control states can be changed. |
| `Name` | string | yes | length 1..64; pattern `^\S+$` | The name for the gating rule. You can use any non-white space character in the name. |
| `RuleConfig` | [RuleConfig](shapes-1.md#ruleconfig) | yes |  | The criteria that you set for gating routing controls that designate how many of the routing control states must be ON to allow you to update target routing control states. |
| `SafetyRuleArn` | string | yes | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the gating rule. |
| `Status` | [Status](shapes-1.md#status) | yes |  | The deployment status of a gating rule. Status can be one of the following: PENDING, DEPLOYED, PENDING_DELETION. |
| `TargetControls` | list<string> | yes |  | An array of target routing control Amazon Resource Names (ARNs) for which the states can only be updated if the rule configuration that you specify evaluates to true for the gating routing control. As a simple example, if you have a single gating control, it acts as an overall "on/off" switch for a set of target routing controls. You can use this to manually override automated failover, for example. |
| `WaitPeriodMs` | integer | yes |  | An evaluation period, in milliseconds (ms), during which any request against the target routing controls will fail. This helps prevent "flapping" of state. The wait period is 5000 ms by default, but you can choose a custom value. |
| `Owner` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the gating rule owner. |

### GatingRuleUpdate

- Kind: structure
- Update to a gating rule. You can update the name or the evaluation period (wait period). If you don't specify one of the items to update, the item is unchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^\S+$` | The name for the gating rule. You can use any non-white space character in the name. |
| `SafetyRuleArn` | string | yes | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the gating rule. |
| `WaitPeriodMs` | integer | yes |  | An evaluation period, in milliseconds (ms), during which any request against the target routing controls will fail. This helps prevent "flapping" of state. The wait period is 5000 ms by default, but you can choose a custom value. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- 500 response - InternalServiceError. Temporary service error. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### NetworkType

- Kind: enum
- The network type of a cluster. NetworkType can be one of the following:<br>IPV4: Cluster endpoints support IPv4 only.<br>DUALSTACK: Cluster endpoints support both IPv4 and IPv6.

| Value | Description |
|---|---|
| `IPV4` |  |
| `DUALSTACK` |  |

### NewAssertionRule

- Kind: structure
- A new assertion rule for a control panel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssertedControls` | list<string> | yes |  | The routing controls that are part of transactions that are evaluated to determine if a request to change a routing control state is allowed. For example, you might include three routing controls, one for each of three Amazon Web Services Regions. |
| `ControlPanelArn` | string | yes | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) for the control panel. |
| `Name` | string | yes | length 1..64; pattern `^\S+$` | The name of the assertion rule. You can use any non-white space character in the name. |
| `RuleConfig` | [RuleConfig](shapes-1.md#ruleconfig) | yes |  | The criteria that you set for specific assertion controls (routing controls) that designate how many control states must be ON as the result of a transaction. For example, if you have three assertion controls, you might specify ATLEAST 2 for your rule configuration. This means that at least two assertion controls must be ON, so that at least two Amazon Web Services Regions have traffic flowing to them. |
| `WaitPeriodMs` | integer | yes |  | An evaluation period, in milliseconds (ms), during which any request against the target routing controls will fail. This helps prevent "flapping" of state. The wait period is 5000 ms by default, but you can choose a custom value. |

### NewGatingRule

- Kind: structure
- A new gating rule for a control panel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ControlPanelArn` | string | yes | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the control panel. |
| `GatingControls` | list<string> | yes |  | The gating controls for the new gating rule. That is, routing controls that are evaluated by the rule configuration that you specify. |
| `Name` | string | yes | length 1..64; pattern `^\S+$` | The name for the new gating rule. |
| `RuleConfig` | [RuleConfig](shapes-1.md#ruleconfig) | yes |  | The criteria that you set for specific gating controls (routing controls) that designate how many control states must be ON to allow you to change (set or unset) the target control states. |
| `TargetControls` | list<string> | yes |  | Routing controls that can only be set or unset if the specified RuleConfig evaluates to true for the specified GatingControls. For example, say you have three gating controls, one for each of three Amazon Web Services Regions. Now you specify ATLEAST 2 as your RuleConfig. With these settings, you can only change (set or unset) the routing controls that you have specified as TargetControls if that rule evaluates to true.<br>In other words, your ability to change the routing controls that you have specified as TargetControls is gated by the rule that you set for the routing controls in GatingControls. |
| `WaitPeriodMs` | integer | yes |  | An evaluation period, in milliseconds (ms), during which any request against the target routing controls will fail. This helps prevent "flapping" of state. The wait period is 5000 ms by default, but you can choose a custom value. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- 404 response - MalformedQueryString. The query string contains a syntax error or resource not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### RoutingControl

- Kind: structure
- A routing control has one of two states: ON and OFF. You can map the routing control state to the state of an Amazon Route 53 health check, which can be used to control traffic routing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ControlPanelArn` | string | no | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the control panel that includes the routing control. |
| `Name` | string | no | length 1..64; pattern `^\S+$` | The name of the routing control. |
| `RoutingControlArn` | string | no | length 1..256; pattern `^[A-Za-z0-9:\/_-]*$` | The Amazon Resource Name (ARN) of the routing control. |
| `Status` | [Status](shapes-1.md#status) | no |  | The deployment status of a routing control. Status can be one of the following: PENDING, DEPLOYED, PENDING_DELETION. |
| `Owner` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the routing control owner. |

### Rule

- Kind: structure
- A safety rule. A safety rule can be an assertion rule or a gating rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ASSERTION` | [AssertionRule](shapes-1.md#assertionrule) | no |  | An assertion rule enforces that, when a routing control state is changed, the criteria set by the rule configuration is met. Otherwise, the change to the routing control state is not accepted. For example, the criteria might be that at least one routing control state is On after the transaction so that traffic continues to flow to at least one cell for the application. This ensures that you avoid a fail-open scenario. |
| `GATING` | [GatingRule](shapes-1.md#gatingrule) | no |  | A gating rule verifies that a gating routing control or set of gating routing controls, evaluates as true, based on a rule configuration that you specify, which allows a set of routing control state changes to complete.<br>For example, if you specify one gating routing control and you set the Type in the rule configuration to OR, that indicates that you must set the gating routing control to On for the rule to evaluate as true; that is, for the gating control "switch" to be "On". When you do that, then you can update the routing control states for the target routing controls that you specify in the gating rule. |

### RuleConfig

- Kind: structure
- The rule configuration for an assertion rule. That is, the criteria that you set for specific assertion controls (routing controls) that specify how many control states must be ON after a transaction completes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Inverted` | boolean | yes |  | Logical negation of the rule. If the rule would usually evaluate true, it's evaluated as false, and vice versa. |
| `Threshold` | integer | yes |  | The value of N, when you specify an ATLEAST rule type. That is, Threshold is the number of controls that must be set when you specify an ATLEAST type. |
| `Type` | [RuleType](shapes-1.md#ruletype) | yes |  | A rule can be one of the following: ATLEAST, AND, or OR. |

### RuleType

- Kind: enum
- An enumerated type that determines how the evaluated rules are processed. RuleType can be one of the following:<br>ATLEAST - At least N routing controls must be set. You specify N as the Threshold in the rule configuration.<br>AND - All routing controls must be set. This is a shortcut for "At least N," where N is the total number of controls in the rule.<br>OR - Any control must be set. This is a shortcut for "At least N," where N is 1.

| Value | Description |
|---|---|
| `ATLEAST` |  |
| `AND` |  |
| `OR` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- 402 response - You attempted to create more resources than the service allows based on service quotas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### Status

- Kind: enum
- The deployment status of a resource. Status can be one of the following:<br>PENDING: Amazon Route 53 Application Recovery Controller is creating the resource.<br>DEPLOYED: The resource is deployed and ready to use.<br>PENDING_DELETION: Amazon Route 53 Application Recovery Controller is deleting the resource.

| Value | Description |
|---|---|
| `PENDING` |  |
| `DEPLOYED` |  |
| `PENDING_DELETION` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- 429 response - LimitExceededException or TooManyRequestsException.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- 400 response - Multiple causes. For example, you might have a malformed query string and input parameter might be out of range, or you might have used parameters together incorrectly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-control-config/service/2020-11-02/route53-recovery-control-config-2020-11-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
