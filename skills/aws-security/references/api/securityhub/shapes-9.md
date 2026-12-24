---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json
---

# AWS SecurityHub data types (securityhub) (part 9/9)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `securityhub`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json#L53445-L53458 (shape `Workflow`, lines 53445-53458 of the model file, verbatim):

```json
    "com.amazonaws.securityhub#Workflow": {
      "type": "structure",
      "members": {
        "Status": {
          "target": "com.amazonaws.securityhub#WorkflowStatus",
          "traits": {
            "smithy.api#documentation": "<p>The status of the investigation into the finding. The workflow status is specific to an individual finding. It does not affect the generation of new findings. For example, setting the workflow status to <code>SUPPRESSED</code> or <code>RESOLVED</code> does not prevent a new finding for the same issue.</p>\n         <p>The allowed values are the following.</p>\n         <ul>\n            <li>\n               <p>\n                  <code>NEW</code> - The initial state of a finding, before it is reviewed.</p>\n               <p>Security Hub CSPM also resets the workflow status from <code>NOTIFIED</code> or\n                  <code>RESOLVED</code> to <code>NEW</code> in the following cases:</p>\n               <ul>\n                  <li>\n                     <p>\n                        <code>RecordState</code> changes from <code>ARCHIVED</code> to\n                        <code>ACTIVE</code>.</p>\n                  </li>\n                  <li>\n                     <p>\n                        <code>ComplianceStatus</code> changes from <code>PASSED</code> to either\n                        <code>WARNING</code>, <code>FAILED</code>, or\n                     <code>NOT_AVAILABLE</code>.</p>\n                  </li>\n               </ul>\n            </li>\n            <li>\n               <p>\n                  <code>NOTIFIED</code> - Indicates that you notified the resource owner about the\n               security issue. Used when the initial reviewer is not the resource owner, and needs\n               intervention from the resource owner.</p>\n            </li>\n            <li>\n               <p>\n                  <code>SUPPRESSED</code> - Indicates that you reviewed the finding and don't believe that any action is needed. The finding is no longer updated.</p>\n            </li>\n            <li>\n               <p>\n                  <code>RESOLVED</code> - The finding was reviewed and remediated and is now\n               considered resolved. </p>\n            </li>\n         </ul>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Provides details about the status of the investigation into a finding.</p>"
      }
    },
```

## Options / Props

### AutoDeploymentMode

- Kind: enum
- Specifies whether a provider deployment starts automatically. Valid values are as follows:<br>- `ENABLED` – Security Hub starts the deployment after the provider completes the provisioning.<br>- `DISABLED` – You start the deployment with `StartProviderDeployment`.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AutomationRulesAction

