---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-readiness/service/2019-12-02/route53-recovery-readiness-2019-12-02.json
---

# AWS Route53 Recovery Readiness data types (route53-recovery-readiness)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `route53-recovery-readiness`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-readiness/service/2019-12-02/route53-recovery-readiness-2019-12-02.json#L2389-L2403 (shape `Message`, lines 2389-2403 of the model file, verbatim):

```json
    "com.amazonaws.route53recoveryreadiness#Message": {
      "type": "structure",
      "members": {
        "MessageText": {
          "target": "com.amazonaws.route53recoveryreadiness#__string",
          "traits": {
            "smithy.api#documentation": "<p>The text of a readiness check message.</p>",
            "smithy.api#jsonName": "messageText"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Information relating to readiness check status.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- User does not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CellOutput

- Kind: structure
- Information about a cell.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CellArn` | string | yes | length 0..256 | The Amazon Resource Name (ARN) for the cell. |
| `CellName` | string | yes | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | The name of the cell. |
| `Cells` | list<string> | yes |  | A list of cell ARNs. |
| `ParentReadinessScopes` | list<string> | yes |  | The readiness scope for the cell, which can be a cell Amazon Resource Name (ARN) or a recovery group ARN. This is a list but currently can have only one element. |
| `Tags` | map<string, string> | no |  | Tags on the resources. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Updating or deleting a resource can cause an inconsistent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DNSTargetResource

