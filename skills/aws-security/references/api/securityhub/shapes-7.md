---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json
---

# AWS SecurityHub data types (securityhub) (part 7/9)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `securityhub`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json#L44534-L44544 (shape `ResourcesMapField`, lines 44534-44544 of the model file, verbatim):

```json
    "com.amazonaws.securityhub#ResourcesMapField": {
      "type": "enum",
      "members": {
        "TAG": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ResourceTags"
          }
        }
      }
    },
```

## Options / Props

### AutomationRulesActionV2

- Kind: structure
- Allows you to configure automated responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [AutomationRulesActionTypeV2](shapes-1.md#automationrulesactiontypev2) | yes |  | The category of action to be executed by the automation rule. |
| `FindingFieldsUpdate` | [AutomationRulesFindingFieldsUpdateV2](shapes-1.md#automationrulesfindingfieldsupdatev2) | no |  | The changes to be applied to fields in a security finding when an automation rule is triggered. |
| `ExternalIntegrationConfiguration` | [ExternalIntegrationConfiguration](shapes-5.md#externalintegrationconfiguration) | no |  | The settings for integrating automation rule actions with external systems or service. |
| `ResourceFieldsUpdate` | [AutomationRulesResourceFieldsUpdateV2](shapes-7.md#automationrulesresourcefieldsupdatev2) | no |  | The changes to be applied to resource fields when an automation rule is triggered. |

### AutomationRulesMetadata

- Kind: structure
- Metadata for automation rules in the calling account. The response includes rules with a `RuleStatus` of `ENABLED` and `DISABLED`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) for the rule. |
| `RuleStatus` | [RuleStatus](shapes-7.md#rulestatus) | no |  | Whether the rule is active after it is created. If this parameter is equal to `ENABLED`, Security Hub CSPM starts applying the rule to findings and finding updates after the rule is created. To change the value of this parameter after creating a rule, use [`BatchUpdateAutomationRules`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchUpdateAutomationRules.html). |
| `RuleOrder` | integer | no | range 1..1000 | An integer ranging from 1 to 1000 that represents the order in which the rule action is applied to findings. Security Hub CSPM applies rules with lower values for this parameter first. |
| `RuleName` | string | no | pattern `\S` | The name of the rule. |
| `Description` | string | no | pattern `\S` | A description of the rule. |
| `IsTerminal` | boolean | no |  | Specifies whether a rule is the last to be applied with respect to a finding that matches the rule criteria. This is useful when a finding matches the criteria for multiple rules, and each rule has different actions. If a rule is terminal, Security Hub CSPM applies the rule action to a finding that matches the rule criteria and doesn't evaluate other rules for the finding. By default, a rule isn't terminal. |
| `CreatedAt` | timestamp | no |  | A timestamp that indicates when the rule was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `UpdatedAt` | timestamp | no |  | A timestamp that indicates when the rule was most recently updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `CreatedBy` | string | no | pattern `\S` | The principal that created a rule. |

### AutomationRulesMetadataV2

- Kind: structure
- Includes essential metadata information about automation rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | no | pattern `\S` | The ARN of the automation rule. |
| `RuleId` | string | no | pattern `\S` | The ID of the automation rule. |
| `RuleOrder` | float | no | range 1.0..1000.0 | The value for the rule priority. |
| `RuleName` | string | no | pattern `\S` | The name of the automation rule. |
| `RuleStatus` | [RuleStatusV2](shapes-7.md#rulestatusv2) | no |  | The status of the automation rule. |
| `Description` | string | no | pattern `\S` | An explanation for the purpose and funcitonality of the automation rule. |
| `Actions` | list<[AutomationRulesActionTypeObjectV2](shapes-1.md#automationrulesactiontypeobjectv2)> | no |  | The list of action to be performed when the rule criteria is met. |
| `CreatedAt` | timestamp | no |  | The timestamp for when the automation rule was created. |
| `UpdatedAt` | timestamp | no |  | The timestamp for the most recent modification to the automation rule. |

### AutomationRulesResourceFieldsUpdateV2

- Kind: structure
- Allows you to define the structure for modifying specific fields of resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Criticality` | [ResourceCriticality](shapes-7.md#resourcecriticality) | yes |  | The criticality level to be assigned to resources that match the automation rule criteria. |

### AwsEc2RouteTableDetails

- Kind: structure
- Provides details about a route table for the specified VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationSet` | list<[AssociationSetDetails](shapes-1.md#associationsetdetails)> | no |  | The associations between a route table and one or more subnets or a gateway. |
| `OwnerId` | string | no | pattern `\S` | The ID of the Amazon Web Services account that owns the route table. |
| `PropagatingVgwSet` | list<[PropagatingVgwSetDetails](shapes-6.md#propagatingvgwsetdetails)> | no |  | Describes a virtual private gateway propagating route. |
| `RouteTableId` | string | no | pattern `\S` | The ID of the route table. |
| `RouteSet` | list<[RouteSetDetails](shapes-7.md#routesetdetails)> | no |  | The routes in the route table. |
| `VpcId` | string | no | pattern `\S` | The ID of the virtual private cloud (VPC). |

### AzureDetail

- Kind: structure
- The detailed Azure configuration for a connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AWSConfigConnectorArn` | string | yes | pattern `\S` | The ARN of the multi-cloud configuration connector used to establish the connection to Azure. |
| `ScopeConfiguration` | [AzureScopeConfiguration](shapes-7.md#azurescopeconfiguration) | yes |  | The scope configuration that defines which Azure resources are monitored. |
| `AzureRegions` | list<string> | yes | length 1..100 | The list of Azure regions being monitored. |

### AzureProviderConfiguration

- Kind: structure
- The configuration for connecting to an Azure environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AWSConfigConnectorArn` | string | yes | pattern `\S` | The ARN of the multi-cloud configuration connector used to establish the connection to Azure. |
| `ScopeConfiguration` | [AzureScopeConfiguration](shapes-7.md#azurescopeconfiguration) | yes |  | The scope configuration that defines which Azure resources are monitored. |
| `AzureRegions` | list<string> | yes | length 1..100 | The list of Azure regions to monitor. |

### AzureScopeConfiguration

- Kind: structure
- The scope configuration for an Azure connector, defining the tenant or subscription scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScopeType` | [ScopeType](shapes-7.md#scopetype) | yes |  | The type of scope. Valid values are `tenant` and `subscription`. |
| `ScopeValues` | list<string> | no | length 0..100 | The list of scope values, such as subscription IDs, when the scope type is `subscription`. |

### AzureUpdateConfiguration

- Kind: structure
- The configuration for updating an Azure connector's scope and regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScopeConfiguration` | [AzureScopeConfiguration](shapes-7.md#azurescopeconfiguration) | yes |  | The updated scope configuration. |
| `AzureRegions` | list<string> | yes | length 1..100 | The updated list of Azure regions to monitor. |

### ClassificationResult

- Kind: structure
- Details about the sensitive data that was detected on the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MimeType` | string | no | pattern `\S` | The type of content that the finding applies to. |
| `SizeClassified` | long | no |  | The total size in bytes of the affected data. |
| `AdditionalOccurrences` | boolean | no |  | Indicates whether there are additional occurrences of sensitive data that are not included in the finding. This occurs when the number of occurrences exceeds the maximum that can be included. |
| `Status` | [ClassificationStatus](shapes-5.md#classificationstatus) | no |  | The current status of the sensitive data detection. |
| `SensitiveData` | list<[SensitiveDataResult](shapes-7.md#sensitivedataresult)> | no |  | Provides details about sensitive data that was identified based on built-in configuration. |
| `CustomDataIdentifiers` | [CustomDataIdentifiersResult](shapes-6.md#customdataidentifiersresult) | no |  | Provides details about sensitive data that was identified based on customer-defined configuration. |

### ConnectorSummary

- Kind: structure
- A condensed overview of the connectorV2..

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectorArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the connectorV2. |
| `ConnectorId` | string | yes | pattern `\S` | The UUID of the connectorV2 to identify connectorV2 resource. |
| `Name` | string | yes | pattern `\S` | The Name field contains the user-defined name assigned to the integration connector. This helps identify and manage multiple connectors within Security Hub. |
| `Description` | string | no | pattern `\S` | The description of the connectorV2. |
| `ProviderSummary` | [ProviderSummary](shapes-7.md#providersummary) | yes |  | The connectorV2 third party provider configuration summary. |
| `CreatedAt` | timestamp | yes |  | ISO 8601 UTC timestamp for the time create the connectorV2. |
| `EnablementStatus` | [EnablementStatus](shapes-5.md#enablementstatus) | no |  | The enablement status of the connector. |
| `EnablementStatusReason` | string | no | pattern `\S` | The reason for the current enablement status. Provides additional context when the connector is in a failed state. |

### CspmConnectorSummary

- Kind: structure
- A summary of a CSPM connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectorArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the connector. |
| `ConnectorId` | string | no | pattern `\S` | The unique identifier of the connector. |
| `Name` | string | no | pattern `\S` | The name of the connector. |
| `Description` | string | no | pattern `\S` | The description of the connector. |
| `ProviderSummary` | [CspmProviderSummary](shapes-7.md#cspmprovidersummary) | no |  | A summary of the cloud provider configuration for the connector. |
| `CreatedAt` | timestamp | no |  | The ISO 8601 UTC timestamp indicating when the connector was created. |
| `CreatedBy` | string | no | pattern `\S` | The service principal that created the connector. |
| `EnablementStatus` | [CspmEnablementStatus](shapes-5.md#cspmenablementstatus) | no |  | The enablement status of the connector. |

### CspmProviderConfiguration

- Kind: union
- The cloud provider configuration for creating a connector. This is a union type that currently supports Azure and GCP.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Azure` | [AzureProviderConfiguration](shapes-7.md#azureproviderconfiguration) | no |  | The Azure provider configuration. |
| `GCP` | [GcpProviderConfiguration](shapes-6.md#gcpproviderconfiguration) | no |  | The GCP provider configuration. |

### CspmProviderDetail

- Kind: union
- The detailed cloud provider configuration for a connector. This is a union type that currently supports Azure and GCP.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Azure` | [AzureDetail](shapes-7.md#azuredetail) | no |  | The Azure provider detail. |
| `GCP` | [GcpDetail](shapes-6.md#gcpdetail) | no |  | The GCP provider detail. |

### CspmProviderSummary

- Kind: structure
- A summary of the cloud provider configuration for a connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProviderName` | [CspmConnectorProviderName](shapes-5.md#cspmconnectorprovidername) | no |  | The name of the cloud provider. |
| `ConnectorStatus` | [CspmConnectorStatus](shapes-5.md#cspmconnectorstatus) | no |  | The connectivity status of the connector. |
| `ProviderConfiguration` | [CspmProviderDetail](shapes-7.md#cspmproviderdetail) | no |  | The provider configuration details. |

### CspmProviderUpdateConfiguration

- Kind: union
- The cloud provider configuration for updating a connector. This is a union type that currently supports Azure and GCP.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Azure` | [AzureUpdateConfiguration](shapes-7.md#azureupdateconfiguration) | no |  | The Azure update configuration. |
| `GCP` | [GcpUpdateConfiguration](shapes-6.md#gcpupdateconfiguration) | no |  | The GCP update configuration. |

### DataClassificationDetails

- Kind: structure
- Provides details about sensitive data that was detected on a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DetailedResultsLocation` | string | no | pattern `\S` | The path to the folder or file that contains the sensitive data. |
| `Result` | [ClassificationResult](shapes-7.md#classificationresult) | no |  | The details about the sensitive data that was detected on the resource. |

### ExportDestination

- Kind: union
- Specifies where Security Hub writes the export output. This is a union: you must specify exactly one member. Currently, the only supported member is `S3`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [S3ExportDestination](shapes-7.md#s3exportdestination) | no |  | The Amazon Simple Storage Service (Amazon S3) bucket and Amazon Web Services Key Management Service (Amazon Web Services KMS) key that Security Hub uses to write the export. |

### ExportSummary

- Kind: structure
- A summary of an export job, as returned by `ListExportJobsV2`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportJobId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the export job. |
| `Name` | string | no | length 1..256 | The user-provided name of the export job, if one was specified. |
| `Status` | [ExportStatus](shapes-5.md#exportstatus) | yes |  | The current state of the export job. |
| `DataType` | [ExportDataType](shapes-5.md#exportdatatype) | yes |  | The category of data that the export job produces. |
| `OutputConfiguration` | [ExportOutputSummary](shapes-5.md#exportoutputsummary) | no |  | The output configuration of the export job. For findings exports, this reports the output format. Present only for findings exports; absent for other data types. |
| `Scopes` | [ExportScopes](shapes-5.md#exportscopes) | no |  | The organization scopes that the export job was started with, echoed verbatim. Absent if the caller didn't supply `Scopes`. |
| `Destination` | [ExportDestination](shapes-7.md#exportdestination) | yes |  | The destination that the export job writes to. |
| `FailureCode` | [ExportFailureCode](shapes-5.md#exportfailurecode) | no |  | A code that classifies why the export job failed. Present only when `Status` is `FAILED`. |
| `FailureMessage` | string | no | pattern `\S` | A human-readable message about why the export job failed. Present only when `Status` is `FAILED`. |
| `StartedAt` | timestamp | yes |  | The time when the export job was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `EndedAt` | timestamp | no |  | The time when the export job reached a terminal state. Absent while the job is `RUNNING`.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### FindingProviderFields

- Kind: structure
- In a [`BatchImportFindings`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchImportFindings.html) request, finding providers use `FindingProviderFields` to provide and update values for the following fields:<br>- `Confidence`<br>- `Criticality`<br>- `RelatedFindings`<br>- `Severity`<br>- `Types`<br>The preceding fields are nested under the `FindingProviderFields` object, but also have analogues of the same name as top-level ASFF fields. When a new finding is sent to Security Hub CSPM by a finding provider, Security Hub CSPM populates the `FindingProviderFields` object automatically, if it is empty, based on the corresponding top-level fields.<br>Finding providers can update `FindingProviderFields` only by using the `BatchImportFindings` operation. Finding providers can't update this object with the [`BatchUpdateFindings`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchUpdateFindings.html) operation. Customers can update the top-level fields by using the `BatchUpdateFindings` operation. Customers can't update `FindingProviderFields`.<br>For information about how Security Hub CSPM handles updates from `BatchImportFindings` to `FindingProviderFields` and to the corresponding top-level attributes, see [Using `FindingProviderFields`](https://docs.aws.amazon.com/securityhub/latest/userguide/finding-update-batchimportfindings.html#batchimportfindings-findingproviderfields) in the Security Hub CSPM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Confidence` | integer | no | range 0..100 | A finding's confidence. Confidence is defined as the likelihood that a finding accurately identifies the behavior or issue that it was intended to identify.<br>Confidence is scored on a 0-100 basis using a ratio scale, where 0 means zero percent confidence and 100 means 100 percent confidence. |
| `Criticality` | integer | no | range 0..100 | The level of importance assigned to the resources associated with the finding.<br>A score of 0 means that the underlying resources have no criticality, and a score of 100 is reserved for the most critical resources. |
| `RelatedFindings` | list<[RelatedFinding](shapes-6.md#relatedfinding)> | no |  | A list of findings that are related to the current finding. |
| `Severity` | [FindingProviderSeverity](shapes-7.md#findingproviderseverity) | no |  | The severity of a finding. |
| `Types` | list<string> | no |  | One or more finding types in the format of `namespace/category/classifier` that classify a finding.<br>Valid namespace values are: Software and Configuration Checks \| TTPs \| Effects \| Unusual Behaviors \| Sensitive Data Identifications |

### FindingProviderSeverity

- Kind: structure
- The severity assigned to a finding by the finding provider. This object may include one or more of the following attributes:<br>- `Label`<br>- `Normalized`<br>- `Original`<br>- `Product`<br>If a [`BatchImportFindings`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchImportFindings.html) request for a new finding only provides `Label` or only provides `Normalized`, Security Hub CSPM automatically populates the value of the other field.<br>The `Normalized` and `Product` attributes are included in the `FindingProviderSeverity` structure to preserve the historical information associated with the finding, even if the top-level `Severity` object is later modified using the [`BatchUpdateFindings`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchUpdateFindings.html) operation.<br>If the top-level `Finding.Severity` object is present, but `Finding.FindingProviderFields` isn't present, Security Hub CSPM creates the `FindingProviderFields.Severity` object and copies the entire `Finding.Severity` object into it. This ensures that the original, provider-supplied details are retained within the `FindingProviderFields.Severity` object, even if the top-level `Severity` object is overwritten.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Label` | [SeverityLabel](shapes-7.md#severitylabel) | no |  | The severity label assigned to the finding by the finding provider. |
| `Original` | string | no | pattern `\S` | The finding provider's original value for the severity.<br>Length Constraints: Minimum length of 1. Maximum length of 64. |

### Policy

- Kind: union
- An object that defines how Security Hub CSPM is configured. It includes whether Security Hub CSPM is enabled or disabled, a list of enabled security standards, a list of enabled or disabled security controls, and a list of custom parameter values for specified controls. If you provide a list of security controls that are enabled in the configuration policy, Security Hub CSPM disables all other controls (including newly released controls). If you provide a list of security controls that are disabled in the configuration policy, Security Hub CSPM enables all other controls (including newly released controls).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityHub` | [SecurityHubPolicy](shapes-7.md#securityhubpolicy) | no |  | The Amazon Web Services service that the configuration policy applies to. |

### ProviderConfiguration

- Kind: union
- The initial configuration settings required to establish an integration between Security Hub and third-party provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JiraCloud` | [JiraCloudProviderConfiguration](shapes-6.md#jiracloudproviderconfiguration) | no |  | The configuration settings required to establish an integration with Jira Cloud. |
| `ServiceNow` | [ServiceNowProviderConfiguration](shapes-7.md#servicenowproviderconfiguration) | no |  | The configuration settings required to establish an integration with ServiceNow ITSM. |
| `Azure` | [AzureProviderConfiguration](shapes-7.md#azureproviderconfiguration) | no |  | The configuration settings required to establish a CSPM integration with Microsoft Azure. |
| `GCP` | [GcpProviderConfiguration](shapes-6.md#gcpproviderconfiguration) | no |  | The configuration settings required to establish a CSPM integration with Google Cloud Platform (GCP). |

### ProviderDetail

- Kind: union
- The third-party provider detail for a service configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JiraCloud` | [JiraCloudDetail](shapes-6.md#jiraclouddetail) | no |  | Details about a Jira Cloud integration. |
| `ServiceNow` | [ServiceNowDetail](shapes-7.md#servicenowdetail) | no |  | Details about a ServiceNow ITSM integration. |
| `Azure` | [AzureDetail](shapes-7.md#azuredetail) | no |  | Details about a Microsoft Azure CSPM integration. |
| `GCP` | [GcpDetail](shapes-6.md#gcpdetail) | no |  | Details about a Google Cloud Platform (GCP) CSPM integration. |

### ProviderSummary

- Kind: structure
- The connectorV2 third-party provider configuration summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProviderName` | [ConnectorProviderName](shapes-5.md#connectorprovidername) | no |  | The name of the provider. |
| `ConnectorStatus` | [ConnectorStatus](shapes-5.md#connectorstatus) | no |  | The status for the connectorV2. |
| `ProviderConfiguration` | [ProviderDetail](shapes-7.md#providerdetail) | no |  |  |

### ProviderUpdateConfiguration

- Kind: union
- The parameters required to update the configuration of an integration provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JiraCloud` | [JiraCloudUpdateConfiguration](shapes-6.md#jiracloudupdateconfiguration) | no |  | The parameters required to update the configuration for a Jira Cloud integration. |
| `ServiceNow` | [ServiceNowUpdateConfiguration](shapes-7.md#servicenowupdateconfiguration) | no |  | The parameters required to update the configuration for a ServiceNow integration. |
| `Azure` | [AzureUpdateConfiguration](shapes-7.md#azureupdateconfiguration) | no |  | The parameters required to update the configuration for a Microsoft Azure CSPM integration. |
| `GCP` | [GcpUpdateConfiguration](shapes-6.md#gcpupdateconfiguration) | no |  | The parameters required to update the configuration for a Google Cloud Platform (GCP) CSPM integration. |

### RemediationCompositeFilter

- Kind: structure
- Enables the creation of criteria for remediation targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringFilters` | list<[RemediationStringFilter](shapes-7.md#remediationstringfilter)> | no | length 0..2 | Enables filtering based on string field values. |

### RemediationFilters

- Kind: structure
- Contains the criteria used to filter remediation targets, such as resource type, priority, or status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompositeFilters` | list<[RemediationCompositeFilter](shapes-7.md#remediationcompositefilter)> | no | length 0..1 | A collection of complex filtering conditions that can be applied to remediation target data. |

### RemediationGuidance

- Kind: structure
- A remediation guidebook outlining guidance in resolving the remediation target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetTypeName` | string | yes | pattern `\S` | The name of the remediation target type. |
| `Pattern` | string | yes | pattern `\S` | The remediation pattern of the remediation target. |
| `Version` | string | yes | pattern `\S` | The guidance version. |
| `Context` | [RemediationGuidanceContext](shapes-6.md#remediationguidancecontext) | yes |  | The context behind the remediation target's existence and guidance. |
| `Specification` | [RemediationGuidanceSpecification](shapes-7.md#remediationguidancespecification) | yes |  | The specification of the remediation target guidance. This outlines required resource parameters and permissions, remediation steps, and the end state. |
| `Examples` | [RemediationGuidanceExamples](shapes-6.md#remediationguidanceexamples) | yes |  | Provided remediation guidance examples in different formats that can be run for remediating the target. |
| `Metadata` | [RemediationGuidanceMetadata](shapes-6.md#remediationguidancemetadata) | yes |  | The metadata of the remediation guidance. |

### RemediationGuidanceSpecification

- Kind: structure
- The specification of the remediation target guidance. This outlines required resource parameters and permissions, remediation steps, and the end state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Parameters` | list<[RemediationParameter](shapes-7.md#remediationparameter)> | no | length 0..50 | An array of the parameters used in running the steps provided. |
| `Steps` | list<[RemediationStep](shapes-7.md#remediationstep)> | no | length 0..50 | An array of ordered steps for resolving the remediation targets. |
| `ExpectedEndState` | string | no | pattern `\S` | The expected end state of the associated resources after completion of the steps. |
| `RequiredPermissions` | list<string> | no | length 0..50 | An array of required permissions to run the steps. |

### RemediationOutcome

- Kind: structure
- The outcome from resolving the remediation target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolvedFindingsCount` | integer | yes |  | The number of associated exposure findings that are resolved by remediating the target. |
| `SeverityReductionFindingsCount` | integer | yes |  | The number of associated exposure findings whose severity is reduced by remediating the target. |
| `SeverityUnchangedCount` | integer | yes |  | The number of associated exposure findings whose severity is unchanged by remediating the target. |

### RemediationParameter

- Kind: structure
- A parameter used in running the guidance steps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `\S` | The name of the parameter. |
| `Type` | string | yes | pattern `\S` | The type of the parameter. |
| `Description` | string | yes | pattern `\S` | A description of the parameter. |
| `Required` | boolean | no |  | Specifies whether the parameter is required for running the guidance steps. |

### RemediationPriority

- Kind: enum

| Value | Description |
|---|---|
| `Critical` |  |
| `High` |  |
| `Medium` |  |
| `Low` |  |

### RemediationResource

- Kind: structure
- Provides comprehensive details about a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | pattern `\S` | The Amazon Web Services account that recorded the resource data in Security Hub. |
| `Region` | string | yes | pattern `\S` | The Amazon Web Services Region in which Security Hub recorded the resource data. |
| `ResourceOwnerAccountId` | string | no | pattern `\S` | The identifier of the cloud account that owns the resource. For Amazon Web Services resources, this is the Amazon Web Services account ID. For Azure resources, this is the Azure subscription ID. |
| `ResourceOwnerOrgId` | string | no | pattern `\S` | The identifier of the cloud organization that owns the resource. For Amazon Web Services resources, this is the Organizations ID. For Azure resources, this is the Azure tenant ID. |
| `Type` | string | yes | pattern `\S` | The type of the resource. |
| `Name` | string | no | pattern `\S` | The name of the resource. |
| `Id` | string | yes | pattern `\S` | The unique identifier for a resource. |
| `ResourceGuid` | string | no | pattern `\S` | The global identifier used to identify a resource. |
| `ResourceRegion` | string | yes | pattern `\S` | The native cloud region where the resource is located. For Amazon Web Services, this is an Amazon Web Services Region (for example, `us-east-1`). For Azure resources, this is the Azure region (for example, `westus2`). This field is always included. |
| `CloudProvider` | [CloudProviderName](shapes-5.md#cloudprovidername) | yes |  | The cloud provider where the resource exists.<br>- `AWS` specifies that the resource exists in Amazon Web Services.<br>- `Azure` specifies that the resource exists in Microsoft Azure. |

### RemediationStatus

- Kind: enum

| Value | Description |
|---|---|
| `New` |  |
| `Updated` |  |
| `Resolved` |  |

### RemediationStep

- Kind: structure
- A step in the remediation guidance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Phase` | string | yes | pattern `\S` | The phase of the remediation plan that this step belongs to (for example, `FIX`). |
| `Description` | string | yes | pattern `\S` | A description of what the step does. |
| `Service` | string | yes | pattern `\S` | Which service this step is performed in. |
| `Action` | string | yes | pattern `\S` | The action to be taken for this step. |
| `Logic` | string | no | pattern `\S` | The logic behind the existence of this step. |
| `Inverse` | string | no | pattern `\S` | The inverse of the step, to be used if the step needs to be rolled back. |
| `VerifyAfter` | string | no | pattern `\S` | The action to take after the step to verify its success. |

### RemediationStringField

- Kind: enum

| Value | Description |
|---|---|
| `Resource.Type` |  |
| `Priority` |  |
| `Status` |  |
| `Resource.Id` |  |
| `Resource.ResourceOwnerAccountId` |  |
| `Resource.CloudProvider` |  |

### RemediationStringFilter

- Kind: structure
- A string filter for filtering remediation targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [RemediationStringField](shapes-7.md#remediationstringfield) | yes |  | The name of the filter field. Valid values are `Resource.Type`, `Priority`, `Status`, `Resource.Id`, `Resource.ResourceOwnerAccountId`, and `Resource.CloudProvider`. |
| `Filter` | [RemediationStringFilterCondition](shapes-7.md#remediationstringfiltercondition) | yes |  | The string filter definition. |

### RemediationStringFilterCondition

- Kind: structure
- The condition to apply to the string filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | yes | pattern `\S` | The value the string filter is comparing against. |

### RemediationSummaryDetail

- Kind: structure
- A summary of the remediation target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | string | yes | pattern `\S` | A summarized action to take for the remediation target. |
| `Description` | string | no | pattern `\S` | A description of the remediation target. |
| `IsImmediate` | boolean | yes |  | Specifies whether the effect of this target is immediate. |
| `PostRemediationSteps` | list<string> | no | length 0..50 | An array of steps to be taken after remediation. |
| `KbArticles` | list<[KbArticle](shapes-6.md#kbarticle)> | no | length 0..10 | An array of `KbArticle` objects. |

### RemediationTrait

- Kind: structure
- The trait associated with the remediation target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | yes | pattern `\S` | The trait type. |
| `Title` | string | yes | pattern `\S` | The trait title. |

### RemediationV2Item

- Kind: structure
- A remediation target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetUid` | string | yes | pattern `\S` | The unique identifier (ID) of the remediation target. |
| `Outcome` | [RemediationOutcome](shapes-7.md#remediationoutcome) | yes |  | The outcome of the remediation target's resolution. |
| `Priority` | [RemediationPriority](shapes-7.md#remediationpriority) | yes |  | The remediation target's priority. Valid values are `Critical`, `High`, `Medium`, and `Low`. |
| `RemediationSummary` | [RemediationSummaryDetail](shapes-7.md#remediationsummarydetail) | yes |  | A summary of the remediation target. |
| `Resource` | [RemediationResource](shapes-7.md#remediationresource) | yes |  | The remediation target's associated resource. |
| `Status` | [RemediationStatus](shapes-7.md#remediationstatus) | yes |  | The current status of the remediation target.<br>- `New` specifies that the remediation target was newly identified.<br>- `Updated` specifies that the remediation target changed after it was identified.<br>- `Resolved` specifies that the remediation target is no longer present. |
| `Trait` | [RemediationTrait](shapes-7.md#remediationtrait) | yes |  | The trait associated with the remediation target. |
| `Guidance` | [RemediationGuidance](shapes-7.md#remediationguidance) | no |  | The remediation target's guidance. Returned only when `ShowGuidance` is `true` in the request. |
| `UpdatedAt` | timestamp | no |  | The remediation target's last updated timestamp.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### ResourceCategory

- Kind: enum

| Value | Description |
|---|---|
| `Compute` |  |
| `Database` |  |
| `Storage` |  |
| `Code` |  |
| `AI/ML` |  |
| `Identity` |  |
| `Network` |  |
| `Messaging` |  |
| `Other` |  |

### ResourceConflictException

- Kind: structure (error, client, HTTP 409)
- The resource specified in the request conflicts with an existing resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | pattern `\S` |  |
| `Code` | string | no | pattern `\S` |  |

### ResourceCriticality

- Kind: enum

| Value | Description |
|---|---|
| `Very High` |  |
| `High` |  |
| `Medium` |  |
| `Low` |  |
| `Unknown` |  |

### ResourceFindingsSummary

- Kind: structure
- A list of summaries for all finding types on a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingType` | string | yes | pattern `\S` | The category or classification of the security finding. |
| `ProductName` | string | yes | pattern `\S` | The name of the product associated with the security finding. |
| `TotalFindings` | integer | yes |  | The total count of security findings. |
| `Severities` | [ResourceSeverityBreakdown](shapes-7.md#resourceseveritybreakdown) | no |  | A breakdown of security findings by their severity levels. |

### ResourceGroupByField

- Kind: enum

| Value | Description |
|---|---|
| `AccountId` |  |
| `AccountName` |  |
| `Region` |  |
| `ResourceProvider` |  |
| `ResourceOwnerAccountId` |  |
| `ResourceOwnerOrgId` |  |
| `ResourceCloudPartition` |  |
| `ResourceRegion` |  |
| `ResourceCategory` |  |
| `ResourceType` |  |
| `ResourceName` |  |
| `FindingsSummary.FindingType` |  |
| `ResourceSubCategory` |  |
| `DiscoveryType` |  |
| `ResourceInfo.AIDetails.HostResourceType` |  |
| `ResourceInfo.AIDetails.CanonicalId` |  |
| `ResourceCriticality` |  |

### ResourceInUseException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because it conflicts with the resource's availability. For example, you tried to update a security control that's currently in the `UPDATING` state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | pattern `\S` |  |
| `Code` | string | no | pattern `\S` |  |

### ResourceInfo

- Kind: structure
- Additional details about a resource that are specific to its category. For AI/ML resources and their host resources, this structure contains `AIDetails`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AIDetails` | [AIDetails](shapes-1.md#aidetails) | no |  | Details that are specific to self-hosted AI resources and their host resources. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request was rejected because we can't find the specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | pattern `\S` |  |
| `Code` | string | no | pattern `\S` |  |

### ResourceOwner

- Kind: structure
- Information about the owner of a resource, including the account and organization that the resource belongs to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Account` | [ResourceOwnerAccount](shapes-7.md#resourceowneraccount) | no |  | Information about the account that owns the resource, for example, an Azure Subscription or Amazon Web Services Account. |
| `Org` | [ResourceOwnerOrg](shapes-7.md#resourceownerorg) | no |  | Information about the organization that owns the resource, for example, an Azure Tenant. |

### ResourceOwnerAccount

- Kind: structure
- Information about the account that owns a resource, for example, an Azure Subscription or Amazon Web Services Account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | pattern `\S` | The unique identifier of the account that owns the resource, for example, Azure Subscription Id or Amazon Web Services Account Id. |

### ResourceOwnerOrg

- Kind: structure
- Information about the organization that owns a resource, for example, an Azure Tenant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | pattern `\S` | The unique identifier of the organization that owns the resource, for example, Azure Tenant Id. |

### ResourceResult

- Kind: structure
- Provides comprehensive details about an Amazon Web Services resource and its associated security findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGuid` | string | no | pattern `\S` | The global identifier used to identify a resource. |
| `ResourceId` | string | yes | pattern `\S` | The unique identifier for a resource. |
| `AccountId` | string | yes | pattern `\S` | The Amazon Web Services account that recorded the resource data in Security Hub. |
| `AccountName` | string | no | pattern `\S` | The name of the Amazon Web Services account that's associated with the resource. |
| `Region` | string | yes | pattern `\S` | The Amazon Web Services Region that recorded the resource data in Security Hub. |
| `ResourceProvider` | string | no | pattern `\S` | The cloud provider where the resource exists. Valid values are `AWS` and `Azure`. This field is always included. |
| `ResourceOwnerAccountId` | string | no | pattern `\S` | The identifier of the cloud account that owns the resource. For Amazon Web Services resources, this is the Amazon Web Services account ID. For Azure resources, this is the Azure subscription ID. |
| `ResourceOwnerOrgId` | string | no | pattern `\S` | The identifier of the cloud organization that owns the resource. For Amazon Web Services resources, this is the Organizations ID. For Azure resources, this is the Azure tenant ID. |
| `ResourceCloudPartition` | string | no | pattern `\S` | The cloud partition where the resource exists. For Amazon Web Services, valid values include `aws`, `aws-cn`, and `aws-us-gov`. This field isn't returned for cloud providers that don't use partitions. |
| `ResourceRegion` | string | no | pattern `\S` | The native cloud region where the resource is located. For Amazon Web Services, this is an Amazon Web Services Region (for example, `us-east-1`). For Azure resources, this is the Azure region (for example, `westus2`). This field is always included. |
| `ResourceCategory` | [ResourceCategory](shapes-7.md#resourcecategory) | no |  | The grouping where the resource belongs. |
| `ResourceType` | string | yes | pattern `\S` | The type of resource. |
| `ResourceName` | string | no | pattern `\S` | The name of the resource. |
| `ResourceCreationTimeDt` | string | no | pattern `\S` | The time when the resource was created. |
| `ResourceDetailCaptureTimeDt` | string | yes | pattern `\S` | The timestamp when information about the resource was captured. |
| `FindingsSummary` | list<[ResourceFindingsSummary](shapes-7.md#resourcefindingssummary)> | no |  | An aggregated view of security findings associated with a resource. |
| `ResourceTags` | list<[ResourceTag](shapes-7.md#resourcetag)> | no |  | The key-value pairs associated with a resource. |
| `ResourceConfig` | document | yes |  | The configuration details of a resource. |
| `ResourceSubCategory` | [ResourceSubCategory](shapes-7.md#resourcesubcategory) | no |  | The AI/ML sub-grouping of the resource. Present only when `ResourceCategory` is `AI/ML`. |
| `DiscoveryType` | [DiscoveryType](shapes-5.md#discoverytype) | no |  | Specifies how the resource was discovered. If the value is `Managed`, the resource is natively provided by a cloud service provider. If the value is `SelfHosted`, the resource is hosted on customer-managed infrastructure, such as a compute instance or container image. |
| `ResourceInfo` | [ResourceInfo](shapes-7.md#resourceinfo) | no |  | Additional resource-type-specific details. For self-hosted AI resources and their host resources, contains an `AIDetails` structure. |
| `ResourceCriticality` | [ResourceCriticality](shapes-7.md#resourcecriticality) | no |  | The criticality assigned to a resource. |
| `CriticalitySources` | list<[CriticalitySource](shapes-5.md#criticalitysource)> | no | length 0..5 | The sources of criticalities determined from a resource. |

### ResourceScopes

- Kind: structure
- Defines the data boundary for a resources query. Scopes determine which organizational units or organizations to retrieve data from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsOrganizations` | list<[AwsOrganizationScope](shapes-4.md#awsorganizationscope)> | no |  | A list of Organizations scopes to include in the query results. Each entry in the list specifies an organization or organizational unit to include for the delegated administrator's account. If the list specifies multiple entries, the entries are combined using OR logic. |

### ResourceSeverityBreakdown

- Kind: structure
- A comprehensive distribution of security findings by severity level for Amazon Web Services resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Other` | integer | no |  | The number of findings not in any of the severity categories. |
| `Fatal` | integer | no |  | The number of findings with a severity level of fatal. |
| `Critical` | integer | no |  | The number of findings with a severity level of critical. |
| `High` | integer | no |  | The number of findings with a severity level of high. |
| `Medium` | integer | no |  | The number of findings with a severity level of medium. |
| `Low` | integer | no |  | The number of findings with a severity level of low. |
| `Informational` | integer | no |  | The number of findings that provide security-related information. |
| `Unknown` | integer | no |  | The number of findings with a severity level cannot be determined. |

### ResourceSubCategory

- Kind: enum

| Value | Description |
|---|---|
| `Model` |  |
| `ModelServing` |  |
| `Agent` |  |
| `AgentFramework` |  |
| `AgentToolsAndIdentity` |  |
| `SafetyAndGuardrail` |  |
| `KnowledgeAndData` |  |
| `OrchestrationAndPipeline` |  |
| `ExternalEndpoint` |  |
| `Development` |  |
| `Other` |  |

### ResourceTag

- Kind: structure
- Represents tag information associated with Amazon Web Services resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | pattern `\S` | The identifier or name of the tag. |
| `Value` | string | yes | pattern `\S` | The data associated with the tag key. |

### ResourcesCount

- Kind: structure
- Contains counts of resources for trend analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllResources` | long | yes | range 0.. | The total count of all resources for the given time interval. |

### ResourcesDateField

- Kind: enum

| Value | Description |
|---|---|
| `ResourceDetailCaptureTime` |  |
| `ResourceCreationTime` |  |

### ResourcesDateFilter

- Kind: structure
- Enables the filtering of Amazon Web Services resources based on date and timestamp attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [ResourcesDateField](shapes-7.md#resourcesdatefield) | no |  | The name of the field. |
| `Filter` | [DateFilter](shapes-5.md#datefilter) | no |  |  |

### ResourcesMapField

- Kind: enum

| Value | Description |
|---|---|
| `ResourceTags` |  |

### ResourcesMapFilter

- Kind: structure
- Enables filtering of Amazon Web Services resources based on key-value map attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [ResourcesMapField](shapes-7.md#resourcesmapfield) | no |  | The name of the field. |
| `Filter` | [MapFilter](shapes-6.md#mapfilter) | no |  |  |

### ResourcesNumberField

- Kind: enum

| Value | Description |
|---|---|
| `FindingsSummary.TotalFindings` |  |
| `FindingsSummary.Severities.Other` |  |
| `FindingsSummary.Severities.Fatal` |  |
| `FindingsSummary.Severities.Critical` |  |
| `FindingsSummary.Severities.High` |  |
| `FindingsSummary.Severities.Medium` |  |
| `FindingsSummary.Severities.Low` |  |
| `FindingsSummary.Severities.Informational` |  |
| `FindingsSummary.Severities.Unknown` |  |
| `ResourceInfo.AIDetails.SelfHostedAIModelResourceCount` |  |
| `ResourceInfo.AIDetails.SelfHostedAIAgentResourceCount` |  |
| `ResourceInfo.AIDetails.SelfHostedAIModelServingResourceCount` |  |
| `ResourceInfo.AIDetails.SelfHostedAIExternalEndpointResourceCount` |  |
| `ResourceInfo.AIDetails.SelfHostedAIDevelopmentResourceCount` |  |
| `ResourceInfo.AIDetails.SelfHostedAIAgentFrameworkResourceCount` |  |
| `ResourceInfo.AIDetails.SelfHostedAIAgentToolsAndIdentityResourceCount` |  |
| `ResourceInfo.AIDetails.SelfHostedTotalAIResourceCount` |  |

### ResourcesNumberFilter

- Kind: structure
- Enables filtering of Amazon Web Services resources based on numerical values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [ResourcesNumberField](shapes-7.md#resourcesnumberfield) | no |  | The name of the field. |
| `Filter` | [NumberFilter](shapes-6.md#numberfilter) | no |  |  |

### ResourcesStringField

- Kind: enum

| Value | Description |
|---|---|
| `ResourceGuid` |  |
| `ResourceId` |  |
| `AccountId` |  |
| `AccountName` |  |
| `Region` |  |
| `ResourceProvider` |  |
| `ResourceOwnerAccountId` |  |
| `ResourceOwnerOrgId` |  |
| `ResourceCloudPartition` |  |
| `ResourceRegion` |  |
| `ResourceCategory` |  |
| `ResourceType` |  |
| `ResourceName` |  |
| `FindingsSummary.FindingType` |  |
| `FindingsSummary.ProductName` |  |
| `ResourceSubCategory` |  |
| `DiscoveryType` |  |
| `ResourceInfo.AIDetails.HostResourceGuid` |  |
| `ResourceInfo.AIDetails.HostResourceType` |  |
| `ResourceInfo.AIDetails.CanonicalId` |  |
| `ResourceCriticality` |  |

### ResourcesTrendsMetricsResult

- Kind: structure
- Contains the resource trend metrics data for a specific time point in the requested time period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | yes |  | The timestamp for this data point in the resources trend metrics. |
| `TrendsValues` | [ResourcesTrendsValues](shapes-7.md#resourcestrendsvalues) | yes |  | The resource trend metric values associated with this timestamp, including resource counts. |

### ResourcesTrendsStringField

- Kind: enum

| Value | Description |
|---|---|
| `account_id` |  |
| `region` |  |
| `resource_type` |  |
| `resource_category` |  |
| `resource_cloud_provider` |  |
| `resource_region` |  |
| `resource_owner_id` |  |
| `resource_owner_organization_id` |  |

### ResourcesTrendsValues

- Kind: structure
- Contains the aggregated resource count values for a specific point in the resources trend timeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourcesCount` | [ResourcesCount](shapes-7.md#resourcescount) | yes |  | The resource count statistics for this data point in the trend timeline. |

### Result

- Kind: structure
- Details about the account that was not processed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no |  | An Amazon Web Services account ID of the account that was not processed. |
| `ProcessingResult` | string | no | pattern `\S` | The reason that the account was not processed. |

### RouteSetDetails

- Kind: structure
- Provides details about the routes in the route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CarrierGatewayId` | string | no | pattern `\S` | The ID of the carrier gateway. |
| `CoreNetworkArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the core network. |
| `DestinationCidrBlock` | string | no | pattern `\S` | The IPv4 CIDR block used for the destination match. |
| `DestinationIpv6CidrBlock` | string | no | pattern `\S` | The IPv6 CIDR block used for the destination match. |
| `DestinationPrefixListId` | string | no | pattern `\S` | The prefix of the destination Amazon Web Services service. |
| `EgressOnlyInternetGatewayId` | string | no | pattern `\S` | The ID of the egress-only internet gateway. |
| `GatewayId` | string | no | pattern `\S` | The ID of a gateway attached to your VPC. |
| `InstanceId` | string | no | pattern `\S` | The ID of a NAT instance in your VPC. |
| `InstanceOwnerId` | string | no | pattern `\S` | The ID of the Amazon Web Services account that owns the instance. |
| `LocalGatewayId` | string | no | pattern `\S` | The ID of the local gateway. |
| `NatGatewayId` | string | no | pattern `\S` | The ID of a NAT gateway. |
| `NetworkInterfaceId` | string | no | pattern `\S` | The ID of the network interface. |
| `Origin` | string | no | pattern `\S` | Describes how the route was created. |
| `State` | string | no | pattern `\S` | The state of the route. |
| `TransitGatewayId` | string | no | pattern `\S` | The ID of a transit gateway. |
| `VpcPeeringConnectionId` | string | no | pattern `\S` | The ID of a VPC peering connection. |

### RuleGroupSourceListDetails

- Kind: structure
- Stateful inspection criteria for a domain list rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeneratedRulesType` | string | no | pattern `\S` | Indicates whether to allow or deny access to the domains listed in `Targets`. |
| `TargetTypes` | list<string> | no |  | The protocols that you want to inspect. Specify `LS_SNI` for HTTPS. Specify `HTTP_HOST` for HTTP. You can specify either or both. |
| `Targets` | list<string> | no |  | The domains that you want to inspect for in your traffic flows. You can provide full domain names, or use the '.' prefix as a wildcard. For example, `.example.com` matches all domains that end with `example.com`. |

### RuleGroupSourceStatefulRulesDetails

- Kind: structure
- A Suricata rule specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | string | no | pattern `\S` | Defines what Network Firewall should do with the packets in a traffic flow when the flow matches the stateful rule criteria. |
| `Header` | [RuleGroupSourceStatefulRulesHeaderDetails](shapes-7.md#rulegroupsourcestatefulrulesheaderdetails) | no |  | The stateful inspection criteria for the rule. |
| `RuleOptions` | list<[RuleGroupSourceStatefulRulesOptionsDetails](shapes-7.md#rulegroupsourcestatefulrulesoptionsdetails)> | no |  | Additional options for the rule. |

### RuleGroupSourceStatefulRulesHeaderDetails

- Kind: structure
- The inspection criteria for a stateful rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Destination` | string | no | pattern `\S` | The destination IP address or address range to inspect for, in CIDR notation. To match with any address, specify `ANY`. |
| `DestinationPort` | string | no | pattern `\S` | The destination port to inspect for. You can specify an individual port, such as `1994`. You also can specify a port range, such as `1990:1994`. To match with any port, specify `ANY`. |
| `Direction` | string | no | pattern `\S` | The direction of traffic flow to inspect. If set to `ANY`, the inspection matches bidirectional traffic, both from the source to the destination and from the destination to the source. If set to `FORWARD`, the inspection only matches traffic going from the source to the destination. |
| `Protocol` | string | no | pattern `\S` | The protocol to inspect for. To inspector for all protocols, use `IP`. |
| `Source` | string | no | pattern `\S` | The source IP address or address range to inspect for, in CIDR notation. To match with any address, specify `ANY`. |
| `SourcePort` | string | no | pattern `\S` | The source port to inspect for. You can specify an individual port, such as `1994`. You also can specify a port range, such as `1990:1994`. To match with any port, specify `ANY`. |

### RuleGroupSourceStatefulRulesOptionsDetails

- Kind: structure
- A rule option for a stateful rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Keyword` | string | no | pattern `\S` | A keyword to look for. |
| `Settings` | list<string> | no |  | A list of settings. |

### RuleGroupSourceStatelessRuleDefinition

- Kind: structure
- The definition of the stateless rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Actions` | list<string> | no |  | The actions to take on a packet that matches one of the stateless rule definition's match attributes. You must specify a standard action (`aws:pass`, `aws:drop`, or `aws:forward_to_sfe`). You can then add custom actions. |
| `MatchAttributes` | [RuleGroupSourceStatelessRuleMatchAttributes](shapes-7.md#rulegroupsourcestatelessrulematchattributes) | no |  | The criteria for Network Firewall to use to inspect an individual packet in a stateless rule inspection. |

### RuleGroupSourceStatelessRuleMatchAttributes

- Kind: structure
- Criteria for the stateless rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationPorts` | list<[RuleGroupSourceStatelessRuleMatchAttributesDestinationPorts](shapes-7.md#rulegroupsourcestatelessrulematchattributesdestinationports)> | no |  | A list of port ranges to specify the destination ports to inspect for. |
| `Destinations` | list<[RuleGroupSourceStatelessRuleMatchAttributesDestinations](shapes-7.md#rulegroupsourcestatelessrulematchattributesdestinations)> | no |  | The destination IP addresses and address ranges to inspect for, in CIDR notation. |
| `Protocols` | list<integer> | no |  | The protocols to inspect for. |
| `SourcePorts` | list<[RuleGroupSourceStatelessRuleMatchAttributesSourcePorts](shapes-7.md#rulegroupsourcestatelessrulematchattributessourceports)> | no |  | A list of port ranges to specify the source ports to inspect for. |
| `Sources` | list<[RuleGroupSourceStatelessRuleMatchAttributesSources](shapes-7.md#rulegroupsourcestatelessrulematchattributessources)> | no |  | The source IP addresses and address ranges to inspect for, in CIDR notation. |
| `TcpFlags` | list<[RuleGroupSourceStatelessRuleMatchAttributesTcpFlags](shapes-7.md#rulegroupsourcestatelessrulematchattributestcpflags)> | no |  | The TCP flags and masks to inspect for. |

### RuleGroupSourceStatelessRuleMatchAttributesDestinationPorts

- Kind: structure
- A port range to specify the destination ports to inspect for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromPort` | integer | no |  | The starting port value for the port range. |
| `ToPort` | integer | no |  | The ending port value for the port range. |

### RuleGroupSourceStatelessRuleMatchAttributesDestinations

- Kind: structure
- A destination IP address or range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressDefinition` | string | no | pattern `\S` | An IP address or a block of IP addresses. |

### RuleGroupSourceStatelessRuleMatchAttributesSourcePorts

- Kind: structure
- A port range to specify the source ports to inspect for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromPort` | integer | no |  | The starting port value for the port range. |
| `ToPort` | integer | no |  | The ending port value for the port range. |

### RuleGroupSourceStatelessRuleMatchAttributesSources

- Kind: structure
- A source IP addresses and address range to inspect for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressDefinition` | string | no | pattern `\S` | An IP address or a block of IP addresses. |

### RuleGroupSourceStatelessRuleMatchAttributesTcpFlags

- Kind: structure
- A set of TCP flags and masks to inspect for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Flags` | list<string> | no |  | Defines the flags from the `Masks` setting that must be set in order for the packet to match. Flags that are listed must be set. Flags that are not listed must not be set. |
| `Masks` | list<string> | no |  | The set of flags to consider in the inspection. If not specified, then all flags are inspected. |

### RuleGroupSourceStatelessRulesDetails

- Kind: structure
- A stateless rule in the rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Priority` | integer | no |  | Indicates the order in which to run this rule relative to all of the rules in the stateless rule group. |
| `RuleDefinition` | [RuleGroupSourceStatelessRuleDefinition](shapes-7.md#rulegroupsourcestatelessruledefinition) | no |  | Provides the definition of the stateless rule. |

### RuleGroupVariables

- Kind: structure
- Additional settings to use in the specified rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpSets` | [RuleGroupVariablesIpSetsDetails](shapes-7.md#rulegroupvariablesipsetsdetails) | no |  | A list of IP addresses and address ranges, in CIDR notation. |
| `PortSets` | [RuleGroupVariablesPortSetsDetails](shapes-7.md#rulegroupvariablesportsetsdetails) | no |  | A list of port ranges. |

### RuleGroupVariablesIpSetsDetails

- Kind: structure
- A list of IP addresses and address ranges, in CIDR notation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Definition` | list<string> | no |  | The list of IP addresses and ranges. |

### RuleGroupVariablesPortSetsDetails

- Kind: structure
- A list of port ranges.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Definition` | list<string> | no |  | The list of port ranges. |

### RuleStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### RuleStatusV2

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### S3ExportDestination

- Kind: structure
- The Amazon S3 destination for an export, including the bucket, the Amazon Web Services KMS key used for encryption, and an optional object key prefix.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketArn` | string | yes | pattern `\S` | The Amazon Resource Name (ARN) of the Amazon S3 bucket that Security Hub writes the export to. You must own the bucket, and its bucket policy must grant the Security Hub service principal (`exportv2.securityhub.amazonaws.com`) permission to write objects. For the required bucket policy, see the Examples section of `StartExportJobV2`. |
| `KmsKeyArn` | string | yes | pattern `\S` | The ARN of the Amazon Web Services KMS key that Security Hub uses to encrypt the export objects with server-side encryption. The key policy must allow the Security Hub service principal (`exportv2.securityhub.amazonaws.com`) to use the key through Amazon S3. For the required key policy, see the Examples section of `StartExportJobV2`.<br>The key must meet all of the following requirements:<br>- It must be a symmetric key with a key usage of `ENCRYPT_DECRYPT`.<br>- It must be a single-Region key. Multi-Region keys, whose key IDs begin with `mrk-`, are rejected.<br>- You must specify the full key ARN. Key IDs and aliases are rejected.<br>- The key must be in the same Amazon Web Services account as the export job.<br>- The key must be in the same Amazon Web Services Region as the export job.<br>- The key must be in the `aws`, `aws-cn`, or `aws-us-gov` partition. |
| `ObjectPrefix` | string | no | length 0..512 | An optional key prefix that Security Hub prepends to the Amazon S3 object keys of the export output. Use a prefix to organize exports within the bucket. The value can be up to 512 characters. |

### ScopeType

- Kind: enum
- The type of scope for an Azure connector. Valid values are `TENANT` (monitor all subscriptions in the tenant) and `SUBSCRIPTION` (monitor specific subscriptions).

| Value | Description |
|---|---|
| `TENANT` |  |
| `SUBSCRIPTION` |  |

### SecurityControlCustomParameter

- Kind: structure
- A list of security controls and control parameter values that are included in a configuration policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityControlId` | string | no | pattern `\S` | The ID of the security control. |
| `Parameters` | map<string, [ParameterConfiguration](shapes-6.md#parameterconfiguration)> | no |  | An object that specifies parameter values for a control in a configuration policy. |

### SecurityControlParameter

- Kind: structure
- A parameter that a security control accepts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of a |
| `Value` | list<string> | no |  | The current value of a control parameter. |

### SecurityControlProperty

- Kind: enum

| Value | Description |
|---|---|
| `Parameters` |  |

### SecurityControlsConfiguration

- Kind: structure
- An object that defines which security controls are enabled in an Security Hub CSPM configuration policy. The enablement status of a control is aligned across all of the enabled standards in an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnabledSecurityControlIdentifiers` | list<string> | no |  | A list of security controls that are enabled in the configuration policy. Security Hub CSPM disables all other controls (including newly released controls) other than the listed controls. |
| `DisabledSecurityControlIdentifiers` | list<string> | no |  | A list of security controls that are disabled in the configuration policy. Security Hub CSPM enables all other controls (including newly released controls) other than the listed controls. |
| `SecurityControlCustomParameters` | list<[SecurityControlCustomParameter](shapes-7.md#securitycontrolcustomparameter)> | no |  | A list of security controls and control parameter values that are included in a configuration policy. |

### SecurityControlsProvider

- Kind: enum

| Value | Description |
|---|---|
| `AWS` |  |
| `Azure` |  |
| `GCP` |  |

### SecurityHubFeature

- Kind: enum

| Value | Description |
|---|---|
| `SecurityHub` |  |
| `SecurityHubV2` |  |

### SecurityHubPolicy

- Kind: structure
- An object that defines how Security Hub CSPM is configured. The configuration policy includes whether Security Hub CSPM is enabled or disabled, a list of enabled security standards, a list of enabled or disabled security controls, and a list of custom parameter values for specified controls. If you provide a list of security controls that are enabled in the configuration policy, Security Hub CSPM disables all other controls (including newly released controls). If you provide a list of security controls that are disabled in the configuration policy, Security Hub CSPM enables all other controls (including newly released controls).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceEnabled` | boolean | no |  | Indicates whether Security Hub CSPM is enabled in the policy. |
| `EnabledStandardIdentifiers` | list<string> | no |  | A list that defines which security standards are enabled in the configuration policy. |
| `SecurityControlsConfiguration` | [SecurityControlsConfiguration](shapes-7.md#securitycontrolsconfiguration) | no |  | An object that defines which security controls are enabled in the configuration policy. The enablement status of a control is aligned across all of the enabled standards in an account. |

### SensitiveDataDetections

- Kind: structure
- The list of detected instances of sensitive data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | long | no |  | The total number of occurrences of sensitive data that were detected. |
| `Type` | string | no | pattern `\S` | The type of sensitive data that was detected. For example, the type might indicate that the data is an email address. |
| `Occurrences` | [Occurrences](shapes-6.md#occurrences) | no |  | Details about the sensitive data that was detected. |

### SensitiveDataResult

- Kind: structure
- Contains a detected instance of sensitive data that are based on built-in identifiers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Category` | string | no | pattern `\S` | The category of sensitive data that was detected. For example, the category can indicate that the sensitive data involved credentials, financial information, or personal information. |
| `Detections` | list<[SensitiveDataDetections](shapes-7.md#sensitivedatadetections)> | no |  | The list of detected instances of sensitive data. |
| `TotalCount` | long | no |  | The total number of occurrences of sensitive data. |

### ServiceNowDetail

- Kind: structure
- Information about a ServiceNow ITSM integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceName` | string | no | pattern `\S` | The instanceName of ServiceNow ITSM. |
| `SecretArn` | string | yes | pattern `\S` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that contains the ServiceNow credentials. |
| `AuthStatus` | [ConnectorAuthStatus](shapes-5.md#connectorauthstatus) | yes |  | The status of the authorization between ServiceNow and the service. |

### ServiceNowProviderConfiguration

- Kind: structure
- The initial configuration settings required to establish an integration between Security Hub and ServiceNow ITSM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceName` | string | yes | pattern `\S` | The instance name of ServiceNow ITSM. |
| `SecretArn` | string | yes | pattern `\S` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that contains the ServiceNow credentials. |

### ServiceNowUpdateConfiguration

- Kind: structure
- The parameters used to modify an existing ServiceNow integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that contains the ServiceNow credentials. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request was rejected because it would exceed the service quota limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | pattern `\S` |  |
| `Code` | string | no | pattern `\S` |  |

### Severity

- Kind: structure
- The severity of the finding.<br>The finding provider can provide the initial severity. The finding provider can only update the severity if it hasn't been updated using `BatchUpdateFindings`.<br>The finding must have either `Label` or `Normalized` populated. If only one of these attributes is populated, then Security Hub CSPM automatically populates the other one. If neither attribute is populated, then the finding is invalid. `Label` is the preferred attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Product` | double | no |  | Deprecated. This attribute isn't included in findings. Instead of providing `Product`, provide `Original`.<br>The native severity as defined by the Amazon Web Services service or integrated partner product that generated the finding. |
| `Label` | [SeverityLabel](shapes-7.md#severitylabel) | no |  | The severity value of the finding. The allowed values are the following.<br>- `INFORMATIONAL` - No issue was found.<br>- `LOW` - The issue does not require action on its own.<br>- `MEDIUM` - The issue must be addressed but not urgently.<br>- `HIGH` - The issue must be addressed as a priority.<br>- `CRITICAL` - The issue must be remediated immediately to avoid it escalating.<br>If you provide `Normalized` and don't provide `Label`, then `Label` is set automatically as follows.<br>- 0 - `INFORMATIONAL`<br>- 1–39 - `LOW`<br>- 40–69 - `MEDIUM`<br>- 70–89 - `HIGH`<br>- 90–100 - `CRITICAL` |
| `Normalized` | integer | no |  | Deprecated. The normalized severity of a finding. Instead of providing `Normalized`, provide `Label`.<br>The value of `Normalized` can be an integer between `0` and `100`.<br>If you provide `Label` and don't provide `Normalized`, then `Normalized` is set automatically as follows.<br>- `INFORMATIONAL` - 0<br>- `LOW` - 1<br>- `MEDIUM` - 40<br>- `HIGH` - 70<br>- `CRITICAL` - 90 |
| `Original` | string | no | pattern `\S` | The native severity from the finding product that generated the finding.<br>Length Constraints: Minimum length of 1. Maximum length of 64. |

### SeverityLabel

- Kind: enum

| Value | Description |
|---|---|
| `INFORMATIONAL` |  |
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |
| `CRITICAL` |  |

### SeverityRating

- Kind: enum

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |
| `CRITICAL` |  |

### SeverityTrendsCount

- Kind: structure
- Contains counts of findings grouped by severity level for trend analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Unknown` | long | yes | range 0.. | The count of findings with Unknown severity level at this point in the trend timeline. |
| `Informational` | long | yes | range 0.. | The count of findings with Informational severity level at this point in the trend timeline. |
| `Low` | long | yes | range 0.. | The count of findings with Low severity level at this point in the trend timeline. |
| `Medium` | long | yes | range 0.. | The count of findings with Medium severity level at this point in the trend timeline. |
| `High` | long | yes | range 0.. | The count of findings with High severity level at this point in the trend timeline. |
| `Critical` | long | yes | range 0.. | The count of findings with Critical severity level at this point in the trend timeline. |
| `Fatal` | long | yes | range 0.. | The count of findings with Fatal severity level at this point in the trend timeline. |
| `Other` | long | yes | range 0.. | The count of findings with severity levels not fitting into the standard categories at this point in the trend timeline. |

### SeverityUpdate

- Kind: structure
- Updates to the severity information for a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Normalized` | integer | no | range 0..100 | The normalized severity for the finding. This attribute is to be deprecated in favor of `Label`.<br>If you provide `Normalized` and don't provide `Label`, `Label` is set automatically as follows.<br>- 0 - `INFORMATIONAL`<br>- 1–39 - `LOW`<br>- 40–69 - `MEDIUM`<br>- 70–89 - `HIGH`<br>- 90–100 - `CRITICAL` |
| `Product` | double | no |  | The native severity as defined by the Amazon Web Services service or integrated partner product that generated the finding. |
| `Label` | [SeverityLabel](shapes-7.md#severitylabel) | no |  | The severity value of the finding. The allowed values are the following.<br>- `INFORMATIONAL` - No issue was found.<br>- `LOW` - The issue does not require action on its own.<br>- `MEDIUM` - The issue must be addressed but not urgently.<br>- `HIGH` - The issue must be addressed as a priority.<br>- `CRITICAL` - The issue must be remediated immediately to avoid it escalating. |

### Signal

- Kind: structure
- Contains information about the signals involved in an Amazon GuardDuty Extended Threat Detection attack sequence. An attack sequence is a type of threat detected by GuardDuty. GuardDuty generates an attack sequence finding when multiple events, or signals, align to a potentially suspicious activity. When GuardDuty and Security Hub CSPM are integrated, GuardDuty sends attack sequence findings to Security Hub CSPM.<br>A signal can be an API activity or a finding that GuardDuty uses to detect an attack sequence finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | The type of the signal used to identify an attack sequence.<br>Signals can be GuardDuty findings or activities observed in data sources that GuardDuty monitors. For more information, see [GuardDuty foundational data sources](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_data-sources.html) in the Amazon GuardDuty User Guide.<br>A signal type can be one of the following values. Here are the related descriptions:<br>- `FINDING` - Individually generated GuardDuty finding.<br>- `CLOUD_TRAIL` - Activity observed from CloudTrail logs<br>- `S3_DATA_EVENTS` - Activity observed from CloudTrail data events for Amazon Simple Storage Service (S3). Activities associated with this type will show up only when you have enabled GuardDuty S3 Protection feature in your account. For more information about S3 Protection and the steps to enable it, see [S3 Protection](https://docs.aws.amazon.com/guardduty/latest/ug/s3-protection.html) in the Amazon GuardDuty User Guide. |
| `Id` | string | no | pattern `\S` | The identifier of the signal. |
| `Title` | string | no | pattern `\S` | The description of the GuardDuty finding. |
| `ProductArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the product that generated the signal. |
| `ResourceIds` | list<string> | no |  | The ARN or ID of the Amazon Web Services resource associated with the signal. |
| `SignalIndicators` | list<[Indicator](shapes-6.md#indicator)> | no | length 0..100 | Contains information about the indicators associated with the signals in this attack sequence finding. The values for `SignalIndicators` are a subset of the values for [SequenceIndicators](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_Sequence.html), but the values for these fields don't always match 1:1. |
| `Name` | string | no | pattern `\S` | The name of the GuardDuty signal. For example, when signal type is `FINDING`, the signal name is the name of the finding. |
| `CreatedAt` | long | no |  | The timestamp when the first finding or activity related to this signal was observed. |
| `UpdatedAt` | long | no |  | The timestamp when this signal was last observed. |
| `FirstSeenAt` | long | no |  | The timestamp when the first finding or activity related to this signal was observed. |
| `LastSeenAt` | long | no |  | The timestamp when the last finding or activity related to this signal was observed. |
| `Severity` | double | no |  | The severity associated with the signal. For more information about severity, see [Severity levels for GuardDuty findings](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings-severity.html) in the Amazon GuardDuty User Guide. |
| `Count` | integer | no |  | The number of times this signal was observed. |
| `ActorIds` | list<string> | no |  | The IDs of the threat actors involved in the signal. |
| `EndpointIds` | list<string> | no |  | Information about the endpoint IDs associated with this signal. |

### SoftwareGroupByField

- Kind: enum
- The software or resource field to group statistics by.

| Value | Description |
|---|---|
| `AccountId` |  |
| `PackageName` |  |
| `PackageVersion` |  |
| `PackageType` |  |
| `Region` |  |
| `ResourceRegion` |  |
| `ResourceType` |  |
| `ResourceId` |  |
| `ResourceProvider` |  |
| `ResourceOwnerAccountId` |  |
| `ResourceOwnerOrgId` |  |
| `ResourceCloudPartition` |  |

### SoftwarePackage

- Kind: structure
- Information about a software package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the software package. |
| `Version` | string | no | pattern `\S` | The version of the software package. |
| `Epoch` | string | no | pattern `\S` | The epoch of the software package. |
| `Release` | string | no | pattern `\S` | The release of the software package. |
| `Architecture` | string | no | pattern `\S` | The architecture used for the software package. |
| `PackageManager` | string | no | pattern `\S` | The source of the package. |
| `FilePath` | string | no | pattern `\S` | The file system path to the package manager inventory file. |
| `FixedInVersion` | string | no | pattern `\S` | The version of the software package in which the vulnerability has been resolved. |
| `Remediation` | string | no | pattern `\S` | Describes the actions a customer can take to resolve the vulnerability in the software package. |
| `SourceLayerHash` | string | no | pattern `\S` | The source layer hash of the vulnerable package. |
| `SourceLayerArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the source layer. |

### SoftwareResourceResult

- Kind: structure
- Provides information about a resource that contains a software package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | pattern `\S` | The Amazon Web Services account that recorded the resource data in Security Hub. |
| `ResourceType` | string | yes | pattern `\S` | The type of resource, for example `AWS::EC2::Instance` or `AWS::Lambda::Function`. |
| `Region` | string | yes | pattern `\S` | The Amazon Web Services Region that recorded the resource data in Security Hub. |
| `ResourceId` | string | yes | pattern `\S` | The unique identifier for a resource. |
| `ResourceProvider` | string | no | pattern `\S` | The cloud provider where the resource exists. Valid values are `AWS` and `Azure`. |
| `ResourceOwnerOrgId` | string | no | pattern `\S` | The identifier of the cloud organization that owns the resource. For Amazon Web Services resources, this is the Organizations ID. For Azure resources, this is the Azure tenant ID. |
| `ResourceOwnerAccountId` | string | no | pattern `\S` | The identifier of the cloud account that owns the resource. For Amazon Web Services resources, this is the Amazon Web Services account ID. For Azure resources, this is the Azure subscription ID. |
| `ResourceCloudPartition` | string | no | pattern `\S` | The cloud partition where the resource exists. For Amazon Web Services, valid values include `aws`, `aws-cn`, and `aws-us-gov`. This field isn't returned for cloud providers that don't use partitions. |
| `ResourceRegion` | string | no | pattern `\S` | The native cloud region where the resource is located. For Amazon Web Services, this is an Amazon Web Services Region (for example, `us-east-1`). For Azure resources, this is the Azure region (for example, `westus2`). |

### SoftwareResult

- Kind: structure
- Provides information about a software package installed on one or more of your resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PackageName` | string | yes | pattern `\S` | The name of the software package. |
| `PackageVersion` | string | no | pattern `\S` | The version of the software package. |
| `PackageType` | string | yes | pattern `\S` | The type of the software package, for example `operating-system`, `application`, or `library`. |
| `ResourceCount` | integer | yes |  | The number of resources that contain this software package. To list these resources, call `GetSoftwareResourcesV2`. |

### SoftwareScopes

- Kind: structure
- Defines the data boundary for a software query. Scopes determine which organizational units or organizations to retrieve data from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsOrganizations` | list<[AwsOrganizationScope](shapes-4.md#awsorganizationscope)> | no |  | A list of Organizations scopes to include in the query results. Each entry in the list specifies an organization or organizational unit to include for the delegated administrator's account. If the list specifies multiple entries, the entries are combined using OR logic. |

### SoftwareStringField

- Kind: enum
- The software or resource field to filter on.

| Value | Description |
|---|---|
| `AccountId` |  |
| `PackageName` |  |
| `PackageVersion` |  |
| `PackageType` |  |
| `Region` |  |
| `ResourceRegion` |  |
| `ResourceType` |  |
| `ResourceId` |  |
| `ResourceProvider` |  |
| `ResourceOwnerAccountId` |  |
| `ResourceOwnerOrgId` |  |
| `ResourceCloudPartition` |  |

### SortCriterion

- Kind: structure
- A collection of finding attributes used to sort findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Field` | string | no | pattern `\S` | The finding attribute used to sort findings. |
| `SortOrder` | [SortOrder](shapes-7.md#sortorder) | no |  | The order used to sort findings. |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `asc` |  |
| `desc` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `Severity`: the model description of `Product` says "Deprecated. This attribute isn't included in findings. Instead of providing Product, provide Original."; the model description of `Normalized` says "Deprecated. The normalized severity of a finding. Instead of providing Normalized, provide Label.".
- Mentions deprecation: members of the data type `SeverityUpdate`: the model description of `Normalized` says "The normalized severity for the finding. This attribute is to be deprecated in favor of Label." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
