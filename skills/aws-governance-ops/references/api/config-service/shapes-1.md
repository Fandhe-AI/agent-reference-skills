---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json
---

# AWS Config data types (config-service) (part 1/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `config-service`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json#L629-L639 (shape `AggregatorFilterType`, lines 629-639 of the model file, verbatim):

```json
    "com.amazonaws.configservice#AggregatorFilterType": {
      "type": "enum",
      "members": {
        "INCLUDE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "INCLUDE"
          }
        }
      }
    },
```

## Options / Props

### AccountAggregationSource

- Kind: structure
- A collection of accounts and regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountIds` | list<string> | yes | length 1.. | The 12-digit account ID of the account being aggregated. |
| `AllAwsRegions` | boolean | no | model default `false` | If true, aggregate existing Config regions and future regions. |
| `AwsRegions` | list<string> | no | length 1.. | The source regions being aggregated. |

### AggregateComplianceByConfigRule

- Kind: structure
- Indicates whether an Config rule is compliant based on account ID, region, compliance, and rule name.<br>A rule is compliant if all of the resources that the rule evaluated comply with it. It is noncompliant if any of these resources do not comply.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | no | length 1..128; pattern `\S` | The name of the Config rule. |
| `Compliance` | [Compliance](shapes-1.md#compliance) | no |  | Indicates whether an Amazon Web Services resource or Config rule is compliant and provides the number of contributors that affect the compliance. |
| `AccountId` | string | no | pattern `^\d{12}$` | The 12-digit account ID of the source account. |
| `AwsRegion` | string | no | length 1..64 | The source region from where the data is aggregated. |

### AggregateComplianceByConformancePack

- Kind: structure
- Provides aggregate compliance of the conformance pack. Indicates whether a conformance pack is compliant based on the name of the conformance pack, account ID, and region.<br>A conformance pack is compliant if all of the rules in a conformance packs are compliant. It is noncompliant if any of the rules are not compliant. The compliance status of a conformance pack is INSUFFICIENT_DATA only if all rules within a conformance pack cannot be evaluated due to insufficient data. If some of the rules in a conformance pack are compliant but the compliance status of other rules in that same conformance pack is INSUFFICIENT_DATA, the conformance pack shows compliant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConformancePackName` | string | no | length 1..256; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | The name of the conformance pack. |
| `Compliance` | [AggregateConformancePackCompliance](shapes-1.md#aggregateconformancepackcompliance) | no |  | The compliance status of the conformance pack. |
| `AccountId` | string | no | pattern `^\d{12}$` | The 12-digit Amazon Web Services account ID of the source account. |
| `AwsRegion` | string | no | length 1..64 | The source Amazon Web Services Region from where the data is aggregated. |

### AggregateComplianceCount

- Kind: structure
- Returns the number of compliant and noncompliant rules for one or more accounts and regions in an aggregator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | no | length 1..256 | The 12-digit account ID or region based on the GroupByKey value. |
| `ComplianceSummary` | [ComplianceSummary](shapes-1.md#compliancesummary) | no |  | The number of compliant and noncompliant Config rules. |

### AggregateConformancePackCompliance

- Kind: structure
- Provides the number of compliant and noncompliant rules within a conformance pack. Also provides the compliance status of the conformance pack and the total rule count which includes compliant rules, noncompliant rules, and rules that cannot be evaluated due to insufficient data.<br>A conformance pack is compliant if all of the rules in a conformance packs are compliant. It is noncompliant if any of the rules are not compliant. The compliance status of a conformance pack is INSUFFICIENT_DATA only if all rules within a conformance pack cannot be evaluated due to insufficient data. If some of the rules in a conformance pack are compliant but the compliance status of other rules in that same conformance pack is INSUFFICIENT_DATA, the conformance pack shows compliant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComplianceType` | [ConformancePackComplianceType](shapes-1.md#conformancepackcompliancetype) | no |  | The compliance status of the conformance pack. |
| `CompliantRuleCount` | integer | no | model default `0` | The number of compliant Config Rules. |
| `NonCompliantRuleCount` | integer | no | model default `0` | The number of noncompliant Config Rules. |
| `TotalRuleCount` | integer | no | model default `0` | Total number of compliant rules, noncompliant rules, and the rules that do not have any applicable resources to evaluate upon resulting in insufficient data. |

### AggregateConformancePackComplianceCount

- Kind: structure
- The number of conformance packs that are compliant and noncompliant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompliantConformancePackCount` | integer | no | model default `0` | Number of compliant conformance packs. |
| `NonCompliantConformancePackCount` | integer | no | model default `0` | Number of noncompliant conformance packs. |

### AggregateConformancePackComplianceFilters

- Kind: structure
- Filters the conformance packs based on an account ID, region, compliance type, and the name of the conformance pack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConformancePackName` | string | no | length 1..256; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | The name of the conformance pack. |
| `ComplianceType` | [ConformancePackComplianceType](shapes-1.md#conformancepackcompliancetype) | no |  | The compliance status of the conformance pack. |
| `AccountId` | string | no | pattern `^\d{12}$` | The 12-digit Amazon Web Services account ID of the source account. |
| `AwsRegion` | string | no | length 1..64 | The source Amazon Web Services Region from where the data is aggregated. |

### AggregateConformancePackComplianceSummary

- Kind: structure
- Provides a summary of compliance based on either account ID or region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComplianceSummary` | [AggregateConformancePackComplianceCount](shapes-1.md#aggregateconformancepackcompliancecount) | no |  | Returns an `AggregateConformancePackComplianceCount` object. |
| `GroupName` | string | no | length 1..256 | Groups the result based on Amazon Web Services account ID or Amazon Web Services Region. |

### AggregateConformancePackComplianceSummaryFilters

- Kind: structure
- Filters the results based on account ID and region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | pattern `^\d{12}$` | The 12-digit Amazon Web Services account ID of the source account. |
| `AwsRegion` | string | no | length 1..64 | The source Amazon Web Services Region from where the data is aggregated. |

### AggregateConformancePackComplianceSummaryGroupKey

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT_ID` |  |
| `AWS_REGION` |  |

### AggregateEvaluationResult

- Kind: structure
- The details of an Config evaluation for an account ID and region in an aggregator. Provides the Amazon Web Services resource that was evaluated, the compliance of the resource, related time stamps, and supplementary information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvaluationResultIdentifier` | [EvaluationResultIdentifier](shapes-1.md#evaluationresultidentifier) | no |  | Uniquely identifies the evaluation result. |
| `ComplianceType` | [ComplianceType](shapes-1.md#compliancetype) | no |  | The resource compliance status.<br>For the `AggregationEvaluationResult` data type, Config supports only the `COMPLIANT` and `NON_COMPLIANT`. Config does not support the `NOT_APPLICABLE` and `INSUFFICIENT_DATA` value. |
| `ResultRecordedTime` | timestamp | no |  | The time when Config recorded the aggregate evaluation result. |
| `ConfigRuleInvokedTime` | timestamp | no |  | The time when the Config rule evaluated the Amazon Web Services resource. |
| `Annotation` | string | no | length 1..256 | Supplementary information about how the agrregate evaluation determined the compliance. |
| `AccountId` | string | no | pattern `^\d{12}$` | The 12-digit account ID of the source account. |
| `AwsRegion` | string | no | length 1..64 | The source region from where the data is aggregated. |

### AggregatedSourceStatus

- Kind: structure
- The current sync status between the source and the aggregator account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceId` | string | no |  | The source account ID or an organization. |
| `SourceType` | [AggregatedSourceType](shapes-1.md#aggregatedsourcetype) | no |  | The source account or an organization. |
| `AwsRegion` | string | no | length 1..64 | The region authorized to collect aggregated data. |
| `LastUpdateStatus` | [AggregatedSourceStatusType](shapes-1.md#aggregatedsourcestatustype) | no |  | Filters the last updated status type.<br>- Valid value FAILED indicates errors while moving data.<br>- Valid value SUCCEEDED indicates the data was successfully moved.<br>- Valid value OUTDATED indicates the data is not the most recent. |
| `LastUpdateTime` | timestamp | no |  | The time of the last update. |
| `LastErrorCode` | string | no |  | The error code that Config returned when the source account aggregation last failed. |
| `LastErrorMessage` | string | no |  | The message indicating that the source account aggregation failed due to an error. |

### AggregatedSourceStatusType

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `SUCCEEDED` |  |
| `OUTDATED` |  |

### AggregatedSourceType

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `ORGANIZATION` |  |

### AggregationAuthorization

- Kind: structure
- An object that represents the authorizations granted to aggregator accounts and regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AggregationAuthorizationArn` | string | no |  | The Amazon Resource Name (ARN) of the aggregation object. |
| `AuthorizedAccountId` | string | no | pattern `^\d{12}$` | The 12-digit account ID of the account authorized to aggregate data. |
| `AuthorizedAwsRegion` | string | no | length 1..64 | The region authorized to collect aggregated data. |
| `CreationTime` | timestamp | no |  | The time stamp when the aggregation authorization was created. |

### AggregatorFilterResourceType

- Kind: structure
- An object to filter the configuration recorders based on the resource types in scope for recording.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [AggregatorFilterType](shapes-1.md#aggregatorfiltertype) | no |  | The type of resource type filter to apply. `INCLUDE` specifies that the list of resource types in the `Value` field will be aggregated and no other resource types will be filtered. |
| `Value` | list<string> | no |  | Comma-separate list of resource types to filter your aggregated configuration recorders. |

### AggregatorFilterServicePrincipal

- Kind: structure
- An object to filter service-linked configuration recorders in an aggregator based on the linked Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [AggregatorFilterType](shapes-1.md#aggregatorfiltertype) | no |  | The type of service principal filter to apply. `INCLUDE` specifies that the list of service principals in the `Value` field will be aggregated and no other service principals will be filtered. |
| `Value` | list<string> | no |  | Comma-separated list of service principals for the linked Amazon Web Services services to filter your aggregated service-linked configuration recorders. |

### AggregatorFilterType

- Kind: enum

| Value | Description |
|---|---|
| `INCLUDE` |  |

### AggregatorFilters

- Kind: structure
- An object to filter the data you specify for an aggregator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [AggregatorFilterResourceType](shapes-1.md#aggregatorfilterresourcetype) | no |  | An object to filter the configuration recorders based on the resource types in scope for recording. |
| `ServicePrincipal` | [AggregatorFilterServicePrincipal](shapes-1.md#aggregatorfilterserviceprincipal) | no |  | An object to filter service-linked configuration recorders in an aggregator based on the linked Amazon Web Services service. |

### AzureConnectorConfiguration

- Kind: structure
- The configuration details for connecting to Microsoft Azure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tenantIdentifier` | string | yes | length 1..128 | The Azure tenant identifier. |
| `clientIdentifier` | string | yes | length 1..128 | The Azure client identifier. |

### ChronologicalOrder

- Kind: enum

| Value | Description |
|---|---|
| `Reverse` |  |
| `Forward` |  |

### Compliance

- Kind: structure
- Indicates whether an Amazon Web Services resource or Config rule is compliant and provides the number of contributors that affect the compliance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComplianceType` | [ComplianceType](shapes-1.md#compliancetype) | no |  | Indicates whether an Amazon Web Services resource or Config rule is compliant.<br>A resource is compliant if it complies with all of the Config rules that evaluate it. A resource is noncompliant if it does not comply with one or more of these rules.<br>A rule is compliant if all of the resources that the rule evaluates comply with it. A rule is noncompliant if any of these resources do not comply.<br>Config returns the `INSUFFICIENT_DATA` value when no evaluation results are available for the Amazon Web Services resource or Config rule.<br>For the `Compliance` data type, Config supports only `COMPLIANT`, `NON_COMPLIANT`, and `INSUFFICIENT_DATA` values. Config does not support the `NOT_APPLICABLE` value for the `Compliance` data type. |
| `ComplianceContributorCount` | [ComplianceContributorCount](shapes-1.md#compliancecontributorcount) | no |  | The number of Amazon Web Services resources or Config rules that cause a result of `NON_COMPLIANT`, up to a maximum number. |

### ComplianceByConfigRule

- Kind: structure
- Indicates whether an Config rule is compliant. A rule is compliant if all of the resources that the rule evaluated comply with it. A rule is noncompliant if any of these resources do not comply.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | no | length 1..64 | The name of the Config rule. |
| `Compliance` | [Compliance](shapes-1.md#compliance) | no |  | Indicates whether the Config rule is compliant. |

### ComplianceByResource

- Kind: structure
- Indicates whether an Amazon Web Services resource that is evaluated according to one or more Config rules is compliant. A resource is compliant if it complies with all of the rules that evaluate it. A resource is noncompliant if it does not comply with one or more of these rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no | length 1..256 | The type of the Amazon Web Services resource that was evaluated. |
| `ResourceId` | string | no | length 1..768 | The ID of the Amazon Web Services resource that was evaluated. |
| `Compliance` | [Compliance](shapes-1.md#compliance) | no |  | Indicates whether the Amazon Web Services resource complies with all of the Config rules that evaluated it. |

### ComplianceContributorCount

- Kind: structure
- The number of Amazon Web Services resources or Config rules responsible for the current compliance of the item, up to a maximum number.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CappedCount` | integer | no | model default `0` | The number of Amazon Web Services resources or Config rules responsible for the current compliance of the item. |
| `CapExceeded` | boolean | no | model default `false` | Indicates whether the maximum count is reached. |

### ComplianceSummary

- Kind: structure
- The number of Config rules or Amazon Web Services resources that are compliant and noncompliant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompliantResourceCount` | [ComplianceContributorCount](shapes-1.md#compliancecontributorcount) | no |  | The number of Config rules or Amazon Web Services resources that are compliant, up to a maximum of 25 for rules and 100 for resources. |
| `NonCompliantResourceCount` | [ComplianceContributorCount](shapes-1.md#compliancecontributorcount) | no |  | The number of Config rules or Amazon Web Services resources that are noncompliant, up to a maximum of 25 for rules and 100 for resources. |
| `ComplianceSummaryTimestamp` | timestamp | no |  | The time that Config created the compliance summary. |

### ComplianceSummaryByResourceType

- Kind: structure
- The number of Amazon Web Services resources of a specific type that are compliant or noncompliant, up to a maximum of 100 for each.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no | length 1..256 | The type of Amazon Web Services resource. |
| `ComplianceSummary` | [ComplianceSummary](shapes-1.md#compliancesummary) | no |  | The number of Amazon Web Services resources that are compliant or noncompliant, up to a maximum of 100 for each. |

### ComplianceType

- Kind: enum

| Value | Description |
|---|---|
| `COMPLIANT` |  |
| `NON_COMPLIANT` |  |
| `NOT_APPLICABLE` |  |
| `INSUFFICIENT_DATA` |  |

### ConfigExportDeliveryInfo

- Kind: structure
- Provides status of the delivery of the snapshot or the configuration history to the specified Amazon S3 bucket. Also provides the status of notifications about the Amazon S3 delivery to the specified Amazon SNS topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastStatus` | [DeliveryStatus](shapes-1.md#deliverystatus) | no |  | Status of the last attempted delivery. |
| `lastErrorCode` | string | no |  | The error code from the last attempted delivery. |
| `lastErrorMessage` | string | no |  | The error message from the last attempted delivery. |
| `lastAttemptTime` | timestamp | no |  | The time of the last attempted delivery. |
| `lastSuccessfulTime` | timestamp | no |  | The time of the last successful delivery. |
| `nextDeliveryTime` | timestamp | no |  | The time that the next delivery occurs. |

### ConfigRuleComplianceFilters

- Kind: structure
- Filters the compliance results based on account ID, region, compliance type, and rule name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | no | length 1..128; pattern `\S` | The name of the Config rule. |
| `ComplianceType` | [ComplianceType](shapes-1.md#compliancetype) | no |  | The rule compliance status.<br>For the `ConfigRuleComplianceFilters` data type, Config supports only `COMPLIANT` and `NON_COMPLIANT`. Config does not support the `NOT_APPLICABLE` and the `INSUFFICIENT_DATA` values. |
| `AccountId` | string | no | pattern `^\d{12}$` | The 12-digit account ID of the source account. |
| `AwsRegion` | string | no | length 1..64 | The source region where the data is aggregated. |

### ConfigRuleComplianceSummaryFilters

- Kind: structure
- Filters the results based on the account IDs and regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | pattern `^\d{12}$` | The 12-digit account ID of the source account. |
| `AwsRegion` | string | no | length 1..64 | The source region where the data is aggregated. |

### ConfigRuleComplianceSummaryGroupKey

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT_ID` |  |
| `AWS_REGION` |  |

### ConfigRuleEvaluationStatus

- Kind: structure
- Status information for your Config Managed rules and Config Custom Policy rules. The status includes information such as the last time the rule ran, the last time it failed, and the related error for the last failure.<br>This operation does not return status information about Config Custom Lambda rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | no | length 1..128; pattern `\S` | The name of the Config rule. |
| `ConfigRuleArn` | string | no |  | The Amazon Resource Name (ARN) of the Config rule. |
| `ConfigRuleId` | string | no |  | The ID of the Config rule. |
| `LastSuccessfulInvocationTime` | timestamp | no |  | The time that Config last successfully invoked the Config rule to evaluate your Amazon Web Services resources. |
| `LastFailedInvocationTime` | timestamp | no |  | The time that Config last failed to invoke the Config rule to evaluate your Amazon Web Services resources. |
| `LastSuccessfulEvaluationTime` | timestamp | no |  | The time that Config last successfully evaluated your Amazon Web Services resources against the rule. |
| `LastFailedEvaluationTime` | timestamp | no |  | The time that Config last failed to evaluate your Amazon Web Services resources against the rule. |
| `FirstActivatedTime` | timestamp | no |  | The time that you first activated the Config rule. |
| `LastDeactivatedTime` | timestamp | no |  | The time that you last turned off the Config rule. |
| `LastErrorCode` | string | no |  | The error code that Config returned when the rule last failed. |
| `LastErrorMessage` | string | no |  | The error message that Config returned when the rule last failed. |
| `FirstEvaluationStarted` | boolean | no | model default `false` | Indicates whether Config has evaluated your resources against the rule at least once.<br>- `true` - Config has evaluated your Amazon Web Services resources against the rule at least once.<br>- `false` - Config has not finished evaluating your Amazon Web Services resources against the rule at least once. |
| `LastDebugLogDeliveryStatus` | string | no |  | The status of the last attempted delivery of a debug log for your Config Custom Policy rules. Either `Successful` or `Failed`. |
| `LastDebugLogDeliveryStatusReason` | string | no |  | The reason Config was not able to deliver a debug log. This is for the last failed attempt to retrieve a debug log for your Config Custom Policy rules. |
| `LastDebugLogDeliveryTime` | timestamp | no |  | The time Config last attempted to deliver a debug log for your Config Custom Policy rules. |

### ConfigRuleState

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETING` |  |
| `DELETING_RESULTS` |  |
| `EVALUATING` |  |

### ConfigSnapshotDeliveryProperties

- Kind: structure
- Provides options for how often Config delivers configuration snapshots to the Amazon S3 bucket in your delivery channel.<br>The frequency for a rule that triggers evaluations for your resources when Config delivers the configuration snapshot is set by one of two values, depending on which is less frequent:<br>- The value for the `deliveryFrequency` parameter within the delivery channel configuration, which sets how often Config delivers configuration snapshots. This value also sets how often Config invokes evaluations for Config rules.<br>- The value for the `MaximumExecutionFrequency` parameter, which sets the maximum frequency with which Config invokes evaluations for the rule. For more information, see ConfigRule.<br>If the `deliveryFrequency` value is less frequent than the `MaximumExecutionFrequency` value for a rule, Config invokes the rule only as often as the `deliveryFrequency` value.<br>- For example, you want your rule to run evaluations when Config delivers the configuration snapshot.<br>- You specify the `MaximumExecutionFrequency` value for `Six_Hours`.<br>- You then specify the delivery channel `deliveryFrequency` value for `TwentyFour_Hours`.<br>- Because the value for `deliveryFrequency` is less frequent than `MaximumExecutionFrequency`, Config invokes evaluations for the rule every 24 hours.<br>You should set the `MaximumExecutionFrequency` value to be at least as frequent as the `deliveryFrequency` value. You can view the `deliveryFrequency` value by using the `DescribeDeliveryChannnels` action.<br>To update the `deliveryFrequency` with which Config delivers your configuration snapshots, use the `PutDeliveryChannel` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deliveryFrequency` | [MaximumExecutionFrequency](shapes-1.md#maximumexecutionfrequency) | no |  | The frequency with which Config delivers configuration snapshots. |

### ConfigStreamDeliveryInfo

- Kind: structure
- A list that contains the status of the delivery of the configuration stream notification to the Amazon SNS topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastStatus` | [DeliveryStatus](shapes-1.md#deliverystatus) | no |  | Status of the last attempted delivery.<br>Note Providing an SNS topic on a [DeliveryChannel](https://docs.aws.amazon.com/config/latest/APIReference/API_DeliveryChannel.html) for Config is optional. If the SNS delivery is turned off, the last status will be Not_Applicable. |
| `lastErrorCode` | string | no |  | The error code from the last attempted delivery. |
| `lastErrorMessage` | string | no |  | The error message from the last attempted delivery. |
| `lastStatusChangeTime` | timestamp | no |  | The time from the last status change. |

### ConfigurationAggregator

- Kind: structure
- The details about the configuration aggregator, including information about source accounts, regions, and metadata of the aggregator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationAggregatorName` | string | no | length 1..256; pattern `^[\w\-]+$` | The name of the aggregator. |
| `ConfigurationAggregatorArn` | string | no | pattern `^arn:aws[a-z\-]*:config:[a-z\-\d]+:\d+:config-aggregator/config-aggregator-[a-z\d]+$` | The Amazon Resource Name (ARN) of the aggregator. |
| `AccountAggregationSources` | list<[AccountAggregationSource](shapes-1.md#accountaggregationsource)> | no | length 0..1 | Provides a list of source accounts and regions to be aggregated. |
| `OrganizationAggregationSource` | [OrganizationAggregationSource](shapes-1.md#organizationaggregationsource) | no |  | Provides an organization and list of regions to be aggregated. |
| `CreationTime` | timestamp | no |  | The time stamp when the configuration aggregator was created. |
| `LastUpdatedTime` | timestamp | no |  | The time of the last update. |
| `CreatedBy` | string | no | length 1..256 | Amazon Web Services service that created the configuration aggregator. |
| `AggregatorFilters` | [AggregatorFilters](shapes-1.md#aggregatorfilters) | no |  | An object to filter the data you specify for an aggregator. |

### ConfigurationItemStatus

- Kind: enum

| Value | Description |
|---|---|
| `OK` |  |
| `ResourceDiscovered` |  |
| `ResourceNotRecorded` |  |
| `ResourceDeleted` |  |
| `ResourceDeletedNotRecorded` |  |

### ConfigurationRecorderFilter

- Kind: structure
- Filters configuration recorders by recording scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filterName` | [ConfigurationRecorderFilterName](shapes-1.md#configurationrecorderfiltername) | no |  | The name of the type of filter. Currently, only `recordingScope` is supported. |
| `filterValue` | list<string> | no |  | The value of the filter. For `recordingScope`, valid values include: `INTERNAL` and `PAID`.<br>`INTERNAL` indicates that the [ConfigurationItems](https://docs.aws.amazon.com/config/latest/APIReference/API_ConfigurationItem.html) in scope for the configuration recorder are recorded for free.<br>`PAID` indicates that the [ConfigurationItems](https://docs.aws.amazon.com/config/latest/APIReference/API_ConfigurationItem.html) in scope for the configuration recorder impact the costs to your bill. |

### ConfigurationRecorderFilterName

- Kind: enum

| Value | Description |
|---|---|
| `recordingScope` |  |

### ConflictException

- Kind: structure (error, client)
- For [PutServiceLinkedConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_PutServiceLinkedConfigurationRecorder.html), you cannot create a service-linked recorder because a service-linked recorder already exists for the specified service.<br>For [PutThirdPartyServiceLinkedConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_PutThirdPartyServiceLinkedConfigurationRecorder.html), you cannot create a service-linked recorder because the specified service principal does not support multiple configuration recorders and one already exists.<br>For [PutThirdPartyServiceLinkedConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_PutThirdPartyServiceLinkedConfigurationRecorder.html), another in-progress operation is currently referencing the same connector or service principal. Please try again later.<br>For [PutConnector](https://docs.aws.amazon.com/config/latest/APIReference/API_PutConnector.html), you cannot create a connector because a connector already exists for the specified connector configuration.<br>For [DeleteServiceLinkedConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_DeleteServiceLinkedConfigurationRecorder.html), you cannot delete the service-linked recorder because it is currently in use by the linked Amazon Web Services service.<br>For [DeleteServiceLinkedConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_DeleteServiceLinkedConfigurationRecorder.html), another in-progress operation is currently referencing the same connector. Please try again later.<br>For [DeleteConnector](https://docs.aws.amazon.com/config/latest/APIReference/API_DeleteConnector.html), another in-progress operation is currently referencing the connector. Please try again later.<br>For [DeleteDeliveryChannel](https://docs.aws.amazon.com/config/latest/APIReference/API_DeleteDeliveryChannel.html), you cannot delete the specified delivery channel because the customer managed configuration recorder is running. Use the [StopConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_StopConfigurationRecorder.html) operation to stop the customer managed configuration recorder.<br>For [AssociateResourceTypes](https://docs.aws.amazon.com/config/latest/APIReference/API_AssociateResourceTypes.html) and [DisassociateResourceTypes](https://docs.aws.amazon.com/config/latest/APIReference/API_DisassociateResourceTypes.html), one of the following errors:<br>- For service-linked configuration recorders, the configuration recorder is not in use by the service. No association or dissociation of resource types is permitted.<br>- For service-linked configuration recorders, your requested change to the configuration recorder has been denied by its linked Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### ConformancePackComplianceFilters

- Kind: structure
- Filters the conformance pack by compliance types and Config rule names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleNames` | list<string> | no | length 0..10 | Filters the results by Config rule names. |
| `ComplianceType` | [ConformancePackComplianceType](shapes-1.md#conformancepackcompliancetype) | no |  | Filters the results by compliance.<br>The allowed values are `COMPLIANT` and `NON_COMPLIANT`. `INSUFFICIENT_DATA` is not supported. |

### ConformancePackComplianceScore

- Kind: structure
- A compliance score is the percentage of the number of compliant rule-resource combinations in a conformance pack compared to the number of total possible rule-resource combinations in the conformance pack. This metric provides you with a high-level view of the compliance state of your conformance packs. You can use it to identify, investigate, and understand the level of compliance in your conformance packs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Score` | string | no |  | Compliance score for the conformance pack. Conformance packs with no evaluation results will have a compliance score of `INSUFFICIENT_DATA`. |
| `ConformancePackName` | string | no | length 1..256; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | The name of the conformance pack. |
| `LastUpdatedTime` | timestamp | no |  | The time that the conformance pack compliance score was last updated. |

### ConformancePackComplianceScoresFilters

- Kind: structure
- A list of filters to apply to the conformance pack compliance score result set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConformancePackNames` | list<string> | yes | length 1..25 | The names of the conformance packs whose compliance scores you want to include in the conformance pack compliance score result set. You can include up to 25 conformance packs in the `ConformancePackNames` array of strings, each with a character limit of 256 characters for the conformance pack name. |

### ConformancePackComplianceSummary

- Kind: structure
- Summary includes the name and status of the conformance pack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConformancePackName` | string | yes | length 1..256; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | The name of the conformance pack name. |
| `ConformancePackComplianceStatus` | [ConformancePackComplianceType](shapes-1.md#conformancepackcompliancetype) | yes |  | The status of the conformance pack. |

### ConformancePackComplianceType

- Kind: enum

| Value | Description |
|---|---|
| `COMPLIANT` |  |
| `NON_COMPLIANT` |  |
| `INSUFFICIENT_DATA` |  |

### ConformancePackEvaluationFilters

- Kind: structure
- Filters a conformance pack by Config rule names, compliance types, Amazon Web Services resource types, and resource IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleNames` | list<string> | no | length 0..10 | Filters the results by Config rule names. |
| `ComplianceType` | [ConformancePackComplianceType](shapes-1.md#conformancepackcompliancetype) | no |  | Filters the results by compliance.<br>The allowed values are `COMPLIANT` and `NON_COMPLIANT`. `INSUFFICIENT_DATA` is not supported. |
| `ResourceType` | string | no | length 1..256 | Filters the results by the resource type (for example, `"AWS::EC2::Instance"`). |
| `ResourceIds` | list<string> | no | length 0..5 | Filters the results by resource IDs.<br>Note:<br>This is valid only when you provide resource type. If there is no resource type, you will see an error. |

### ConformancePackEvaluationResult

- Kind: structure
- The details of a conformance pack evaluation. Provides Config rule and Amazon Web Services resource type that was evaluated, the compliance of the conformance pack, related time stamps, and supplementary information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComplianceType` | [ConformancePackComplianceType](shapes-1.md#conformancepackcompliancetype) | yes |  | The compliance type. The allowed values are `COMPLIANT` and `NON_COMPLIANT`. `INSUFFICIENT_DATA` is not supported. |
| `EvaluationResultIdentifier` | [EvaluationResultIdentifier](shapes-1.md#evaluationresultidentifier) | yes |  |  |
| `ConfigRuleInvokedTime` | timestamp | yes |  | The time when Config rule evaluated Amazon Web Services resource. |
| `ResultRecordedTime` | timestamp | yes |  | The time when Config recorded the evaluation result. |
| `Annotation` | string | no | length 0..256 | Supplementary information about how the evaluation determined the compliance. |

### ConformancePackInputParameter

- Kind: structure
- Input parameters in the form of key-value pairs for the conformance pack, both of which you define. For managed conformance packs, keys can have a maximum character length of 255 characters, and values can have a maximum length of 1024 characters. For custom conformance packs, keys can have a maximum character length of 255 characters, and values can have a maximum length of 4096 characters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | string | yes | length 0..255 | One part of a key-value pair. |
| `ParameterValue` | string | yes | length 0..4096 | Another part of the key-value pair. |

### ConformancePackRuleCompliance

- Kind: structure
- Compliance information of one or more Config rules within a conformance pack. You can filter using Config rule names and compliance types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | no | length 1..128; pattern `\S` | Name of the Config rule. |
| `ComplianceType` | [ConformancePackComplianceType](shapes-1.md#conformancepackcompliancetype) | no |  | Compliance of the Config rule. |
| `Controls` | list<string> | no | length 0..20 | Controls for the conformance pack. A control is a process to prevent or detect problems while meeting objectives. A control can align with a specific compliance regime or map to internal controls defined by an organization. |

### ConformancePackScope

- Kind: structure
- Defines which resources trigger an evaluation for the Config rules in a conformance pack. The scope is a tag key, or a combination of a tag key and value, that is applied to every rule in the conformance pack. Specify a scope to constrain which resources trigger an evaluation for the rules. Otherwise, evaluations of rules in the conformance pack are triggered when any resource in your recording group changes in configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagKey` | string | yes | length 1..128 | The tag key that applies to only those Amazon Web Services resources that you want to trigger an evaluation for the rules in the conformance pack. Defines the Scope$TagKey of all Config rules in the conformance pack. |
| `TagValue` | string | no | length 0..256 | The tag value that applies to only those Amazon Web Services resources that you want to trigger an evaluation for the rules in the conformance pack. If you do not specify a value for `TagValue`, resources that have the tag key `TagKey` trigger an evaluation, regardless of the tag value. Defines the Scope$TagValue of all Config rules in the conformance pack. |

### ConformancePackSource

- Kind: structure
- Provides the identifier of the managed conformance pack that Config deploys in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIdentifier` | string | yes | length 1..256 | A predefined identifier for a managed conformance pack. The identifier specifies which managed conformance pack Config deploys in your account. |

### ConformancePackState

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `CREATE_COMPLETE` |  |
| `CREATE_FAILED` |  |
| `UPDATE_IN_PROGRESS` |  |
| `UPDATE_COMPLETE` |  |
| `UPDATE_FAILED` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_FAILED` |  |

### ConformancePackStatusDetail

- Kind: structure
- Status details of a conformance pack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConformancePackName` | string | yes | length 1..256; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | Name of the conformance pack. |
| `ConformancePackId` | string | yes | length 1..1024 | ID of the conformance pack. |
| `ConformancePackArn` | string | yes | length 1..2048 | Amazon Resource Name (ARN) of comformance pack. |
| `ConformancePackState` | [ConformancePackState](shapes-1.md#conformancepackstate) | yes |  | Indicates deployment status of conformance pack.<br>Config sets the state of the conformance pack to:<br>- CREATE_IN_PROGRESS when a conformance pack creation is in progress for an account.<br>- CREATE_COMPLETE when a conformance pack has been successfully created in your account.<br>- CREATE_FAILED when a conformance pack creation failed in your account.<br>- UPDATE_IN_PROGRESS when a conformance pack update is in progress for an account.<br>- UPDATE_COMPLETE when a conformance pack has been successfully updated in your account.<br>- UPDATE_FAILED when a conformance pack update failed in your account.<br>- DELETE_IN_PROGRESS when a conformance pack deletion is in progress.<br>- DELETE_FAILED when a conformance pack deletion failed in your account. |
| `StackArn` | string | no | length 1..2048 | Amazon Resource Name (ARN) of CloudFormation stack.<br>Note:<br>Custom conformance packs populate this field. Managed conformance packs leave it empty. |
| `ConformancePackStatusReason` | string | no | length 0..2000 | The reason of conformance pack creation failure. |
| `LastUpdateRequestedTime` | timestamp | yes |  | Last time when conformation pack creation and update was requested. |
| `LastUpdateCompletedTime` | timestamp | no |  | Last time when conformation pack creation and update was successful. |
| `Type` | [ConformancePackType](shapes-1.md#conformancepacktype) | no |  | The type of the conformance pack. Valid values:<br>- `CUSTOM` – A custom conformance pack.<br>- `MANAGED` – A managed conformance pack. |

### ConformancePackTemplateValidationException

- Kind: structure (error, client)
- You have specified a template that is not valid or supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### ConformancePackType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOM` |  |
| `MANAGED` |  |

### Connector

- Kind: structure
- The details of the connector, including the connector configuration and connector ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256 | The name of the connector. |
| `arn` | string | yes | length 1..1000 | The Amazon Resource Name (ARN) of the connector. |
| `connectorConfiguration` | [ConnectorConfiguration](shapes-1.md#connectorconfiguration) | yes |  | The provider-specific configuration for connecting to the third-party cloud service provider. |
| `createdTime` | timestamp | yes |  | The date and time that the connector was created. |

### ConnectorConfiguration

- Kind: structure
- The provider-specific configuration for connecting to the third-party cloud service provider. You must specify exactly one provider configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `azure` | [AzureConnectorConfiguration](shapes-1.md#azureconnectorconfiguration) | no |  | The configuration for an Azure connector. |
| `gcp` | [GcpConnectorConfiguration](shapes-1.md#gcpconnectorconfiguration) | no |  | The configuration for a Google Cloud connector. |

### ConnectorFilter

- Kind: structure
- Filters connectors based on the connector provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filterName` | [ConnectorFilterName](shapes-1.md#connectorfiltername) | no |  | The name of the filter. Currently, only `provider` is supported. |
| `filterValues` | list<string> | no | length 0..10 | The value of the filter. For `provider`, valid values include:<br>- `AZURE` – The connector is for Microsoft Azure<br>- `GCP` – The connector is for Google Cloud |

### ConnectorFilterName

- Kind: enum

| Value | Description |
|---|---|
| `provider` |  |

### CustomPolicyDetails

- Kind: structure
- Provides the runtime system, policy definition, and whether debug logging enabled. You can specify the following CustomPolicyDetails parameter values only for Config Custom Policy rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyRuntime` | string | yes | length 1..64; pattern `^guard\-2\.x\.x$` | The runtime system for your Config Custom Policy rule. Guard is a policy-as-code language that allows you to write policies that are enforced by Config Custom Policy rules. For more information about Guard, see the [Guard GitHub Repository](https://github.com/aws-cloudformation/cloudformation-guard). |
| `PolicyText` | string | yes | length 0..10000 | The policy definition containing the logic for your Config Custom Policy rule. |
| `EnableDebugLogDelivery` | boolean | no | model default `false` | The boolean expression for enabling debug logging for your Config Custom Policy rule. The default value is `false`. |

### DeliveryChannel

- Kind: structure
- The channel through which Config delivers notifications and updated configuration states.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..256 | The name of the delivery channel. By default, Config assigns the name "default" when creating the delivery channel. To change the delivery channel name, you must use the DeleteDeliveryChannel action to delete your current delivery channel, and then you must use the PutDeliveryChannel command to create a delivery channel that has the desired name. |
| `s3BucketName` | string | no |  | The name of the Amazon S3 bucket to which Config delivers configuration snapshots and configuration history files.<br>If you specify a bucket that belongs to another Amazon Web Services account, that bucket must have policies that grant access permissions to Config. For more information, see [Permissions for the Amazon S3 Bucket](https://docs.aws.amazon.com/config/latest/developerguide/s3-bucket-policy.html) in the Config Developer Guide. |
| `s3KeyPrefix` | string | no |  | The prefix for the specified Amazon S3 bucket. |
| `s3KmsKeyArn` | string | no |  | The Amazon Resource Name (ARN) of the Key Management Service (KMS ) KMS key (KMS key) used to encrypt objects delivered by Config. Must belong to the same Region as the destination S3 bucket. |
| `snsTopicARN` | string | no |  | The Amazon Resource Name (ARN) of the Amazon SNS topic to which Config sends notifications about configuration changes.<br>If you choose a topic from another account, the topic must have policies that grant access permissions to Config. For more information, see [Permissions for the Amazon SNS Topic](https://docs.aws.amazon.com/config/latest/developerguide/sns-topic-policy.html) in the Config Developer Guide. |
| `configSnapshotDeliveryProperties` | [ConfigSnapshotDeliveryProperties](shapes-1.md#configsnapshotdeliveryproperties) | no |  | The options for how often Config delivers configuration snapshots to the Amazon S3 bucket. |

### DeliveryChannelStatus

- Kind: structure
- The status of a specified delivery channel.<br>Valid values: `Success` | `Failure`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the delivery channel. |
| `configSnapshotDeliveryInfo` | [ConfigExportDeliveryInfo](shapes-1.md#configexportdeliveryinfo) | no |  | A list containing the status of the delivery of the snapshot to the specified Amazon S3 bucket. |
| `configHistoryDeliveryInfo` | [ConfigExportDeliveryInfo](shapes-1.md#configexportdeliveryinfo) | no |  | A list that contains the status of the delivery of the configuration history to the specified Amazon S3 bucket. |
| `configStreamDeliveryInfo` | [ConfigStreamDeliveryInfo](shapes-1.md#configstreamdeliveryinfo) | no |  | A list containing the status of the delivery of the configuration stream notification to the specified Amazon SNS topic. |

### DeliveryStatus

- Kind: enum

| Value | Description |
|---|---|
| `Success` |  |
| `Failure` |  |
| `Not_Applicable` |  |

### DescribeConformancePacksFilters

- Kind: structure
- Filters for filtering results from DescribeConformancePacks and DescribeConformancePackStatus by conformance pack type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Types` | list<[ConformancePackType](shapes-1.md#conformancepacktype)> | no | length 1..2 | Filters results by conformance pack type. Valid values:<br>- `CUSTOM` – A custom conformance pack.<br>- `MANAGED` – A managed conformance pack.<br>If you specify both values, Config returns conformance packs of either type. |

### Evaluation

- Kind: structure
- Identifies an Amazon Web Services resource and indicates whether it complies with the Config rule that it was evaluated against.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComplianceResourceType` | string | yes | length 1..256 | The type of Amazon Web Services resource that was evaluated. |
| `ComplianceResourceId` | string | yes | length 1..768 | The ID of the Amazon Web Services resource that was evaluated. |
| `ComplianceType` | [ComplianceType](shapes-1.md#compliancetype) | yes |  | Indicates whether the Amazon Web Services resource complies with the Config rule that it was evaluated against.<br>For the `Evaluation` data type, Config supports only the `COMPLIANT`, `NON_COMPLIANT`, and `NOT_APPLICABLE` values. Config does not support the `INSUFFICIENT_DATA` value for this data type.<br>Similarly, Config does not accept `INSUFFICIENT_DATA` as the value for `ComplianceType` from a `PutEvaluations` request. For example, an Lambda function for a custom Config rule cannot pass an `INSUFFICIENT_DATA` value to Config. |
| `Annotation` | string | no | length 1..256 | Supplementary information about how the evaluation determined the compliance. |
| `OrderingTimestamp` | timestamp | yes |  | The time of the event in Config that triggered the evaluation. For event-based evaluations, the time indicates when Config created the configuration item that triggered the evaluation. For periodic evaluations, the time indicates when Config triggered the evaluation at the frequency that you specified (for example, every 24 hours). |

### EvaluationContext

- Kind: structure
- Use EvaluationContext to group independently initiated proactive resource evaluations. For example, CFN Stack. If you want to check just a resource definition, you do not need to provide evaluation context.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvaluationContextIdentifier` | string | no | length 1..128 | A unique EvaluationContextIdentifier ID for an EvaluationContext. |

### EvaluationMode

- Kind: enum

| Value | Description |
|---|---|
| `DETECTIVE` |  |
| `PROACTIVE` |  |

### EvaluationModeConfiguration

- Kind: structure
- The configuration object for Config rule evaluation mode. The supported valid values are Detective or Proactive.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [EvaluationMode](shapes-1.md#evaluationmode) | no |  | The mode of an evaluation. The valid values are Detective or Proactive. |

### EvaluationResult

- Kind: structure
- The details of an Config evaluation. Provides the Amazon Web Services resource that was evaluated, the compliance of the resource, related time stamps, and supplementary information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvaluationResultIdentifier` | [EvaluationResultIdentifier](shapes-1.md#evaluationresultidentifier) | no |  | Uniquely identifies the evaluation result. |
| `ComplianceType` | [ComplianceType](shapes-1.md#compliancetype) | no |  | Indicates whether the Amazon Web Services resource complies with the Config rule that evaluated it.<br>For the `EvaluationResult` data type, Config supports only the `COMPLIANT`, `NON_COMPLIANT`, and `NOT_APPLICABLE` values. Config does not support the `INSUFFICIENT_DATA` value for the `EvaluationResult` data type. |
| `ResultRecordedTime` | timestamp | no |  | The time when Config recorded the evaluation result. |
| `ConfigRuleInvokedTime` | timestamp | no |  | The time when the Config rule evaluated the Amazon Web Services resource. |
| `Annotation` | string | no | length 1..256 | Supplementary information about how the evaluation determined the compliance. |
| `ResultToken` | string | no |  | An encrypted token that associates an evaluation with an Config rule. The token identifies the rule, the Amazon Web Services resource being evaluated, and the event that triggered the evaluation. |

### EvaluationResultIdentifier

- Kind: structure
- Uniquely identifies an evaluation result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvaluationResultQualifier` | [EvaluationResultQualifier](shapes-1.md#evaluationresultqualifier) | no |  | Identifies an Config rule used to evaluate an Amazon Web Services resource, and provides the type and ID of the evaluated resource. |
| `OrderingTimestamp` | timestamp | no |  | The time of the event that triggered the evaluation of your Amazon Web Services resources. The time can indicate when Config delivered a configuration item change notification, or it can indicate when Config delivered the configuration snapshot, depending on which event triggered the evaluation. |
| `ResourceEvaluationId` | string | no | length 1..128 | A Unique ID for an evaluation result. |

### EvaluationResultQualifier

- Kind: structure
- Identifies an Config rule that evaluated an Amazon Web Services resource, and provides the type and ID of the resource that the rule evaluated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | no | length 1..128; pattern `\S` | The name of the Config rule that was used in the evaluation. |
| `ResourceType` | string | no | length 1..256 | The type of Amazon Web Services resource that was evaluated. |
| `ResourceId` | string | no | length 1..768 | The ID of the evaluated Amazon Web Services resource. |
| `EvaluationMode` | [EvaluationMode](shapes-1.md#evaluationmode) | no |  | The mode of an evaluation. The valid values are Detective or Proactive. |

### EventSource

- Kind: enum

| Value | Description |
|---|---|
| `aws.config` |  |

### ExternalEvaluation

- Kind: structure
- Identifies an Amazon Web Services resource and indicates whether it complies with the Config rule that it was evaluated against.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComplianceResourceType` | string | yes | length 1..256 | The evaluated compliance resource type. Config accepts `AWS::::Account` resource type. |
| `ComplianceResourceId` | string | yes | length 1..768 | The evaluated compliance resource ID. Config accepts only Amazon Web Services account ID. |
| `ComplianceType` | [ComplianceType](shapes-1.md#compliancetype) | yes |  | The compliance of the Amazon Web Services resource. The valid values are `COMPLIANT, NON_COMPLIANT,` and `NOT_APPLICABLE`. |
| `Annotation` | string | no | length 1..256 | Supplementary information about the reason of compliance. For example, this task was completed on a specific date. |
| `OrderingTimestamp` | timestamp | yes |  | The time when the compliance was recorded. |

### FieldInfo

- Kind: structure
- Details about the fields such as name of the field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Name of the field. |

### GcpConnectorConfiguration

- Kind: structure
- The configuration details for connecting to Google Cloud.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gcpOrganizationId` | string | no | length 1..20 | The ID of the Google Cloud organization that contains the connector's management project, which is the project of the service account in `serviceAccountEmail`.<br>Required if the management project belongs to an organization. A connector needs an organization ID to record an entire organization or more than one project. Omit it only if the management project doesn't belong to an organization. In that case, the connector can record only the management project. |
| `serviceAccountEmail` | string | yes | length 1..256; pattern `^[a-z][a-z0-9\-]*@[a-z][a-z0-9\-]*[a-z0-9]\.iam\.gserviceaccount\.com$` | The email address of the Google Cloud service account that Config uses to access your Google Cloud resources. The format is `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com`.<br>The project that contains this service account is the connector's management project. If the connector has no `gcpOrganizationId`, it can record only the management project. |
| `workloadIdentityPoolProvider` | string | yes | length 1..512; pattern `^projects/[0-9]+/locations/global/workloadIdentityPools/[^/]+/providers/[^/]+$` | The full resource name of the Google Cloud workload identity pool provider that trusts Config. The format is `projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/providers/PROVIDER_ID`. |

### GroupedResourceCount

- Kind: structure
- The count of resources that are grouped by the group name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..256 | The name of the group that can be region, account ID, or resource type. For example, region1, region2 if the region was chosen as `GroupByKey`. |
| `ResourceCount` | long | yes | model default `0` | The number of resources in the group. |

### IdempotentParameterMismatch

- Kind: structure (error, client, HTTP 400)
- Using the same client token with one or more different parameters. Specify a new client token with the parameter changes and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InsufficientDeliveryPolicyException

- Kind: structure (error, client)
- Your Amazon S3 bucket policy does not allow Config to write to it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### InsufficientPermissionsException

- Kind: structure (error, client)
- Indicates one of the following errors:<br>- For [PutConfigRule](https://docs.aws.amazon.com/config/latest/APIReference/API_PutConfigRule.html), the rule cannot be created because the IAM role assigned to Config lacks permissions to perform the config:Put\* action.<br>- For [PutConfigRule](https://docs.aws.amazon.com/config/latest/APIReference/API_PutConfigRule.html), the Lambda function cannot be invoked. Check the function ARN, and check the function's permissions.<br>- For [PutOrganizationConfigRule](https://docs.aws.amazon.com/config/latest/APIReference/API_PutOrganizationConfigRule.html), organization Config rule cannot be created because you do not have permissions to call IAM `GetRole` action or create a service-linked role.<br>- For [PutConformancePack](https://docs.aws.amazon.com/config/latest/APIReference/API_PutConformancePack.html) and [PutOrganizationConformancePack](https://docs.aws.amazon.com/config/latest/APIReference/API_PutOrganizationConformancePack.html), a conformance pack cannot be created because you do not have the following permissions:<br>- You do not have permission to call IAM `GetRole` action or create a service-linked role.<br>- You do not have permission to read Amazon S3 bucket or call SSM:GetDocument.<br>- For [PutServiceLinkedConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_PutServiceLinkedConfigurationRecorder.html), a service-linked configuration recorder cannot be created because you do not have the following permissions: IAM `CreateServiceLinkedRole`.<br>- For [PutConnector](https://docs.aws.amazon.com/config/latest/APIReference/API_PutConnector.html), a connector cannot be created because you do not have the following permissions: IAM `CreateServiceLinkedRole`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### InvalidConfigurationRecorderNameException

- Kind: structure (error, client)
- The configuration recorder name is not valid. The prefix "`AWSConfigurationRecorderFor`" is reserved for service-linked configuration recorders.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### InvalidDeliveryChannelNameException

- Kind: structure (error, client)
- The specified delivery channel name is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### InvalidExpressionException

- Kind: structure (error, client)
- The syntax of the query is incorrect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### InvalidLimitException

- Kind: structure (error, client)
- The specified limit is outside the allowable range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### InvalidNextTokenException

- Kind: structure (error, client)
- The specified next token is not valid. Specify the `nextToken` string that was returned in the previous response to get the next page of results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### InvalidParameterValueException

- Kind: structure (error, client)
- One or more of the specified parameters are not valid. Verify that your parameters are valid and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### InvalidRecordingGroupException

- Kind: structure (error, client)
- One of the following errors:<br>- You have provided a combination of parameter values that is not valid. For example:<br>- Setting the `allSupported` field of [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html) to `true`, but providing a non-empty list for the `resourceTypes`field of [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html).<br>- Setting the `allSupported` field of [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html) to `true`, but also setting the `useOnly` field of [RecordingStrategy](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingStrategy.html) to `EXCLUSION_BY_RESOURCE_TYPES`.<br>- Every parameter is either null, false, or empty.<br>- You have reached the limit of the number of resource types you can provide for the recording group.<br>- You have provided resource types or a recording strategy that are not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### InvalidResultTokenException

- Kind: structure (error, client)
- The specified `ResultToken` is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### InvalidRoleException

- Kind: structure (error, client)
- You have provided a null or empty Amazon Resource Name (ARN) for the IAM role assumed by Config and used by the customer managed configuration recorder.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### InvalidS3KeyPrefixException

- Kind: structure (error, client)
- The specified Amazon S3 key prefix is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### InvalidS3KmsKeyArnException

- Kind: structure (error, client)
- The specified Amazon KMS Key ARN is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### InvalidSNSTopicARNException

- Kind: structure (error, client)
- The specified Amazon SNS topic does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### InvalidTimeRangeException

- Kind: structure (error, client)
- The specified time range is not valid. The earlier time is not chronologically before the later time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### LastDeliveryChannelDeleteFailedException

- Kind: structure (error, client)
- You cannot delete the delivery channel you specified because the customer managed configuration recorder is running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### LimitExceededException

- Kind: structure (error, client)
- For `PutServiceLinkedConfigurationRecorder` API, this exception is thrown if the number of service-linked roles in the account exceeds the limit.<br>For `StartConfigRulesEvaluation` API, this exception is thrown if an evaluation is in progress or if you call the StartConfigRulesEvaluation API more than once per minute.<br>For `PutConfigurationAggregator` API, this exception is thrown if the number of accounts and aggregators exceeds the limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### MaxActiveResourcesExceededException

- Kind: structure (error, client)
- You have reached the limit of active custom resource types in your account. There is a limit of 100,000. Delete unused resources using [DeleteResourceConfig](https://docs.aws.amazon.com/config/latest/APIReference/API_DeleteResourceConfig.html) .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### MaxNumberOfConfigRulesExceededException

- Kind: structure (error, client)
- Failed to add the Config rule because the account already contains the maximum number of 1000 rules. Consider deleting any deactivated rules before you add new rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### MaxNumberOfConfigurationRecordersExceededException

- Kind: structure (error, client)
- You have reached the limit of the number of configuration recorders you can create.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### MaxNumberOfConformancePacksExceededException

- Kind: structure (error, client)
- You have reached the limit of the number of conformance packs you can create in an account. For more information, see [Service Limits](https://docs.aws.amazon.com/config/latest/developerguide/configlimits.html) in the Config Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### MaxNumberOfConnectorsExceededException

- Kind: structure (error, client)
- You have reached the limit of the number of connectors in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### MaxNumberOfDeliveryChannelsExceededException

- Kind: structure (error, client)
- You have reached the limit of the number of delivery channels you can create.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### MaxNumberOfOrganizationConfigRulesExceededException

- Kind: structure (error, client)
- You have reached the limit of the number of organization Config rules you can create. For more information, see see [Service Limits](https://docs.aws.amazon.com/config/latest/developerguide/configlimits.html) in the Config Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### MaxNumberOfOrganizationConformancePacksExceededException

- Kind: structure (error, client)
- You have reached the limit of the number of organization conformance packs you can create in an account. For more information, see [Service Limits](https://docs.aws.amazon.com/config/latest/developerguide/configlimits.html) in the Config Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### MaxNumberOfRetentionConfigurationsExceededException

- Kind: structure (error, client)
- Failed to add the retention configuration because a retention configuration with that name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### MaximumExecutionFrequency

- Kind: enum

| Value | Description |
|---|---|
| `One_Hour` |  |
| `Three_Hours` |  |
| `Six_Hours` |  |
| `Twelve_Hours` |  |
| `TwentyFour_Hours` |  |

### MemberAccountRuleStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_SUCCESSFUL` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `DELETE_SUCCESSFUL` |  |
| `DELETE_FAILED` |  |
| `DELETE_IN_PROGRESS` |  |
| `UPDATE_SUCCESSFUL` |  |
| `UPDATE_IN_PROGRESS` |  |
| `UPDATE_FAILED` |  |

### MemberAccountStatus

- Kind: structure
- Organization Config rule creation or deletion status in each member account. This includes the name of the rule, the status, error code and error message when the rule creation or deletion failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | pattern `^\d{12}$` | The 12-digit account ID of a member account. |
| `ConfigRuleName` | string | yes | length 1..64 | The name of Config rule deployed in the member account. |
| `MemberAccountRuleStatus` | [MemberAccountRuleStatus](shapes-1.md#memberaccountrulestatus) | yes |  | Indicates deployment status for Config rule in the member account. When management account calls `PutOrganizationConfigRule` action for the first time, Config rule status is created in the member account. When management account calls `PutOrganizationConfigRule` action for the second time, Config rule status is updated in the member account. Config rule status is deleted when the management account deletes `OrganizationConfigRule` and disables service access for `config-multiaccountsetup.amazonaws.com`.<br>Config sets the state of the rule to:<br>- `CREATE_SUCCESSFUL` when Config rule has been created in the member account.<br>- `CREATE_IN_PROGRESS` when Config rule is being created in the member account.<br>- `CREATE_FAILED` when Config rule creation has failed in the member account.<br>- `DELETE_FAILED` when Config rule deletion has failed in the member account.<br>- `DELETE_IN_PROGRESS` when Config rule is being deleted in the member account.<br>- `DELETE_SUCCESSFUL` when Config rule has been deleted in the member account.<br>- `UPDATE_SUCCESSFUL` when Config rule has been updated in the member account.<br>- `UPDATE_IN_PROGRESS` when Config rule is being updated in the member account.<br>- `UPDATE_FAILED` when Config rule deletion has failed in the member account. |
| `ErrorCode` | string | no |  | An error code that is returned when Config rule creation or deletion failed in the member account. |
| `ErrorMessage` | string | no |  | An error message indicating that Config rule account creation or deletion has failed due to an error in the member account. |
| `LastUpdateTime` | timestamp | no |  | The timestamp of the last status update. |

### MessageType

- Kind: enum

| Value | Description |
|---|---|
| `ConfigurationItemChangeNotification` |  |
| `ConfigurationSnapshotDeliveryCompleted` |  |
| `ScheduledNotification` |  |
| `OversizedConfigurationItemChangeNotification` |  |

### NoAvailableConfigurationRecorderException

- Kind: structure (error, client)
- There are no customer managed configuration recorders available to record your resources. Use the [PutConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_PutConfigurationRecorder.html) operation to create the customer managed configuration recorder.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### NoAvailableDeliveryChannelException

- Kind: structure (error, client)
- There is no delivery channel available to record configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### NoAvailableOrganizationException

- Kind: structure (error, client)
- Organization is no longer available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### NoRunningConfigurationRecorderException

- Kind: structure (error, client)
- There is no configuration recorder running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### NoSuchBucketException

- Kind: structure (error, client)
- The specified Amazon S3 bucket does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### NoSuchConfigRuleException

- Kind: structure (error, client)
- The Config rule in the request is not valid. Verify that the rule is an Config Process Check rule, that the rule name is correct, and that valid Amazon Resouce Names (ARNs) are used before trying again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### NoSuchConfigRuleInConformancePackException

- Kind: structure (error, client)
- Config rule that you passed in the filter does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### NoSuchConfigurationAggregatorException

- Kind: structure (error, client)
- You have specified a configuration aggregator that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### NoSuchConfigurationRecorderException

- Kind: structure (error, client)
- You have specified a configuration recorder that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### NoSuchConformancePackException

- Kind: structure (error, client)
- You specified one or more conformance packs that do not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### NoSuchDeliveryChannelException

- Kind: structure (error, client)
- You have specified a delivery channel that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### NoSuchOrganizationConfigRuleException

- Kind: structure (error, client)
- The Config rule in the request is not valid. Verify that the rule is an organization Config Process Check rule, that the rule name is correct, and that valid Amazon Resouce Names (ARNs) are used before trying again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### NoSuchOrganizationConformancePackException

- Kind: structure (error, client)
- Config organization conformance pack that you passed in the filter does not exist.<br>For DeleteOrganizationConformancePack, you tried to delete an organization conformance pack that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### NoSuchRemediationConfigurationException

- Kind: structure (error, client)
- You specified an Config rule without a remediation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### NoSuchRemediationExceptionException

- Kind: structure (error, client)
- You tried to delete a remediation exception that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### NoSuchRetentionConfigurationException

- Kind: structure (error, client)
- You have specified a retention configuration that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### OrganizationAccessDeniedException

- Kind: structure (error, client)
- For `PutConfigurationAggregator` API, you can see this exception for the following reasons:<br>- No permission to call `EnableAWSServiceAccess` API<br>- The configuration aggregator cannot be updated because your Amazon Web Services Organization management account or the delegated administrator role changed. Delete this aggregator and create a new one with the current Amazon Web Services Organization.<br>- The configuration aggregator is associated with a previous Amazon Web Services Organization and Config cannot aggregate data with current Amazon Web Services Organization. Delete this aggregator and create a new one with the current Amazon Web Services Organization.<br>- You are not a registered delegated administrator for Config with permissions to call `ListDelegatedAdministrators` API. Ensure that the management account registers delagated administrator for Config service principal name before the delegated administrator creates an aggregator.<br>For all `OrganizationConfigRule` and `OrganizationConformancePack` APIs, Config throws an exception if APIs are called from member accounts. All APIs must be called from organization management account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### OrganizationAggregationSource

- Kind: structure
- This object contains regions to set up the aggregator and an IAM role to retrieve organization details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes |  | ARN of the IAM role used to retrieve Amazon Web Services Organization details associated with the aggregator account. |
| `AwsRegions` | list<string> | no | length 1.. | The source regions being aggregated. |
| `AllAwsRegions` | boolean | no | model default `false` | If true, aggregate existing Config regions and future regions. |

### OrganizationAllFeaturesNotEnabledException

- Kind: structure (error, client)
- Config resource cannot be created because your organization does not have all features enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### OrganizationConfigRule

- Kind: structure
- An organization Config rule that has information about Config rules that Config creates in member accounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationConfigRuleName` | string | yes | length 1..64; pattern `^[A-Za-z0-9-_]+$` | The name that you assign to organization Config rule. |
| `OrganizationConfigRuleArn` | string | yes | length 1..256 | Amazon Resource Name (ARN) of organization Config rule. |
| `OrganizationManagedRuleMetadata` | [OrganizationManagedRuleMetadata](shapes-1.md#organizationmanagedrulemetadata) | no |  | An `OrganizationManagedRuleMetadata` object. |
| `OrganizationCustomRuleMetadata` | [OrganizationCustomRuleMetadata](shapes-1.md#organizationcustomrulemetadata) | no |  | An `OrganizationCustomRuleMetadata` object. |
| `ExcludedAccounts` | list<string> | no | length 0..1000 | A comma-separated list of accounts excluded from organization Config rule. |
| `LastUpdateTime` | timestamp | no |  | The timestamp of the last update. |
| `OrganizationCustomPolicyRuleMetadata` | [OrganizationCustomPolicyRuleMetadataNoPolicy](shapes-1.md#organizationcustompolicyrulemetadatanopolicy) | no |  | An object that specifies metadata for your organization's Config Custom Policy rule. The metadata includes the runtime system in use, which accounts have debug logging enabled, and other custom rule metadata, such as resource type, resource ID of Amazon Web Services resource, and organization trigger types that initiate Config to evaluate Amazon Web Services resources against a rule. |

### OrganizationConfigRuleTriggerType

- Kind: enum

| Value | Description |
|---|---|
| `ConfigurationItemChangeNotification` |  |
| `OversizedConfigurationItemChangeNotification` |  |
| `ScheduledNotification` |  |

### OrganizationConfigRuleTriggerTypeNoSN

- Kind: enum

| Value | Description |
|---|---|
| `ConfigurationItemChangeNotification` |  |
| `OversizedConfigurationItemChangeNotification` |  |

### OrganizationConformancePack

- Kind: structure
- An organization conformance pack that has information about conformance packs that Config creates in member accounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationConformancePackName` | string | yes | length 1..128; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | The name you assign to an organization conformance pack. |
| `OrganizationConformancePackArn` | string | yes | length 1..256 | Amazon Resource Name (ARN) of organization conformance pack. |
| `DeliveryS3Bucket` | string | no | length 0..63 | The name of the Amazon S3 bucket where Config stores conformance pack templates.<br>Note:<br>This field is optional. |
| `DeliveryS3KeyPrefix` | string | no | length 0..1024 | Any folder structure you want to add to an Amazon S3 bucket.<br>Note:<br>This field is optional. |
| `ConformancePackInputParameters` | list<[ConformancePackInputParameter](shapes-1.md#conformancepackinputparameter)> | no | length 0..330 | A list of `ConformancePackInputParameter` objects. |
| `ExcludedAccounts` | list<string> | no | length 0..1000 | A comma-separated list of accounts excluded from organization conformance pack. |
| `LastUpdateTime` | timestamp | yes |  | Last time when organization conformation pack was updated. |

### OrganizationConformancePackTemplateValidationException

- Kind: structure (error, client)
- You have specified a template that is not valid or supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### OrganizationCustomPolicyRuleMetadata

- Kind: structure
- An object that specifies metadata for your organization's Config Custom Policy rule. The metadata includes the runtime system in use, which accounts have debug logging enabled, and other custom rule metadata, such as resource type, resource ID of Amazon Web Services resource, and organization trigger types that initiate Config to evaluate Amazon Web Services resources against a rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..256 | The description that you provide for your organization Config Custom Policy rule. |
| `OrganizationConfigRuleTriggerTypes` | list<[OrganizationConfigRuleTriggerTypeNoSN](shapes-1.md#organizationconfigruletriggertypenosn)> | no |  | The type of notification that initiates Config to run an evaluation for a rule. For Config Custom Policy rules, Config supports change-initiated notification types:<br>- `ConfigurationItemChangeNotification` - Initiates an evaluation when Config delivers a configuration item as a result of a resource change.<br>- `OversizedConfigurationItemChangeNotification` - Initiates an evaluation when Config delivers an oversized configuration item. Config may generate this notification type when a resource changes and the notification exceeds the maximum size allowed by Amazon SNS. |
| `InputParameters` | string | no | length 1..1024 | A string, in JSON format, that is passed to your organization Config Custom Policy rule. |
| `MaximumExecutionFrequency` | [MaximumExecutionFrequency](shapes-1.md#maximumexecutionfrequency) | no |  | The maximum frequency with which Config runs evaluations for a rule. Your Config Custom Policy rule is triggered when Config delivers the configuration snapshot. For more information, see ConfigSnapshotDeliveryProperties. |
| `ResourceTypesScope` | list<string> | no | length 0..100 | The type of the Amazon Web Services resource that was evaluated. |
| `ResourceIdScope` | string | no | length 1..768 | The ID of the Amazon Web Services resource that was evaluated. |
| `TagKeyScope` | string | no | length 1..128 | One part of a key-value pair that make up a tag. A key is a general label that acts like a category for more specific tag values. |
| `TagValueScope` | string | no | length 1..256 | The optional part of a key-value pair that make up a tag. A value acts as a descriptor within a tag category (key). |
| `PolicyRuntime` | string | yes | length 1..64; pattern `^guard\-2\.x\.x$` | The runtime system for your organization Config Custom Policy rules. Guard is a policy-as-code language that allows you to write policies that are enforced by Config Custom Policy rules. For more information about Guard, see the [Guard GitHub Repository](https://github.com/aws-cloudformation/cloudformation-guard). |
| `PolicyText` | string | yes | length 0..10000 | The policy definition containing the logic for your organization Config Custom Policy rule. |
| `DebugLogDeliveryAccounts` | list<string> | no | length 0..1000 | A list of accounts that you can enable debug logging for your organization Config Custom Policy rule. List is null when debug logging is enabled for all accounts. |

### OrganizationCustomPolicyRuleMetadataNoPolicy

- Kind: structure
- metadata for your organization Config Custom Policy rule including the runtime system in use, which accounts have debug logging enabled, and other custom rule metadata such as resource type, resource ID of Amazon Web Services resource, and organization trigger types that trigger Config to evaluate Amazon Web Services resources against a rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..256 | The description that you provide for your organization Config Custom Policy rule. |
| `OrganizationConfigRuleTriggerTypes` | list<[OrganizationConfigRuleTriggerTypeNoSN](shapes-1.md#organizationconfigruletriggertypenosn)> | no |  | The type of notification that triggers Config to run an evaluation for a rule. For Config Custom Policy rules, Config supports change triggered notification types:<br>- `ConfigurationItemChangeNotification` - Triggers an evaluation when Config delivers a configuration item as a result of a resource change.<br>- `OversizedConfigurationItemChangeNotification` - Triggers an evaluation when Config delivers an oversized configuration item. Config may generate this notification type when a resource changes and the notification exceeds the maximum size allowed by Amazon SNS. |
| `InputParameters` | string | no | length 1..1024 | A string, in JSON format, that is passed to your organization Config Custom Policy rule. |
| `MaximumExecutionFrequency` | [MaximumExecutionFrequency](shapes-1.md#maximumexecutionfrequency) | no |  | The maximum frequency with which Config runs evaluations for a rule. Your Config Custom Policy rule is triggered when Config delivers the configuration snapshot. For more information, see ConfigSnapshotDeliveryProperties. |
| `ResourceTypesScope` | list<string> | no | length 0..100 | The type of the Amazon Web Services resource that was evaluated. |
| `ResourceIdScope` | string | no | length 1..768 | The ID of the Amazon Web Services resource that was evaluated. |
| `TagKeyScope` | string | no | length 1..128 | One part of a key-value pair that make up a tag. A key is a general label that acts like a category for more specific tag values. |
| `TagValueScope` | string | no | length 1..256 | The optional part of a key-value pair that make up a tag. A value acts as a descriptor within a tag category (key). |
| `PolicyRuntime` | string | no | length 1..64; pattern `^guard\-2\.x\.x$` | The runtime system for your organization Config Custom Policy rules. Guard is a policy-as-code language that allows you to write policies that are enforced by Config Custom Policy rules. For more information about Guard, see the [Guard GitHub Repository](https://github.com/aws-cloudformation/cloudformation-guard). |
| `DebugLogDeliveryAccounts` | list<string> | no | length 0..1000 | A list of accounts that you can enable debug logging for your organization Config Custom Policy rule. List is null when debug logging is enabled for all accounts. |

### OrganizationCustomRuleMetadata

- Kind: structure
- An object that specifies organization custom rule metadata such as resource type, resource ID of Amazon Web Services resource, Lambda function ARN, and organization trigger types that trigger Config to evaluate your Amazon Web Services resources against a rule. It also provides the frequency with which you want Config to run evaluations for the rule if the trigger type is periodic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..256 | The description that you provide for your organization Config rule. |
| `LambdaFunctionArn` | string | yes | length 1..256 | The lambda function ARN. |
| `OrganizationConfigRuleTriggerTypes` | list<[OrganizationConfigRuleTriggerType](shapes-1.md#organizationconfigruletriggertype)> | yes |  | The type of notification that triggers Config to run an evaluation for a rule. You can specify the following notification types:<br>- `ConfigurationItemChangeNotification` - Triggers an evaluation when Config delivers a configuration item as a result of a resource change.<br>- `OversizedConfigurationItemChangeNotification` - Triggers an evaluation when Config delivers an oversized configuration item. Config may generate this notification type when a resource changes and the notification exceeds the maximum size allowed by Amazon SNS.<br>- `ScheduledNotification` - Triggers a periodic evaluation at the frequency specified for `MaximumExecutionFrequency`. |
| `InputParameters` | string | no | length 1..1024 | A string, in JSON format, that is passed to your organization Config rule Lambda function. |
| `MaximumExecutionFrequency` | [MaximumExecutionFrequency](shapes-1.md#maximumexecutionfrequency) | no |  | The maximum frequency with which Config runs evaluations for a rule. Your custom rule is triggered when Config delivers the configuration snapshot. For more information, see ConfigSnapshotDeliveryProperties.<br>Note:<br>By default, rules with a periodic trigger are evaluated every 24 hours. To change the frequency, specify a valid value for the `MaximumExecutionFrequency` parameter. |
| `ResourceTypesScope` | list<string> | no | length 0..100 | The type of the Amazon Web Services resource that was evaluated. |
| `ResourceIdScope` | string | no | length 1..768 | The ID of the Amazon Web Services resource that was evaluated. |
| `TagKeyScope` | string | no | length 1..128 | One part of a key-value pair that make up a tag. A key is a general label that acts like a category for more specific tag values. |
| `TagValueScope` | string | no | length 1..256 | The optional part of a key-value pair that make up a tag. A value acts as a descriptor within a tag category (key). |

### OrganizationManagedRuleMetadata

- Kind: structure
- An object that specifies organization managed rule metadata such as resource type and ID of Amazon Web Services resource along with the rule identifier. It also provides the frequency with which you want Config to run evaluations for the rule if the trigger type is periodic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..256 | The description that you provide for your organization Config rule. |
| `RuleIdentifier` | string | yes | length 1..256 | For organization config managed rules, a predefined identifier from a list. For example, `IAM_PASSWORD_POLICY` is a managed rule. To reference a managed rule, see [Using Config managed rules](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_use-managed-rules.html). |
| `InputParameters` | string | no | length 1..1024 | A string, in JSON format, that is passed to your organization Config rule Lambda function. |
| `MaximumExecutionFrequency` | [MaximumExecutionFrequency](shapes-1.md#maximumexecutionfrequency) | no |  | The maximum frequency with which Config runs evaluations for a rule. This is for an Config managed rule that is triggered at a periodic frequency.<br>Note:<br>By default, rules with a periodic trigger are evaluated every 24 hours. To change the frequency, specify a valid value for the `MaximumExecutionFrequency` parameter. |
| `ResourceTypesScope` | list<string> | no | length 0..100 | The type of the Amazon Web Services resource that was evaluated. |
| `ResourceIdScope` | string | no | length 1..768 | The ID of the Amazon Web Services resource that was evaluated. |
| `TagKeyScope` | string | no | length 1..128 | One part of a key-value pair that make up a tag. A key is a general label that acts like a category for more specific tag values. |
| `TagValueScope` | string | no | length 1..256 | The optional part of a key-value pair that make up a tag. A value acts as a descriptor within a tag category (key). |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
