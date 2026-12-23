---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_observabilityadmin.html
---

# Amazon CloudWatch Observability Admin Service IAM actions, resources and condition keys (`observabilityadmin`)

## Signature / Usage

Use `observabilityadmin:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `observabilityadmin` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/pipeline-iam-reference.html (lines 785-800 of its Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/pipeline-iam-reference.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowPipelineCreationForSpecificSourceType",
            "Effect": "Allow",
            "Action": "observabilityadmin:CreateTelemetryPipeline",
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "observabilityadmin:SourceType": "cloudwatch_logs"
                }
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `observabilityadmin:CreateCentralizationRuleForOrganization` | Grants permission to create a new organization centralization rule with the specified name for the organization | Write | organization-centralization-rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `observabilityadmin:CentralizationBackupRegion`, `observabilityadmin:CentralizationDestinationAccount`, `observabilityadmin:CentralizationDestinationRegion`, `observabilityadmin:CentralizationRuleName`, `observabilityadmin:CentralizationSourceId`, `observabilityadmin:CentralizationSourceOrganizationalUnitId`, `observabilityadmin:CentralizationSourceRegions` |
| `observabilityadmin:CreateConnector` | Grants permission to create a connector to a third-party cloud provider | Write | connector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `observabilityadmin:CreateDatasetIntegration` | Grants permission to create a dataset integration for the account | Write | dataset-integration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `observabilityadmin:CreateS3TableIntegration` | Grants permission to create a new s3 table integration with the specified configuration | Write | s3tableintegration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `observabilityadmin:CreateTelemetryPipeline` | Grants permission to create a new telemetry pipeline with the specified name and configuration | Write | telemetry-pipeline\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `observabilityadmin:SourceType` |
| `observabilityadmin:CreateTelemetryRule` | Grants permission to create a new telemetry rule with the specified name for the account | Write | telemetry-rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `observabilityadmin:TargetRegions` |
| `observabilityadmin:CreateTelemetryRuleForOrganization` | Grants permission to create a new organization telemetry rule with the specified name for the organization | Write | organization-telemetry-rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `observabilityadmin:TargetRegions` |
| `observabilityadmin:DeleteCentralizationRuleForOrganization` | Grants permission to delete an organization centralization rule with the specified name for the organization | Write | organization-centralization-rule\* | `aws:ResourceTag/${TagKey}`, `observabilityadmin:CentralizationRuleName` |
| `observabilityadmin:DeleteConnector` | Grants permission to delete a connector and its telemetry manifest | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:DeleteDatasetIntegration` | Grants permission to delete the specified dataset integration for the account | Write | dataset-integration\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:DeleteS3TableIntegration` | Grants permission to delete the s3 table integration with the specified arn | Write | s3tableintegration\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:DeleteTelemetryPipeline` | Grants permission to delete the telemetry pipeline with the specified arn | Write | telemetry-pipeline\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:DeleteTelemetryRule` | Grants permission to delete a telemetry rule with the specified name for the account | Write | telemetry-rule\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:DeleteTelemetryRuleForOrganization` | Grants permission to delete an organization telemetry rule with the specified name for the organization | Write | organization-telemetry-rule\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:GetCentralizationRuleForOrganization` | Grants permission to retrieve the specified organization centralization rule for the organization | Read | organization-centralization-rule\* | `aws:ResourceTag/${TagKey}`, `observabilityadmin:CentralizationRuleName` |
| `observabilityadmin:GetConnector` | Grants permission to retrieve the details of a connector | Read | connector\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:GetConnectorTelemetryManifest` | Grants permission to retrieve the telemetry manifest of a connector | Read | connector\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:GetConnectorTelemetrySetup` | Grants permission to generate the setup artifacts for the telemetry manifest of a connector | Read | connector\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:GetDatasetIntegration` | Grants permission to retrieve the specified dataset integration for the account | Read | dataset-integration\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:GetS3TableIntegration` | Grants permission to retrieve the specified s3 table integration for the account | Read | s3tableintegration\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:GetTelemetryEnrichmentStatus` | Grants permission to retrieve the status of the Resource tags for telemetry feature for the account | Read | not listed | not listed |
| `observabilityadmin:GetTelemetryEvaluationStatus` | Grants permission to retrieve the Telemetry Config feature status for the account | Read | not listed | not listed |
| `observabilityadmin:GetTelemetryEvaluationStatusForOrganization` | Grants permission to retrieve the Telemetry Config feature status for the organization | Read | not listed | not listed |
| `observabilityadmin:GetTelemetryPipeline` | Grants permission to Get the telemetry pipeline with the specified name or arn | Read | telemetry-pipeline\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:GetTelemetryRule` | Grants permission to retrieve the specified telemetry rule for the account | Read | telemetry-rule\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:GetTelemetryRuleForOrganization` | Grants permission to retrieve the specified organization telemetry rule for the organization | Read | organization-telemetry-rule\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:GetThirdPartyTelemetryEnrichment` | Grants permission to retrieve a third-party telemetry enrichment, including its status and source configuration | Read | telemetry-enrichment\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:ListCentralizationRulesForOrganization` | Grants permission to list the centralization rules for the organization | List | not listed | not listed |
| `observabilityadmin:ListConnectors` | Grants permission to list the connectors for the account | List | not listed | not listed |
| `observabilityadmin:ListDatasetIntegrations` | Grants permission to list dataset integrations for the account | List | not listed | not listed |
| `observabilityadmin:ListResourceTelemetry` | Grants permission to retrieve telemetry configurations for resources associated with the account | Read | not listed | `observabilityadmin:TargetRegions` |
| `observabilityadmin:ListResourceTelemetryForOrganization` | Grants permission to retrieve telemetry configurations for resources associated with accounts in the organization | Read | not listed | `observabilityadmin:TargetRegions` |
| `observabilityadmin:ListResourcesByConnector` | Grants permission to list the resources in a third-party cloud provider that a connector can access | Read | connector\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:ListS3TableIntegrations` | Grants permission to list s3 table integrations for the account | List | not listed | not listed |
| `observabilityadmin:ListTagsForResource` | Grants permission to list the tags for the specified resource | List | connector, dataset-integration, organization-centralization-rule, organization-telemetry-rule, s3tableintegration, telemetry-enrichment, telemetry-pipeline, telemetry-rule | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:ListTelemetryPipelines` | Grants permission to List telemetry pipelines for the account | List | not listed | not listed |
| `observabilityadmin:ListTelemetryRules` | Grants permission to list the telemetry rules for the account | List | not listed | not listed |
| `observabilityadmin:ListTelemetryRulesForOrganization` | Grants permission to list the telemetry rules for the organization | List | not listed | not listed |
| `observabilityadmin:ListThirdPartyTelemetryEnrichments` | Grants permission to list the third-party telemetry enrichments for the account | List | not listed | not listed |
| `observabilityadmin:PutConnectorTelemetryManifest` | Grants permission to create or replace the telemetry manifest of a connector | Write | connector\* | `aws:ResourceTag/${TagKey}`, `observabilityadmin:AzureTelemetryRegion` |
| `observabilityadmin:StartTelemetryEnrichment` | Grants permission to enable the Resource tags for telemetry feature for the account | Write | not listed | not listed |
| `observabilityadmin:StartTelemetryEvaluation` | Grants permission to start the Telemetry Config feature for the account | Write | not listed | `observabilityadmin:TargetRegions` |
| `observabilityadmin:StartTelemetryEvaluationForOrganization` | Grants permission to start the Telemetry Config feature for the organization | Write | not listed | `observabilityadmin:TargetRegions` |
| `observabilityadmin:StartTelemetryPipelineRefresh` | Grants permission to start a refresh of an external-cloud telemetry pipeline | Write | telemetry-pipeline\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:StartThirdPartyTelemetryEnrichment` | Grants permission to start a third-party telemetry enrichment | Write | telemetry-enrichment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `observabilityadmin:StopTelemetryEnrichment` | Grants permission to disable the Resource tags for telemetry feature for the account | Write | not listed | not listed |
| `observabilityadmin:StopTelemetryEvaluation` | Grants permission to stop the Telemetry Config feature for the account | Write | not listed | not listed |
| `observabilityadmin:StopTelemetryEvaluationForOrganization` | Grants permission to stop the Telemetry Config feature for the organization | Write | not listed | not listed |
| `observabilityadmin:StopThirdPartyTelemetryEnrichment` | Grants permission to stop a third-party telemetry enrichment | Write | telemetry-enrichment\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:TagResource` | Grants permission to add or update the specified tags for the specified resource | Tagging, Write | connector, dataset-integration, organization-centralization-rule, organization-telemetry-rule, s3tableintegration, telemetry-enrichment, telemetry-pipeline, telemetry-rule | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `observabilityadmin:TestTelemetryPipeline` | Grants permission to Test a telemetry pipeline configuration with sample data | Read | not listed | not listed |
| `observabilityadmin:UntagResource` | Grants permission to remove the specified tags from the specified resource | Tagging, Write | connector, dataset-integration, organization-centralization-rule, organization-telemetry-rule, s3tableintegration, telemetry-enrichment, telemetry-pipeline, telemetry-rule | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `observabilityadmin:UpdateCentralizationRuleForOrganization` | Grants permission to update the specified centralization rule for the organization | Write | organization-centralization-rule\* | `aws:ResourceTag/${TagKey}`, `observabilityadmin:CentralizationBackupRegion`, `observabilityadmin:CentralizationDestinationAccount`, `observabilityadmin:CentralizationDestinationRegion`, `observabilityadmin:CentralizationRuleName`, `observabilityadmin:CentralizationSourceId`, `observabilityadmin:CentralizationSourceOrganizationalUnitId`, `observabilityadmin:CentralizationSourceRegions` |
| `observabilityadmin:UpdateDatasetIntegration` | Grants permission to update the specified dataset integration for the account | Write | dataset-integration\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:UpdateTelemetryPipeline` | Grants permission to Update the telemetry pipeline with the specified arn | Write | telemetry-pipeline\* | `aws:ResourceTag/${TagKey}` |
| `observabilityadmin:UpdateTelemetryRule` | Grants permission to update the specified telemetry rule for the account | Write | telemetry-rule\* | `aws:ResourceTag/${TagKey}`, `observabilityadmin:TargetRegions` |
| `observabilityadmin:UpdateTelemetryRuleForOrganization` | Grants permission to update the specified telemetry rule for the organization | Write | organization-telemetry-rule\* | `aws:ResourceTag/${TagKey}`, `observabilityadmin:TargetRegions` |
| `observabilityadmin:ValidateTelemetryPipelineConfiguration` | Grants permission to Validate a telemetry pipeline configuration | Read | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `connector` | `arn:${Partition}:observabilityadmin:${Region}:${Account}:connector/${ConnectorProvider}/${ConnectorId}` | `aws:ResourceTag/${TagKey}` |
| `dataset-integration` | `arn:${Partition}:observabilityadmin:${Region}:${Account}:dataset-integration/${DatasetIntegrationIdentifier}` | `aws:ResourceTag/${TagKey}` |
| `organization-centralization-rule` | `arn:${Partition}:observabilityadmin:${Region}:${Account}:organization-centralization-rule/${CentralizationRuleName}` | `aws:ResourceTag/${TagKey}` |
| `organization-telemetry-rule` | `arn:${Partition}:observabilityadmin:${Region}:${Account}:organization-telemetry-rule/${TelemetryRuleName}` | `aws:ResourceTag/${TagKey}` |
| `s3tableintegration` | `arn:${Partition}:observabilityadmin:${Region}:${Account}:s3tableintegration/${S3TableIntegrationIdentifier}` | `aws:ResourceTag/${TagKey}` |
| `telemetry-enrichment` | `arn:${Partition}:observabilityadmin:${Region}:${Account}:telemetry-enrichments/${TelemetryEnrichmentId}` | `aws:ResourceTag/${TagKey}` |
| `telemetry-pipeline` | `arn:${Partition}:observabilityadmin:${Region}:${Account}:telemetry-pipeline/${TelemetryPipelineIdentifier}` | `aws:ResourceTag/${TagKey}` |
| `telemetry-rule` | `arn:${Partition}:observabilityadmin:${Region}:${Account}:telemetry-rule/${TelemetryRuleName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `observabilityadmin:AzureTelemetryRegion` | Filters access by the Azure regions that are declared in the telemetry manifest passed in the request | ArrayOfString |
| `observabilityadmin:CentralizationBackupRegion` | Filters access by the backup region that is passed in the request | String |
| `observabilityadmin:CentralizationDestinationAccount` | Filters access by the destination account that is passed in the request | String |
| `observabilityadmin:CentralizationDestinationRegion` | Filters access by the destination region that is passed in the request | String |
| `observabilityadmin:CentralizationRuleName` | Filters access by the name of the centralization rule that is passed in the request | String |
| `observabilityadmin:CentralizationSourceId` | Filters access by the source account, organizational unit, or organization IDs that is passed in the request | ArrayOfString |
| `observabilityadmin:CentralizationSourceOrganizationalUnitId` | Filters access by the parent organizational units of the source accounts and organizational units that are passed in the request | ArrayOfString |
| `observabilityadmin:CentralizationSourceRegions` | Filters access by the source regions that are passed in the request | ArrayOfString |
| `observabilityadmin:SourceType` | Filters access by the source type that is passed in the request | String |
| `observabilityadmin:TargetRegions` | Filters access by the regions that are targetted by the request | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateCentralizationRuleForOrganization` | not listed | `observabilityadmin:CreateCentralizationRuleForOrganization`, `observabilityadmin:TagResource` |
| `CreateConnector` | not listed | `observabilityadmin:CreateConnector`, `observabilityadmin:TagResource`, `iam:PassRole` |
| `CreateDatasetIntegration` | not listed | `observabilityadmin:CreateDatasetIntegration`, `observabilityadmin:TagResource`, `iam:PassRole` |
| `CreateS3TableIntegration` | not listed | `observabilityadmin:CreateS3TableIntegration`, `observabilityadmin:TagResource`, `iam:PassRole` |
| `CreateTelemetryPipeline` | not listed | `observabilityadmin:CreateTelemetryPipeline`, `observabilityadmin:TagResource`, `iam:PassRole` |
| `CreateTelemetryRule` | not listed | `observabilityadmin:CreateTelemetryRule`, `observabilityadmin:TagResource` |
| `CreateTelemetryRuleForOrganization` | not listed | `observabilityadmin:CreateTelemetryRuleForOrganization`, `observabilityadmin:TagResource` |
| `DeleteCentralizationRuleForOrganization` | not listed | `observabilityadmin:DeleteCentralizationRuleForOrganization` |
| `DeleteConnector` | not listed | `observabilityadmin:DeleteConnector` |
| `DeleteDatasetIntegration` | not listed | `observabilityadmin:DeleteDatasetIntegration` |
| `DeleteS3TableIntegration` | not listed | `observabilityadmin:DeleteS3TableIntegration` |
| `DeleteTelemetryPipeline` | not listed | `observabilityadmin:DeleteTelemetryPipeline` |
| `DeleteTelemetryRule` | not listed | `observabilityadmin:DeleteTelemetryRule` |
| `DeleteTelemetryRuleForOrganization` | not listed | `observabilityadmin:DeleteTelemetryRuleForOrganization` |
| `GetCentralizationRuleForOrganization` | not listed | `observabilityadmin:GetCentralizationRuleForOrganization` |
| `GetConnector` | not listed | `observabilityadmin:GetConnector` |
| `GetConnectorTelemetryManifest` | not listed | `observabilityadmin:GetConnectorTelemetryManifest` |
| `GetConnectorTelemetrySetup` | not listed | `observabilityadmin:GetConnectorTelemetrySetup` |
| `GetDatasetIntegration` | not listed | `observabilityadmin:GetDatasetIntegration` |
| `GetS3TableIntegration` | not listed | `observabilityadmin:GetS3TableIntegration` |
| `GetTelemetryEnrichmentStatus` | not listed | `observabilityadmin:GetTelemetryEnrichmentStatus` |
| `GetTelemetryEvaluationStatus` | not listed | `observabilityadmin:GetTelemetryEvaluationStatus` |
| `GetTelemetryEvaluationStatusForOrganization` | not listed | `observabilityadmin:GetTelemetryEvaluationStatusForOrganization` |
| `GetTelemetryPipeline` | not listed | `observabilityadmin:GetTelemetryPipeline` |
| `GetTelemetryRule` | not listed | `observabilityadmin:GetTelemetryRule` |
| `GetTelemetryRuleForOrganization` | not listed | `observabilityadmin:GetTelemetryRuleForOrganization` |
| `GetThirdPartyTelemetryEnrichment` | not listed | `observabilityadmin:GetThirdPartyTelemetryEnrichment` |
| `ListCentralizationRulesForOrganization` | not listed | `observabilityadmin:ListCentralizationRulesForOrganization` |
| `ListConnectors` | not listed | `observabilityadmin:ListConnectors` |
| `ListDatasetIntegrations` | not listed | `observabilityadmin:ListDatasetIntegrations` |
| `ListResourceTelemetry` | not listed | `observabilityadmin:ListResourceTelemetry` |
| `ListResourceTelemetryForOrganization` | not listed | `observabilityadmin:ListResourceTelemetryForOrganization` |
| `ListResourcesByConnector` | not listed | `observabilityadmin:ListResourcesByConnector` |
| `ListS3TableIntegrations` | not listed | `observabilityadmin:ListS3TableIntegrations` |
| `ListTagsForResource` | not listed | `observabilityadmin:ListTagsForResource` |
| `ListTelemetryPipelines` | not listed | `observabilityadmin:ListTelemetryPipelines` |
| `ListTelemetryRules` | not listed | `observabilityadmin:ListTelemetryRules` |
| `ListTelemetryRulesForOrganization` | not listed | `observabilityadmin:ListTelemetryRulesForOrganization` |
| `ListThirdPartyTelemetryEnrichments` | not listed | `observabilityadmin:ListThirdPartyTelemetryEnrichments` |
| `PutConnectorTelemetryManifest` | not listed | `observabilityadmin:PutConnectorTelemetryManifest` |
| `StartTelemetryEnrichment` | not listed | `observabilityadmin:StartTelemetryEnrichment` |
| `StartTelemetryEvaluation` | not listed | `observabilityadmin:StartTelemetryEvaluation` |
| `StartTelemetryEvaluationForOrganization` | not listed | `observabilityadmin:StartTelemetryEvaluationForOrganization` |
| `StartTelemetryPipelineRefresh` | not listed | `observabilityadmin:StartTelemetryPipelineRefresh` |
| `StopTelemetryEnrichment` | not listed | `observabilityadmin:StopTelemetryEnrichment` |
| `StopTelemetryEvaluation` | not listed | `observabilityadmin:StopTelemetryEvaluation` |
| `StopTelemetryEvaluationForOrganization` | not listed | `observabilityadmin:StopTelemetryEvaluationForOrganization` |
| `StopThirdPartyTelemetryEnrichment` | not listed | `observabilityadmin:StopThirdPartyTelemetryEnrichment` |
| `TagResource` | not listed | `observabilityadmin:TagResource` |
| `TestTelemetryPipeline` | not listed | `observabilityadmin:TestTelemetryPipeline` |
| `UntagResource` | not listed | `observabilityadmin:UntagResource` |
| `UpdateCentralizationRuleForOrganization` | not listed | `observabilityadmin:UpdateCentralizationRuleForOrganization` |
| `UpdateDatasetIntegration` | not listed | `observabilityadmin:UpdateDatasetIntegration`, `iam:PassRole` |
| `UpdateTelemetryPipeline` | not listed | `observabilityadmin:UpdateTelemetryPipeline`, `iam:PassRole` |
| `UpdateTelemetryRule` | not listed | `observabilityadmin:UpdateTelemetryRule` |
| `UpdateTelemetryRuleForOrganization` | not listed | `observabilityadmin:UpdateTelemetryRuleForOrganization` |
| `ValidateTelemetryPipelineConfiguration` | not listed | `observabilityadmin:ValidateTelemetryPipelineConfiguration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_observabilityadmin.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/pipeline-iam-reference.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/pipeline-iam-reference.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 57 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