- Kind: structure
- A component for DNS/routing control readiness checks and architecture checks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | no |  | The domain name that acts as an ingress point to a portion of the customer application. |
| `HostedZoneArn` | string | no |  | The hosted zone Amazon Resource Name (ARN) that contains the DNS record with the provided name of the target resource. |
| `RecordSetId` | string | no |  | The Route 53 record set ID that uniquely identifies a DNS record, given a name and a type. |
| `RecordType` | string | no |  | The type of DNS record of the target resource. |
| `TargetResource` | [TargetResource](shapes-1.md#targetresource) | no |  | The target resource of the DNS target resource. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ListRulesOutput

- Kind: structure
- Readiness rule information, including the resource type, rule ID, and rule description.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | yes | length 0..64 | The resource type that the readiness rule applies to. |
| `RuleDescription` | string | yes | length 0..256 | The description of a readiness rule. |
| `RuleId` | string | yes | length 0..64 | The ID for the readiness rule. |

### Message

- Kind: structure
- Information relating to readiness check status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MessageText` | string | no |  | The text of a readiness check message. |

### NLBResource

- Kind: structure
- The Network Load Balancer resource that a DNS target resource points to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Network Load Balancer resource Amazon Resource Name (ARN). |

### R53ResourceRecord

- Kind: structure
- The Route 53 resource that a DNS target resource record points to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | no |  | The DNS target domain name. |
| `RecordSetId` | string | no |  | The Route 53 Resource Record Set ID. |

### Readiness

- Kind: enum
- The readiness status.

| Value | Description |
|---|---|
| `READY` |  |
| `NOT_READY` |  |
| `UNKNOWN` |  |
| `NOT_AUTHORIZED` |  |

### ReadinessCheckOutput

- Kind: structure
- A readiness check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReadinessCheckArn` | string | yes | length 0..256 | The Amazon Resource Name (ARN) associated with a readiness check. |
| `ReadinessCheckName` | string | no | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | Name of a readiness check. |
| `ResourceSet` | string | yes | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | Name of the resource set to be checked. |
| `Tags` | map<string, string> | no |  |  |

### ReadinessCheckSummary

- Kind: structure
- Summary of all readiness check statuses in a recovery group, paginated in GetRecoveryGroupReadinessSummary and GetCellReadinessSummary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Readiness` | [Readiness](shapes-1.md#readiness) | no |  | The readiness status of this readiness check. |
| `ReadinessCheckName` | string | no |  | The name of a readiness check. |

### Recommendation

- Kind: structure
- Recommendations that are provided to make an application more recovery resilient.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendationText` | string | yes |  | Text of the recommendations that are provided to make an application more recovery resilient. |

### RecoveryGroupOutput

- Kind: structure
- A representation of the application, typically containing multiple cells.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cells` | list<string> | yes |  | A list of a cell's Amazon Resource Names (ARNs). |
| `RecoveryGroupArn` | string | yes | length 0..256 | The Amazon Resource Name (ARN) for the recovery group. |
| `RecoveryGroupName` | string | yes | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | The name of the recovery group. |
| `Tags` | map<string, string> | no |  | The tags associated with the recovery group. |

### Resource

- Kind: structure
- The resource element of a resource set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComponentId` | string | no |  | The component identifier of the resource, generated when DNS target resource is used. |
| `DnsTargetResource` | [DNSTargetResource](shapes-1.md#dnstargetresource) | no |  | The DNS target resource. |
| `ReadinessScopes` | list<string> | no |  | A list of recovery group Amazon Resource Names (ARNs) and cell ARNs that this resource is contained within. |
| `ResourceArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon Web Services resource. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceResult

- Kind: structure
- The result of a successful Resource request, with status for an individual resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComponentId` | string | no |  | The component id of the resource. |
| `LastCheckedTimestamp` | timestamp | yes |  | The time (UTC) that the resource was last checked for readiness, in ISO-8601 format. |
| `Readiness` | [Readiness](shapes-1.md#readiness) | yes |  | The readiness of a resource. |
| `ResourceArn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |

### ResourceSetOutput

- Kind: structure
- A collection of resources of the same type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceSetArn` | string | yes | length 0..256 | The Amazon Resource Name (ARN) for the resource set. |
| `ResourceSetName` | string | yes | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | The name of the resource set. |
| `ResourceSetType` | string | yes | pattern `^AWS::[A-Za-z0-9]+::[A-Za-z0-9]+$` | The resource type of the resources in the resource set. Enter one of the following values for resource type:<br>AWS::ApiGateway::Stage, AWS::ApiGatewayV2::Stage, AWS::AutoScaling::AutoScalingGroup, AWS::CloudWatch::Alarm, AWS::EC2::CustomerGateway, AWS::DynamoDB::Table, AWS::EC2::Volume, AWS::ElasticLoadBalancing::LoadBalancer, AWS::ElasticLoadBalancingV2::LoadBalancer, AWS::Lambda::Function, AWS::MSK::Cluster, AWS::RDS::DBCluster, AWS::Route53::HealthCheck, AWS::SQS::Queue, AWS::SNS::Topic, AWS::SNS::Subscription, AWS::EC2::VPC, AWS::EC2::VPNConnection, AWS::EC2::VPNGateway, AWS::Route53RecoveryReadiness::DNSTargetResource |
| `Resources` | list<[Resource](shapes-1.md#resource)> | yes |  | A list of resource objects. |
| `Tags` | map<string, string> | no |  |  |

### RuleResult

- Kind: structure
- The result of a successful Rule request, with status for an individual rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastCheckedTimestamp` | timestamp | yes |  | The time the resource was last checked for readiness, in ISO-8601 format, UTC. |
| `Messages` | list<[Message](shapes-1.md#message)> | yes |  | Details about the resource's readiness. |
| `Readiness` | [Readiness](shapes-1.md#readiness) | yes |  | The readiness at rule level. |
| `RuleId` | string | yes |  | The identifier of the rule. |

### TargetResource

- Kind: structure
- The target resource that the Route 53 record points to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NLBResource` | [NLBResource](shapes-1.md#nlbresource) | no |  | The Network Load Balancer Resource. |
| `R53Resource` | [R53ResourceRecord](shapes-1.md#r53resourcerecord) | no |  | The Route 53 resource. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an AWS service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-readiness/service/2019-12-02/route53-recovery-readiness-2019-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
