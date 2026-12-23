---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json
---

# AWS SecurityHub data types (securityhub) (part 5/9)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `securityhub`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json#L26513-L26523 (shape `DateRangeUnit`, lines 26513-26523 of the model file, verbatim):

```json
    "com.amazonaws.securityhub#DateRangeUnit": {
      "type": "enum",
      "members": {
        "DAYS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "DAYS"
          }
        }
      }
    },
```

## Options / Props

### AccountFreeTrialStatus

- Kind: structure
- The free trial status of each Security Hub feature for an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | pattern `^[0-9]{12}$` | The Amazon Web Services account identifier that the free trial statuses apply to. |
| `EvaluatedAt` | timestamp | yes |  | The date and time at which Security Hub evaluated the free trial statuses for this account. Every status in `FreeTrialStatuses` reflects this point in time. |
| `FreeTrialStatuses` | list<[FreeTrialStatus](shapes-5.md#freetrialstatus)> | yes | length 0..50 | An array of free trial statuses, one for each feature that has a free trial period for the account. The array is empty if the account has no free trial to report. |

### AssociationFilters

- Kind: structure
- Options for filtering the `ListConfigurationPolicyAssociations` response. You can filter by the Amazon Resource Name (ARN) or universally unique identifier (UUID) of a configuration policy, `AssociationType`, or `AssociationStatus`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationPolicyId` | string | no | pattern `\S` | The ARN or UUID of the configuration policy. |
| `AssociationType` | [AssociationType](shapes-1.md#associationtype) | no |  | Indicates whether the association between a target and a configuration was directly applied by the Security Hub CSPM delegated administrator or inherited from a parent. |
| `AssociationStatus` | [ConfigurationPolicyAssociationStatus](shapes-5.md#configurationpolicyassociationstatus) | no |  | The current status of the association between a target and a configuration policy. Possible values are `PENDING`, `SUCCESS`, `FAILED`, and `DISABLED`. The value is `DISABLED` when central configuration is disabled because the organization is managed by Security Hub CSPM policies in Organizations. |

### AwsRoute53HostedZoneDetails

- Kind: structure
- Provides details about a specified Amazon Route 53 hosted zone, including the four name servers assigned to the hosted zone. A hosted zone represents a collection of records that can be managed together, belonging to a single parent domain name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostedZone` | [AwsRoute53HostedZoneObjectDetails](shapes-4.md#awsroute53hostedzoneobjectdetails) | no |  | An object that contains information about the specified hosted zone. |
| `Vpcs` | list<[AwsRoute53HostedZoneVpcDetails](shapes-4.md#awsroute53hostedzonevpcdetails)> | no |  | An object that contains information about the Amazon Virtual Private Clouds (Amazon VPCs) that are associated with the specified hosted zone. |
| `NameServers` | list<string> | no |  | An object that contains a list of the authoritative name servers for a hosted zone or for a reusable delegation set. |
| `QueryLoggingConfig` | [AwsRoute53QueryLoggingConfigDetails](shapes-5.md#awsroute53queryloggingconfigdetails) | no |  | An array that contains one `QueryLoggingConfig` element for each DNS query logging configuration that is associated with the current Amazon Web Services account. |

### AwsRoute53QueryLoggingConfigDetails

- Kind: structure
- Provides details about a specified Amazon Route 53 configuration for DNS query logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsLogGroupArn` | [CloudWatchLogsLogGroupArnConfigDetails](shapes-5.md#cloudwatchlogsloggrouparnconfigdetails) | no |  | The Amazon Resource Name (ARN) of the Amazon CloudWatch Logs log group that Route 53 is publishing logs to. |

### AwsSecretsManagerSecretDetails

- Kind: structure
- Details about an Secrets Manager secret.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RotationRules` | [AwsSecretsManagerSecretRotationRules](shapes-5.md#awssecretsmanagersecretrotationrules) | no |  | Defines the rotation schedule for the secret. |
| `RotationOccurredWithinFrequency` | boolean | no |  | Whether the rotation occurred within the specified rotation frequency. |
| `KmsKeyId` | string | no | pattern `\S` | The ARN, Key ID, or alias of the KMS key used to encrypt the `SecretString` or `SecretBinary` values for versions of this secret. |
| `RotationEnabled` | boolean | no |  | Whether rotation is enabled. |
| `RotationLambdaArn` | string | no | pattern `\S` | The ARN of the Lambda function that rotates the secret. |
| `Deleted` | boolean | no |  | Whether the secret is deleted. |
| `Name` | string | no | pattern `\S` | The name of the secret. |
| `Description` | string | no | pattern `\S` | The user-provided description of the secret. |

### AwsSecretsManagerSecretRotationRules

- Kind: structure
- Defines the rotation schedule for the secret.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomaticallyAfterDays` | integer | no |  | The number of days after the previous rotation to rotate the secret. |

### AwsSecurityFindingIdentifier

- Kind: structure
- Identifies which finding to get the finding history for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | pattern `\S` | The identifier of the finding that was specified by the finding provider. |
| `ProductArn` | string | yes | pattern `\S` | The ARN generated by Security Hub CSPM that uniquely identifies a product that generates findings. This can be the ARN for a third-party product that is integrated with Security Hub CSPM, or the ARN for a custom integration. |

### AwsSnsTopicDetails

- Kind: structure
- Provides information about an Amazon SNS topic to which notifications can be published.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsMasterKeyId` | string | no | pattern `\S` | The ID of an Amazon Web Services managed key for Amazon SNS or a customer managed key. |
| `Subscription` | list<[AwsSnsTopicSubscription](shapes-5.md#awssnstopicsubscription)> | no |  | Subscription is an embedded property that describes the subscription endpoints of an Amazon SNS topic. |
| `TopicName` | string | no | pattern `\S` | The name of the Amazon SNS topic. |
| `Owner` | string | no | pattern `\S` | The subscription's owner. |
| `SqsSuccessFeedbackRoleArn` | string | no | pattern `\S` | Indicates successful message delivery status for an Amazon SNS topic that is subscribed to an Amazon SQS endpoint. |
| `SqsFailureFeedbackRoleArn` | string | no | pattern `\S` | Indicates failed message delivery status for an Amazon SNS topic that is subscribed to an Amazon SQS endpoint. |
| `ApplicationSuccessFeedbackRoleArn` | string | no | pattern `\S` | Indicates failed message delivery status for an Amazon SNS topic that is subscribed to a platform application endpoint. |
| `FirehoseSuccessFeedbackRoleArn` | string | no | pattern `\S` | Indicates successful message delivery status for an Amazon SNS topic that is subscribed to an Amazon Kinesis Data Firehose endpoint. |
| `FirehoseFailureFeedbackRoleArn` | string | no | pattern `\S` | Indicates failed message delivery status for an Amazon SNS topic that is subscribed to an Amazon Kinesis Data Firehose endpoint. |
| `HttpSuccessFeedbackRoleArn` | string | no | pattern `\S` | Indicates successful message delivery status for an Amazon SNS topic that is subscribed to an HTTP endpoint. |
| `HttpFailureFeedbackRoleArn` | string | no | pattern `\S` | Indicates failed message delivery status for an Amazon SNS topic that is subscribed to an HTTP endpoint. |

### AwsSnsTopicSubscription

- Kind: structure
- A wrapper type for the attributes of an Amazon SNS subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Endpoint` | string | no | pattern `\S` | The subscription's endpoint (format depends on the protocol). |
| `Protocol` | string | no | pattern `\S` | The subscription's protocol. |

### AwsSqsQueueDetails

- Kind: structure
- Data about a queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsDataKeyReusePeriodSeconds` | integer | no |  | The length of time, in seconds, for which Amazon SQS can reuse a data key to encrypt or decrypt messages before calling KMS again. |
| `KmsMasterKeyId` | string | no | pattern `\S` | The ID of an Amazon Web Services managed key for Amazon SQS or a custom KMS key. |
| `QueueName` | string | no | pattern `\S` | The name of the new queue. |
| `DeadLetterTargetArn` | string | no | pattern `\S` | The ARN of the dead-letter queue to which Amazon SQS moves messages after the value of `maxReceiveCount` is exceeded. |

### AwsSsmComplianceSummary

- Kind: structure
- Provides the details about the compliance status for a patch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no | pattern `\S` | The current patch compliance status. Valid values are as follows:<br>- `COMPLIANT`<br>- `NON_COMPLIANT`<br>- `UNSPECIFIED_DATA` |
| `CompliantCriticalCount` | integer | no |  | For the patches that are compliant, the number that have a severity of `CRITICAL`. |
| `CompliantHighCount` | integer | no |  | For the patches that are compliant, the number that have a severity of `HIGH`. |
| `CompliantMediumCount` | integer | no |  | For the patches that are compliant, the number that have a severity of `MEDIUM`. |
| `ExecutionType` | string | no | pattern `\S` | The type of execution that was used determine compliance. |
| `NonCompliantCriticalCount` | integer | no |  | For the patch items that are noncompliant, the number of items that have a severity of `CRITICAL`. |
| `CompliantInformationalCount` | integer | no |  | For the patches that are compliant, the number that have a severity of `INFORMATIONAL`. |
| `NonCompliantInformationalCount` | integer | no |  | For the patches that are noncompliant, the number that have a severity of `INFORMATIONAL`. |
| `CompliantUnspecifiedCount` | integer | no |  | For the patches that are compliant, the number that have a severity of `UNSPECIFIED`. |
| `NonCompliantLowCount` | integer | no |  | For the patches that are noncompliant, the number that have a severity of `LOW`. |
| `NonCompliantHighCount` | integer | no |  | For the patches that are noncompliant, the number that have a severity of `HIGH`. |
| `CompliantLowCount` | integer | no |  | For the patches that are compliant, the number that have a severity of `LOW`. |
| `ComplianceType` | string | no | pattern `\S` | The type of resource for which the compliance was determined. For `AwsSsmPatchCompliance`, `ComplianceType` is `Patch`. |
| `PatchBaselineId` | string | no | pattern `\S` | The identifier of the patch baseline. The patch baseline lists the patches that are approved for installation. |
| `OverallSeverity` | string | no | pattern `\S` | The highest severity for the patches. Valid values are as follows:<br>- `CRITICAL`<br>- `HIGH`<br>- `MEDIUM`<br>- `LOW`<br>- `INFORMATIONAL`<br>- `UNSPECIFIED` |
| `NonCompliantMediumCount` | integer | no |  | For the patches that are noncompliant, the number that have a severity of `MEDIUM`. |
| `NonCompliantUnspecifiedCount` | integer | no |  | For the patches that are noncompliant, the number that have a severity of `UNSPECIFIED`. |
| `PatchGroup` | string | no | pattern `\S` | The identifier of the patch group for which compliance was determined. A patch group uses tags to group EC2 instances that should have the same patch compliance. |

### AwsSsmPatch

- Kind: structure
- Provides details about the compliance for a patch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComplianceSummary` | [AwsSsmComplianceSummary](shapes-5.md#awsssmcompliancesummary) | no |  | The compliance status details for the patch. |

### AwsSsmPatchComplianceDetails

- Kind: structure
- Provides information about the state of a patch on an instance based on the patch baseline that was used to patch the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Patch` | [AwsSsmPatch](shapes-5.md#awsssmpatch) | no |  | Information about the status of a patch. |

### AwsStepFunctionStateMachineDetails

- Kind: structure
- Provides details about an Step Functions state machine, which is a workflow consisting of a series of event- driven steps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Label` | string | no | pattern `\S` | A user-defined or an auto-generated string that identifies a `Map` state. This parameter is present only if the `stateMachineArn` specified in input is a qualified state machine ARN. |
| `LoggingConfiguration` | [AwsStepFunctionStateMachineLoggingConfigurationDetails](shapes-5.md#awsstepfunctionstatemachineloggingconfigurationdetails) | no |  | Used to set CloudWatch Logs options. |
| `Name` | string | no | pattern `\S` | The name of the state machine. |
| `RoleArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the IAM role used when creating this state machine. |
| `StateMachineArn` | string | no | pattern `\S` | The ARN that identifies the state machine. |
| `Status` | string | no | pattern `\S` | The current status of the state machine. |
| `TracingConfiguration` | [AwsStepFunctionStateMachineTracingConfigurationDetails](shapes-5.md#awsstepfunctionstatemachinetracingconfigurationdetails) | no |  | Specifies whether X-Ray tracing is enabled. |
| `Type` | string | no | pattern `\S` | The type of the state machine (STANDARD or EXPRESS). |

### AwsStepFunctionStateMachineLoggingConfigurationDestinationsCloudWatchLogsLogGroupDetails

- Kind: structure
- An object describing a CloudWatch log group. For more information, see [Amazon Web Services::Logs::LogGroup](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-logs-loggroup.html) in the CloudFormation User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogGroupArn` | string | no | pattern `\S` | The ARN (ends with `:*`) of the CloudWatch Logs log group to which you want your logs emitted. |

### AwsStepFunctionStateMachineLoggingConfigurationDestinationsDetails

- Kind: structure
- An array of objects that describes where your execution history events will be logged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsLogGroup` | [AwsStepFunctionStateMachineLoggingConfigurationDestinationsCloudWatchLogsLogGroupDetails](shapes-5.md#awsstepfunctionstatemachineloggingconfigurationdestinationscloudwatchlogsloggroupdetails) | no |  | An object describing a CloudWatch Logs log group. For more information, see [Amazon Web Services::Logs::LogGroup](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-logs-loggroup.html) in the CloudFormation User Guide. |

### AwsStepFunctionStateMachineLoggingConfigurationDetails

- Kind: structure
- The `LoggingConfiguration` data type is used to set CloudWatch Logs options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Destinations` | list<[AwsStepFunctionStateMachineLoggingConfigurationDestinationsDetails](shapes-5.md#awsstepfunctionstatemachineloggingconfigurationdestinationsdetails)> | no |  | An array of objects that describes where your execution history events will be logged. |
| `IncludeExecutionData` | boolean | no |  | Determines whether execution data is included in your log. When set to false, data is excluded. |
| `Level` | string | no | pattern `\S` | Defines which category of execution history events are logged. |

### AwsStepFunctionStateMachineTracingConfigurationDetails

- Kind: structure
- Specifies whether X-Ray tracing is enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | When set to true, X-Ray tracing is enabled. |

### AwsWafRateBasedRuleDetails

- Kind: structure
- Details about a rate-based rule for global resources. A rate-based rule provides settings to indicate when to allow, block, or count a request. Rate-based rules include the number of requests that arrive over a specified period of time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | no | pattern `\S` | The name of the metrics for the rate-based rule. |
| `Name` | string | no | pattern `\S` | The name of the rate-based rule. |
| `RateKey` | string | no | pattern `\S` | The field that WAF uses to determine whether requests are likely arriving from single source and are subject to rate monitoring. |
| `RateLimit` | long | no |  | The maximum number of requests that have an identical value for the field specified in `RateKey` that are allowed within a five-minute period. If the number of requests exceeds `RateLimit` and the other predicates specified in the rule are met, WAF triggers the action for the rule. |
| `RuleId` | string | no | pattern `\S` | The unique identifier for the rate-based rule. |
| `MatchPredicates` | list<[AwsWafRateBasedRuleMatchPredicate](shapes-5.md#awswafratebasedrulematchpredicate)> | no |  | The predicates to include in the rate-based rule. |

### AwsWafRateBasedRuleMatchPredicate

- Kind: structure
- A match predicate. A predicate might look for characteristics such as specific IP addresses, geographic locations, or sizes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataId` | string | no | pattern `\S` | The unique identifier for the predicate. |
| `Negated` | boolean | no |  | If set to `true`, then the rule actions are performed on requests that match the predicate settings.<br>If set to `false`, then the rule actions are performed on all requests except those that match the predicate settings. |
| `Type` | string | no | pattern `\S` | The type of predicate. Valid values are as follows:<br>- `ByteMatch`<br>- `GeoMatch`<br>- `IPMatch`<br>- `RegexMatch`<br>- `SizeConstraint`<br>- `SqlInjectionMatch`<br>- `XssMatch` |

### AwsWafRegionalRateBasedRuleDetails

- Kind: structure
- contains details about a rate-based rule for Regional resources. A rate-based rule provides settings to indicate when to allow, block, or count a request. Rate-based rules include the number of requests that arrive over a specified period of time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | no | pattern `\S` | The name of the metrics for the rate-based rule. |
| `Name` | string | no | pattern `\S` | The name of the rate-based rule. |
| `RateKey` | string | no | pattern `\S` | The field that WAF uses to determine whether requests are likely arriving from single source and are subject to rate monitoring. |
| `RateLimit` | long | no |  | The maximum number of requests that have an identical value for the field specified in `RateKey` that are allowed within a five-minute period. If the number of requests exceeds `RateLimit` and the other predicates specified in the rule are met, WAF triggers the action for the rule. |
| `RuleId` | string | no | pattern `\S` | The unique identifier for the rate-based rule. |
| `MatchPredicates` | list<[AwsWafRegionalRateBasedRuleMatchPredicate](shapes-5.md#awswafregionalratebasedrulematchpredicate)> | no |  | The predicates to include in the rate-based rule. |

### AwsWafRegionalRateBasedRuleMatchPredicate

- Kind: structure
- Details for a match predicate. A predicate might look for characteristics such as specific IP addresses, geographic locations, or sizes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataId` | string | no | pattern `\S` | The unique identifier for the predicate. |
| `Negated` | boolean | no |  | If set to `true`, then the rule actions are performed on requests that match the predicate settings.<br>If set to `false`, then the rule actions are performed on all requests except those that match the predicate settings. |
| `Type` | string | no | pattern `\S` | The type of predicate. Valid values are as follows:<br>- `ByteMatch`<br>- `GeoMatch`<br>- `IPMatch`<br>- `RegexMatch`<br>- `SizeConstraint`<br>- `SqlInjectionMatch`<br>- `XssMatch` |

### AwsWafRegionalRuleDetails

- Kind: structure
- Provides information about an WAF Regional rule. This rule identifies the web requests that you want to allow, block, or count.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | no | pattern `\S` | A name for the metrics for the rule. |
| `Name` | string | no | pattern `\S` | A descriptive name for the rule. |
| `PredicateList` | list<[AwsWafRegionalRulePredicateListDetails](shapes-5.md#awswafregionalrulepredicatelistdetails)> | no |  | Specifies the `ByteMatchSet`, `IPSet`, `SqlInjectionMatchSet`, `XssMatchSet`, `RegexMatchSet`, `GeoMatchSet`, and `SizeConstraintSet` objects that you want to add to a rule and, for each object, indicates whether you want to negate the settings. |
| `RuleId` | string | no | pattern `\S` | The ID of the rule. |

### AwsWafRegionalRuleGroupDetails

- Kind: structure
- Provides information about an WAF Regional rule group. The rule group is a collection of rules for inspecting and controlling web requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | no | pattern `\S` | A name for the metrics for this rule group. |
| `Name` | string | no | pattern `\S` | The descriptive name of the rule group. |
| `RuleGroupId` | string | no | pattern `\S` | The ID of the rule group. |
| `Rules` | list<[AwsWafRegionalRuleGroupRulesDetails](shapes-5.md#awswafregionalrulegrouprulesdetails)> | no |  | Provides information about the rule statements used to identify the web requests that you want to allow, block, or count. |

### AwsWafRegionalRuleGroupRulesActionDetails

- Kind: structure
- Describes the action that WAF should take on a web request when it matches the criteria defined in the rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | Specifies the `ByteMatchSet`, `IPSet`, `SqlInjectionMatchSet`, `XssMatchSet`, `RegexMatchSet`, `GeoMatchSet`, and `SizeConstraintSet` objects that you want to add to a rule and, for each object, indicates whether you want to negate the settings. |

### AwsWafRegionalRuleGroupRulesDetails

- Kind: structure
- Provides information about the rules attached to a rule group

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [AwsWafRegionalRuleGroupRulesActionDetails](shapes-5.md#awswafregionalrulegrouprulesactiondetails) | no |  | The action that WAF should take on a web request when it matches the criteria defined in the rule. |
| `Priority` | integer | no |  | If you define more than one rule in a web ACL, WAF evaluates each request against the rules in order based on the value of `Priority`. |
| `RuleId` | string | no | pattern `\S` | The ID for a rule. |
| `Type` | string | no | pattern `\S` | The type of rule in the rule group. |

### AwsWafRegionalRulePredicateListDetails

- Kind: structure
- Provides details about the `ByteMatchSet`, `IPSet`, `SqlInjectionMatchSet`, `XssMatchSet`, `RegexMatchSet`, `GeoMatchSet`, and `SizeConstraintSet` objects that you want to add to a rule and, for each object, indicates whether you want to negate the settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataId` | string | no | pattern `\S` | A unique identifier for a predicate in a rule, such as `ByteMatchSetId` or `IPSetId`. |
| `Negated` | boolean | no |  | Specifies if you want WAF to allow, block, or count requests based on the settings in the `ByteMatchSet`, `IPSet`, `SqlInjectionMatchSet`, `XssMatchSet`, `RegexMatchSet`, `GeoMatchSet`, or `SizeConstraintSet`. |
| `Type` | string | no | pattern `\S` | The type of predicate in a rule, such as `ByteMatch` or `IPSet`. |

### AwsWafRegionalWebAclDetails

- Kind: structure
- Provides information about the web access control list (web ACL). The web ACL contains the rules that identify the requests that you want to allow, block, or count.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultAction` | string | no | pattern `\S` | The action to perform if none of the rules contained in the web ACL match. |
| `MetricName` | string | no | pattern `\S` | A name for the metrics for this web ACL. |
| `Name` | string | no | pattern `\S` | A descriptive name for the web ACL. |
| `RulesList` | list<[AwsWafRegionalWebAclRulesListDetails](shapes-5.md#awswafregionalwebaclruleslistdetails)> | no |  | An array that contains the action for each rule in a web ACL, the priority of the rule, and the ID of the rule. |
| `WebAclId` | string | no | pattern `\S` | The ID of the web ACL. |

### AwsWafRegionalWebAclRulesListActionDetails

- Kind: structure
- The action that WAF takes when a web request matches all conditions in the rule, such as allow, block, or count the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | For actions that are associated with a rule, the action that WAF takes when a web request matches all conditions in a rule. |

### AwsWafRegionalWebAclRulesListDetails

- Kind: structure
- A combination of `ByteMatchSet`, `IPSet`, and/or `SqlInjectionMatchSet` objects that identify the web requests that you want to allow, block, or count.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [AwsWafRegionalWebAclRulesListActionDetails](shapes-5.md#awswafregionalwebaclruleslistactiondetails) | no |  | The action that WAF takes when a web request matches all conditions in the rule, such as allow, block, or count the request. |
| `OverrideAction` | [AwsWafRegionalWebAclRulesListOverrideActionDetails](shapes-5.md#awswafregionalwebaclruleslistoverrideactiondetails) | no |  | Overrides the rule evaluation result in the rule group. |
| `Priority` | integer | no |  | The order in which WAF evaluates the rules in a web ACL. |
| `RuleId` | string | no | pattern `\S` | The ID of an WAF Regional rule to associate with a web ACL. |
| `Type` | string | no | pattern `\S` | For actions that are associated with a rule, the action that WAF takes when a web request matches all conditions in a rule. |

### AwsWafRegionalWebAclRulesListOverrideActionDetails

- Kind: structure
- Provides details about the action to use in the place of the action that results from the rule group evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | Overrides the rule evaluation result in the rule group. |

### AwsWafRuleDetails

- Kind: structure
- Provides information about a WAF rule. This rule specifies the web requests that you want to allow, block, or count.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | no | pattern `\S` | The name of the metrics for this rule. |
| `Name` | string | no | pattern `\S` | A descriptive name for the rule. |
| `PredicateList` | list<[AwsWafRulePredicateListDetails](shapes-5.md#awswafrulepredicatelistdetails)> | no |  | Specifies the `ByteMatchSet`, `IPSet`, `SqlInjectionMatchSet`, `XssMatchSet`, `RegexMatchSet`, `GeoMatchSet`, and `SizeConstraintSet` objects that you want to add to a rule and, for each object, indicates whether you want to negate the settings. |
| `RuleId` | string | no | pattern `\S` | The ID of the WAF rule. |

### AwsWafRuleGroupDetails

- Kind: structure
- Provides information about an WAF rule group. A rule group is a collection of rules for inspecting and controlling web requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | no | pattern `\S` | The name of the metrics for this rule group. |
| `Name` | string | no | pattern `\S` | The name of the rule group. |
| `RuleGroupId` | string | no | pattern `\S` | The ID of the rule group. |
| `Rules` | list<[AwsWafRuleGroupRulesDetails](shapes-5.md#awswafrulegrouprulesdetails)> | no |  | Provides information about the rules attached to the rule group. These rules identify the web requests that you want to allow, block, or count. |

### AwsWafRuleGroupRulesActionDetails

- Kind: structure
- Provides information about what action WAF should take on a web request when it matches the criteria defined in the rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | The action that WAF should take on a web request when it matches the rule's statement. |

### AwsWafRuleGroupRulesDetails

- Kind: structure
- Provides information about the rules attached to the rule group. These rules identify the web requests that you want to allow, block, or count.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [AwsWafRuleGroupRulesActionDetails](shapes-5.md#awswafrulegrouprulesactiondetails) | no |  | Provides information about what action WAF should take on a web request when it matches the criteria defined in the rule. |
| `Priority` | integer | no |  | If you define more than one rule in a web ACL, WAF evaluates each request against the rules in order based on the value of `Priority`. |
| `RuleId` | string | no | pattern `\S` | The rule ID for a rule. |
| `Type` | string | no | pattern `\S` | The type of rule. |

### AwsWafRulePredicateListDetails

- Kind: structure
- Provides details about the `ByteMatchSet`, `IPSet`, `SqlInjectionMatchSet`, `XssMatchSet`, `RegexMatchSet`, `GeoMatchSet`, and `SizeConstraintSet` objects that you want to add to a rule and, for each object, indicates whether you want to negate the settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataId` | string | no | pattern `\S` | A unique identifier for a predicate in a rule, such as `ByteMatchSetId` or `IPSetId`. |
| `Negated` | boolean | no |  | Specifies if you want WAF to allow, block, or count requests based on the settings in the `ByteMatchSet`, `IPSet`, `SqlInjectionMatchSet`, `XssMatchSet`, `RegexMatchSet`, `GeoMatchSet`, or `SizeConstraintSet`. |
| `Type` | string | no | pattern `\S` | The type of predicate in a rule, such as `ByteMatch` or `IPSet`. |

### AwsWafv2ActionAllowDetails

- Kind: structure
- Specifies that WAF should allow the request and optionally defines additional custom handling for the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomRequestHandling` | [AwsWafv2CustomRequestHandlingDetails](shapes-5.md#awswafv2customrequesthandlingdetails) | no |  | Defines custom handling for the web request. For information about customizing web requests and responses, see [Customizing web requests and responses in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html) in the WAF Developer Guide.. |

### AwsWafv2ActionBlockDetails

- Kind: structure
- Specifies that WAF should block the request and optionally defines additional custom handling for the response to the web request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomResponse` | [AwsWafv2CustomResponseDetails](shapes-5.md#awswafv2customresponsedetails) | no |  | Defines a custom response for the web request. For information, see [Customizing web requests and responses in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html) in the WAF Developer Guide.. |

### AwsWafv2CustomHttpHeader

- Kind: structure
- A custom header for custom request and response handling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the custom header. |
| `Value` | string | no | pattern `\S` | The value of the custom header. |

### AwsWafv2CustomRequestHandlingDetails

- Kind: structure
- Custom request handling behavior that inserts custom headers into a web request. WAF uses custom request handling when the rule action doesn't block the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InsertHeaders` | list<[AwsWafv2CustomHttpHeader](shapes-5.md#awswafv2customhttpheader)> | no |  | The HTTP headers to insert into the request. |

### AwsWafv2CustomResponseDetails

- Kind: structure
- A custom response to send to the client. You can define a custom response for rule actions and default web ACL actions that are set to block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomResponseBodyKey` | string | no | pattern `\S` | References the response body that you want WAF to return to the web request client. You can define a custom response for a rule action or a default web ACL action that is set to block. |
| `ResponseCode` | integer | no |  | The HTTP status code to return to the client. For a list of status codes that you can use in your custom responses, see [Supported status codes for custom response](https://docs.aws.amazon.com/waf/latest/developerguide/customizing-the-response-status-codes.html) in the WAF Developer Guide. |
| `ResponseHeaders` | list<[AwsWafv2CustomHttpHeader](shapes-5.md#awswafv2customhttpheader)> | no |  | The HTTP headers to use in the response. |

### AwsWafv2RuleGroupDetails

- Kind: structure
- Details about an WAFv2 rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Capacity` | long | no |  | The web ACL capacity units (WCUs) required for this rule group. |
| `Description` | string | no | pattern `\S` | A description of the rule group that helps with identification. |
| `Id` | string | no | pattern `\S` | A unique identifier for the rule group. |
| `Name` | string | no | pattern `\S` | The name of the rule group. You cannot change the name of a rule group after you create it. |
| `Arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the entity. |
| `Rules` | list<[AwsWafv2RulesDetails](shapes-5.md#awswafv2rulesdetails)> | no |  | The Rule statements used to identify the web requests that you want to allow, block, or count. Each rule includes one top-level statement that WAF uses to identify matching web requests, and parameters that govern how WAF handles them. |
| `Scope` | string | no | pattern `\S` | Specifies whether the rule group is for an Amazon CloudFront distribution or for a regional application. A regional application can be an Application Load Balancer (ALB), an Amazon API Gateway REST API, an AppSync GraphQL API, or an Amazon Cognito user pool. |
| `VisibilityConfig` | [AwsWafv2VisibilityConfigDetails](shapes-5.md#awswafv2visibilityconfigdetails) | no |  | Defines and enables Amazon CloudWatch metrics and web request sample collection. |

### AwsWafv2RulesActionCaptchaDetails

- Kind: structure
- Specifies that WAF should run a CAPTCHA check against the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomRequestHandling` | [AwsWafv2CustomRequestHandlingDetails](shapes-5.md#awswafv2customrequesthandlingdetails) | no |  | Defines custom handling for the web request, used when the CAPTCHA inspection determines that the request's token is valid and unexpired. For more information, see [Customizing web requests and responses in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html) in the WAF Developer Guide.. |

### AwsWafv2RulesActionCountDetails

- Kind: structure
- Specifies that WAF should count the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomRequestHandling` | [AwsWafv2CustomRequestHandlingDetails](shapes-5.md#awswafv2customrequesthandlingdetails) | no |  | Defines custom handling for the web request. For more information, see [Customizing web requests and responses in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html) in the WAF Developer Guide.. |

### AwsWafv2RulesActionDetails

- Kind: structure
- The action that WAF should take on a web request when it matches a rule's statement. Settings at the web ACL level can override the rule action setting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Allow` | [AwsWafv2ActionAllowDetails](shapes-5.md#awswafv2actionallowdetails) | no |  | Instructs WAF to allow the web request. |
| `Block` | [AwsWafv2ActionBlockDetails](shapes-5.md#awswafv2actionblockdetails) | no |  | Instructs WAF to block the web request. |
| `Captcha` | [AwsWafv2RulesActionCaptchaDetails](shapes-5.md#awswafv2rulesactioncaptchadetails) | no |  | Instructs WAF to run a CAPTCHA check against the web request. |
| `Count` | [AwsWafv2RulesActionCountDetails](shapes-5.md#awswafv2rulesactioncountdetails) | no |  | Instructs WAF to count the web request and then continue evaluating the request using the remaining rules in the web ACL. |

### AwsWafv2RulesDetails

- Kind: structure
- Provides details about rules in a rule group. A rule identifies web requests that you want to allow, block, or count. Each rule includes one top-level Statement that WAF uses to identify matching web requests, and parameters that govern how WAF handles them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [AwsWafv2RulesActionDetails](shapes-5.md#awswafv2rulesactiondetails) | no |  | The action that WAF should take on a web request when it matches the rule statement. Settings at the web ACL level can override the rule action setting. |
| `Name` | string | no | pattern `\S` | The name of the rule. |
| `OverrideAction` | string | no | pattern `\S` | The action to use in the place of the action that results from the rule group evaluation. |
| `Priority` | integer | no |  | If you define more than one Rule in a WebACL, WAF evaluates each request against the Rules in order based on the value of `Priority`. WAF processes rules with lower priority first. The priorities don't need to be consecutive, but they must all be different. |
| `VisibilityConfig` | [AwsWafv2VisibilityConfigDetails](shapes-5.md#awswafv2visibilityconfigdetails) | no |  | Defines and enables Amazon CloudWatch metrics and web request sample collection. |

### AwsWafv2VisibilityConfigDetails

- Kind: structure
- Defines and enables Amazon CloudWatch metrics and web request sample collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchMetricsEnabled` | boolean | no |  | A boolean indicating whether the associated resource sends metrics to Amazon CloudWatch. For the list of available metrics, see [WAF metrics and dimensions](https://docs.aws.amazon.com/waf/latest/developerguide/monitoring-cloudwatch.html#waf-metrics) in the WAF Developer Guide. |
| `MetricName` | string | no | pattern `\S` | A name of the Amazon CloudWatch metric. |
| `SampledRequestsEnabled` | boolean | no |  | A boolean indicating whether WAF should store a sampling of the web requests that match the rules. You can view the sampled requests through the WAF console. |

### AwsWafv2WebAclActionDetails

- Kind: structure
- Specifies the action that Amazon CloudFront or WAF takes when a web request matches the conditions in the rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Allow` | [AwsWafv2ActionAllowDetails](shapes-5.md#awswafv2actionallowdetails) | no |  | Specifies that WAF should allow requests by default. |
| `Block` | [AwsWafv2ActionBlockDetails](shapes-5.md#awswafv2actionblockdetails) | no |  | Specifies that WAF should block requests by default. |

### AwsWafv2WebAclCaptchaConfigDetails

- Kind: structure
- Specifies how WAF should handle CAPTCHA evaluations for rules that don't have their own `CaptchaConfig` settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImmunityTimeProperty` | [AwsWafv2WebAclCaptchaConfigImmunityTimePropertyDetails](shapes-5.md#awswafv2webaclcaptchaconfigimmunitytimepropertydetails) | no |  | Determines how long a CAPTCHA timestamp in the token remains valid after the client successfully solves a CAPTCHA puzzle. |

### AwsWafv2WebAclCaptchaConfigImmunityTimePropertyDetails

- Kind: structure
- Used for CAPTCHA and challenge token settings. Determines how long a CAPTCHA or challenge timestamp remains valid after WAF updates it for a successful CAPTCHA or challenge response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImmunityTime` | long | no |  | The amount of time, in seconds, that a CAPTCHA or challenge timestamp is considered valid by WAF. |

### AwsWafv2WebAclDetails

- Kind: structure
- Details about an WAFv2 web Access Control List (ACL).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the web ACL. |
| `Arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the web ACL that you want to associate with the resource. |
| `ManagedbyFirewallManager` | boolean | no |  | Indicates whether this web ACL is managed by Firewall Manager. |
| `Id` | string | no | pattern `\S` | A unique identifier for the web ACL. |
| `Capacity` | long | no |  | The web ACL capacity units (WCUs) currently being used by this web ACL. |
| `CaptchaConfig` | [AwsWafv2WebAclCaptchaConfigDetails](shapes-5.md#awswafv2webaclcaptchaconfigdetails) | no |  | Specifies how WAF should handle CAPTCHA evaluations for rules that don't have their own `CaptchaConfig` settings. |
| `DefaultAction` | [AwsWafv2WebAclActionDetails](shapes-5.md#awswafv2webaclactiondetails) | no |  | The action to perform if none of the Rules contained in the web ACL match. |
| `Description` | string | no | pattern `\S` | A description of the web ACL that helps with identification. |
| `Rules` | list<[AwsWafv2RulesDetails](shapes-5.md#awswafv2rulesdetails)> | no |  | The Rule statements used to identify the web requests that you want to allow, block, or count. Each rule includes one top-level statement that WAF uses to identify matching web requests, and parameters that govern how WAF handles them. |
| `VisibilityConfig` | [AwsWafv2VisibilityConfigDetails](shapes-5.md#awswafv2visibilityconfigdetails) | no |  | Defines and enables Amazon CloudWatch metrics and web request sample collection. |

### AwsXrayEncryptionConfigDetails

- Kind: structure
- Information about the encryption configuration for X-Ray.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | no | pattern `\S` | The identifier of the KMS key that is used for encryption. Provided if `Type` is `KMS`. |
| `Status` | string | no | pattern `\S` | The current status of the encryption configuration. Valid values are `ACTIVE` or `UPDATING`.<br>When `Status` is equal to `UPDATING`, X-Ray might use both the old and new encryption. |
| `Type` | string | no | pattern `\S` | The type of encryption. `KMS` indicates that the encryption uses KMS keys. `NONE` indicates the default encryption. |

### BatchUpdateFindingsUnprocessedFinding

- Kind: structure
- A finding from a `BatchUpdateFindings` request that Security Hub CSPM was unable to update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingIdentifier` | [AwsSecurityFindingIdentifier](shapes-5.md#awssecurityfindingidentifier) | yes |  | The identifier of the finding that was not updated. |
| `ErrorCode` | string | yes | pattern `\S` | The code associated with the error. Possible values are:<br>- `ConcurrentUpdateError` - Another request attempted to update the finding while this request was being processed. This error may also occur if you call [`BatchUpdateFindings`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchUpdateFindings.html) and [`BatchImportFindings`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchImportFindings.html) at the same time.<br>- `DuplicatedFindingIdentifier` - The request included two or more findings with the same `FindingIdentifier`.<br>- `FindingNotFound` - The `FindingIdentifier` included in the request did not match an existing finding.<br>- `FindingSizeExceeded` - The finding size was greater than the permissible value of 240 KB.<br>- `InternalFailure` - An internal service failure occurred when updating the finding.<br>- `InvalidInput` - The finding update contained an invalid value that did not satisfy the [Amazon Web Services Security Finding Format](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-findings-format.html) syntax. |
| `ErrorMessage` | string | yes | pattern `\S` | The message associated with the error. Possible values are:<br>- `Concurrent finding updates detected`<br>- `Finding Identifier is duplicated`<br>- `Finding Not Found`<br>- `Finding size exceeded 240 KB`<br>- `Internal service failure`<br>- `Invalid Input` |

### BatchUpdateFindingsV2UnprocessedFindingErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `ResourceNotFoundException` |  |
| `ValidationException` |  |
| `InternalServerException` |  |
| `ConflictException` |  |

### BooleanConfigurationOptions

- Kind: structure
- The options for customizing a security control parameter with a boolean. For a boolean parameter, the options are `true` and `false`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | boolean | no |  | The Security Hub CSPM default value for a boolean parameter. |

### BooleanFilter

- Kind: structure
- Boolean filter for querying findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | boolean | no |  | The value of the boolean. |

### Cell

- Kind: structure
- An occurrence of sensitive data detected in a Microsoft Excel workbook, comma-separated value (CSV) file, or tab-separated value (TSV) file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | long | no |  | The column number of the column that contains the data. For a Microsoft Excel workbook, the column number corresponds to the alphabetical column identifiers. For example, a value of 1 for Column corresponds to the A column in the workbook. |
| `Row` | long | no |  | The row number of the row that contains the data. |
| `ColumnName` | string | no | pattern `\S` | The name of the column that contains the data. |
| `CellReference` | string | no | pattern `\S` | For a Microsoft Excel workbook, provides the location of the cell, as an absolute cell reference, that contains the data. For example, Sheet2!C5 for cell C5 on Sheet2. |

### CidrBlockAssociation

- Kind: structure
- An IPv4 CIDR block association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no | pattern `\S` | The association ID for the IPv4 CIDR block. |
| `CidrBlock` | string | no | pattern `\S` | The IPv4 CIDR block. |
| `CidrBlockState` | string | no | pattern `\S` | Information about the state of the IPv4 CIDR block. |

### City

- Kind: structure
- Information about a city.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CityName` | string | no | pattern `\S` | The name of the city. |

### ClassificationStatus

- Kind: structure
- Provides details about the current status of the sensitive data detection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no | pattern `\S` | The code that represents the status of the sensitive data detection. |
| `Reason` | string | no | pattern `\S` | A longer description of the current status of the sensitive data detection. |

### CloudProviderName

- Kind: enum

| Value | Description |
|---|---|
| `Azure` |  |
| `AWS` |  |
| `GCP` |  |

### CloudWatchLogsLogGroupArnConfigDetails

- Kind: structure
- The Amazon Resource Name (ARN) and other details of the Amazon CloudWatch Logs log group that Amazon Route 53 is publishing logs to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsLogGroupArn` | string | no | pattern `\S` | The ARN of the CloudWatch Logs log group that Route 53 is publishing logs to. |
| `HostedZoneId` | string | no | pattern `\S` | The ID of the hosted zone that CloudWatch Logs is logging queries for. |
| `Id` | string | no | pattern `\S` | The ID for a DNS query logging configuration. |

### CodeRepositoryDetails

- Kind: structure
- Details about an external code repository with which you can connect your Amazon Web Services resources. The connection is established through Amazon Inspector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProviderType` | string | no | pattern `\S` | The type of repository provider. |
| `ProjectName` | string | no | pattern `\S` | The name of the project in the code repository. |
| `CodeSecurityIntegrationArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the code security integration associated with the repository. |

### CodeVulnerabilitiesFilePath

- Kind: structure
- Provides details about where a code vulnerability is located in your Lambda function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndLine` | integer | no |  | The line number of the last line of code in which the vulnerability is located. |
| `FileName` | string | no | pattern `\S` | The name of the file in which the code vulnerability is located. |
| `FilePath` | string | no | pattern `\S` | The file path to the code in which the vulnerability is located. |
| `StartLine` | integer | no |  | The line number of the first line of code in which the vulnerability is located. |

### ComplianceStatus

- Kind: enum

| Value | Description |
|---|---|
| `PASSED` |  |
| `WARNING` |  |
| `FAILED` |  |
| `NOT_AVAILABLE` |  |

### ConfigurationPolicyAssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `SUCCESS` |  |
| `FAILED` |  |
| `DISABLED` |  |

### ConfigurationPolicySummary

- Kind: structure
- An object that contains the details of an Security Hub CSPM configuration policy that’s returned in a `ListConfigurationPolicies` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the configuration policy. |
| `Id` | string | no | pattern `\S` | The universally unique identifier (UUID) of the configuration policy. |
| `Name` | string | no | pattern `\S` | The name of the configuration policy. Alphanumeric characters and the following ASCII characters are permitted: `-, ., !, *, /`. |
| `Description` | string | no | pattern `\S` | The description of the configuration policy. |
| `UpdatedAt` | timestamp | no |  | The date and time, in UTC and ISO 8601 format, that the configuration policy was last updated. |
| `ServiceEnabled` | boolean | no |  | Indicates whether the service that the configuration policy applies to is enabled in the policy. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request causes conflict with the current state of the service resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | pattern `\S` |  |
| `Code` | string | no | pattern `\S` |  |

### ConnectionDirection

- Kind: enum

| Value | Description |
|---|---|
| `INBOUND` |  |
| `OUTBOUND` |  |

### ConnectorAuthStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `FAILED` |  |

### ConnectorProviderName

- Kind: enum

| Value | Description |
|---|---|
| `JIRA_CLOUD` |  |
| `SERVICENOW` |  |
| `AZURE` |  |
| `GCP` |  |

### ConnectorStatus

- Kind: enum

| Value | Description |
|---|---|
| `CONNECTED` |  |
| `DEGRADED` |  |
| `FAILED_TO_CONNECT` |  |
| `PENDING_AUTHORIZATION` |  |
| `PENDING_CONFIGURATION` |  |
| `UNKNOWN` |  |

### ControlFindingGenerator

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD_CONTROL` |  |
| `SECURITY_CONTROL` |  |

### ControlStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### Country

- Kind: structure
- Information about a country.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CountryCode` | string | no | pattern `\S` | The 2-letter ISO 3166 country code for the country. |
| `CountryName` | string | no | pattern `\S` | The name of the country. |

### CriticalitySource

- Kind: structure
- Details the source and reason of a criticality.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | [CriticalitySourceType](shapes-5.md#criticalitysourcetype) | yes |  | The source of the criticality. |
| `Reason` | string | yes | pattern `\S` | The reason the criticality was assigned. |

### CriticalitySourceType

- Kind: enum

| Value | Description |
|---|---|
| `AutomationRule` |  |
| `ResourceName` |  |
| `TagInference` |  |
| `CloudWatchTelemetryInference` |  |
| `InstalledSoftwareAndPackageInference` |  |

### CspmConnectorProviderName

- Kind: enum
- The name of the cloud provider for a CSPM connector.

| Value | Description |
|---|---|
| `AZURE` |  |
| `GCP` |  |

### CspmConnectorStatus

- Kind: enum
- The connectivity status of a CSPM connector.

| Value | Description |
|---|---|
| `CONNECTED` |  |
| `DEGRADED` |  |
| `FAILED_TO_CONNECT` |  |
| `UNKNOWN` |  |

### CspmEnablementStatus

- Kind: enum
- The enablement status of a CSPM connector. Indicates the lifecycle state of the connector resource.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `PENDING_ENABLEMENT` |  |
| `PENDING_UPDATE` |  |
| `PENDING_DELETION` |  |

### Cvss

- Kind: structure
- CVSS scores from the advisory related to the vulnerability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | string | no | pattern `\S` | The version of CVSS for the CVSS score. |
| `BaseScore` | double | no |  | The base CVSS score. |
| `BaseVector` | string | no | pattern `\S` | The base scoring vector for the CVSS score. |
| `Source` | string | no | pattern `\S` | The origin of the original CVSS score and vector. |
| `Adjustments` | list<[Adjustment](shapes-1.md#adjustment)> | no |  | Adjustments to the CVSS metrics. |

### DateFilter

- Kind: structure
- A date filter for querying findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Start` | string | no | pattern `\S` | A timestamp that provides the start date for the date filter.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `End` | string | no | pattern `\S` | A timestamp that provides the end date for the date filter.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `DateRange` | [DateRange](shapes-5.md#daterange) | no |  | A date range for the date filter. |

### DateRange

- Kind: structure
- A date range for the date filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | integer | no |  | A date range value for the date filter. |
| `Unit` | [DateRangeUnit](shapes-5.md#daterangeunit) | no |  | A date range unit for the date filter. |
| `Comparison` | [DateRangeComparison](shapes-5.md#daterangecomparison) | no |  | The condition to apply to a date range filter. If you specify `WITHIN`, Security Hub filters for dates within the specified date range. If you specify `OLDER_THAN`, Security Hub filters for dates before the specified date range. If you don't specify a value, the default is `WITHIN`. |

### DateRangeComparison

- Kind: enum

| Value | Description |
|---|---|
| `WITHIN` |  |
| `OLDER_THAN` |  |

### DateRangeUnit

- Kind: enum

| Value | Description |
|---|---|
| `DAYS` |  |

### DiscoveryType

- Kind: enum

| Value | Description |
|---|---|
| `Managed` |  |
| `SelfHosted` |  |

### DnsRequestAction

- Kind: structure
- Provided if `ActionType` is `DNS_REQUEST`. It provides details about the DNS request that was detected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | no | pattern `\S` | The DNS domain that is associated with the DNS request.<br>Length Constraints: 128. |
| `Protocol` | string | no | pattern `\S` | The protocol that was used for the DNS request.<br>Length Constraints: Minimum length of 1. Maximum length of 64. |
| `Blocked` | boolean | no |  | Indicates whether the DNS request was blocked. |

### DoubleConfigurationOptions

- Kind: structure
- The options for customizing a security control parameter that is a double.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | double | no |  | The Security Hub CSPM default value for a control parameter that is a double. |
| `Min` | double | no |  | The minimum valid value for a control parameter that is a double. |
| `Max` | double | no |  | The maximum valid value for a control parameter that is a double. |

### EnablementStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `PENDING_ENABLEMENT` |  |
| `FAILED_TO_ENABLE` |  |
| `PENDING_UPDATE` |  |
| `FAILED_TO_UPDATE` |  |
| `PENDING_DELETION` |  |
| `FAILED_TO_DELETE` |  |

### EnumConfigurationOptions

- Kind: structure
- The options for customizing a security control parameter that is an enum.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | string | no | pattern `\S` | The Security Hub CSPM default value for a control parameter that is an enum. |
| `AllowedValues` | list<string> | no |  | The valid values for a control parameter that is an enum. |

### EnumListConfigurationOptions

- Kind: structure
- The options for customizing a security control parameter that is a list of enums.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | list<string> | no |  | The Security Hub CSPM default value for a control parameter that is a list of enums. |
| `MaxItems` | integer | no |  | The maximum number of list items that an enum list control parameter can accept. |
| `AllowedValues` | list<string> | no |  | The valid values for a control parameter that is a list of enums. |

### ExportDataType

- Kind: enum
- The category of data that an export job produces. Currently, the only supported value is `FINDINGS`.

| Value | Description |
|---|---|
| `FINDINGS` |  |

### ExportFailureCode

- Kind: enum
- Classifies why a terminal-state export job failed. Present only when `Status` is `FAILED`. Valid values are as follows:<br>- `ACCESS_DENIED` – Security Hub couldn't read a required resource or write to the destination. Verify the bucket policy and key policy.<br>- `RESOURCE_NOT_FOUND` – A referenced destination bucket or Amazon Web Services KMS key no longer exists.<br>- `INTERNAL_ERROR` – An unclassified service-side error occurred. Retry the export, and if the failure persists, contact Amazon Web Services Support.

| Value | Description |
|---|---|
| `ACCESS_DENIED` |  |
| `RESOURCE_NOT_FOUND` |  |
| `INTERNAL_ERROR` |  |

### ExportOutputSummary

- Kind: union
- A summary of the output configuration for an export job. The populated member corresponds to the data type that was exported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Findings` | [FindingsOutputSummary](shapes-5.md#findingsoutputsummary) | no |  | The output configuration summary for a findings export. |

### ExportScopes

- Kind: structure
- Defines the data boundary for a findings export. Scopes determine which organizational units or organizations to retrieve data from.<br>Only a delegated administrator can use this structure. If a delegated administrator omits it, the export covers the entire organization; any other caller exports only findings from its own account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsOrganizations` | list<[AwsOrganizationScope](shapes-4.md#awsorganizationscope)> | no |  | A list of Organizations scopes to include in the export. Each entry in the list specifies an organization or organizational unit to include for the delegated administrator's account. If the list specifies multiple entries, the entries are combined using OR logic. |

### ExportStatus

- Kind: enum
- The state of an export job. Valid values are as follows:<br>- `RUNNING` – The job is queued or in progress.<br>- `SUCCEEDED` – The job completed and the output is available in the destination bucket.<br>- `FAILED` – The job didn't complete. See `FailureCode` and `FailureMessage`.<br>- `CANCELLED` – The job was canceled with `CancelExportJobV2`.

| Value | Description |
|---|---|
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `CANCELLED` |  |

### ExposureFinding

- Kind: structure
- Provides details about an exposure finding and the effect the specific remediation target has on it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetadataUid` | string | yes | pattern `\S` | The unique identifier (ID) of the Security Hub exposure finding, found under the `metadata.uid` field of the finding. |
| `Title` | string | yes | pattern `\S` | The title of the exposure finding. |
| `PreviousSeverity` | [ExposureSeverity](shapes-5.md#exposureseverity) | yes |  | The severity of the exposure finding before the remediation target is resolved. |
| `ProjectedSeverity` | [ExposureSeverity](shapes-5.md#exposureseverity) | yes |  | The severity of the exposure finding after the remediation target is resolved. |
| `Impact` | [ExposureImpact](shapes-5.md#exposureimpact) | yes |  | The impact resolving a remediation target has on the exposure finding.<br>- `Reduces` specifies that resolving the remediation target lowers the severity of the exposure finding, but does not resolve it.<br>- `Resolves` specifies that resolving the remediation target resolves the exposure finding.<br>- `Unchanged` specifies that resolving the remediation target does not change the severity of the exposure finding. |

### ExposureImpact

- Kind: enum

| Value | Description |
|---|---|
| `Reduces` |  |
| `Resolves` |  |
| `Unchanged` |  |

### ExposureSeverity

- Kind: enum

| Value | Description |
|---|---|
| `Informational` |  |
| `Low` |  |
| `Medium` |  |
| `High` |  |
| `Critical` |  |

### ExternalIntegrationConfiguration

- Kind: structure
- Defines the settings and parameters required for integrating external security tools and services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectorArn` | string | no | pattern `\S` | The ARN of the connector that establishes the integration. |

### FeatureDetail

- Kind: structure
- Contains the status and metadata for an opt-in feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureStatus` | [FeatureStatus](shapes-5.md#featurestatus) | no |  | The current enablement status of the feature. Valid values: `ENABLED` \| `DISABLED`. |
| `UpdatedAt` | timestamp | no |  | The date and time when the feature status was last updated. |

### FeatureName

- Kind: enum
- The name of an opt-in feature. Valid values: `NETWORK_SCANNING`.

| Value | Description |
|---|---|
| `NETWORK_SCANNING` |  |

### FeatureStatus

- Kind: enum
- The enablement status of a feature. Valid values: `ENABLED` | `DISABLED`.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### FilePaths

- Kind: structure
- Provides information about the file paths that were affected by the threat.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilePath` | string | no | pattern `\S` | Path to the infected or suspicious file on the resource it was detected on.<br>Length Constraints: Minimum of 1 length. Maximum of 128 length. |
| `FileName` | string | no | pattern `\S` | The name of the infected or suspicious file corresponding to the hash.<br>Length Constraints: Minimum of 1 length. Maximum of 128 length. |
| `ResourceId` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the resource on which the threat was detected.<br>Length Constraints: Minimum of 1 length. Maximum of 128 length. |
| `Hash` | string | no | pattern `\S` | The hash value for the infected or suspicious file.<br>Length Constraints: Minimum of 1 length. Maximum of 128 length. |

### FindingAggregator

- Kind: structure
- A finding aggregator is a Security Hub CSPM resource that specifies cross-Region aggregation settings, including the home Region and any linked Regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingAggregatorArn` | string | no | pattern `\S` | The ARN of the finding aggregator. You use the finding aggregator ARN to retrieve details for, update, and delete the finding aggregator. |

### FindingHistoryRecord

- Kind: structure
- A list of events that changed the specified finding during the specified time period. Each record represents a single finding change event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingIdentifier` | [AwsSecurityFindingIdentifier](shapes-5.md#awssecurityfindingidentifier) | no |  |  |
| `UpdateTime` | timestamp | no |  | A timestamp that indicates when Security Hub CSPM processed the updated finding record.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `FindingCreated` | boolean | no |  | Identifies whether the event marks the creation of a new finding. A value of `True` means that the finding is newly created. A value of `False` means that the finding isn’t newly created. |
| `UpdateSource` | [FindingHistoryUpdateSource](shapes-5.md#findinghistoryupdatesource) | no |  | Identifies the source of the event that changed the finding. For example, an integrated Amazon Web Services service or third-party partner integration may call [`BatchImportFindings`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchImportFindings.html), or an Security Hub CSPM customer may call [`BatchUpdateFindings`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchUpdateFindings.html). |
| `Updates` | list<[FindingHistoryUpdate](shapes-5.md#findinghistoryupdate)> | no |  | An array of objects that provides details about the finding change event, including the Amazon Web Services Security Finding Format (ASFF) field that changed, the value of the field before the change, and the value of the field after the change. |
| `NextToken` | string | no |  | A token for pagination purposes. Provide this token in the subsequent request to [`GetFindingsHistory`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_GetFindingsHistory.html) to get up to an additional 100 results of history for the same finding that you specified in your initial request. |

### FindingHistoryUpdate

- Kind: structure
- An array of objects that provides details about a change to a finding, including the Amazon Web Services Security Finding Format (ASFF) field that changed, the value of the field before the change, and the value of the field after the change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdatedField` | string | no | pattern `\S` | The ASFF field that changed during the finding change event. |
| `OldValue` | string | no | pattern `\S` | The value of the ASFF field before the finding change event. |
| `NewValue` | string | no | pattern `\S` | The value of the ASFF field after the finding change event. To preserve storage and readability, Security Hub CSPM omits this value if [`FindingHistoryRecord`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_FindingHistoryRecord.html) exceeds database limits. |

### FindingHistoryUpdateSource

- Kind: structure
- Identifies the source of the finding change event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [FindingHistoryUpdateSourceType](shapes-5.md#findinghistoryupdatesourcetype) | no |  | Describes the type of finding change event, such as a call to [`BatchImportFindings`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchImportFindings.html) (by an integrated Amazon Web Services service or third party partner integration) or [`BatchUpdateFindings`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchUpdateFindings.html) (by a Security Hub CSPM customer). |
| `Identity` | string | no | pattern `\S` | The identity of the source that initiated the finding change event. For example, the Amazon Resource Name (ARN) of a partner that calls BatchImportFindings or of a customer that calls BatchUpdateFindings. |

### FindingHistoryUpdateSourceType

- Kind: enum

| Value | Description |
|---|---|
| `BATCH_UPDATE_FINDINGS` |  |
| `BATCH_IMPORT_FINDINGS` |  |

### FindingScopes

- Kind: structure
- Defines the data boundary for a findings query. Scopes determine which organizational units or organizations to retrieve data from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsOrganizations` | list<[AwsOrganizationScope](shapes-4.md#awsorganizationscope)> | no |  | A list of Organizations scopes to include in the query results. Each entry in the list specifies an organization or organizational unit to include for the delegated administrator's account. If the list specifies multiple entries, the entries are combined using OR logic. |

### FindingsExportFormat

- Kind: enum
- The output format of an export. `CSV` produces comma-separated rows. `OCSF_JSON` produces newline-delimited JSON records in the Open Cybersecurity Schema Framework (OCSF) format.

| Value | Description |
|---|---|
| `CSV` |  |
| `OCSF_JSON` |  |

### FindingsOutputSummary

- Kind: structure
- A summary of the output configuration for a findings export, returned by `ListExportJobsV2`. Unlike the configuration returned by `GetExportJobV2`, it reports only the output format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | [FindingsExportFormat](shapes-5.md#findingsexportformat) | yes |  | The output format of the export. `CSV` produces comma-separated rows that are suitable for spreadsheets and analysis tools. `OCSF_JSON` produces newline-delimited JSON records in the Open Cybersecurity Schema Framework (OCSF) format used elsewhere in Security Hub. |

### FindingsSelectableField

- Kind: enum
- An OCSF finding field path that can be included in `FindingsOutput.SelectedFields`, for example `finding_info.title`, `severity`, or `cloud.account.uid`. Each value corresponds to a field in the OCSF finding schema.

| Value | Description |
|---|---|
| `metadata.uid` |  |
| `activity_name` |  |
| `cloud.account.name` |  |
| `cloud.account.uid` |  |
| `cloud.provider` |  |
| `cloud.region` |  |
| `compliance.assessments.category` |  |
| `compliance.assessments.name` |  |
| `compliance.control` |  |
| `compliance.status` |  |
| `compliance.standards` |  |
| `finding_info.desc` |  |
| `finding_info.src_url` |  |
| `finding_info.title` |  |
| `finding_info.types` |  |
| `finding_info.uid` |  |
| `finding_info.related_events.traits.category` |  |
| `finding_info.related_events.uid` |  |
| `finding_info.related_events.product.uid` |  |
| `finding_info.related_events.title` |  |
| `metadata.product.feature.uid` |  |
| `metadata.product.name` |  |
| `metadata.product.uid` |  |
| `metadata.product.vendor_name` |  |
| `remediation.desc` |  |
| `remediation.references` |  |
| `resources.cloud_partition` |  |
| `resources.name` |  |
| `resources.owner.account.uid` |  |
| `resources.owner.org.uid` |  |
| `resources.owner.account.name` |  |
| `resources.provider` |  |
| `resources.region` |  |
| `resources.type` |  |
| `resources.uid` |  |
| `severity` |  |
| `status` |  |
| `comment` |  |
| `vulnerabilities.fix_coverage` |  |
| `class_name` |  |
| `databucket.encryption_details.algorithm` |  |
| `databucket.encryption_details.key_uid` |  |
| `databucket.file.data_classifications.classifier_details.type` |  |
| `evidences.actor.user.account.uid` |  |
| `evidences.api.operation` |  |
| `evidences.api.response.error_message` |  |
| `evidences.api.service.name` |  |
| `evidences.connection_info.direction` |  |
| `evidences.connection_info.protocol_name` |  |
| `evidences.dst_endpoint.autonomous_system.name` |  |
| `evidences.dst_endpoint.location.city` |  |
| `evidences.dst_endpoint.location.country` |  |
| `evidences.src_endpoint.autonomous_system.name` |  |
| `evidences.src_endpoint.hostname` |  |
| `evidences.src_endpoint.location.city` |  |
| `evidences.src_endpoint.location.country` |  |
| `finding_info.analytic.name` |  |
| `malware.name` |  |
| `malware_scan_info.uid` |  |
| `malware.severity` |  |
| `resources.cloud_function.layers.uid_alt` |  |
| `resources.cloud_function.runtime` |  |
| `resources.cloud_function.user.uid` |  |
| `resources.device.encryption_details.key_uid` |  |
| `resources.device.image.uid` |  |
| `resources.image.architecture` |  |
| `resources.image.registry_uid` |  |
| `resources.image.repository_name` |  |
| `resources.image.uid` |  |
| `resources.subnet_info.uid` |  |
| `resources.vpc_uid` |  |
| `vulnerabilities.affected_code.file.path` |  |
| `vulnerabilities.affected_packages.name` |  |
| `vulnerabilities.cve.cvss.vendor_name` |  |
| `vulnerabilities.cve.cvss.version` |  |
| `vulnerabilities.cve.epss.score` |  |
| `vulnerabilities.cve.uid` |  |
| `vulnerabilities.related_vulnerabilities` |  |
| `vendor_attributes.severity` |  |
| `activity_id` |  |
| `compliance.status_id` |  |
| `confidence_score` |  |
| `severity_id` |  |
| `status_id` |  |
| `finding_info.related_events_count` |  |
| `evidences.api.response.code` |  |
| `evidences.dst_endpoint.autonomous_system.number` |  |
| `evidences.dst_endpoint.port` |  |
| `evidences.src_endpoint.autonomous_system.number` |  |
| `evidences.src_endpoint.port` |  |
| `resources.image.in_use_count` |  |
| `vulnerabilities.cve.cvss.base_score` |  |
| `vendor_attributes.severity_id` |  |
| `finding_info.created_time_dt` |  |
| `finding_info.first_seen_time_dt` |  |
| `finding_info.last_seen_time_dt` |  |
| `finding_info.modified_time_dt` |  |
| `resources.image.created_time_dt` |  |
| `resources.image.last_used_time_dt` |  |
| `resources.modified_time_dt` |  |
| `compliance.assessments.meets_criteria` |  |
| `vulnerabilities.is_exploit_available` |  |
| `vulnerabilities.is_fix_available` |  |
| `resources.tags` |  |
| `compliance.control_parameters` |  |
| `databucket.tags` |  |
| `finding_info.tags` |  |
| `evidences.dst_endpoint.ip` |  |
| `evidences.src_endpoint.ip` |  |

### FindingsTrendsStringField

- Kind: enum

| Value | Description |
|---|---|
| `account_id` |  |
| `region` |  |
| `finding_types` |  |
| `finding_status` |  |
| `finding_cve_ids` |  |
| `finding_compliance_status` |  |
| `finding_control_id` |  |
| `finding_class_name` |  |
| `finding_provider` |  |
| `finding_activity_name` |  |
| `resource_cloud_providers` |  |
| `resource_regions` |  |
| `resource_owner_ids` |  |
| `resource_owner_organization_ids` |  |

### FirewallPolicyStatefulRuleGroupReferencesDetails

- Kind: structure
- A stateful rule group that is used by the firewall policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | pattern `\S` | The ARN of the stateful rule group. |

### FirewallPolicyStatelessRuleGroupReferencesDetails

- Kind: structure
- A stateless rule group that is used by the firewall policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Priority` | integer | no |  | The order in which to run the stateless rule group. |
| `ResourceArn` | string | no | pattern `\S` | The ARN of the stateless rule group. |

### FreeTrialStatus

- Kind: structure
- The free trial period for a Security Hub feature, and whether the trial is currently active.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureType` | [FreeTrialType](shapes-5.md#freetrialtype) | yes |  | The feature that the free trial period applies to. Valid values:<br>- `SECURITY_HUB_V2` specifies Security Hub.<br>- `SECURITY_HUB_V2_MULTI_CLOUD_AZURE` specifies Security Hub coverage for Microsoft Azure resources. |
| `Status` | [FreeTrialStatusValue](shapes-5.md#freetrialstatusvalue) | yes |  | Specifies whether the free trial period is currently active. Valid values:<br>- `ACTIVE` specifies that the free trial period is ongoing.<br>- `INACTIVE` specifies that the free trial period has ended, or that it never started.<br>To determine whether a trial has expired, compare `ExpiresAt` to the current time. |
| `StartedAt` | timestamp | yes |  | The date and time at which the free trial period began. |
| `ExpiresAt` | timestamp | yes |  | The date and time at which the free trial period ends. |

### FreeTrialStatusValue

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### FreeTrialType

- Kind: enum

| Value | Description |
|---|---|
| `SECURITY_HUB_V2` |  |
| `SECURITY_HUB_V2_MULTI_CLOUD_AZURE` |  |

### GcpScopeConfiguration

- Kind: structure
- The scope configuration for a GCP connector, defining the organization or project scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScopeType` | [GcpScopeType](shapes-5.md#gcpscopetype) | yes |  | The type of scope. Valid values are `ORGANIZATION` and `PROJECT`. |
| `ScopeValues` | list<string> | no | length 0..100 | The list of scope values. Use an organization ID when the scope type is `ORGANIZATION`, or project IDs when the scope type is `PROJECT`. |

### GcpScopeType

- Kind: enum
- The type of scope for a GCP connector. Valid values are `ORGANIZATION` (monitor all projects in the organization) and `PROJECT` (monitor specific projects).

| Value | Description |
|---|---|
| `PROJECT` |  |
| `ORGANIZATION` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
