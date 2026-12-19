---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_config.html
---

# AWS Config IAM actions, resources and condition keys (`config`)

## Signature / Usage

Use `config:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `config` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/config/latest/developerguide/security_iam_id-based-policy-examples.html (lines 336-350 of its Markdown twin https://docs.aws.amazon.com/config/latest/developerguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-17, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "VisualEditor0",
            "Effect": "Deny",
            "Action": [
                "config:PutConfigRule",
                "config:DeleteConfigRule",
                "config:DeleteEvaluationResults"
            ],
            "Resource": "arn:aws:config:us-east-1:123456789012:config-rule/config-rule-ID"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `config:AssociateResourceTypes` | Grants permission to add all specified resource types to the RecordingGroup of configuration recorder and includes those resource types when recording | Write | ConfigurationRecorder\* | `aws:ResourceTag/${TagKey}` |
| `config:BatchGetAggregateResourceConfig` | Grants permission to return the current configuration items for resources that are present in your AWS Config aggregator | Read | ConfigurationAggregator\* | `aws:ResourceTag/${TagKey}` |
| `config:BatchGetResourceConfig` | Grants permission to return the current configuration for one or more requested resources | Read | not listed | not listed |
| `config:DeleteAggregationAuthorization` | Grants permission to delete the authorization granted to the specified configuration aggregator account in a specified region | Write | AggregationAuthorization\* | `aws:ResourceTag/${TagKey}` |
| `config:DeleteConfigRule` | Grants permission to delete the specified AWS Config rule and all of its evaluation results | Write | ConfigRule\* | `aws:ResourceTag/${TagKey}` |
| `config:DeleteConfigurationAggregator` | Grants permission to delete the specified configuration aggregator and the aggregated data associated with the aggregator | Write | ConfigurationAggregator\* | `aws:ResourceTag/${TagKey}` |
| `config:DeleteConfigurationRecorder` | Grants permission to delete the customer managed configuration recorder | Write | ConfigurationRecorder\* | `aws:ResourceTag/${TagKey}` |
| `config:DeleteConformancePack` | Grants permission to delete the specified conformance pack and all the AWS Config rules and all evaluation results within that conformance pack | Write | ConformancePack\* | `aws:ResourceTag/${TagKey}`, `config:ConformancePackType` |
| `config:DeleteConnector` | Grants permission to delete a connector configuration | Write | Connector\* | `aws:ResourceTag/${TagKey}` |
| `config:DeleteDeliveryChannel` | Grants permission to delete the delivery channel | Write | not listed | not listed |
| `config:DeleteEvaluationResults` | Grants permission to delete the evaluation results for the specified Config rule | Write | ConfigRule\* | `aws:ResourceTag/${TagKey}` |
| `config:DeleteOrganizationConfigRule` | Grants permission to delete the specified organization config rule and all of its evaluation results from all member accounts in that organization | Write | OrganizationConfigRule\* | `aws:ResourceTag/${TagKey}` |
| `config:DeleteOrganizationConformancePack` | Grants permission to delete the specified organization conformance pack and all of its evaluation results from all member accounts in that organization | Write | OrganizationConformancePack\* | `aws:ResourceTag/${TagKey}` |
| `config:DeletePendingAggregationRequest` | Grants permission to delete pending authorization requests for a specified aggregator account in a specified region | Write | not listed | not listed |
| `config:DeleteRemediationConfiguration` | Grants permission to delete the remediation configuration | Write | RemediationConfiguration\* | not listed |
| `config:DeleteRemediationExceptions` | Grants permission to delete one or more remediation exceptions for specific resource keys for a specific AWS Config Rule | Write | not listed | not listed |
| `config:DeleteResourceConfig` | Grants permission to record the configuration state for a custom resource that has been deleted | Write | not listed | not listed |
| `config:DeleteRetentionConfiguration` | Grants permission to delete the retention configuration | Write | not listed | not listed |
| `config:DeleteServiceLinkedConfigurationRecorder` | Grants permission to delete the service-linked configuration recorder | Write | ConfigurationRecorder\* | `aws:ResourceTag/${TagKey}`, `config:ConfigurationRecorderServicePrincipal` |
| `config:DeleteStoredQuery` | Grants permission to delete the stored query for an AWS account in an AWS Region | Write | StoredQuery\* | `aws:ResourceTag/${TagKey}` |
| `config:DeliverConfigSnapshot` | Grants permission to schedule delivery of a configuration snapshot to the Amazon S3 bucket in the specified delivery channel | Read | not listed | not listed |
| `config:DescribeAggregateComplianceByConfigRules` | Grants permission to return a list of compliant and noncompliant rules with the number of resources for compliant and noncompliant rules | Read | ConfigurationAggregator\* | `aws:ResourceTag/${TagKey}` |
| `config:DescribeAggregateComplianceByConformancePacks` | Grants permission to return a list of compliant and noncompliant conformance packs along with count of compliant, non-compliant and total rules within each conformance pack | Read | ConfigurationAggregator\* | `aws:ResourceTag/${TagKey}` |
| `config:DescribeAggregationAuthorizations` | Grants permission to return a list of authorizations granted to various aggregator accounts and regions | List | not listed | not listed |
| `config:DescribeComplianceByConfigRule` | Grants permission to indicate whether the specified AWS Config rules are compliant | Read | not listed | not listed |
| `config:DescribeComplianceByResource` | Grants permission to indicate whether the specified AWS resources are compliant | Read | not listed | not listed |
| `config:DescribeConfigRuleEvaluationStatus` | Grants permission to return status information for each of your AWS managed Config rules | Read | not listed | not listed |
| `config:DescribeConfigRules` | Grants permission to return details about your AWS Config rules | List | not listed | not listed |
| `config:DescribeConfigurationAggregatorSourcesStatus` | Grants permission to return status information for sources within an aggregator | Read | ConfigurationAggregator\* | `aws:ResourceTag/${TagKey}` |
| `config:DescribeConfigurationAggregators` | Grants permission to return the details of one or more configuration aggregators | List | not listed | not listed |
| `config:DescribeConfigurationRecorderStatus` | Grants permission to return the current status of the specified configuration recorder | Read | ConfigurationRecorder\* | `aws:ResourceTag/${TagKey}`, `config:ConfigurationRecorderServicePrincipal` |
| `config:DescribeConfigurationRecorders` | Grants permission to return the names of one or more specified configuration recorders | Read | ConfigurationRecorder\* | `aws:ResourceTag/${TagKey}`, `config:ConfigurationRecorderServicePrincipal` |
| `config:DescribeConformancePackCompliance` | Grants permission to return compliance information for each rule in that conformance pack | Read | ConformancePack\* | `aws:ResourceTag/${TagKey}` |
| `config:DescribeConformancePackStatus` | Grants permission to provide one or more conformance packs deployment status | Read | not listed | not listed |
| `config:DescribeConformancePacks` | Grants permission to return a list of one or more conformance packs | List | not listed | not listed |
| `config:DescribeDeliveryChannelStatus` | Grants permission to return the current status of the specified delivery channel | Read | not listed | not listed |
| `config:DescribeDeliveryChannels` | Grants permission to return details about the specified delivery channel | List | not listed | not listed |
| `config:DescribeOrganizationConfigRuleStatuses` | Grants permission to provide organization config rule deployment status for an organization | Read | not listed | not listed |
| `config:DescribeOrganizationConfigRules` | Grants permission to return a list of organization config rules | List | not listed | not listed |
| `config:DescribeOrganizationConformancePackStatuses` | Grants permission to provide organization conformance pack deployment status for an organization | Read | not listed | not listed |
| `config:DescribeOrganizationConformancePacks` | Grants permission to return a list of organization conformance packs | List | not listed | not listed |
| `config:DescribePendingAggregationRequests` | Grants permission to return a list of all pending aggregation requests | List | not listed | not listed |
| `config:DescribeRemediationConfigurations` | Grants permission to return the details of one or more remediation configurations | List | RemediationConfiguration\* | not listed |
| `config:DescribeRemediationExceptions` | Grants permission to return the details of one or more remediation exceptions | List | not listed | not listed |
| `config:DescribeRemediationExecutionStatus` | Grants permission to provide a detailed view of a Remediation Execution for a set of resources including state, timestamps and any error messages for steps that have failed | Read | RemediationConfiguration\* | not listed |
| `config:DescribeRetentionConfigurations` | Grants permission to return the details of one or more retention configurations | List | not listed | not listed |
| `config:DisassociateResourceTypes` | Grants permission to remove all specified resource types from the RecordingGroup of configuration recorder and excludes these resource types when recording | Write | ConfigurationRecorder\* | `aws:ResourceTag/${TagKey}` |
| `config:GetAggregateComplianceDetailsByConfigRule` | Grants permission to return the evaluation results for the specified AWS Config rule for a specific resource in a rule | Read | ConfigurationAggregator\* | `aws:ResourceTag/${TagKey}` |
| `config:GetAggregateConfigRuleComplianceSummary` | Grants permission to return the number of compliant and noncompliant rules for one or more accounts and regions in an aggregator | Read | ConfigurationAggregator\* | `aws:ResourceTag/${TagKey}` |
| `config:GetAggregateConformancePackComplianceSummary` | Grants permission to return the number of compliant and noncompliant conformance packs for one or more accounts and regions in an aggregator | Read | ConfigurationAggregator\* | `aws:ResourceTag/${TagKey}` |
| `config:GetAggregateDiscoveredResourceCounts` | Grants permission to return the resource counts across accounts and regions that are present in your AWS Config aggregator | Read | ConfigurationAggregator\* | `aws:ResourceTag/${TagKey}` |
| `config:GetAggregateResourceConfig` | Grants permission to return configuration item that is aggregated for your specific resource in a specific source account and region | Read | ConfigurationAggregator\* | `aws:ResourceTag/${TagKey}` |
| `config:GetComplianceDetailsByConfigRule` | Grants permission to return the evaluation results for the specified AWS Config rule | Read | ConfigRule\* | `aws:ResourceTag/${TagKey}` |
| `config:GetComplianceDetailsByResource` | Grants permission to return the evaluation results for the specified AWS resource | Read | not listed | not listed |
| `config:GetComplianceSummaryByConfigRule` | Grants permission to return the number of AWS Config rules that are compliant and noncompliant, up to a maximum of 25 for each | Read | not listed | not listed |
| `config:GetComplianceSummaryByResourceType` | Grants permission to return the number of resources that are compliant and the number that are noncompliant | Read | not listed | not listed |
| `config:GetConformancePackComplianceDetails` | Grants permission to return compliance details of a conformance pack for all AWS resources that are monitered by conformance pack | Read | ConformancePack\* | `aws:ResourceTag/${TagKey}` |
| `config:GetConformancePackComplianceSummary` | Grants permission to provide compliance summary for one or more conformance packs | Read | ConformancePack\* | `aws:ResourceTag/${TagKey}` |
| `config:GetConnector` | Grants permission to return the details of a specific connector configuration | Read | Connector\* | `aws:ResourceTag/${TagKey}` |
| `config:GetCustomRulePolicy` | Grants permission to return the policy definition containing the logic for your AWS Config Custom Policy rule | Read | ConfigRule\* | `aws:ResourceTag/${TagKey}` |
| `config:GetDiscoveredResourceCounts` | Grants permission to return the resource types, the number of each resource type, and the total number of resources that AWS Config is recording in this region for your AWS account | Read | not listed | not listed |
| `config:GetOrganizationConfigRuleDetailedStatus` | Grants permission to return detailed status for each member account within an organization for a given organization config rule | Read | OrganizationConfigRule\* | `aws:ResourceTag/${TagKey}` |
| `config:GetOrganizationConformancePackDetailedStatus` | Grants permission to return detailed status for each member account within an organization for a given organization conformance pack | Read | OrganizationConformancePack\* | `aws:ResourceTag/${TagKey}` |
| `config:GetOrganizationCustomRulePolicy` | Grants permission to return the policy definition containing the logic for your organization AWS Config Custom Policy rule | Read | OrganizationConfigRule\* | `aws:ResourceTag/${TagKey}` |
| `config:GetResourceConfigHistory` | Grants permission to return a list of configuration items for the specified resource | Read | not listed | not listed |
| `config:GetResourceEvaluationSummary` | Grants permission to return the summary of resource evaluations for a specific resource evaluation ID | Read | not listed | not listed |
| `config:GetStoredQuery` | Grants permission to return the details of a specific stored query | Read | StoredQuery\* | `aws:ResourceTag/${TagKey}` |
| `config:ListAggregateDiscoveredResources` | Grants permission to accept a resource type and returns a list of resource identifiers that are aggregated for a specific resource type across accounts and regions | List | ConfigurationAggregator\* | `aws:ResourceTag/${TagKey}` |
| `config:ListConfigurationRecorders` | Grants permission to list the configuration recorder summaries for an AWS account in an AWS Region | List | not listed | not listed |
| `config:ListConformancePackComplianceScores` | Grants permission to return the percentage of compliant rule-resource combinations in a conformance pack compared to the number of total possible rule-resource combinations | List | not listed | not listed |
| `config:ListConnectors` | Grants permission to list all connectors in the AWS account and region | List | not listed | not listed |
| `config:ListDiscoveredResources` | Grants permission to accept a resource type and returns a list of resource identifiers for the resources of that type | List | not listed | not listed |
| `config:ListResourceEvaluations` | Grants permission to list the resource evaluation summaries for an AWS account in an AWS Region | List | not listed | not listed |
| `config:ListStoredQueries` | Grants permission to list the stored queries for an AWS account in an AWS Region | List | not listed | not listed |
| `config:ListTagsForResource` | Grants permission to list the tags for AWS Config resource | Read | AggregationAuthorization, ConfigRule, ConfigurationAggregator, ConfigurationRecorder, ConformancePack, Connector, OrganizationConfigRule, OrganizationConformancePack, StoredQuery | `aws:ResourceTag/${TagKey}` |
| `config:PutAggregationAuthorization` | Grants permission to authorize the aggregator account and region to collect data from the source account and region | Write | AggregationAuthorization\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `config:PutConfigRule` | Grants permission to add or update an AWS Config rule for evaluating whether your AWS resources comply with your desired configurations | Write | ConfigRule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `config:PutConfigurationAggregator` | Grants permission to create and update the configuration aggregator with the selected source accounts and regions | Write | ConfigurationAggregator\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `config:PutConfigurationRecorder` | Grants permission to create or update a customer managed configuration recorder to record the selected resource configurations | Write | ConfigurationRecorder\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `config:PutConformancePack` | Grants permission to create or update a conformance pack | Write | ConformancePack\* | `aws:ResourceTag/${TagKey}`, `config:ConformancePackType` |
| `config:PutConnector` | Grants permission to create a connector configuration that contains provider identity information, as well as other optional provider-specific information required for third-party recording | Write | Connector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `config:PutDeliveryChannel` | Grants permission to create a delivery channel object to deliver configuration information to an Amazon S3 bucket and Amazon SNS topic | Write | not listed | not listed |
| `config:PutEvaluations` | Grants permission to be used by an AWS Lambda function to deliver evaluation results to AWS Config | Write | not listed | not listed |
| `config:PutExternalEvaluation` | Grants permission to deliver evaluation result to AWS Config | Write | ConfigRule\* | `aws:ResourceTag/${TagKey}` |
| `config:PutOrganizationConfigRule` | Grants permission to add or update organization config rule for your entire organization evaluating whether your AWS resources comply with your desired configurations | Write | OrganizationConfigRule\* | `aws:ResourceTag/${TagKey}` |
| `config:PutOrganizationConformancePack` | Grants permission to add or update organization conformance pack for your entire organization evaluating whether your AWS resources comply with your desired configurations | Write | OrganizationConformancePack\* | `aws:ResourceTag/${TagKey}` |
| `config:PutRemediationConfigurations` | Grants permission to add or update the remediation configuration with a specific AWS Config rule with the selected target or action | Write | RemediationConfiguration\* | not listed |
| `config:PutRemediationExceptions` | Grants permission to add or update remediation exceptions for specific resources for a specific AWS Config rule | Write | not listed | not listed |
| `config:PutResourceConfig` | Grants permission to record the configuration state for the resource provided in the request | Write | not listed | not listed |
| `config:PutRetentionConfiguration` | Grants permission to create and update the retention configuration with details about retention period (number of days) that AWS Config stores your historical information | Write | not listed | not listed |
| `config:PutServiceLinkedConfigurationRecorder` | Grants permission to create a new service-linked configuration recorder to record the resource configurations in scope for the linked service | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `config:ConfigurationRecorderServicePrincipal` |
| `config:PutStoredQuery` | Grants permission to save a new query or updates an existing saved query | Write | StoredQuery\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `config:PutThirdPartyServiceLinkedConfigurationRecorder` | Grants permission to create or update a service-linked configuration recorder for a third-party provider linked to a specific AWS partner service | Write | Connector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `config:ConfigurationRecorderServicePrincipal` |
| `config:SelectAggregateResourceConfig` | Grants permission to accept a structured query language (SQL) SELECT command and an aggregator to query configuration state of AWS resources across multiple accounts and regions, performs the corresponding search, and returns resource configurations matching the properties | Read | ConfigurationAggregator\* | `aws:ResourceTag/${TagKey}` |
| `config:SelectResourceConfig` | Grants permission to accept a structured query language (SQL) SELECT command, performs the corresponding search, and returns resource configurations matching the properties | Read | not listed | not listed |
| `config:StartConfigRulesEvaluation` | Grants permission to evaluate your resources against the specified Config rules | Write | ConfigRule\* | `aws:ResourceTag/${TagKey}` |
| `config:StartConfigurationRecorder` | Grants permission to the customer managed configuration recorder to start recording configurations of the AWS resources you have selected to record in your AWS account | Write | ConfigurationRecorder\* | `aws:ResourceTag/${TagKey}` |
| `config:StartRemediationExecution` | Grants permission to run an on-demand remediation for the specified AWS Config rules against the last known remediation configuration | Write | not listed | not listed |
| `config:StartResourceEvaluation` | Grants permission to evaluate your resource details against the AWS Config rules in your account | Write | not listed | not listed |
| `config:StopConfigurationRecorder` | Grants permission to the customer managed configuration recorder to stop recording configurations of the AWS resources you have selected to record in your AWS account | Write | ConfigurationRecorder\* | `aws:ResourceTag/${TagKey}` |
| `config:TagResource` | Grants permission to associate the specified tags to a resource with the specified resourceArn | Tagging, Write | AggregationAuthorization, ConfigRule, ConfigurationAggregator, ConfigurationRecorder, ConformancePack, Connector, OrganizationConfigRule, OrganizationConformancePack, StoredQuery | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `config:UntagResource` | Grants permission to delete specified tags from a resource | Tagging, Write | AggregationAuthorization, ConfigRule, ConfigurationAggregator, ConfigurationRecorder, ConformancePack, Connector, OrganizationConfigRule, OrganizationConformancePack, StoredQuery | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `config:AllowVendedLogDeliveryForResource` | Grants permission to configure vended log delivery for Config | Permissions management, Write | ConfigurationRecorder\* | `aws:ResourceTag/${TagKey}`, `config:ConfigurationRecorderServicePrincipal` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `AggregationAuthorization` | `arn:${Partition}:config:${Region}:${Account}:aggregation-authorization/${AggregatorAccount}/${AggregatorRegion}` | `aws:ResourceTag/${TagKey}` |
| `ConfigRule` | `arn:${Partition}:config:${Region}:${Account}:config-rule/${ConfigRuleId}` | `aws:ResourceTag/${TagKey}` |
| `ConfigurationAggregator` | `arn:${Partition}:config:${Region}:${Account}:config-aggregator/${AggregatorId}` | `aws:ResourceTag/${TagKey}` |
| `ConfigurationRecorder` | `arn:${Partition}:config:${Region}:${Account}:configuration-recorder/${RecorderName}/${RecorderId}` | `aws:ResourceTag/${TagKey}` |
| `ConformancePack` | `arn:${Partition}:config:${Region}:${Account}:conformance-pack/${ConformancePackName}/${ConformancePackId}` | `aws:ResourceTag/${TagKey}` |
| `Connector` | `arn:${Partition}:config:${Region}:${Account}:connector/${Provider}/${ProviderId}/${ConnectorId}` | `aws:ResourceTag/${TagKey}` |
| `OrganizationConfigRule` | `arn:${Partition}:config:${Region}:${Account}:organization-config-rule/${OrganizationConfigRuleId}` | `aws:ResourceTag/${TagKey}` |
| `OrganizationConformancePack` | `arn:${Partition}:config:${Region}:${Account}:organization-conformance-pack/${OrganizationConformancePackId}` | `aws:ResourceTag/${TagKey}` |
| `RemediationConfiguration` | `arn:${Partition}:config:${Region}:${Account}:remediation-configuration/${RemediationConfigurationId}` | not listed |
| `StoredQuery` | `arn:${Partition}:config:${Region}:${Account}:stored-query/${StoredQueryName}/${StoredQueryId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tags in the request | ArrayOfString |
| `config:ConfigurationRecorderServicePrincipal` | Filters access by service principal of the configuration recorder | String |
| `config:ConformancePackType` | Filters access by the type of the conformance pack | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateResourceTypes` | not listed | `config:AssociateResourceTypes` |
| `BatchGetAggregateResourceConfig` | not listed | `config:BatchGetAggregateResourceConfig` |
| `BatchGetResourceConfig` | not listed | `config:BatchGetResourceConfig` |
| `DeleteAggregationAuthorization` | not listed | `config:DeleteAggregationAuthorization` |
| `DeleteConfigRule` | not listed | `config:DeleteConfigRule` |
| `DeleteConfigurationAggregator` | not listed | `config:DeleteConfigurationAggregator` |
| `DeleteConfigurationRecorder` | not listed | `config:DeleteConfigurationRecorder` |
| `DeleteConformancePack` | not listed | `config:DeleteConformancePack` |
| `DeleteConnector` | not listed | `config:DeleteConnector` |
| `DeleteDeliveryChannel` | not listed | `config:DeleteDeliveryChannel` |
| `DeleteEvaluationResults` | not listed | `config:DeleteEvaluationResults` |
| `DeleteOrganizationConfigRule` | not listed | `config:DeleteOrganizationConfigRule` |
| `DeleteOrganizationConformancePack` | not listed | `config:DeleteOrganizationConformancePack` |
| `DeletePendingAggregationRequest` | not listed | `config:DeletePendingAggregationRequest` |
| `DeleteRemediationConfiguration` | not listed | `config:DeleteRemediationConfiguration` |
| `DeleteRemediationExceptions` | not listed | `config:DeleteRemediationExceptions` |
| `DeleteResourceConfig` | not listed | `config:DeleteResourceConfig` |
| `DeleteRetentionConfiguration` | not listed | `config:DeleteRetentionConfiguration` |
| `DeleteServiceLinkedConfigurationRecorder` | not listed | `config:DeleteServiceLinkedConfigurationRecorder` |
| `DeleteStoredQuery` | not listed | `config:DeleteStoredQuery` |
| `DeliverConfigSnapshot` | not listed | `config:DeliverConfigSnapshot` |
| `DescribeAggregateComplianceByConfigRules` | not listed | `config:DescribeAggregateComplianceByConfigRules` |
| `DescribeAggregateComplianceByConformancePacks` | not listed | `config:DescribeAggregateComplianceByConformancePacks` |
| `DescribeAggregationAuthorizations` | not listed | `config:DescribeAggregationAuthorizations` |
| `DescribeComplianceByConfigRule` | not listed | `config:DescribeComplianceByConfigRule` |
| `DescribeComplianceByResource` | not listed | `config:DescribeComplianceByResource` |
| `DescribeConfigRuleEvaluationStatus` | not listed | `config:DescribeConfigRuleEvaluationStatus` |
| `DescribeConfigRules` | not listed | `config:DescribeConfigRules` |
| `DescribeConfigurationAggregatorSourcesStatus` | not listed | `config:DescribeConfigurationAggregatorSourcesStatus` |
| `DescribeConfigurationAggregators` | not listed | `config:DescribeConfigurationAggregators` |
| `DescribeConfigurationRecorderStatus` | not listed | `config:DescribeConfigurationRecorderStatus` |
| `DescribeConfigurationRecorders` | not listed | `config:DescribeConfigurationRecorders` |
| `DescribeConformancePackCompliance` | not listed | `config:DescribeConformancePackCompliance` |
| `DescribeConformancePackStatus` | not listed | `config:DescribeConformancePackStatus` |
| `DescribeConformancePacks` | not listed | `config:DescribeConformancePacks` |
| `DescribeDeliveryChannelStatus` | not listed | `config:DescribeDeliveryChannelStatus` |
| `DescribeDeliveryChannels` | not listed | `config:DescribeDeliveryChannels` |
| `DescribeOrganizationConfigRuleStatuses` | not listed | `config:DescribeOrganizationConfigRuleStatuses` |
| `DescribeOrganizationConfigRules` | not listed | `config:DescribeOrganizationConfigRules` |
| `DescribeOrganizationConformancePackStatuses` | not listed | `config:DescribeOrganizationConformancePackStatuses` |
| `DescribeOrganizationConformancePacks` | not listed | `config:DescribeOrganizationConformancePacks` |
| `DescribePendingAggregationRequests` | not listed | `config:DescribePendingAggregationRequests` |
| `DescribeRemediationConfigurations` | not listed | `config:DescribeRemediationConfigurations` |
| `DescribeRemediationExceptions` | not listed | `config:DescribeRemediationExceptions` |
| `DescribeRemediationExecutionStatus` | not listed | `config:DescribeRemediationExecutionStatus` |
| `DescribeRetentionConfigurations` | not listed | `config:DescribeRetentionConfigurations` |
| `DisassociateResourceTypes` | not listed | `config:DisassociateResourceTypes` |
| `GetAggregateComplianceDetailsByConfigRule` | not listed | `config:GetAggregateComplianceDetailsByConfigRule` |
| `GetAggregateConfigRuleComplianceSummary` | not listed | `config:GetAggregateConfigRuleComplianceSummary` |
| `GetAggregateConformancePackComplianceSummary` | not listed | `config:GetAggregateConformancePackComplianceSummary` |
| `GetAggregateDiscoveredResourceCounts` | not listed | `config:GetAggregateDiscoveredResourceCounts` |
| `GetAggregateResourceConfig` | not listed | `config:GetAggregateResourceConfig` |
| `GetComplianceDetailsByConfigRule` | not listed | `config:GetComplianceDetailsByConfigRule` |
| `GetComplianceDetailsByResource` | not listed | `config:GetComplianceDetailsByResource` |
| `GetComplianceSummaryByConfigRule` | not listed | `config:GetComplianceSummaryByConfigRule` |
| `GetComplianceSummaryByResourceType` | not listed | `config:GetComplianceSummaryByResourceType` |
| `GetConformancePackComplianceDetails` | not listed | `config:GetConformancePackComplianceDetails` |
| `GetConformancePackComplianceSummary` | not listed | `config:GetConformancePackComplianceSummary` |
| `GetConnector` | not listed | `config:GetConnector` |
| `GetCustomRulePolicy` | not listed | `config:GetCustomRulePolicy` |
| `GetDiscoveredResourceCounts` | not listed | `config:GetDiscoveredResourceCounts` |
| `GetOrganizationConfigRuleDetailedStatus` | not listed | `config:GetOrganizationConfigRuleDetailedStatus` |
| `GetOrganizationConformancePackDetailedStatus` | not listed | `config:GetOrganizationConformancePackDetailedStatus` |
| `GetOrganizationCustomRulePolicy` | not listed | `config:GetOrganizationCustomRulePolicy` |
| `GetResourceConfigHistory` | not listed | `config:GetResourceConfigHistory` |
| `GetResourceEvaluationSummary` | not listed | `config:GetResourceEvaluationSummary` |
| `GetStoredQuery` | not listed | `config:GetStoredQuery` |
| `ListAggregateDiscoveredResources` | not listed | `config:ListAggregateDiscoveredResources` |
| `ListConfigurationRecorders` | not listed | `config:ListConfigurationRecorders` |
| `ListConformancePackComplianceScores` | not listed | `config:ListConformancePackComplianceScores` |
| `ListConnectors` | not listed | `config:ListConnectors` |
| `ListDiscoveredResources` | not listed | `config:ListDiscoveredResources` |
| `ListResourceEvaluations` | not listed | `config:ListResourceEvaluations` |
| `ListStoredQueries` | not listed | `config:ListStoredQueries` |
| `ListTagsForResource` | not listed | `config:ListTagsForResource` |
| `PutAggregationAuthorization` | not listed | `config:PutAggregationAuthorization`, `config:TagResource` |
| `PutConfigRule` | not listed | `config:PutConfigRule`, `config:TagResource` |
| `PutConfigurationAggregator` | not listed | `config:PutConfigurationAggregator`, `config:TagResource`, `iam:PassRole` |
| `PutConfigurationRecorder` | not listed | `config:PutConfigurationRecorder`, `config:TagResource`, `iam:PassRole` |
| `PutConformancePack` | not listed | `config:PutConformancePack`, `config:TagResource`, `iam:PassRole` |
| `PutConnector` | not listed | `config:PutConnector`, `config:TagResource` |
| `PutDeliveryChannel` | not listed | `config:PutDeliveryChannel` |
| `PutEvaluations` | not listed | `config:PutEvaluations` |
| `PutExternalEvaluation` | not listed | `config:PutExternalEvaluation` |
| `PutOrganizationConfigRule` | not listed | `config:PutOrganizationConfigRule`, `config:TagResource` |
| `PutOrganizationConformancePack` | not listed | `config:PutOrganizationConformancePack`, `config:TagResource`, `iam:PassRole` |
| `PutRemediationConfigurations` | not listed | `config:PutRemediationConfigurations`, `iam:PassRole` |
| `PutRemediationExceptions` | not listed | `config:PutRemediationExceptions` |
| `PutResourceConfig` | not listed | `config:PutResourceConfig` |
| `PutRetentionConfiguration` | not listed | `config:PutRetentionConfiguration` |
| `PutServiceLinkedConfigurationRecorder` | not listed | `config:PutServiceLinkedConfigurationRecorder`, `config:TagResource` |
| `PutStoredQuery` | not listed | `config:PutStoredQuery`, `config:TagResource` |
| `PutThirdPartyServiceLinkedConfigurationRecorder` | not listed | `config:GetConnector`, `config:PutThirdPartyServiceLinkedConfigurationRecorder` |
| `SelectAggregateResourceConfig` | not listed | `config:SelectAggregateResourceConfig` |
| `SelectResourceConfig` | not listed | `config:SelectResourceConfig` |
| `StartConfigRulesEvaluation` | not listed | `config:StartConfigRulesEvaluation` |
| `StartConfigurationRecorder` | not listed | `config:StartConfigurationRecorder` |
| `StartRemediationExecution` | not listed | `config:StartRemediationExecution` |
| `StartResourceEvaluation` | not listed | `config:StartResourceEvaluation` |
| `StopConfigurationRecorder` | not listed | `config:StopConfigurationRecorder` |
| `TagResource` | not listed | `config:TagResource` |
| `UntagResource` | not listed | `config:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_config.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/config/latest/developerguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/config/latest/developerguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 336-350 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
