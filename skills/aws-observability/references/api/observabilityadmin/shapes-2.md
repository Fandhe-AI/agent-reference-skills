---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/observabilityadmin/service/2018-05-10/observabilityadmin-2018-05-10.json
---

# CloudWatch Observability Admin Service data types (observabilityadmin) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `observabilityadmin`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/observabilityadmin/service/2018-05-10/observabilityadmin-2018-05-10.json#L10059-L10072 (shape `WAFLogType`, lines 10059-10072 of the model file, verbatim):

```json
    "com.amazonaws.observabilityadmin#WAFLogType": {
      "type": "enum",
      "members": {
        "WAF_LOGS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "WAF_LOGS"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p> Enumeration of supported WAF log types. Currently only WAF_LOGS is supported. </p>"
      }
    },
```

## Options / Props

### TelemetryDestinationConfiguration

- Kind: structure
- Configuration specifying where and how telemetry data should be delivered for Amazon Web Services resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationType` | [DestinationType](shapes-1.md#destinationtype) | no |  | The type of destination for the telemetry data (e.g., "Amazon CloudWatch Logs", "S3"). |
| `DestinationPattern` | string | no |  | The pattern used to generate the destination path or name, supporting macros like \<resourceId> and \<accountId>. |
| `RetentionInDays` | integer | no | range 1..3653 | The number of days to retain the telemetry data in the destination. |
| `VPCFlowLogParameters` | [VPCFlowLogParameters](shapes-1.md#vpcflowlogparameters) | no |  | Configuration parameters specific to VPC Flow Logs when VPC is the resource type. |
| `CloudtrailParameters` | [CloudtrailParameters](shapes-1.md#cloudtrailparameters) | no |  | Configuration parameters specific to Amazon Web Services CloudTrail when CloudTrail is the source type. |
| `ELBLoadBalancerLoggingParameters` | [ELBLoadBalancerLoggingParameters](shapes-1.md#elbloadbalancerloggingparameters) | no |  | Configuration parameters specific to ELB load balancer logging when ELB is the resource type. |
| `WAFLoggingParameters` | [WAFLoggingParameters](shapes-2.md#wafloggingparameters) | no |  | Configuration parameters specific to WAF logging when WAF is the resource type. |
| `LogDeliveryParameters` | [LogDeliveryParameters](shapes-1.md#logdeliveryparameters) | no |  | The configuration parameters for log delivery when the resource type supports configurable log types, such as Amazon Bedrock Knowledge Bases, Amazon Bedrock AgentCore payment managers, Amazon Web Services Network Firewall firewalls, or Elastic Load Balancing Application Load Balancers. |
| `MskMonitoringParameters` | [MskMonitoringParameters](shapes-1.md#mskmonitoringparameters) | no |  | Configuration parameters specific to MSK monitoring when MSK is the resource type. |
| `KmsKeyArn` | string | no | length 1..2048; pattern `^arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:\d{12}:key/(mrk-)?[a-f0-9-]+$` | The Amazon Resource Name (ARN) of the customer-managed Amazon Web Services KMS key used to encrypt the log groups created during telemetry rule remediation. |

### TelemetryRule

- Kind: structure
- Defines how telemetry should be configured for specific Amazon Web Services resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of Amazon Web Services resource to configure telemetry for (for example, `AWS::EC2::VPC`, `AWS::EKS::Cluster`, `AWS::ElasticLoadBalancingV2::LoadBalancer`, `AWS::Bedrock::KnowledgeBase`, `AWS::BedrockAgentCore::PaymentManager`, `AWS::XRay::TransactionSearchConfig`, `AWS::CloudWatchOmni`, or `AWS::NetworkFirewall::Firewall`). |
| `TelemetryType` | [TelemetryType](shapes-1.md#telemetrytype) | yes |  | The type of telemetry to collect (Logs, Metrics, Traces, or Insights). |
| `TelemetrySourceTypes` | list<[TelemetrySourceType](shapes-1.md#telemetrysourcetype)> | no |  | The specific telemetry source types to configure for the resource, such as VPC_FLOW_LOGS or EKS_AUDIT_LOGS. TelemetrySourceTypes must be correlated with the specific resource type. |
| `DestinationConfiguration` | [TelemetryDestinationConfiguration](shapes-2.md#telemetrydestinationconfiguration) | no |  | Configuration specifying where and how the telemetry data should be delivered. |
| `Scope` | string | no |  | The organizational scope to which the rule applies, specified using accounts or organizational units. |
| `SelectionCriteria` | string | no |  | Criteria for selecting which resources the rule applies to, such as resource tags. |
| `AllowFieldUpdates` | boolean | no |  | If set to `true`, Amazon CloudWatch Observability Admin detects and remediates configuration drift in telemetry resources that it manages. For example, if a VPC flow log's format, traffic type, or aggregation interval no longer matches the rule's destination configuration, the flow log is replaced with one that matches. Only Observability Admin-managed resources are updated; customer-created resources are never modified. Currently supported for `AWS::EC2::VPC` resources (VPC flow logs). |
| `Regions` | list<string> | no | length 1.. | An optional list of Amazon Web Services Regions where this telemetry rule should be replicated. When specified, the rule is created in the home region and automatically replicated to all listed regions. Mutually exclusive with `AllRegions`. |
| `AllRegions` | boolean | no |  | If set to `true`, the telemetry rule is replicated to all Amazon Web Services Regions where Amazon CloudWatch Observability Admin is available in the current partition. When new regions become available, the rule automatically replicates to them. Mutually exclusive with `Regions`. |

### WAFLogType

- Kind: enum
- Enumeration of supported WAF log types. Currently only WAF_LOGS is supported.

| Value | Description |
|---|---|
| `WAF_LOGS` |  |

### WAFLoggingParameters

- Kind: structure
- Configuration parameters for WAF logging, including redacted fields and logging filters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RedactedFields` | list<[FieldToMatch](shapes-1.md#fieldtomatch)> | no | length ..100 | The fields to redact from WAF logs to protect sensitive information. |
| `LoggingFilter` | [LoggingFilter](shapes-1.md#loggingfilter) | no |  | A filter configuration that determines which WAF log records to include or exclude. |
| `LogType` | [WAFLogType](shapes-2.md#waflogtype) | no |  | The type of WAF logs to collect (currently supports WAF_LOGS). |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/observabilityadmin/service/2018-05-10/observabilityadmin-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