- Kind: structure
- One or more actions that Security Hub CSPM takes when a finding matches the defined criteria of a rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [AutomationRulesActionType](shapes-1.md#automationrulesactiontype) | no |  | Specifies the type of action that Security Hub CSPM takes when a finding matches the defined criteria of a rule. |
| `FindingFieldsUpdate` | [AutomationRulesFindingFieldsUpdate](shapes-9.md#automationrulesfindingfieldsupdate) | no |  | Specifies that the automation rule action is an update to a finding field. |

### AutomationRulesConfig

- Kind: structure
- Defines the configuration of an automation rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of a rule. |
| `RuleStatus` | [RuleStatus](shapes-7.md#rulestatus) | no |  | Whether the rule is active after it is created. If this parameter is equal to `ENABLED`, Security Hub CSPM starts applying the rule to findings and finding updates after the rule is created. |
| `RuleOrder` | integer | no | range 1..1000 | An integer ranging from 1 to 1000 that represents the order in which the rule action is applied to findings. Security Hub CSPM applies rules with lower values for this parameter first. |
| `RuleName` | string | no | pattern `\S` | The name of the rule. |
| `Description` | string | no | pattern `\S` | A description of the rule. |
| `IsTerminal` | boolean | no |  | Specifies whether a rule is the last to be applied with respect to a finding that matches the rule criteria. This is useful when a finding matches the criteria for multiple rules, and each rule has different actions. If a rule is terminal, Security Hub CSPM applies the rule action to a finding that matches the rule criteria and doesn't evaluate other rules for the finding. By default, a rule isn't terminal. |
| `Criteria` | [AutomationRulesFindingFilters](shapes-8.md#automationrulesfindingfilters) | no |  | A set of [Amazon Web Services Security Finding Format](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-findings-format.html) finding field attributes and corresponding expected values that Security Hub CSPM uses to filter findings. If a rule is enabled and a finding matches the conditions specified in this parameter, Security Hub CSPM applies the rule action to the finding. |
| `Actions` | list<[AutomationRulesAction](shapes-9.md#automationrulesaction)> | no | length 1..1 | One or more actions to update finding fields if a finding matches the defined criteria of the rule. |
| `CreatedAt` | timestamp | no |  | A timestamp that indicates when the rule was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `UpdatedAt` | timestamp | no |  | A timestamp that indicates when the rule was most recently updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `CreatedBy` | string | no | pattern `\S` | The principal that created a rule. |

### AutomationRulesFindingFieldsUpdate

- Kind: structure
- Identifies the finding fields that the automation rule action updates when a finding matches the defined criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Note` | [NoteUpdate](shapes-6.md#noteupdate) | no |  |  |
| `Severity` | [SeverityUpdate](shapes-7.md#severityupdate) | no |  |  |
| `VerificationState` | [VerificationState](shapes-8.md#verificationstate) | no |  | The rule action updates the `VerificationState` field of a finding. |
| `Confidence` | integer | no | range 0..100 | The rule action updates the `Confidence` field of a finding. |
| `Criticality` | integer | no | range 0..100 | The rule action updates the `Criticality` field of a finding. |
| `Types` | list<string> | no |  | The rule action updates the `Types` field of a finding. |
| `UserDefinedFields` | map<string, string> | no |  | The rule action updates the `UserDefinedFields` field of a finding. |
| `Workflow` | [WorkflowUpdate](shapes-9.md#workflowupdate) | no |  |  |
| `RelatedFindings` | list<[RelatedFinding](shapes-6.md#relatedfinding)> | no |  | The rule action updates the `RelatedFindings` field of a finding. |

### AwsSecurityFinding

- Kind: structure
- Provides a consistent format for Security Hub CSPM findings. `AwsSecurityFinding` format allows you to share findings between Amazon Web Services security services and third-party solutions.<br>Note:<br>A finding is a potential security issue generated either by Amazon Web Services services or by the integrated third-party solutions and standards checks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaVersion` | string | yes | pattern `\S` | The schema version that a finding is formatted for. The value is `2018-10-08`. |
| `Id` | string | yes | pattern `\S` | The security findings provider-specific identifier for a finding.<br>Length Constraints: Minimum length of 1. Maximum length of 512. |
| `ProductArn` | string | yes | pattern `\S` | The ARN generated by Security Hub CSPM that uniquely identifies a product that generates findings. This can be the ARN for a third-party product that is integrated with Security Hub CSPM, or the ARN for a custom integration.<br>Length Constraints: Minimum length of 12. Maximum length of 2048. |
| `ProductName` | string | no | pattern `\S` | The name of the product that generated the finding.<br>Security Hub CSPM populates this attribute automatically for each finding. You cannot update this attribute with `BatchImportFindings` or `BatchUpdateFindings`. The exception to this is a custom integration.<br>When you use the Security Hub CSPM console or API to filter findings by product name, you use this attribute.<br>Length Constraints: Minimum length of 1. Maximum length of 128. |
| `CompanyName` | string | no | pattern `\S` | The name of the company for the product that generated the finding.<br>Security Hub CSPM populates this attribute automatically for each finding. You cannot update this attribute with `BatchImportFindings` or `BatchUpdateFindings`. The exception to this is a custom integration.<br>When you use the Security Hub CSPM console or API to filter findings by company name, you use this attribute.<br>Length Constraints: Minimum length of 1. Maximum length of 128. |
| `Region` | string | no | pattern `\S` | The Region from which the finding was generated.<br>Security Hub CSPM populates this attribute automatically for each finding. You cannot update it using `BatchImportFindings` or `BatchUpdateFindings`.<br>Length Constraints: Minimum length of 1. Maximum length of 16. |
| `GeneratorId` | string | yes | pattern `\S` | The identifier for the solution-specific component (a discrete unit of logic) that generated a finding. In various security findings providers' solutions, this generator can be called a rule, a check, a detector, a plugin, or something else.<br>Length Constraints: Minimum length of 1. Maximum length of 512. |
| `AwsAccountId` | string | yes | pattern `\S` | The Amazon Web Services account ID that a finding is generated in.<br>Length Constraints: 12. |
| `Types` | list<string> | no |  | One or more finding types in the format of `namespace/category/classifier` that classify a finding.<br>Valid namespace values are: Software and Configuration Checks \| TTPs \| Effects \| Unusual Behaviors \| Sensitive Data Identifications<br>Array Members: Maximum number of 50 items. |
| `FirstObservedAt` | string | no | pattern `\S` | Indicates when the security findings provider first observed the potential security issue that a finding captured.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `LastObservedAt` | string | no | pattern `\S` | Indicates when the security findings provider most recently observed a change in the resource that is involved in the finding.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `CreatedAt` | string | yes | pattern `\S` | Indicates when the security findings provider created the potential security issue that a finding captured.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `UpdatedAt` | string | yes | pattern `\S` | Indicates when the security findings provider last updated the finding record.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `Severity` | [Severity](shapes-7.md#severity) | no |  | A finding's severity. |
| `Confidence` | integer | no |  | A finding's confidence. Confidence is defined as the likelihood that a finding accurately identifies the behavior or issue that it was intended to identify.<br>Confidence is scored on a 0-100 basis using a ratio scale, where 0 means zero percent confidence and 100 means 100 percent confidence. |
| `Criticality` | integer | no |  | The level of importance assigned to the resources associated with the finding.<br>A score of 0 means that the underlying resources have no criticality, and a score of 100 is reserved for the most critical resources. |
| `Title` | string | yes | pattern `\S` | A finding's title. `Title` is a required property.<br>Length Constraints: Minimum length of 1. Maximum length of 256. |
| `Description` | string | yes | pattern `\S` | A finding's description. `Description` is a required property.<br>Length Constraints: Minimum length of 1. Maximum length of 1024. |
| `Remediation` | [Remediation](shapes-6.md#remediation) | no |  | A data type that describes the remediation options for a finding. |
| `SourceUrl` | string | no | pattern `\S` | A URL that links to a page about the current finding in the security findings provider's solution. |
| `ProductFields` | map<string, string> | no |  | A data type where security findings providers can include additional solution-specific details that aren't part of the defined `AwsSecurityFinding` format.<br>Can contain up to 50 key-value pairs. For each key-value pair, the key can contain up to 128 characters, and the value can contain up to 2048 characters. |
| `UserDefinedFields` | map<string, string> | no |  | A list of name/value string pairs associated with the finding. These are custom, user-defined fields added to a finding.<br>Can contain up to 50 key-value pairs. For each key-value pair, the key can contain up to 128 characters, and the value can contain up to 1024 characters. |
| `Malware` | list<[Malware](shapes-6.md#malware)> | no |  | A list of malware related to a finding.<br>Array Members: Maximum number of 5 items. |
| `Network` | [Network](shapes-6.md#network) | no |  | The details of network-related information about a finding. |
| `NetworkPath` | list<[NetworkPathComponent](shapes-6.md#networkpathcomponent)> | no |  | Provides information about a network path that is relevant to a finding. Each entry under `NetworkPath` represents a component of that path. |
| `Process` | [ProcessDetails](shapes-6.md#processdetails) | no |  | The details of process-related information about a finding. |
| `Threats` | list<[Threat](shapes-8.md#threat)> | no |  | Details about the threat detected in a security finding and the file paths that were affected by the threat.<br>Array Members: Minimum number of 1 item. Maximum number of 32 items. |
| `ThreatIntelIndicators` | list<[ThreatIntelIndicator](shapes-8.md#threatintelindicator)> | no |  | Threat intelligence details related to a finding.<br>Array Members: Minimum number of 1 item. Maximum number of 5 items. |
| `Resources` | list<[Resource](shapes-9.md#resource)> | yes |  | A set of resource data types that describe the resources that the finding refers to.<br>Array Members: Minimum number of 1 item. Maximum number of 32 items. |
| `Compliance` | [Compliance](shapes-8.md#compliance) | no |  | This data type is exclusive to findings that are generated as the result of a check run against a specific rule in a supported security standard, such as CIS Amazon Web Services Foundations. Contains security standard-related finding details. |
| `VerificationState` | [VerificationState](shapes-8.md#verificationstate) | no |  | Indicates the veracity of a finding. |
| `WorkflowState` | [WorkflowState](shapes-9.md#workflowstate) | no |  | The workflow state of a finding. |
| `Workflow` | [Workflow](shapes-9.md#workflow) | no |  | Provides information about the status of the investigation into a finding. |
| `RecordState` | [RecordState](shapes-6.md#recordstate) | no |  | The record state of a finding. |
| `RelatedFindings` | list<[RelatedFinding](shapes-6.md#relatedfinding)> | no |  | A list of related findings.<br>Array Members: Minimum number of 1 item. Maximum number of 10 items. |
| `Note` | [Note](shapes-6.md#note) | no |  | A user-defined note added to a finding. |
| `Vulnerabilities` | list<[Vulnerability](shapes-8.md#vulnerability)> | no |  | Provides a list of vulnerabilities associated with the findings. |
| `PatchSummary` | [PatchSummary](shapes-6.md#patchsummary) | no |  | Provides an overview of the patch compliance status for an instance against a selected compliance standard. |
| `Action` | [Action](shapes-6.md#action) | no |  | Provides details about an action that affects or that was taken on a resource. |
| `FindingProviderFields` | [FindingProviderFields](shapes-7.md#findingproviderfields) | no |  | In a `BatchImportFindings` request, finding providers use `FindingProviderFields` to provide and update their own values for confidence, criticality, related findings, severity, and types. |
| `Sample` | boolean | no |  | Indicates whether the finding is a sample finding. |
| `GeneratorDetails` | [GeneratorDetails](shapes-6.md#generatordetails) | no |  | Provides metadata for the Amazon CodeGuru detector associated with a finding. This field pertains to findings that relate to Lambda functions. Amazon Inspector identifies policy violations and vulnerabilities in Lambda function code based on internal detectors developed in collaboration with Amazon CodeGuru. Security Hub CSPM receives those findings. |
| `ProcessedAt` | string | no | pattern `\S` | A timestamp that indicates when Security Hub CSPM received a finding and begins to process it.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `AwsAccountName` | string | no | pattern `\S` | The name of the Amazon Web Services account from which a finding was generated.<br>Length Constraints: Minimum length of 1. Maximum length of 50. |
| `Detection` | [Detection](shapes-8.md#detection) | no |  | Provides details about an Amazon GuardDuty Extended Threat Detection attack sequence. GuardDuty generates an attack sequence finding when multiple events align to a potentially suspicious activity. To receive GuardDuty attack sequence findings in Security Hub CSPM, you must have GuardDuty enabled. For more information, see [GuardDuty Extended Threat Detection](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-extended-threat-detection.html) in the Amazon GuardDuty User Guide. |

### DeploymentParameter

- Kind: structure
- A key-value pair for a parameter of a capability template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The name of the parameter. The capability template declares the parameter names. For the parameters of each capability, see [Tenant data and deployment parameters](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-setup.html#securityhub-v2-extended-plan-deployment-prereqs-provider-keys) in the Security Hub User Guide. |
| `Value` | string | yes | length 1..256 | The value of the parameter. |

### DeploymentStatus

- Kind: enum
- The status of a provider deployment. Valid values are as follows:<br>- `CAPABILITY_PROVISIONING_IN_PROGRESS` – The provider is provisioning the capability.<br>- `CAPABILITY_PROVISIONING_COMPLETED` – The provider completed the provisioning of the capability. Security Hub waits until the tenant is ready and the provider sends the required provider parameters. You can't start the deployment in this status.<br>- `CAPABILITY_PROVISIONING_FAILED` – The provisioning of the capability failed. `DeploymentStatusReason` describes the cause.<br>- `PENDING_DEPLOYMENT` – The tenant is ready and the provider sent the required provider parameters. You can start the deployment. If `AutoDeploymentMode` is `ENABLED`, Security Hub starts it for you.<br>- `DEPLOYING` – CloudFormation creates or updates the stack and the stack set.<br>- `DEPLOYED` – CloudFormation completed the stack, and no stack instance failed or was cancelled in the stack operations of the latest deployment attempt. A stack instance that a later operation repaired doesn't count as failed.<br>- `DEPLOY_FAILED` – The stack operation failed, or at least one stack instance failed or was cancelled. `DeploymentStatusReason` describes the cause, for example, `UPDATE_STACK SUCCEEDED, but 2 FAILED of 10 stack instances in StackSet` followed by the stack set name.<br>- `DELETING` – CloudFormation deletes the stack and the stack set.<br>- `DELETE_FAILED` – The deletion failed. You can delete the deployment again.<br>- `DELETED` – Security Hub deleted the deployment.

| Value | Description |
|---|---|
| `CAPABILITY_PROVISIONING_IN_PROGRESS` |  |
| `CAPABILITY_PROVISIONING_COMPLETED` |  |
| `CAPABILITY_PROVISIONING_FAILED` |  |
| `PENDING_DEPLOYMENT` |  |
| `DEPLOYING` |  |
| `DEPLOY_FAILED` |  |
| `DEPLOYED` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |
| `DELETED` |  |

### DeploymentTargetType

- Kind: enum
- The type of target of a provider deployment. Valid values are as follows:<br>- `ALL_ACCOUNTS` – The deployment targets all accounts in the organization.<br>- `ORGANIZATIONAL_UNITS` – The deployment targets the accounts in the specified organizational units (OUs).

| Value | Description |
|---|---|
| `ALL_ACCOUNTS` |  |
| `ORGANIZATIONAL_UNITS` |  |

### DeploymentTargets

- Kind: structure
- The organizational units (OUs) or the organization root that a provider deployment targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetType` | [DeploymentTargetType](shapes-9.md#deploymenttargettype) | yes |  | The type of target. If the value is `ALL_ACCOUNTS`, the deployment targets all accounts in the organization. If the value is `ORGANIZATIONAL_UNITS`, the deployment targets the accounts in the OUs that you specify. |
| `OrganizationalUnitIds` | list<string> | yes | length 1..50 | The IDs of the target OUs, or the ID of the organization root. If `TargetType` is `ALL_ACCOUNTS`, specify only the ID of the organization root (`r-*`). If `TargetType` is `ORGANIZATIONAL_UNITS`, specify 1–50 OU IDs. |

### EncryptionKeyType

- Kind: enum
- The type of key that Security Hub uses to encrypt the tenant data. Valid values are as follows:<br>- `AWS_OWNED_KEY` – Security Hub uses an Amazon Web Services owned key. This is the default value.<br>- `CUSTOMER_MANAGED_KEY` – Security Hub uses the customer managed key in Key Management Service (KMS) that you specify in `KmsEncryptionKeyId`.

| Value | Description |
|---|---|
| `CUSTOMER_MANAGED_KEY` |  |
| `AWS_OWNED_KEY` |  |

### ProviderDeploymentSummary

- Kind: structure
- A summary of a provider deployment, as returned by `ListProviderDeployments`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeploymentId` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The unique identifier of the provider deployment. |
| `DeploymentArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the provider deployment. |
| `TenantId` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the provider tenant that the deployment is for. |
| `ProductId` | string | yes | length 1..255; pattern `^[\w\-]+$` | The identifier of the Extended plan product that the deployment is for. |
| `CapabilityId` | string | yes | length 1..64; pattern `^[A-Z][A-Z0-9_]*$` | The identifier of the capability that the deployment deploys. |
| `CapabilityVersion` | string | yes | length 1..64 | The version of the capability template that the deployment uses. |
| `DeploymentStatus` | [DeploymentStatus](shapes-9.md#deploymentstatus) | yes |  | The status of the deployment. For the meaning of each status, see [Deployment statuses](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-monitor.html#securityhub-v2-extended-plan-deployment-status) in the Security Hub User Guide. |
| `AutoDeploymentMode` | [AutoDeploymentMode](shapes-9.md#autodeploymentmode) | yes |  | Shows whether Security Hub starts the deployment automatically after the provider completes the provisioning. |
| `CreatedAt` | timestamp | yes |  | The date and time when the deployment was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `UpdatedAt` | timestamp | yes |  | The date and time when the deployment was last updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `StartedAt` | timestamp | no |  | The date and time when the most recent deployment started.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### ProviderParameter

- Kind: structure
- A key-value pair for a provider parameter that the provider sends with `PutProviderParameters`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The name of the provider parameter. The capability template declares the parameter names. |
| `Value` | string | yes | length 1..256; sensitive | The value of the provider parameter. |

### ProviderTenantSummary

- Kind: structure
- A summary of a provider tenant, as returned by `ListProviderTenants`. The summary doesn't include the tenant data or the encryption settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TenantId` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The unique identifier of the provider tenant. |
| `TenantArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the provider tenant. |
| `ProductId` | string | yes | length 1..255; pattern `^[\w\-]+$` | The identifier of the Extended plan product that the tenant is for. |
| `TenantStatus` | [TenantStatus](shapes-9.md#tenantstatus) | yes |  | The status of the tenant. For the meaning of each status, see [Tenant statuses](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-monitor.html#securityhub-v2-extended-plan-deployment-tenant-status) in the Security Hub User Guide. |
| `TenantStatusReason` | string | no | length 0..1024 | Describes why the tenant is in a failed status. This parameter is present when `TenantStatus` is `PROVIDER_PROVISIONING_FAILED`. |
| `CreatedAt` | timestamp | yes |  | The date and time when the tenant was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `UpdatedAt` | timestamp | yes |  | The date and time when the tenant was last updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### ProvisioningStatus

- Kind: enum
- The provisioning status that a provider sends. Valid values are as follows:<br>- `ACKNOWLEDGED` – The provider received the provisioning request.<br>- `IN_PROGRESS` – The provider provisions the tenant or the capability. The provider can send this status more than one time to update the provider parameters.<br>- `COMPLETED` – The provider completed the provisioning.<br>- `FAILED` – The provisioning failed. `FailedReason` describes the cause.

| Value | Description |
|---|---|
| `ACKNOWLEDGED` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### Resource

- Kind: structure
- A resource related to a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | yes | pattern `\S` | The type of the resource that details are provided for. If possible, set `Type` to one of the supported resource types. For example, if the resource is an EC2 instance, then set `Type` to `AwsEc2Instance`.<br>If the resource does not match any of the provided types, then set `Type` to `Other`.<br>Length Constraints: Minimum length of 1. Maximum length of 256. |
| `Id` | string | yes | pattern `\S` | The canonical identifier for the given resource type. |
| `Partition` | [Partition](shapes-6.md#partition) | no |  | The canonical Amazon Web Services partition name that the Region is assigned to. |
| `Region` | string | no | pattern `\S` | The canonical Amazon Web Services external Region name where this resource is located.<br>Length Constraints: Minimum length of 1. Maximum length of 16. |
| `Provider` | [CloudProviderName](shapes-5.md#cloudprovidername) | no |  | The cloud provider that the resource belongs to. Valid values are `AWS` and `Azure`. |
| `Owner` | [ResourceOwner](shapes-7.md#resourceowner) | no |  | Information about the account and organization that own the resource. |
| `ResourceRole` | string | no | pattern `\S` | Identifies the role of the resource in the finding. A resource is either the actor or target of the finding activity, |
| `Tags` | map<string, string> | no |  | A list of Amazon Web Services tags associated with a resource at the time the finding was processed. Tags must follow [Amazon Web Services tag naming limits and requirements](https://docs.aws.amazon.com/tag-editor/latest/userguide/tagging.html#tag-conventions). |
| `DataClassification` | [DataClassificationDetails](shapes-7.md#dataclassificationdetails) | no |  | Contains information about sensitive data that was detected on the resource. |
| `Details` | [ResourceDetails](shapes-9.md#resourcedetails) | no |  | Additional details about the resource related to a finding. |
| `ApplicationName` | string | no | pattern `\S` | The name of the application that is related to a finding. |
| `ApplicationArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the application that is related to a finding. |

### ResourceDetails

- Kind: structure
- Additional details about a resource related to a finding.<br>To provide the details, use the object that corresponds to the resource type. For example, if the resource type is `AwsEc2Instance`, then you use the `AwsEc2Instance` object to provide the details.<br>If the type-specific object does not contain all of the fields you want to populate, then you use the `Other` object to populate those additional fields.<br>You also use the `Other` object to populate the details when the selected type does not have a corresponding object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsAutoScalingAutoScalingGroup` | [AwsAutoScalingAutoScalingGroupDetails](shapes-1.md#awsautoscalingautoscalinggroupdetails) | no |  | Details for an autoscaling group. |
| `AwsCodeBuildProject` | [AwsCodeBuildProjectDetails](shapes-1.md#awscodebuildprojectdetails) | no |  | Details for an CodeBuild project. |
| `AwsCloudFrontDistribution` | [AwsCloudFrontDistributionDetails](shapes-1.md#awscloudfrontdistributiondetails) | no |  | Details about a CloudFront distribution. |
| `AwsEc2Instance` | [AwsEc2InstanceDetails](shapes-2.md#awsec2instancedetails) | no |  | Details about an EC2 instance related to a finding. |
| `AwsEc2NetworkInterface` | [AwsEc2NetworkInterfaceDetails](shapes-2.md#awsec2networkinterfacedetails) | no |  | Details for an EC2 network interface. |
| `AwsEc2SecurityGroup` | [AwsEc2SecurityGroupDetails](shapes-2.md#awsec2securitygroupdetails) | no |  | Details for an EC2 security group. |
| `AwsEc2Volume` | [AwsEc2VolumeDetails](shapes-2.md#awsec2volumedetails) | no |  | Details for an Amazon EC2 volume. |
| `AwsEc2Vpc` | [AwsEc2VpcDetails](shapes-6.md#awsec2vpcdetails) | no |  | Details for an Amazon EC2 VPC. |
| `AwsEc2Eip` | [AwsEc2EipDetails](shapes-2.md#awsec2eipdetails) | no |  | Details about an Elastic IP address. |
| `AwsEc2Subnet` | [AwsEc2SubnetDetails](shapes-6.md#awsec2subnetdetails) | no |  | Details about a subnet in Amazon EC2. |
| `AwsEc2NetworkAcl` | [AwsEc2NetworkAclDetails](shapes-6.md#awsec2networkacldetails) | no |  | Details about an EC2 network access control list (ACL). |
| `AwsElbv2LoadBalancer` | [AwsElbv2LoadBalancerDetails](shapes-6.md#awselbv2loadbalancerdetails) | no |  | Details about a load balancer. |
| `AwsElasticBeanstalkEnvironment` | [AwsElasticBeanstalkEnvironmentDetails](shapes-3.md#awselasticbeanstalkenvironmentdetails) | no |  | Details about an Elastic Beanstalk environment. |
| `AwsElasticsearchDomain` | [AwsElasticsearchDomainDetails](shapes-3.md#awselasticsearchdomaindetails) | no |  | Details for an Elasticsearch domain. |
| `AwsS3Bucket` | [AwsS3BucketDetails](shapes-4.md#awss3bucketdetails) | no |  | Details about an S3 bucket related to a finding. |
| `AwsS3AccountPublicAccessBlock` | [AwsS3AccountPublicAccessBlockDetails](shapes-4.md#awss3accountpublicaccessblockdetails) | no |  | Details about the Amazon S3 Public Access Block configuration for an account. |
| `AwsS3Object` | [AwsS3ObjectDetails](shapes-4.md#awss3objectdetails) | no |  | Details about an S3 object related to a finding. |
| `AwsSecretsManagerSecret` | [AwsSecretsManagerSecretDetails](shapes-5.md#awssecretsmanagersecretdetails) | no |  | Details about a Secrets Manager secret. |
| `AwsIamAccessKey` | [AwsIamAccessKeyDetails](shapes-3.md#awsiamaccesskeydetails) | no |  | Details about an IAM access key related to a finding. |
| `AwsIamUser` | [AwsIamUserDetails](shapes-3.md#awsiamuserdetails) | no |  | Details about an IAM user. |
| `AwsIamPolicy` | [AwsIamPolicyDetails](shapes-3.md#awsiampolicydetails) | no |  | Details about an IAM permissions policy. |
| `AwsApiGatewayV2Stage` | [AwsApiGatewayV2StageDetails](shapes-1.md#awsapigatewayv2stagedetails) | no |  | Provides information about a version 2 stage for Amazon API Gateway. |
| `AwsApiGatewayV2Api` | [AwsApiGatewayV2ApiDetails](shapes-2.md#awsapigatewayv2apidetails) | no |  | Provides information about a version 2 API in Amazon API Gateway. |
| `AwsDynamoDbTable` | [AwsDynamoDbTableDetails](shapes-2.md#awsdynamodbtabledetails) | no |  | Details about a DynamoDB table. |
| `AwsApiGatewayStage` | [AwsApiGatewayStageDetails](shapes-1.md#awsapigatewaystagedetails) | no |  | Provides information about a version 1 Amazon API Gateway stage. |
| `AwsApiGatewayRestApi` | [AwsApiGatewayRestApiDetails](shapes-1.md#awsapigatewayrestapidetails) | no |  | Provides information about a REST API in version 1 of Amazon API Gateway. |
| `AwsCloudTrailTrail` | [AwsCloudTrailTrailDetails](shapes-1.md#awscloudtrailtraildetails) | no |  | Provides details about a CloudTrail trail. |
| `AwsSsmPatchCompliance` | [AwsSsmPatchComplianceDetails](shapes-5.md#awsssmpatchcompliancedetails) | no |  | Provides information about the state of a patch on an instance based on the patch baseline that was used to patch the instance. |
| `AwsCertificateManagerCertificate` | [AwsCertificateManagerCertificateDetails](shapes-1.md#awscertificatemanagercertificatedetails) | no |  | Provides details about an Certificate Manager certificate. |
| `AwsRedshiftCluster` | [AwsRedshiftClusterDetails](shapes-4.md#awsredshiftclusterdetails) | no |  | Contains details about an Amazon Redshift cluster. |
| `AwsElbLoadBalancer` | [AwsElbLoadBalancerDetails](shapes-3.md#awselbloadbalancerdetails) | no |  | Contains details about a Classic Load Balancer. |
| `AwsIamGroup` | [AwsIamGroupDetails](shapes-3.md#awsiamgroupdetails) | no |  | Contains details about an IAM group. |
| `AwsIamRole` | [AwsIamRoleDetails](shapes-3.md#awsiamroledetails) | no |  | Details about an IAM role. |
| `AwsKmsKey` | [AwsKmsKeyDetails](shapes-3.md#awskmskeydetails) | no |  | Details about an KMS key. |
| `AwsLambdaFunction` | [AwsLambdaFunctionDetails](shapes-3.md#awslambdafunctiondetails) | no |  | Details about a Lambda function. |
| `AwsLambdaLayerVersion` | [AwsLambdaLayerVersionDetails](shapes-4.md#awslambdalayerversiondetails) | no |  | Details for a Lambda layer version. |
| `AwsRdsDbInstance` | [AwsRdsDbInstanceDetails](shapes-4.md#awsrdsdbinstancedetails) | no |  | Details about an Amazon RDS database instance. |
| `AwsSnsTopic` | [AwsSnsTopicDetails](shapes-5.md#awssnstopicdetails) | no |  | Details about an SNS topic. |
| `AwsSqsQueue` | [AwsSqsQueueDetails](shapes-5.md#awssqsqueuedetails) | no |  | Details about an SQS queue. |
| `AwsWafWebAcl` | [AwsWafWebAclDetails](shapes-8.md#awswafwebacldetails) | no |  | Details for an WAF web ACL. |
| `AwsRdsDbSnapshot` | [AwsRdsDbSnapshotDetails](shapes-4.md#awsrdsdbsnapshotdetails) | no |  | Details about an Amazon RDS database snapshot. |
| `AwsRdsDbClusterSnapshot` | [AwsRdsDbClusterSnapshotDetails](shapes-4.md#awsrdsdbclustersnapshotdetails) | no |  | Details about an Amazon RDS database cluster snapshot. |
| `AwsRdsDbCluster` | [AwsRdsDbClusterDetails](shapes-4.md#awsrdsdbclusterdetails) | no |  | Details about an Amazon RDS database cluster. |
| `AwsEcsCluster` | [AwsEcsClusterDetails](shapes-2.md#awsecsclusterdetails) | no |  | Details about an Amazon ECS cluster. |
| `AwsEcsContainer` | [AwsEcsContainerDetails](shapes-4.md#awsecscontainerdetails) | no |  | Provides information about a Docker container that's part of a task. |
| `AwsEcsTaskDefinition` | [AwsEcsTaskDefinitionDetails](shapes-3.md#awsecstaskdefinitiondetails) | no |  | Details about a task definition. A task definition describes the container and volume definitions of an Amazon Elastic Container Service task. |
| `Container` | [ContainerDetails](shapes-8.md#containerdetails) | no |  | Details about a container resource related to a finding. |
| `Other` | map<string, string> | no |  | Details about a resource that are not available in a type-specific details object. Use the `Other` object in the following cases.<br>- The type-specific object does not contain all of the fields that you want to populate. In this case, first use the type-specific object to populate those fields. Use the `Other` object to populate the fields that are missing from the type-specific object.<br>- The resource type does not have a corresponding object. This includes resources for which the type is `Other`. |
| `AwsRdsEventSubscription` | [AwsRdsEventSubscriptionDetails](shapes-4.md#awsrdseventsubscriptiondetails) | no |  | Details about an RDS event notification subscription. |
| `AwsEcsService` | [AwsEcsServiceDetails](shapes-2.md#awsecsservicedetails) | no |  | Details about a service within an ECS cluster. |
| `AwsAutoScalingLaunchConfiguration` | [AwsAutoScalingLaunchConfigurationDetails](shapes-1.md#awsautoscalinglaunchconfigurationdetails) | no |  | Provides details about a launch configuration. |
| `AwsEc2VpnConnection` | [AwsEc2VpnConnectionDetails](shapes-2.md#awsec2vpnconnectiondetails) | no |  | Details about an Amazon EC2 VPN connection. |
| `AwsEcrContainerImage` | [AwsEcrContainerImageDetails](shapes-2.md#awsecrcontainerimagedetails) | no |  | Information about an Amazon ECR image. |
| `AwsOpenSearchServiceDomain` | [AwsOpenSearchServiceDomainDetails](shapes-4.md#awsopensearchservicedomaindetails) | no |  | Details about an Amazon OpenSearch Service domain. |
| `AwsEc2VpcEndpointService` | [AwsEc2VpcEndpointServiceDetails](shapes-2.md#awsec2vpcendpointservicedetails) | no |  | Details about the service configuration for a VPC endpoint service. |
| `AwsXrayEncryptionConfig` | [AwsXrayEncryptionConfigDetails](shapes-5.md#awsxrayencryptionconfigdetails) | no |  | Information about the encryption configuration for X-Ray. |
| `AwsWafRateBasedRule` | [AwsWafRateBasedRuleDetails](shapes-5.md#awswafratebasedruledetails) | no |  | Details about a rate-based rule for global resources. |
| `AwsWafRegionalRateBasedRule` | [AwsWafRegionalRateBasedRuleDetails](shapes-5.md#awswafregionalratebasedruledetails) | no |  | Details about a rate-based rule for Regional resources. |
| `AwsEcrRepository` | [AwsEcrRepositoryDetails](shapes-2.md#awsecrrepositorydetails) | no |  | Information about an Amazon Elastic Container Registry repository. |
| `AwsEksCluster` | [AwsEksClusterDetails](shapes-3.md#awseksclusterdetails) | no |  | Details about an Amazon EKS cluster. |
| `AwsNetworkFirewallFirewallPolicy` | [AwsNetworkFirewallFirewallPolicyDetails](shapes-8.md#awsnetworkfirewallfirewallpolicydetails) | no |  | Details about an Network Firewall firewall policy. |
| `AwsNetworkFirewallFirewall` | [AwsNetworkFirewallFirewallDetails](shapes-4.md#awsnetworkfirewallfirewalldetails) | no |  | Details about an Network Firewall firewall. |
| `AwsNetworkFirewallRuleGroup` | [AwsNetworkFirewallRuleGroupDetails](shapes-8.md#awsnetworkfirewallrulegroupdetails) | no |  | Details about an Network Firewall rule group. |
| `AwsRdsDbSecurityGroup` | [AwsRdsDbSecurityGroupDetails](shapes-4.md#awsrdsdbsecuritygroupdetails) | no |  | Details about an Amazon RDS DB security group. |
| `AwsKinesisStream` | [AwsKinesisStreamDetails](shapes-3.md#awskinesisstreamdetails) | no |  | Details about an Amazon Kinesis data stream. |
| `AwsEc2TransitGateway` | [AwsEc2TransitGatewayDetails](shapes-2.md#awsec2transitgatewaydetails) | no |  | Details about an Amazon EC2 transit gateway that interconnects your virtual private clouds (VPC) and on-premises networks. |
| `AwsEfsAccessPoint` | [AwsEfsAccessPointDetails](shapes-3.md#awsefsaccesspointdetails) | no |  | Details about an Amazon EFS access point. An access point is an application-specific view into an EFS file system that applies an operating system user and group, and a file system path, to any file system request made through the access point. |
| `AwsCloudFormationStack` | [AwsCloudFormationStackDetails](shapes-1.md#awscloudformationstackdetails) | no |  | Details about an CloudFormation stack. A stack is a collection of Amazon Web Services resources that you can manage as a single unit. |
| `AwsCloudWatchAlarm` | [AwsCloudWatchAlarmDetails](shapes-1.md#awscloudwatchalarmdetails) | no |  | Details about an Amazon CloudWatch alarm. An alarm allows you to monitor and receive alerts about your Amazon Web Services resources and applications across multiple Regions. |
| `AwsEc2VpcPeeringConnection` | [AwsEc2VpcPeeringConnectionDetails](shapes-8.md#awsec2vpcpeeringconnectiondetails) | no |  | Details about an Amazon EC2 VPC peering connection. A VPC peering connection is a networking connection between two VPCs that enables you to route traffic between them privately. |
| `AwsWafRegionalRuleGroup` | [AwsWafRegionalRuleGroupDetails](shapes-5.md#awswafregionalrulegroupdetails) | no |  | Details about an WAF rule group for Regional resources. |
| `AwsWafRegionalRule` | [AwsWafRegionalRuleDetails](shapes-5.md#awswafregionalruledetails) | no |  | Details about an WAF rule for Regional resources. |
| `AwsWafRegionalWebAcl` | [AwsWafRegionalWebAclDetails](shapes-5.md#awswafregionalwebacldetails) | no |  | Details about an WAF web access control list (web ACL) for Regional resources. |
| `AwsWafRule` | [AwsWafRuleDetails](shapes-5.md#awswafruledetails) | no |  | Details about an WAF rule for global resources. |
| `AwsWafRuleGroup` | [AwsWafRuleGroupDetails](shapes-5.md#awswafrulegroupdetails) | no |  | Details about an WAF rule group for global resources. |
| `AwsEcsTask` | [AwsEcsTaskDetails](shapes-4.md#awsecstaskdetails) | no |  | Details about a task in a cluster. |
| `AwsBackupBackupVault` | [AwsBackupBackupVaultDetails](shapes-1.md#awsbackupbackupvaultdetails) | no |  | Provides details about an Backup backup vault. |
| `AwsBackupBackupPlan` | [AwsBackupBackupPlanDetails](shapes-1.md#awsbackupbackupplandetails) | no |  | Provides details about an Backup backup plan. |
| `AwsBackupRecoveryPoint` | [AwsBackupRecoveryPointDetails](shapes-1.md#awsbackuprecoverypointdetails) | no |  | Provides details about an Backup backup, or recovery point. |
| `AwsEc2LaunchTemplate` | [AwsEc2LaunchTemplateDetails](shapes-2.md#awsec2launchtemplatedetails) | no |  |  |
| `AwsSageMakerNotebookInstance` | [AwsSageMakerNotebookInstanceDetails](shapes-4.md#awssagemakernotebookinstancedetails) | no |  |  |
| `AwsWafv2WebAcl` | [AwsWafv2WebAclDetails](shapes-5.md#awswafv2webacldetails) | no |  |  |
| `AwsWafv2RuleGroup` | [AwsWafv2RuleGroupDetails](shapes-5.md#awswafv2rulegroupdetails) | no |  |  |
| `AwsEc2RouteTable` | [AwsEc2RouteTableDetails](shapes-7.md#awsec2routetabledetails) | no |  | Provides details about a route table. A route table contains a set of rules, called routes, that determine where to direct network traffic from your subnet or gateway. |
| `AwsAmazonMqBroker` | [AwsAmazonMqBrokerDetails](shapes-1.md#awsamazonmqbrokerdetails) | no |  | Provides details about AppSync message broker. A message broker allows software applications and components to communicate using various programming languages, operating systems, and formal messaging protocols. |
| `AwsAppSyncGraphQlApi` | [AwsAppSyncGraphQlApiDetails](shapes-1.md#awsappsyncgraphqlapidetails) | no |  | Provides details about an AppSync Graph QL API, which lets you query multiple databases, microservices, and APIs from a single GraphQL endpoint. |
| `AwsEventSchemasRegistry` | [AwsEventSchemasRegistryDetails](shapes-3.md#awseventschemasregistrydetails) | no |  | A schema defines the structure of events that are sent to Amazon EventBridge. Schema registries are containers for schemas. They collect and organize schemas so that your schemas are in logical groups. |
| `AwsGuardDutyDetector` | [AwsGuardDutyDetectorDetails](shapes-3.md#awsguarddutydetectordetails) | no |  | Provides details about an Amazon GuardDuty detector. A detector is an object that represents the GuardDuty service. A detector is required for GuardDuty to become operational. |
| `AwsStepFunctionStateMachine` | [AwsStepFunctionStateMachineDetails](shapes-5.md#awsstepfunctionstatemachinedetails) | no |  | Provides details about an Step Functions state machine, which is a workflow consisting of a series of event-driven steps. |
| `AwsAthenaWorkGroup` | [AwsAthenaWorkGroupDetails](shapes-1.md#awsathenaworkgroupdetails) | no |  | Provides information about an Amazon Athena workgroup. A workgroup helps you separate users, teams, applications, or workloads. It also helps you set limits on data processing and track costs. |
| `AwsEventsEventbus` | [AwsEventsEventbusDetails](shapes-3.md#awseventseventbusdetails) | no |  | Provides details about Amazon EventBridge event bus for an endpoint. An event bus is a router that receives events and delivers them to zero or more destinations, or targets. |
| `AwsDmsEndpoint` | [AwsDmsEndpointDetails](shapes-2.md#awsdmsendpointdetails) | no |  | Provides details about an Database Migration Service (DMS) endpoint. An endpoint provides connection, data store type, and location information about your data store. |
| `AwsEventsEndpoint` | [AwsEventsEndpointDetails](shapes-3.md#awseventsendpointdetails) | no |  | Provides details about an Amazon EventBridge global endpoint. The endpoint can improve your application’s availability by making it Regional-fault tolerant. |
| `AwsDmsReplicationTask` | [AwsDmsReplicationTaskDetails](shapes-2.md#awsdmsreplicationtaskdetails) | no |  | Provides details about an DMS replication task. A replication task moves a set of data from the source endpoint to the target endpoint. |
| `AwsDmsReplicationInstance` | [AwsDmsReplicationInstanceDetails](shapes-2.md#awsdmsreplicationinstancedetails) | no |  | Provides details about an DMS replication instance. DMS uses a replication instance to connect to your source data store, read the source data, and format the data for consumption by the target data store. |
| `AwsRoute53HostedZone` | [AwsRoute53HostedZoneDetails](shapes-5.md#awsroute53hostedzonedetails) | no |  | Provides details about an Amazon Route 53 hosted zone, including the four name servers assigned to the hosted zone. A hosted zone represents a collection of records that can be managed together, belonging to a single parent domain name. |
| `AwsMskCluster` | [AwsMskClusterDetails](shapes-4.md#awsmskclusterdetails) | no |  | Provides details about an Amazon Managed Streaming for Apache Kafka (Amazon MSK) cluster. |
| `AwsS3AccessPoint` | [AwsS3AccessPointDetails](shapes-4.md#awss3accesspointdetails) | no |  | Provides details about an Amazon Simple Storage Service (Amazon S3) access point. S3 access points are named network endpoints that are attached to S3 buckets that you can use to perform S3 object operations. |
| `AwsEc2ClientVpnEndpoint` | [AwsEc2ClientVpnEndpointDetails](shapes-2.md#awsec2clientvpnendpointdetails) | no |  | Provides details about an Client VPN endpoint. A Client VPN endpoint is the resource that you create and configure to enable and manage client VPN sessions. It's the termination point for all client VPN sessions. |
| `CodeRepository` | [CodeRepositoryDetails](shapes-5.md#coderepositorydetails) | no |  | Details about an external code repository with which you can connect your Amazon Web Services resources. The connection is established through Amazon Inspector. |
| `AzureResource` | document | no |  | Details about an Azure resource that is related to a finding. |
| `GcpResource` | document | no |  | Details about a GCP resource that is related to a finding. |

### SecurityHubPlan

- Kind: enum
- The Security Hub plan for an account in an Amazon Web Services Region. Valid values are the following:<br>- `SECURITYHUB` - The standard Security Hub plan.<br>- `SECURITYHUB_ESSENTIALS` - The Security Hub Essentials plan, which includes opt-in capabilities you can use, such as network scanning (`NETWORK_SCANNING`), that aren't available with the `SECURITYHUB` plan.

| Value | Description |
|---|---|
| `SECURITYHUB` |  |
| `SECURITYHUB_ESSENTIALS` |  |

### TenantDataItem

- Kind: structure
- A key-value pair of tenant data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key of the tenant data item. The product sets the keys that it requires. For the keys that each product requires, see [Tenant data and deployment parameters](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-setup.html#securityhub-v2-extended-plan-deployment-prereqs-provider-keys) in the Security Hub User Guide. |
| `Value` | string | yes | length 1..256; sensitive | The value of the tenant data item. The product can set a format for the value. |

### TenantStatus

- Kind: enum
- The status of a provider tenant. Valid values are as follows:<br>- `PROVIDER_PROVISIONING_IN_PROGRESS` – The provider is provisioning your tenant.<br>- `PROVIDER_PROVISIONING_COMPLETED` – The provider completed the provisioning of your tenant.<br>- `PROVIDER_PROVISIONING_FAILED` – The provisioning of your tenant failed. `TenantStatusReason` describes the cause.<br>- `DELETED` – You deleted the tenant.<br>For the meaning of each status, see [Tenant statuses](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-monitor.html#securityhub-v2-extended-plan-deployment-tenant-status) in the Security Hub User Guide.

| Value | Description |
|---|---|
| `PROVIDER_PROVISIONING_IN_PROGRESS` |  |
| `PROVIDER_PROVISIONING_COMPLETED` |  |
| `PROVIDER_PROVISIONING_FAILED` |  |
| `DELETED` |  |

### UpdateAutomationRulesRequestItem

- Kind: structure
- Specifies the parameters to update in an existing automation rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | yes | pattern `\S` | The Amazon Resource Name (ARN) for the rule. |
| `RuleStatus` | [RuleStatus](shapes-7.md#rulestatus) | no |  | Whether the rule is active after it is created. If this parameter is equal to `ENABLED`, Security Hub CSPM starts applying the rule to findings and finding updates after the rule is created. To change the value of this parameter after creating a rule, use [`BatchUpdateAutomationRules`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchUpdateAutomationRules.html). |
| `RuleOrder` | integer | no | range 1..1000 | An integer ranging from 1 to 1000 that represents the order in which the rule action is applied to findings. Security Hub CSPM applies rules with lower values for this parameter first. |
| `Description` | string | no | pattern `\S` | A description of the rule. |
| `RuleName` | string | no | pattern `\S` | The name of the rule. |
| `IsTerminal` | boolean | no |  | Specifies whether a rule is the last to be applied with respect to a finding that matches the rule criteria. This is useful when a finding matches the criteria for multiple rules, and each rule has different actions. If a rule is terminal, Security Hub CSPM applies the rule action to a finding that matches the rule criteria and doesn't evaluate other rules for the finding. By default, a rule isn't terminal. |
| `Criteria` | [AutomationRulesFindingFilters](shapes-8.md#automationrulesfindingfilters) | no |  | A set of ASFF finding field attributes and corresponding expected values that Security Hub CSPM uses to filter findings. If a rule is enabled and a finding matches the conditions specified in this parameter, Security Hub CSPM applies the rule action to the finding. |
| `Actions` | list<[AutomationRulesAction](shapes-9.md#automationrulesaction)> | no | length 1..1 | One or more actions to update finding fields if a finding matches the conditions specified in `Criteria`. |

### Workflow

- Kind: structure
- Provides details about the status of the investigation into a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [WorkflowStatus](shapes-9.md#workflowstatus) | no |  | The status of the investigation into the finding. The workflow status is specific to an individual finding. It does not affect the generation of new findings. For example, setting the workflow status to `SUPPRESSED` or `RESOLVED` does not prevent a new finding for the same issue.<br>The allowed values are the following.<br>- `NEW` - The initial state of a finding, before it is reviewed.<br>Security Hub CSPM also resets the workflow status from `NOTIFIED` or `RESOLVED` to `NEW` in the following cases:<br>- `RecordState` changes from `ARCHIVED` to `ACTIVE`.<br>- `ComplianceStatus` changes from `PASSED` to either `WARNING`, `FAILED`, or `NOT_AVAILABLE`.<br>- `NOTIFIED` - Indicates that you notified the resource owner about the security issue. Used when the initial reviewer is not the resource owner, and needs intervention from the resource owner.<br>- `SUPPRESSED` - Indicates that you reviewed the finding and don't believe that any action is needed. The finding is no longer updated.<br>- `RESOLVED` - The finding was reviewed and remediated and is now considered resolved. |

### WorkflowState

- Kind: enum
- Deprecated: This filter is deprecated. Instead, use SeverityLabel or FindingProviderFieldsSeverityLabel.

| Value | Description |
|---|---|
| `NEW` |  |
| `ASSIGNED` |  |
| `IN_PROGRESS` |  |
| `DEFERRED` |  |
| `RESOLVED` |  |

### WorkflowStatus

- Kind: enum

| Value | Description |
|---|---|
| `NEW` |  |
| `NOTIFIED` |  |
| `RESOLVED` |  |
| `SUPPRESSED` |  |

### WorkflowUpdate

- Kind: structure
- Used to update information about the investigation into the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [WorkflowStatus](shapes-9.md#workflowstatus) | no |  | The status of the investigation into the finding. The workflow status is specific to an individual finding. It does not affect the generation of new findings. For example, setting the workflow status to `SUPPRESSED` or `RESOLVED` does not prevent a new finding for the same issue.<br>The allowed values are the following.<br>- `NEW` - The initial state of a finding, before it is reviewed.<br>Security Hub CSPM also resets `WorkFlowStatus` from `NOTIFIED` or `RESOLVED` to `NEW` in the following cases:<br>- The record state changes from `ARCHIVED` to `ACTIVE`.<br>- The compliance status changes from `PASSED` to either `WARNING`, `FAILED`, or `NOT_AVAILABLE`.<br>- `NOTIFIED` - Indicates that you notified the resource owner about the security issue. Used when the initial reviewer is not the resource owner, and needs intervention from the resource owner.<br>- `RESOLVED` - The finding was reviewed and remediated and is now considered resolved.<br>- `SUPPRESSED` - Indicates that you reviewed the finding and don't believe that any action is needed. The finding is no longer updated. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: the data type `WorkflowState` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This filter is deprecated. Instead, use SeverityLabel or FindingProviderFieldsSeverityLabel.").

## Related

- [README](README.md)
