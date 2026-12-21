---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auditmanager/service/2017-07-25/auditmanager-2017-07-25.json
---

# AWS Audit Manager data types (auditmanager)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `auditmanager`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auditmanager/service/2017-07-25/auditmanager-2017-07-25.json#L997-L1007 (shape `AssessmentReportDestinationType`, lines 997-1007 of the model file, verbatim):

```json
    "com.amazonaws.auditmanager#AssessmentReportDestinationType": {
      "type": "enum",
      "members": {
        "S3": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "S3"
          }
        }
      }
    },
```

## Options / Props

### AWSAccount

- Kind: structure
- The wrapper of Amazon Web Services account details, such as account ID or email address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 12..12; pattern `^[0-9]{12}$` | The identifier for the Amazon Web Services account. |
| `emailAddress` | string | no | length 1..320; pattern `^.*@.*$`; sensitive | The email address that's associated with the Amazon Web Services account. |
| `name` | string | no | length 1..50; pattern `^[\u0020-\u007E]+$` | The name of the Amazon Web Services account. |

### AWSService

- Kind: structure
- An Amazon Web Services service such as Amazon S3 or CloudTrail.<br>For an example of how to find an Amazon Web Services service name and how to define it in your assessment scope, see the following:<br>- [Finding an Amazon Web Services service name to use in your assessment scope](https://docs.aws.amazon.com/audit-manager/latest/APIReference/API_GetServicesInScope.html#API_GetServicesInScope_Example_2)<br>- [Defining an Amazon Web Services service name in your assessment scope](https://docs.aws.amazon.com/audit-manager/latest/APIReference/API_GetServicesInScope.html#API_GetServicesInScope_Example_3)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | no | length 1..40; pattern `^[a-zA-Z0-9-\s().]+$` | The name of the Amazon Web Services service. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Your account isn't registered with Audit Manager. Check the delegated administrator setup on the Audit Manager settings page, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..2048; pattern `.*` |  |

### AccountStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |
| `PENDING_ACTIVATION` |  |

### ActionEnum

- Kind: enum

| Value | Description |
|---|---|
| `CREATE` |  |
| `UPDATE_METADATA` |  |
| `ACTIVE` |  |
| `INACTIVE` |  |
| `DELETE` |  |
| `UNDER_REVIEW` |  |
| `REVIEWED` |  |
| `IMPORT_EVIDENCE` |  |

### Assessment

- Kind: structure
- An entity that defines the scope of audit evidence collected by Audit Manager. An Audit Manager assessment is an implementation of an Audit Manager framework.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..2048; pattern `^arn:.*:auditmanager:` | The Amazon Resource Name (ARN) of the assessment. |
| `awsAccount` | [AWSAccount](shapes-1.md#awsaccount) | no |  | The Amazon Web Services account that's associated with the assessment. |
| `metadata` | [AssessmentMetadata](shapes-1.md#assessmentmetadata) | no |  | The metadata for the assessment. |
| `framework` | [AssessmentFramework](shapes-1.md#assessmentframework) | no | sensitive | The framework that the assessment was created from. |
| `tags` | map<string, string> | no | length 0..50 | The tags that are associated with the assessment. |

### AssessmentControl

- Kind: structure
- The control entity that represents a standard control or a custom control in an Audit Manager assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the control. |
| `name` | string | no | length 1..300; pattern `^[^\\]*$` | The name of the control. |
| `description` | string | no | length 0..1000; pattern `^[\w\W\s\S]*$`; deprecated: This data type will be deprecated on May 19, 2025. To view the assessment control description, use GetControl.; sensitive | The description of the control. |
| `status` | [ControlStatus](shapes-1.md#controlstatus) | no |  | The status of the control. |
| `response` | [ControlResponse](shapes-1.md#controlresponse) | no |  | The response of the control. |
| `comments` | list<[ControlComment](shapes-1.md#controlcomment)> | no |  | The list of comments that's attached to the control. |
| `evidenceSources` | list<string> | no |  | The list of data sources for the evidence. |
| `evidenceCount` | integer | no | model default `0` | The amount of evidence that's collected for the control. |
| `assessmentReportEvidenceCount` | integer | no | model default `0` | The amount of evidence in the assessment report. |

### AssessmentControlSet

- Kind: structure
- Represents a set of controls in an Audit Manager assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..300; pattern `^[\w\W\s\S]*$` | The identifier of the control set in the assessment. This is the control set name in a plain string format. |
| `description` | string | no | length 1..2048; pattern `\S` | The description for the control set. |
| `status` | [ControlSetStatus](shapes-1.md#controlsetstatus) | no |  | The current status of the control set. |
| `roles` | list<[Role](shapes-1.md#role)> | no | sensitive | The roles that are associated with the control set. |
| `controls` | list<[AssessmentControl](shapes-1.md#assessmentcontrol)> | no |  | The list of controls that's contained with the control set. |
| `delegations` | list<[Delegation](shapes-1.md#delegation)> | no |  | The delegations that are associated with the control set. |
| `systemEvidenceCount` | integer | no | model default `0` | The total number of evidence objects that are retrieved automatically for the control set. |
| `manualEvidenceCount` | integer | no | model default `0` | The total number of evidence objects that are uploaded manually to the control set. |

### AssessmentEvidenceFolder

- Kind: structure
- The folder where Audit Manager stores evidence for an assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..300; pattern `^[\w\W\s\S]*$` | The name of the evidence folder. |
| `date` | timestamp | no |  | The date when the first evidence was added to the evidence folder. |
| `assessmentId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the assessment. |
| `controlSetId` | string | no | length 1..300; pattern `^[\w\W\s\S]*$` | The identifier for the control set. |
| `controlId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the control. |
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the folder that the evidence is stored in. |
| `dataSource` | string | no | length 0..2048; pattern `.*` | The Amazon Web Services service that the evidence was collected from. |
| `author` | string | no | length 0..2048; pattern `.*` | The name of the user who created the evidence folder. |
| `totalEvidence` | integer | no | model default `0` | The total amount of evidence in the evidence folder. |
| `assessmentReportSelectionCount` | integer | no | model default `0` | The total count of evidence that's included in the assessment report. |
| `controlName` | string | no | length 1..300; pattern `^[^\\]*$` | The name of the control. |
| `evidenceResourcesIncludedCount` | integer | no | model default `0` | The amount of evidence that's included in the evidence folder. |
| `evidenceByTypeConfigurationDataCount` | integer | no | model default `0` | The number of evidence that falls under the configuration data category. This evidence is collected from configuration snapshots of other Amazon Web Services services such as Amazon EC2, Amazon S3, or IAM. |
| `evidenceByTypeManualCount` | integer | no | model default `0` | The number of evidence that falls under the manual category. This evidence is imported manually. |
| `evidenceByTypeComplianceCheckCount` | integer | no | model default `0` | The number of evidence that falls under the compliance check category. This evidence is collected from Config or Security Hub CSPM. |
| `evidenceByTypeComplianceCheckIssuesCount` | integer | no | model default `0` | The total number of issues that were reported directly from Security Hub CSPM, Config, or both. |
| `evidenceByTypeUserActivityCount` | integer | no | model default `0` | The number of evidence that falls under the user activity category. This evidence is collected from CloudTrail logs. |
| `evidenceAwsServiceSourceCount` | integer | no | model default `0` | The total number of Amazon Web Services resources that were assessed to generate the evidence. |

### AssessmentFramework

- Kind: structure
- The file used to structure and automate Audit Manager assessments for a given compliance standard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the framework. |
| `arn` | string | no | length 20..2048; pattern `^arn:.*:auditmanager:` | The Amazon Resource Name (ARN) of the framework. |
| `metadata` | [FrameworkMetadata](shapes-1.md#frameworkmetadata) | no |  |  |
| `controlSets` | list<[AssessmentControlSet](shapes-1.md#assessmentcontrolset)> | no |  | The control sets that are associated with the framework. |

### AssessmentFrameworkMetadata

- Kind: structure
- The metadata that's associated with a standard framework or a custom framework.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..2048; pattern `^arn:.*:auditmanager:` | The Amazon Resource Name (ARN) of the framework. |
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the framework. |
| `type` | [FrameworkType](shapes-1.md#frameworktype) | no |  | The framework type, such as a standard framework or a custom framework. |
| `name` | string | no | length 1..300; pattern `^[^\\]*$` | The name of the framework. |
| `description` | string | no | length 1..1000; pattern `^[\w\W\s\S]*$` | The description of the framework. |
| `logo` | string | no | length 1..255; pattern `^[\w,\s-]+\.[A-Za-z]+$` | The logo that's associated with the framework. |
| `complianceType` | string | no | length 0..100; pattern `^[\w\W\s\S]*$`; sensitive | The compliance type that the new custom framework supports, such as CIS or HIPAA. |
| `controlsCount` | integer | no | model default `0` | The number of controls that are associated with the framework. |
| `controlSetsCount` | integer | no | model default `0` | The number of control sets that are associated with the framework. |
| `createdAt` | timestamp | no |  | The time when the framework was created. |
| `lastUpdatedAt` | timestamp | no |  | The time when the framework was most recently updated. |

### AssessmentFrameworkShareRequest

- Kind: structure
- Represents a share request for a custom framework in Audit Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the share request. |
| `frameworkId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the shared custom framework. |
| `frameworkName` | string | no | length 1..300; pattern `^[^\\]*$` | The name of the custom framework that the share request is for. |
| `frameworkDescription` | string | no | length 1..1000; pattern `^[\w\W\s\S]*$` | The description of the shared custom framework. |
| `status` | [ShareRequestStatus](shapes-1.md#sharerequeststatus) | no |  | The status of the share request. |
| `sourceAccount` | string | no | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account of the sender. |
| `destinationAccount` | string | no | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account of the recipient. |
| `destinationRegion` | string | no | pattern `^[a-z]{2}-[a-z]+-[0-9]{1}$` | The Amazon Web Services Region of the recipient. |
| `expirationTime` | timestamp | no |  | The time when the share request expires. |
| `creationTime` | timestamp | no |  | The time when the share request was created. |
| `lastUpdated` | timestamp | no |  | Specifies when the share request was last updated. |
| `comment` | string | no | length 0..500; pattern `^[\w\W\s\S]*$` | An optional comment from the sender about the share request. |
| `standardControlsCount` | integer | no |  | The number of standard controls that are part of the shared custom framework. |
| `customControlsCount` | integer | no |  | The number of custom controls that are part of the shared custom framework. |
| `complianceType` | string | no | length 0..100; pattern `^[\w\W\s\S]*$`; sensitive | The compliance type that the shared custom framework supports, such as CIS or HIPAA. |

### AssessmentMetadata

- Kind: structure
- The metadata that's associated with the specified assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..300; pattern `^[^\\]*$`; sensitive | The name of the assessment. |
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |
| `description` | string | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The description of the assessment. |
| `complianceType` | string | no | length 0..100; pattern `^[\w\W\s\S]*$`; sensitive | The name of the compliance standard that's related to the assessment, such as PCI-DSS. |
| `status` | [AssessmentStatus](shapes-1.md#assessmentstatus) | no |  | The overall status of the assessment. |
| `assessmentReportsDestination` | [AssessmentReportsDestination](shapes-1.md#assessmentreportsdestination) | no | sensitive | The destination that evidence reports are stored in for the assessment. |
| `scope` | [Scope](shapes-1.md#scope) | no | sensitive | The wrapper of Amazon Web Services accounts and services that are in scope for the assessment. |
| `roles` | list<[Role](shapes-1.md#role)> | no | sensitive | The roles that are associated with the assessment. |
| `delegations` | list<[Delegation](shapes-1.md#delegation)> | no |  | The delegations that are associated with the assessment. |
| `creationTime` | timestamp | no |  | Specifies when the assessment was created. |
| `lastUpdated` | timestamp | no |  | The time of the most recent update. |

### AssessmentMetadataItem

- Kind: structure
- A metadata object that's associated with an assessment in Audit Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..300; pattern `^[^\\]*$`; sensitive | The name of the assessment. |
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |
| `complianceType` | string | no | length 0..100; pattern `^[\w\W\s\S]*$`; sensitive | The name of the compliance standard that's related to the assessment, such as PCI-DSS. |
| `status` | [AssessmentStatus](shapes-1.md#assessmentstatus) | no |  | The current status of the assessment. |
| `roles` | list<[Role](shapes-1.md#role)> | no | sensitive | The roles that are associated with the assessment. |
| `delegations` | list<[Delegation](shapes-1.md#delegation)> | no |  | The delegations that are associated with the assessment. |
| `creationTime` | timestamp | no |  | Specifies when the assessment was created. |
| `lastUpdated` | timestamp | no |  | The time of the most recent update. |

### AssessmentReport

- Kind: structure
- A finalized document that's generated from an Audit Manager assessment. These reports summarize the relevant evidence that was collected for your audit, and link to the relevant evidence folders. These evidence folders are named and organized according to the controls that are specified in your assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment report. |
| `name` | string | no | length 1..300; pattern `^[a-zA-Z0-9-_\.]+$` | The name that's given to the assessment report. |
| `description` | string | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The description of the specified assessment report. |
| `awsAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The identifier for the specified Amazon Web Services account. |
| `assessmentId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the specified assessment. |
| `assessmentName` | string | no | length 1..300; pattern `^[^\\]*$`; sensitive | The name of the associated assessment. |
| `author` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_()\s\+=,.@]+$`; sensitive | The name of the user who created the assessment report. |
| `status` | [AssessmentReportStatus](shapes-1.md#assessmentreportstatus) | no |  | The current status of the specified assessment report. |
| `creationTime` | timestamp | no |  | Specifies when the assessment report was created. |

### AssessmentReportDestinationType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |

### AssessmentReportEvidenceError

- Kind: structure
- An error entity for assessment report evidence errors. This is used to provide more meaningful errors than a simple string message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evidenceId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the evidence. |
| `errorCode` | string | no | length 3..3; pattern `^[0-9]{3}$` | The error code that was returned. |
| `errorMessage` | string | no | length 0..300; pattern `^[\w\W\s\S]*$` | The error message that was returned. |

### AssessmentReportMetadata

- Kind: structure
- The metadata objects that are associated with the specified assessment report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment report. |
| `name` | string | no | length 1..300; pattern `^[a-zA-Z0-9-_\.]+$` | The name of the assessment report. |
| `description` | string | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The description of the assessment report. |
| `assessmentId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the associated assessment. |
| `assessmentName` | string | no | length 1..300; pattern `^[^\\]*$`; sensitive | The name of the associated assessment. |
| `author` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_()\s\+=,.@]+$`; sensitive | The name of the user who created the assessment report. |
| `status` | [AssessmentReportStatus](shapes-1.md#assessmentreportstatus) | no |  | The current status of the assessment report. |
| `creationTime` | timestamp | no |  | Specifies when the assessment report was created. |

### AssessmentReportStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |

### AssessmentReportsDestination

- Kind: structure
- The location where Audit Manager saves assessment reports for the given assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `destinationType` | [AssessmentReportDestinationType](shapes-1.md#assessmentreportdestinationtype) | no |  | The destination type, such as Amazon S3. |
| `destination` | string | no | length 1..1024; pattern `^(S\|s)3:\/\/[a-zA-Z0-9\-\.\(\)\'\*\_\!\=\+\@\:\s\,\?\/]+$` | The destination bucket where Audit Manager stores assessment reports. |

### AssessmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### BatchCreateDelegationByAssessmentError

- Kind: structure
- An error entity for the `BatchCreateDelegationByAssessment` API. This is used to provide more meaningful errors than a simple string message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createDelegationRequest` | [CreateDelegationRequest](shapes-1.md#createdelegationrequest) | no |  | The API request to batch create delegations in Audit Manager. |
| `errorCode` | string | no | length 3..3; pattern `^[0-9]{3}$` | The error code that the `BatchCreateDelegationByAssessment` API returned. |
| `errorMessage` | string | no | length 0..300; pattern `^[\w\W\s\S]*$` | The error message that the `BatchCreateDelegationByAssessment` API returned. |

### BatchDeleteDelegationByAssessmentError

- Kind: structure
- An error entity for the `BatchDeleteDelegationByAssessment` API. This is used to provide more meaningful errors than a simple string message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `delegationId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the delegation. |
| `errorCode` | string | no | length 3..3; pattern `^[0-9]{3}$` | The error code that the `BatchDeleteDelegationByAssessment` API returned. |
| `errorMessage` | string | no | length 0..300; pattern `^[\w\W\s\S]*$` | The error message that the `BatchDeleteDelegationByAssessment` API returned. |

### BatchImportEvidenceToAssessmentControlError

- Kind: structure
- An error entity for the `BatchImportEvidenceToAssessmentControl` API. This is used to provide more meaningful errors than a simple string message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `manualEvidence` | [ManualEvidence](shapes-1.md#manualevidence) | no |  | Manual evidence that can't be collected automatically by Audit Manager. |
| `errorCode` | string | no | length 3..3; pattern `^[0-9]{3}$` | The error code that the `BatchImportEvidenceToAssessmentControl` API returned. |
| `errorMessage` | string | no | length 0..300; pattern `^[\w\W\s\S]*$` | The error message that the `BatchImportEvidenceToAssessmentControl` API returned. |

### ChangeLog

- Kind: structure
- The record of a change within Audit Manager. For example, this could be the status change of an assessment or the delegation of a control set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `objectType` | [ObjectTypeEnum](shapes-1.md#objecttypeenum) | no |  | The object that was changed, such as an assessment, control, or control set. |
| `objectName` | string | no | length 1..2048; pattern `\S` | The name of the object that changed. This could be the name of an assessment, control, or control set. |
| `action` | [ActionEnum](shapes-1.md#actionenum) | no |  | The action that was performed. |
| `createdAt` | timestamp | no |  | The time when the action was performed and the changelog record was created. |
| `createdBy` | string | no | length 20..2048; pattern `^arn:.*:iam:` | The user or role that performed the action. |

### Control

- Kind: structure
- A control in Audit Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..2048; pattern `^arn:.*:auditmanager:` | The Amazon Resource Name (ARN) of the control. |
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the control. |
| `type` | [ControlType](shapes-1.md#controltype) | no |  | Specifies whether the control is a standard control or a custom control. |
| `name` | string | no | length 1..300; pattern `^[^\\]*$` | The name of the control. |
| `description` | string | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The description of the control. |
| `testingInformation` | string | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The steps that you should follow to determine if the control has been satisfied. |
| `actionPlanTitle` | string | no | length 0..300; pattern `^[\w\W\s\S]*$`; sensitive | The title of the action plan for remediating the control. |
| `actionPlanInstructions` | string | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The recommended actions to carry out if the control isn't fulfilled. |
| `controlSources` | string | no | length 1..100; pattern `^[a-zA-Z_0-9-\s.,]+$` | The data source types that determine where Audit Manager collects evidence from for the control. |
| `controlMappingSources` | list<[ControlMappingSource](shapes-1.md#controlmappingsource)> | no | length 1.. | The data mapping sources for the control. |
| `createdAt` | timestamp | no |  | The time when the control was created. |
| `lastUpdatedAt` | timestamp | no |  | The time when the control was most recently updated. |
| `createdBy` | string | no | length 1..100; pattern `^[a-zA-Z0-9\s-_()\[\]]+$`; sensitive | The user or role that created the control. |
| `lastUpdatedBy` | string | no | length 1..100; pattern `^[a-zA-Z0-9\s-_()\[\]]+$`; sensitive | The user or role that most recently updated the control. |
| `tags` | map<string, string> | no | length 0..50 | The tags associated with the control. |
| `state` | [ControlState](shapes-1.md#controlstate) | no |  | The state of the control. The `END_OF_SUPPORT` state is applicable to standard controls only. This state indicates that the standard control can still be used to collect evidence, but Audit Manager is no longer updating or maintaining that control. |

### ControlComment

- Kind: structure
- A comment that's posted by a user on a control. This includes the author's name, the comment text, and a timestamp.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_()\s\+=,.@]+$`; sensitive | The name of the user who authored the comment. |
| `commentBody` | string | no | length 0..500; pattern `^[\w\W\s\S]*$`; sensitive | The body text of a control comment. |
| `postedDate` | timestamp | no |  | The time when the comment was posted. |

### ControlDomainInsights

- Kind: structure
- A summary of the latest analytics data for a specific control domain.<br>Control domain insights are grouped by control domain, and ranked by the highest total count of non-compliant evidence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 0..2048; pattern `.*` | The name of the control domain. |
| `id` | string | no | length 13..2048; pattern `^arn:.*:controlcatalog:.*:.*:domain/.*\|UNCATEGORIZED\|^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the control domain. Audit Manager supports the control domains that are provided by Amazon Web Services Control Catalog. For information about how to find a list of available control domains, see [`ListDomains`](https://docs.aws.amazon.com/controlcatalog/latest/APIReference/API_ListDomains.html) in the Amazon Web Services Control Catalog API Reference. |
| `controlsCountByNoncompliantEvidence` | integer | no |  | The number of controls in the control domain that collected non-compliant evidence on the `lastUpdated` date. |
| `totalControlsCount` | integer | no |  | The total number of controls in the control domain. |
| `evidenceInsights` | [EvidenceInsights](shapes-1.md#evidenceinsights) | no |  | A breakdown of the compliance check status for the evidence that’s associated with the control domain. |
| `lastUpdated` | timestamp | no |  | The time when the control domain insights were last updated. |

### ControlInsightsMetadataByAssessmentItem

- Kind: structure
- A summary of the latest analytics data for a specific control in a specific active assessment.<br>Control insights are grouped by control domain, and ranked by the highest total count of non-compliant evidence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 0..2048; pattern `.*` | The name of the assessment control. |
| `id` | string | no | length 13..2048; pattern `^arn:.*:controlcatalog:.*:.*:domain/.*\|UNCATEGORIZED\|^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment control. |
| `evidenceInsights` | [EvidenceInsights](shapes-1.md#evidenceinsights) | no |  | A breakdown of the compliance check status for the evidence that’s associated with the assessment control. |
| `controlSetName` | string | no | length 1..2048; pattern `\S` | The name of the control set that the assessment control belongs to. |
| `lastUpdated` | timestamp | no |  | The time when the assessment control insights were last updated. |

### ControlInsightsMetadataItem

- Kind: structure
- A summary of the latest analytics data for a specific control.<br>This data reflects the total counts for the specified control across all active assessments. Control insights are grouped by control domain, and ranked by the highest total count of non-compliant evidence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 0..2048; pattern `.*` | The name of the control. |
| `id` | string | no | length 13..2048; pattern `^arn:.*:controlcatalog:.*:.*:domain/.*\|UNCATEGORIZED\|^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the control. |
| `evidenceInsights` | [EvidenceInsights](shapes-1.md#evidenceinsights) | no |  | A breakdown of the compliance check status for the evidence that’s associated with the control. |
| `lastUpdated` | timestamp | no |  | The time when the control insights were last updated. |

### ControlMappingSource

- Kind: structure
- The data source that determines where Audit Manager collects evidence from for the control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the source. |
| `sourceName` | string | no | length 1..300 | The name of the source. |
| `sourceDescription` | string | no | length 0..1000; pattern `^[\w\W\s\S]*$` | The description of the source. |
| `sourceSetUpOption` | [SourceSetUpOption](shapes-1.md#sourcesetupoption) | no |  | The setup option for the data source. This option reflects if the evidence collection method is automated or manual. If you don’t provide a value for `sourceSetUpOption`, Audit Manager automatically infers and populates the correct value based on the `sourceType` that you specify. |
| `sourceType` | [SourceType](shapes-1.md#sourcetype) | no |  | Specifies which type of data source is used to collect evidence.<br>- The source can be an individual data source type, such as `AWS_Cloudtrail`, `AWS_Config`, `AWS_Security_Hub`, `AWS_API_Call`, or `MANUAL`.<br>- The source can also be a managed grouping of data sources, such as a `Core_Control` or a `Common_Control`. |
| `sourceKeyword` | [SourceKeyword](shapes-1.md#sourcekeyword) | no |  |  |
| `sourceFrequency` | [SourceFrequency](shapes-1.md#sourcefrequency) | no |  | Specifies how often evidence is collected from the control mapping source. |
| `troubleshootingText` | string | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The instructions for troubleshooting the control. |

### ControlMetadata

- Kind: structure
- The metadata that's associated with the standard control or custom control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..2048; pattern `^arn:.*:auditmanager:` | The Amazon Resource Name (ARN) of the control. |
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the control. |
| `name` | string | no | length 1..300; pattern `^[^\\]*$` | The name of the control. |
| `controlSources` | string | no | length 1..100; pattern `^[a-zA-Z_0-9-\s.,]+$` | The data source that determines where Audit Manager collects evidence from for the control. |
| `createdAt` | timestamp | no |  | The time when the control was created. |
| `lastUpdatedAt` | timestamp | no |  | The time when the control was most recently updated. |

### ControlResponse

- Kind: enum

| Value | Description |
|---|---|
| `MANUAL` |  |
| `AUTOMATE` |  |
| `DEFER` |  |
| `IGNORE` |  |

### ControlSet

- Kind: structure
- A set of controls in Audit Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the control set in the assessment. This is the control set name in a plain string format. |
| `name` | string | no | length 1..300; pattern `^[^\\\_]*$` | The name of the control set. |
| `controls` | list<[Control](shapes-1.md#control)> | no | length 1.. | The list of controls within the control set. |

### ControlSetStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `UNDER_REVIEW` |  |
| `REVIEWED` |  |

### ControlState

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `END_OF_SUPPORT` |  |

### ControlStatus

- Kind: enum

| Value | Description |
|---|---|
| `UNDER_REVIEW` |  |
| `REVIEWED` |  |
| `INACTIVE` |  |

### ControlType

- Kind: enum

| Value | Description |
|---|---|
| `Standard` |  |
| `Custom` |  |
| `Core` |  |

### CreateAssessmentFrameworkControl

- Kind: structure
- The control entity attributes that uniquely identify an existing control to be added to a framework in Audit Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the control. |

### CreateAssessmentFrameworkControlSet

- Kind: structure
- A `controlSet` entity that represents a collection of controls in Audit Manager. This doesn't contain the control set ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..300; pattern `^[^\\\_]*$` | The name of the control set. |
| `controls` | list<[CreateAssessmentFrameworkControl](shapes-1.md#createassessmentframeworkcontrol)> | no | length 1.. | The list of controls within the control set. This doesn't contain the control set ID. |

### CreateControlMappingSource

- Kind: structure
- The mapping attributes that determine the evidence source for a given control, along with related parameters and metadata. This doesn't contain `mappingID`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceName` | string | no | length 1..300 | The name of the control mapping data source. |
| `sourceDescription` | string | no | length 0..1000; pattern `^[\w\W\s\S]*$` | The description of the data source that determines where Audit Manager collects evidence from for the control. |
| `sourceSetUpOption` | [SourceSetUpOption](shapes-1.md#sourcesetupoption) | no |  | The setup option for the data source. This option reflects if the evidence collection method is automated or manual. If you don’t provide a value for `sourceSetUpOption`, Audit Manager automatically infers and populates the correct value based on the `sourceType` that you specify. |
| `sourceType` | [SourceType](shapes-1.md#sourcetype) | no |  | Specifies which type of data source is used to collect evidence.<br>- The source can be an individual data source type, such as `AWS_Cloudtrail`, `AWS_Config`, `AWS_Security_Hub`, `AWS_API_Call`, or `MANUAL`.<br>- The source can also be a managed grouping of data sources, such as a `Core_Control` or a `Common_Control`. |
| `sourceKeyword` | [SourceKeyword](shapes-1.md#sourcekeyword) | no |  |  |
| `sourceFrequency` | [SourceFrequency](shapes-1.md#sourcefrequency) | no |  | Specifies how often evidence is collected from the control mapping source. |
| `troubleshootingText` | string | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The instructions for troubleshooting the control. |

### CreateDelegationRequest

- Kind: structure
- A collection of attributes that's used to create a delegation for an assessment in Audit Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comment` | string | no | length 0..350; pattern `^[\w\W\s\S]*$`; sensitive | A comment that's related to the delegation request. |
| `controlSetId` | string | no | length 1..300; pattern `^[\w\W\s\S]*$` | The unique identifier for the control set. |
| `roleArn` | string | no | length 20..2048; pattern `^arn:.*:iam:` | The Amazon Resource Name (ARN) of the IAM role. |
| `roleType` | [RoleType](shapes-1.md#roletype) | no |  | The type of customer persona.<br>Note:<br>In `CreateAssessment`, `roleType` can only be `PROCESS_OWNER`.<br>In `UpdateSettings`, `roleType` can only be `PROCESS_OWNER`.<br>In `BatchCreateDelegationByAssessment`, `roleType` can only be `RESOURCE_OWNER`. |

### DataSourceType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_Cloudtrail` |  |
| `AWS_Config` |  |
| `AWS_Security_Hub` |  |
| `AWS_API_Call` |  |
| `MANUAL` |  |

### DefaultExportDestination

- Kind: structure
- The default s3 bucket where Audit Manager saves the files that you export from evidence finder.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `destinationType` | [ExportDestinationType](shapes-1.md#exportdestinationtype) | no |  | The destination type, such as Amazon S3. |
| `destination` | string | no | length 1..1024; pattern `^(S\|s)3:\/\/[a-zA-Z0-9\-\.\(\)\'\*\_\!\=\+\@\:\s\,\?\/]+$` | The destination bucket where Audit Manager stores exported files. |

### Delegation

- Kind: structure
- The assignment of a control set to a delegate for review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the delegation. |
| `assessmentName` | string | no | length 1..300; pattern `^[^\\]*$`; sensitive | The name of the assessment that's associated with the delegation. |
| `assessmentId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the assessment that's associated with the delegation. |
| `status` | [DelegationStatus](shapes-1.md#delegationstatus) | no |  | The status of the delegation. |
| `roleArn` | string | no | length 20..2048; pattern `^arn:.*:iam:` | The Amazon Resource Name (ARN) of the IAM role. |
| `roleType` | [RoleType](shapes-1.md#roletype) | no |  | The type of customer persona.<br>Note:<br>In `CreateAssessment`, `roleType` can only be `PROCESS_OWNER`.<br>In `UpdateSettings`, `roleType` can only be `PROCESS_OWNER`.<br>In `BatchCreateDelegationByAssessment`, `roleType` can only be `RESOURCE_OWNER`. |
| `creationTime` | timestamp | no |  | Specifies when the delegation was created. |
| `lastUpdated` | timestamp | no |  | Specifies when the delegation was last updated. |
| `controlSetId` | string | no | length 1..300; pattern `^[\w\W\s\S]*$` | The identifier for the control set that's associated with the delegation. |
| `comment` | string | no | length 0..350; pattern `^[\w\W\s\S]*$`; sensitive | The comment that's related to the delegation. |
| `createdBy` | string | no | length 1..100; pattern `^[a-zA-Z0-9\s-_()\[\]]+$`; sensitive | The user or role that created the delegation. |

### DelegationMetadata

- Kind: structure
- The metadata that's associated with the delegation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the delegation. |
| `assessmentName` | string | no | length 1..300; pattern `^[^\\]*$`; sensitive | The name of the associated assessment. |
| `assessmentId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |
| `status` | [DelegationStatus](shapes-1.md#delegationstatus) | no |  | The current status of the delegation. |
| `roleArn` | string | no | length 20..2048; pattern `^arn:.*:iam:` | The Amazon Resource Name (ARN) of the IAM role. |
| `creationTime` | timestamp | no |  | Specifies when the delegation was created. |
| `controlSetName` | string | no | length 1..2048; pattern `\S` | Specifies the name of the control set that was delegated for review. |

### DelegationStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `UNDER_REVIEW` |  |
| `COMPLETE` |  |

### DeleteResources

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `DEFAULT` |  |

### DeregistrationPolicy

- Kind: structure
- The deregistration policy for the data that's stored in Audit Manager. You can use this attribute to determine how your data is handled when you [deregister Audit Manager](https://docs.aws.amazon.com/audit-manager/latest/APIReference/API_DeregisterAccount.html).<br>By default, Audit Manager retains evidence data for two years from the time of its creation. Other Audit Manager resources (including assessments, custom controls, and custom frameworks) remain in Audit Manager indefinitely, and are available if you [re-register Audit Manager](https://docs.aws.amazon.com/audit-manager/latest/APIReference/API_RegisterAccount.html) in the future. For more information about data retention, see [Data Protection](https://docs.aws.amazon.com/audit-manager/latest/userguide/data-protection.html) in the Audit Manager User Guide.<br>Important:<br>If you choose to delete all data, this action permanently deletes all evidence data in your account within seven days. It also deletes all of the Audit Manager resources that you created, including assessments, custom controls, and custom frameworks. Your data will not be available if you re-register Audit Manager in the future.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deleteResources` | [DeleteResources](shapes-1.md#deleteresources) | no |  | Specifies which Audit Manager data will be deleted when you deregister Audit Manager.<br>- If you set the value to `ALL`, all of your data is deleted within seven days of deregistration.<br>- If you set the value to `DEFAULT`, none of your data is deleted at the time of deregistration. However, keep in mind that the Audit Manager data retention policy still applies. As a result, any evidence data will be deleted two years after its creation date. Your other Audit Manager resources will continue to exist indefinitely. |

### Evidence

- Kind: structure
- A record that contains the information needed to demonstrate compliance with the requirements specified by a control. Examples of evidence include change activity invoked by a user, or a system configuration snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSource` | string | no | length 0..2048; pattern `.*` | The data source where the evidence was collected from. |
| `evidenceAwsAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The identifier for the Amazon Web Services account. |
| `time` | timestamp | no |  | The timestamp that represents when the evidence was collected. |
| `eventSource` | string | no | length 1..40; pattern `^[a-zA-Z0-9-\s().]+$` | The Amazon Web Services service that the evidence is collected from. |
| `eventName` | string | no | length 0..100; pattern `^[\w\W\s\S]*$` | The name of the evidence event. |
| `evidenceByType` | string | no | length 0..2048; pattern `.*` | The type of automated evidence. |
| `resourcesIncluded` | list<[Resource](shapes-1.md#resource)> | no |  | The list of resources that are assessed to generate the evidence. |
| `attributes` | map<string, string> | no |  | The names and values that are used by the evidence event. This includes an attribute name (such as `allowUsersToChangePassword`) and value (such as `true` or `false`). |
| `iamId` | string | no | length 20..2048; pattern `^arn:.*:iam:` | The unique identifier for the user or role that's associated with the evidence. |
| `complianceCheck` | string | no | length 0..2048; pattern `.*` | The evaluation status for automated evidence that falls under the compliance check category.<br>- Audit Manager classes evidence as non-compliant if Security Hub CSPM reports a Fail result, or if Config reports a Non-compliant result.<br>- Audit Manager classes evidence as compliant if Security Hub CSPM reports a Pass result, or if Config reports a Compliant result.<br>- If a compliance check isn't available or applicable, then no compliance evaluation can be made for that evidence. This is the case if the evidence uses Config or Security Hub CSPM as the underlying data source type, but those services aren't enabled. This is also the case if the evidence uses an underlying data source type that doesn't support compliance checks (such as manual evidence, Amazon Web Services API calls, or CloudTrail). |
| `awsOrganization` | string | no | length 0..2048; pattern `.*` | The Amazon Web Services account that the evidence is collected from, and its organization path. |
| `awsAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The identifier for the Amazon Web Services account. |
| `evidenceFolderId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the folder that the evidence is stored in. |
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the evidence. |
| `assessmentReportSelection` | string | no | length 0..2048; pattern `.*` | Specifies whether the evidence is included in the assessment report. |

### EvidenceFinderBackfillStatus

- Kind: enum

| Value | Description |
|---|---|
| `NOT_STARTED` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |

### EvidenceFinderEnablement

- Kind: structure
- The settings object that specifies whether evidence finder is enabled. This object also describes the related event data store, and the backfill status for populating the event data store with evidence data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventDataStoreArn` | string | no | length 20..2048; pattern `^arn:.*:cloudtrail:` | The Amazon Resource Name (ARN) of the CloudTrail Lake event data store that’s used by evidence finder. The event data store is the lake of evidence data that evidence finder runs queries against. |
| `enablementStatus` | [EvidenceFinderEnablementStatus](shapes-1.md#evidencefinderenablementstatus) | no |  | The current status of the evidence finder feature and the related event data store.<br>- `ENABLE_IN_PROGRESS` means that you requested to enable evidence finder. An event data store is currently being created to support evidence finder queries.<br>- `ENABLED` means that an event data store was successfully created and evidence finder is enabled. We recommend that you wait 7 days until the event data store is backfilled with your past two years’ worth of evidence data. You can use evidence finder in the meantime, but not all data might be available until the backfill is complete.<br>- `DISABLE_IN_PROGRESS` means that you requested to disable evidence finder, and your request is pending the deletion of the event data store.<br>- `DISABLED` means that you have permanently disabled evidence finder and the event data store has been deleted. You can't re-enable evidence finder after this point. |
| `backfillStatus` | [EvidenceFinderBackfillStatus](shapes-1.md#evidencefinderbackfillstatus) | no |  | The current status of the evidence data backfill process.<br>The backfill starts after you enable evidence finder. During this task, Audit Manager populates an event data store with your past two years’ worth of evidence data so that your evidence can be queried.<br>- `NOT_STARTED` means that the backfill hasn’t started yet.<br>- `IN_PROGRESS` means that the backfill is in progress. This can take up to 7 days to complete, depending on the amount of evidence data.<br>- `COMPLETED` means that the backfill is complete. All of your past evidence is now queryable. |
| `error` | string | no | length 0..300; pattern `^[\w\W\s\S]*$` | Represents any errors that occurred when enabling or disabling evidence finder. |

### EvidenceFinderEnablementStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `ENABLE_IN_PROGRESS` |  |
| `DISABLE_IN_PROGRESS` |  |

### EvidenceInsights

- Kind: structure
- A breakdown of the latest compliance check status for the evidence in your Audit Manager assessments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `noncompliantEvidenceCount` | integer | no |  | The number of compliance check evidence that Audit Manager classified as non-compliant. This includes evidence that was collected from Security Hub CSPM with a Fail ruling, or collected from Config with a Non-compliant ruling. |
| `compliantEvidenceCount` | integer | no |  | The number of compliance check evidence that Audit Manager classified as compliant. This includes evidence that was collected from Security Hub CSPM with a Pass ruling, or collected from Config with a Compliant ruling. |
| `inconclusiveEvidenceCount` | integer | no |  | The number of evidence that a compliance check ruling isn't available for. Evidence is inconclusive when the associated control uses Security Hub CSPM or Config as a data source but you didn't enable those services. This is also the case when a control uses a data source that doesn’t support compliance checks (for example, manual evidence, API calls, or CloudTrail).<br>Note:<br>If evidence has a compliance check status of not applicable in the console, it's classified as inconclusive in `EvidenceInsights` data. |

### ExportDestinationType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |

### Framework

- Kind: structure
- The file that's used to structure and automate Audit Manager assessments for a given compliance standard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..2048; pattern `^arn:.*:auditmanager:` | The Amazon Resource Name (ARN) of the framework. |
| `id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the framework. |
| `name` | string | no | length 1..300; pattern `^[^\\]*$` | The name of the framework. |
| `type` | [FrameworkType](shapes-1.md#frameworktype) | no |  | Specifies whether the framework is a standard framework or a custom framework. |
| `complianceType` | string | no | length 0..100; pattern `^[\w\W\s\S]*$`; sensitive | The compliance type that the framework supports, such as CIS or HIPAA. |
| `description` | string | no | length 1..1000; pattern `^[\w\W\s\S]*$` | The description of the framework. |
| `logo` | string | no | length 1..255; pattern `^[\w,\s-]+\.[A-Za-z]+$` | The logo that's associated with the framework. |
| `controlSources` | string | no | length 1..100; pattern `^[a-zA-Z_0-9-\s.,]+$`; deprecated: Use controlSources from the Control | The control data sources where Audit Manager collects evidence from.<br>Important:<br>This API parameter is no longer supported. |
| `controlSets` | list<[ControlSet](shapes-1.md#controlset)> | no | length 1..; sensitive | The control sets that are associated with the framework.<br>Note:<br>The `Controls` object returns a partial response when called through Framework APIs. For a complete `Controls` object, use `GetControl`. |
| `createdAt` | timestamp | no |  | The time when the framework was created. |
| `lastUpdatedAt` | timestamp | no |  | The time when the framework was most recently updated. |
| `createdBy` | string | no | length 1..100; pattern `^[a-zA-Z0-9\s-_()\[\]]+$`; sensitive | The user or role that created the framework. |
| `lastUpdatedBy` | string | no | length 1..100; pattern `^[a-zA-Z0-9\s-_()\[\]]+$`; sensitive | The user or role that most recently updated the framework. |
| `tags` | map<string, string> | no | length 0..50 | The tags that are associated with the framework. |

### FrameworkMetadata

- Kind: structure
- The metadata of a framework, such as the name, ID, or description.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..300; pattern `^[^\\]*$`; sensitive | The name of the framework. |
| `description` | string | no | length 1..200; pattern `^[\w\W\s\S]*$` | The description of the framework. |
| `logo` | string | no | length 1..255; pattern `^[\w,\s-]+\.[A-Za-z]+$` | The logo that's associated with the framework. |
| `complianceType` | string | no | length 0..100; pattern `^[\w\W\s\S]*$`; sensitive | The compliance standard that's associated with the framework. For example, this could be PCI DSS or HIPAA. |

### FrameworkType

- Kind: enum

| Value | Description |
|---|---|
| `Standard` |  |
| `Custom` |  |

### Insights

- Kind: structure
- A summary of the latest analytics data for all your active assessments.<br>This summary is a snapshot of the data that your active assessments collected on the `lastUpdated` date. It’s important to understand that the following totals are daily counts based on this date — they aren’t a total sum to date.<br>The `Insights` data is eventually consistent. This means that, when you read data from `Insights`, the response might not instantly reflect the results of a recently completed write or update operation. If you repeat your read request after a few hours, the response should return the latest data.<br>Note:<br>If you delete an assessment or change its status to inactive, `InsightsByAssessment` includes data for that assessment as follows.<br>- Inactive assessments - If Audit Manager collected evidence for your assessment before you changed it inactive, that evidence is included in the `InsightsByAssessment` counts for that day.<br>- Deleted assessments - If Audit Manager collected evidence for your assessment before you deleted it, that evidence isn't included in the `InsightsByAssessment` counts for that day.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activeAssessmentsCount` | integer | no |  | The number of active assessments in Audit Manager. |
| `noncompliantEvidenceCount` | integer | no |  | The number of compliance check evidence that Audit Manager classified as non-compliant on the `lastUpdated` date. This includes evidence that was collected from Security Hub CSPM with a Fail ruling, or collected from Config with a Non-compliant ruling. |
| `compliantEvidenceCount` | integer | no |  | The number of compliance check evidence that Audit Manager classified as compliant on the `lastUpdated` date. This includes evidence that was collected from Security Hub CSPM with a Pass ruling, or collected from Config with a Compliant ruling. |
| `inconclusiveEvidenceCount` | integer | no |  | The number of evidence without a compliance check ruling. Evidence is inconclusive when the associated control uses Security Hub CSPM or Config as a data source but you didn't enable those services. This is also the case when a control uses a data source that doesn’t support compliance checks (for example: manual evidence, API calls, or CloudTrail).<br>Note:<br>If evidence has a compliance check status of not applicable, it's classed as inconclusive in `Insights` data. |
| `assessmentControlsCountByNoncompliantEvidence` | integer | no |  | The number of assessment controls that collected non-compliant evidence on the `lastUpdated` date. |
| `totalAssessmentControlsCount` | integer | no |  | The total number of controls across all active assessments. |
| `lastUpdated` | timestamp | no |  | The time when the cross-assessment insights were last updated. |

### InsightsByAssessment

- Kind: structure
- A summary of the latest analytics data for a specific active assessment.<br>This summary is a snapshot of the data that was collected on the `lastUpdated` date. It’s important to understand that the totals in `InsightsByAssessment` are daily counts based on this date — they aren’t a total sum to date.<br>The `InsightsByAssessment` data is eventually consistent. This means that when you read data from `InsightsByAssessment`, the response might not instantly reflect the results of a recently completed write or update operation. If you repeat your read request after a few hours, the response returns the latest data.<br>Note:<br>If you delete an assessment or change its status to inactive, `InsightsByAssessment` includes data for that assessment as follows.<br>- Inactive assessments - If Audit Manager collected evidence for your assessment before you changed it inactive, that evidence is included in the `InsightsByAssessment` counts for that day.<br>- Deleted assessments - If Audit Manager collected evidence for your assessment before you deleted it, that evidence isn't included in the `InsightsByAssessment` counts for that day.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `noncompliantEvidenceCount` | integer | no |  | The number of compliance check evidence that Audit Manager classified as non-compliant. This includes evidence that was collected from Security Hub CSPM with a Fail ruling, or collected from Config with a Non-compliant ruling. |
| `compliantEvidenceCount` | integer | no |  | The number of compliance check evidence that Audit Manager classified as compliant. This includes evidence that was collected from Security Hub CSPM with a Pass ruling, or collected from Config with a Compliant ruling. |
| `inconclusiveEvidenceCount` | integer | no |  | The amount of evidence without a compliance check ruling. Evidence is inconclusive if the associated control uses Security Hub CSPM or Config as a data source and you didn't enable those services. This is also the case if a control uses a data source that doesn’t support compliance checks (for example, manual evidence, API calls, or CloudTrail).<br>Note:<br>If evidence has a compliance check status of not applicable, it's classified as inconclusive in `InsightsByAssessment` data. |
| `assessmentControlsCountByNoncompliantEvidence` | integer | no |  | The number of assessment controls that collected non-compliant evidence on the `lastUpdated` date. |
| `totalAssessmentControlsCount` | integer | no |  | The total number of controls in the assessment. |
| `lastUpdated` | timestamp | no |  | The time when the assessment insights were last updated. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal service error occurred during the processing of your request. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..2048; pattern `.*` |  |

### KeywordInputType

- Kind: enum

| Value | Description |
|---|---|
| `SELECT_FROM_LIST` |  |
| `UPLOAD_FILE` |  |
| `INPUT_TEXT` |  |

### ManualEvidence

- Kind: structure
- Evidence that's manually added to a control in Audit Manager. `manualEvidence` can be one of the following: `evidenceFileName`, `s3ResourcePath`, or `textResponse`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3ResourcePath` | string | no | length 1..1024; pattern `^(S\|s)3:\/\/[a-zA-Z0-9\-\.\(\)\'\*\_\!\=\+\@\:\s\,\?\/]+$` | The S3 URL of the object that's imported as manual evidence. |
| `textResponse` | string | no | length 1..1000; pattern `^[\w\W\s\S]*$`; sensitive | The plain text response that's entered and saved as manual evidence. |
| `evidenceFileName` | string | no | length 1..300; pattern `^[^\/]*$`; sensitive | The name of the file that's uploaded as manual evidence. This name is populated using the `evidenceFileName` value from the [`GetEvidenceFileUploadUrl`](https://docs.aws.amazon.com/audit-manager/latest/APIReference/API_GetEvidenceFileUploadUrl.html) API response. |

### Notification

- Kind: structure
- The notification that informs a user of an update in Audit Manager. For example, this includes the notification that's sent when a control set is delegated for review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 47..50; pattern `^[0-9]{10,13}_[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the notification. |
| `assessmentId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the assessment. |
| `assessmentName` | string | no | length 1..300; pattern `^[^\\]*$`; sensitive | The name of the related assessment. |
| `controlSetId` | string | no | length 1..300; pattern `^[\w\W\s\S]*$` | The identifier for the control set. |
| `controlSetName` | string | no | length 1..2048; pattern `\S` | Specifies the name of the control set that the notification is about. |
| `description` | string | no | length 1..2048; pattern `\S` | The description of the notification. |
| `eventTime` | timestamp | no |  | The time when the notification was sent. |
| `source` | string | no | length 1..2048; pattern `\S` | The sender of the notification. |

### ObjectTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `ASSESSMENT` |  |
| `CONTROL_SET` |  |
| `CONTROL` |  |
| `DELEGATION` |  |
| `ASSESSMENT_REPORT` |  |

### Resource

- Kind: structure
- A system asset that's evaluated in an Audit Manager assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..2048; pattern `^arn:` | The Amazon Resource Name (ARN) for the resource. |
| `value` | string | no | length 0..2048; pattern `.*` | The value of the resource. |
| `complianceCheck` | string | no | length 0..2048; pattern `.*` | The evaluation status for a resource that was assessed when collecting compliance check evidence.<br>- Audit Manager classes the resource as non-compliant if Security Hub CSPM reports a Fail result, or if Config reports a Non-compliant result.<br>- Audit Manager classes the resource as compliant if Security Hub CSPM reports a Pass result, or if Config reports a Compliant result.<br>- If a compliance check isn't available or applicable, then no compliance evaluation can be made for that resource. This is the case if a resource assessment uses Config or Security Hub CSPM as the underlying data source type, but those services aren't enabled. This is also the case if the resource assessment uses an underlying data source type that doesn't support compliance checks (such as manual evidence, Amazon Web Services API calls, or CloudTrail). |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource that's specified in the request can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..2048; pattern `.*` |  |
| `resourceId` | string | yes | length 0..2048; pattern `.*` | The unique identifier for the resource. |
| `resourceType` | string | yes | length 0..2048; pattern `.*` | The type of resource that's affected by the error. |

### Role

- Kind: structure
- The wrapper that contains the Audit Manager role information of the current user. This includes the role type and IAM Amazon Resource Name (ARN).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleType` | [RoleType](shapes-1.md#roletype) | yes |  | The type of customer persona.<br>Note:<br>In `CreateAssessment`, `roleType` can only be `PROCESS_OWNER`.<br>In `UpdateSettings`, `roleType` can only be `PROCESS_OWNER`.<br>In `BatchCreateDelegationByAssessment`, `roleType` can only be `RESOURCE_OWNER`. |
| `roleArn` | string | yes | length 20..2048; pattern `^arn:.*:iam:` | The Amazon Resource Name (ARN) of the IAM role. |

### RoleType

- Kind: enum

| Value | Description |
|---|---|
| `PROCESS_OWNER` |  |
| `RESOURCE_OWNER` |  |

### Scope

- Kind: structure
- The wrapper that contains the Amazon Web Services accounts that are in scope for the assessment.<br>Note:<br>You no longer need to specify which Amazon Web Services services are in scope when you create or update an assessment. Audit Manager infers the services in scope by examining your assessment controls and their data sources, and then mapping this information to the relevant Amazon Web Services services.<br>If an underlying data source changes for your assessment, we automatically update the services scope as needed to reflect the correct Amazon Web Services services. This ensures that your assessment collects accurate and comprehensive evidence about all of the relevant services in your AWS environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsAccounts` | list<[AWSAccount](shapes-1.md#awsaccount)> | no | length 1..200; sensitive | The Amazon Web Services accounts that are included in the scope of the assessment. |
| `awsServices` | list<[AWSService](shapes-1.md#awsservice)> | no | deprecated: You can't specify services in scope when creating/updating an assessment. If you use the parameter to specify one or more AWS services, Audit Manager ignores the input. Instead the value of the parameter will show as empty indicating that the services are defined and managed by Audit Manager. | The Amazon Web Services services that are included in the scope of the assessment.<br>Important:<br>This API parameter is no longer supported. If you use this parameter to specify one or more Amazon Web Services services, Audit Manager ignores this input. Instead, the value for `awsServices` will show as empty. |

### ServiceMetadata

- Kind: structure
- The metadata that's associated with the Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..40; pattern `^[a-zA-Z0-9-\s().]+$` | The name of the Amazon Web Services service. |
| `displayName` | string | no | length 1..2048; pattern `\S` | The display name of the Amazon Web Services service. |
| `description` | string | no | length 1..2048; pattern `\S` | The description of the Amazon Web Services service. |
| `category` | string | no | length 1..2048; pattern `\S` | The category that the Amazon Web Services service belongs to, such as compute, storage, or database. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You've reached your account quota for this resource type. To perform the requested action, delete some existing resources or [request a quota increase](https://docs.aws.amazon.com/general/latest/gr/aws_service_limits.html) from the Service Quotas console. For a list of Audit Manager service quotas, see [Quotas and restrictions for Audit Manager](https://docs.aws.amazon.com/audit-manager/latest/userguide/service-quotas.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..2048; pattern `.*` |  |

### SettingAttribute

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `IS_AWS_ORG_ENABLED` |  |
| `SNS_TOPIC` |  |
| `DEFAULT_ASSESSMENT_REPORTS_DESTINATION` |  |
| `DEFAULT_PROCESS_OWNERS` |  |
| `EVIDENCE_FINDER_ENABLEMENT` |  |
| `DEREGISTRATION_POLICY` |  |
| `DEFAULT_EXPORT_DESTINATION` |  |

### Settings

- Kind: structure
- The settings object that holds all supported Audit Manager settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isAwsOrgEnabled` | boolean | no |  | Specifies whether Organizations is enabled. |
| `snsTopic` | string | no | length 1..255; pattern `^[a-zA-Z0-9-_\(\)\[\]]+$`; sensitive | The designated Amazon Simple Notification Service (Amazon SNS) topic. |
| `defaultAssessmentReportsDestination` | [AssessmentReportsDestination](shapes-1.md#assessmentreportsdestination) | no | sensitive | The default S3 destination bucket for storing assessment reports. |
| `defaultProcessOwners` | list<[Role](shapes-1.md#role)> | no | sensitive | The designated default audit owners. |
| `kmsKey` | string | no | length 7..2048; pattern `^arn:.*:kms:.*\|DEFAULT$` | The KMS key details. |
| `evidenceFinderEnablement` | [EvidenceFinderEnablement](shapes-1.md#evidencefinderenablement) | no |  | The current evidence finder status and event data store details. |
| `deregistrationPolicy` | [DeregistrationPolicy](shapes-1.md#deregistrationpolicy) | no |  | The deregistration policy for your Audit Manager data. You can use this attribute to determine how your data is handled when you deregister Audit Manager. |
| `defaultExportDestination` | [DefaultExportDestination](shapes-1.md#defaultexportdestination) | no |  | The default S3 destination bucket for storing evidence finder exports. |

### ShareRequestAction

- Kind: enum

| Value | Description |
|---|---|
| `ACCEPT` |  |
| `DECLINE` |  |
| `REVOKE` |  |

### ShareRequestStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `REPLICATING` |  |
| `SHARED` |  |
| `EXPIRING` |  |
| `FAILED` |  |
| `EXPIRED` |  |
| `DECLINED` |  |
| `REVOKED` |  |

### ShareRequestType

- Kind: enum

| Value | Description |
|---|---|
| `SENT` |  |
| `RECEIVED` |  |

### SourceFrequency

- Kind: enum

| Value | Description |
|---|---|
| `DAILY` |  |
| `WEEKLY` |  |
| `MONTHLY` |  |

### SourceKeyword

- Kind: structure
- A keyword that relates to the control data source.<br>For manual evidence, this keyword indicates if the manual evidence is a file or text.<br>For automated evidence, this keyword identifies a specific CloudTrail event, Config rule, Security Hub CSPM control, or Amazon Web Services API name.<br>To learn more about the supported keywords that you can use when mapping a control data source, see the following pages in the Audit Manager User Guide:<br>- [Config rules supported by Audit Manager](https://docs.aws.amazon.com/audit-manager/latest/userguide/control-data-sources-config.html)<br>- [Security Hub CSPM controls supported by Audit Manager](https://docs.aws.amazon.com/audit-manager/latest/userguide/control-data-sources-ash.html)<br>- [API calls supported by Audit Manager](https://docs.aws.amazon.com/audit-manager/latest/userguide/control-data-sources-api.html)<br>- [CloudTrail event names supported by Audit Manager](https://docs.aws.amazon.com/audit-manager/latest/userguide/control-data-sources-cloudtrail.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keywordInputType` | [KeywordInputType](shapes-1.md#keywordinputtype) | no |  | The input method for the keyword.<br>- `SELECT_FROM_LIST` is used when mapping a data source for automated evidence.<br>- When `keywordInputType` is `SELECT_FROM_LIST`, a keyword must be selected to collect automated evidence. For example, this keyword can be a CloudTrail event name, a rule name for Config, a Security Hub CSPM control, or the name of an Amazon Web Services API call.<br>- `UPLOAD_FILE` and `INPUT_TEXT` are only used when mapping a data source for manual evidence.<br>- When `keywordInputType` is `UPLOAD_FILE`, a file must be uploaded as manual evidence.<br>- When `keywordInputType` is `INPUT_TEXT`, text must be entered as manual evidence. |
| `keywordValue` | string | no | length 1..100; pattern `^[a-zA-Z_0-9-\s().:\/]+$` | The value of the keyword that's used when mapping a control data source. For example, this can be a CloudTrail event name, a rule name for Config, a Security Hub CSPM control, or the name of an Amazon Web Services API call.<br>If you’re mapping a data source to a rule in Config, the `keywordValue` that you specify depends on the type of rule:<br>- For [managed rules](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_use-managed-rules.html), you can use the rule identifier as the `keywordValue`. You can find the rule identifier from the [list of Config managed rules](https://docs.aws.amazon.com/config/latest/developerguide/managed-rules-by-aws-config.html). For some rules, the rule identifier is different from the rule name. For example, the rule name `restricted-ssh` has the following rule identifier: `INCOMING_SSH_DISABLED`. Make sure to use the rule identifier, not the rule name.<br>Keyword example for managed rules:<br>- Managed rule name: [s3-bucket-acl-prohibited](https://docs.aws.amazon.com/config/latest/developerguide/s3-bucket-acl-prohibited.html)<br>`keywordValue`: `S3_BUCKET_ACL_PROHIBITED`<br>- For [custom rules](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_develop-rules.html), you form the `keywordValue` by adding the `Custom_` prefix to the rule name. This prefix distinguishes the custom rule from a managed rule.<br>Keyword example for custom rules:<br>- Custom rule name: my-custom-config-rule<br>`keywordValue`: `Custom_my-custom-config-rule`<br>- For [service-linked rules](https://docs.aws.amazon.com/config/latest/developerguide/service-linked-awsconfig-rules.html), you form the `keywordValue` by adding the `Custom_` prefix to the rule name. In addition, you remove the suffix ID that appears at the end of the rule name.<br>Keyword examples for service-linked rules:<br>- Service-linked rule name: CustomRuleForAccount-conformance-pack-szsm1uv0w<br>`keywordValue`: `Custom_CustomRuleForAccount-conformance-pack`<br>- Service-linked rule name: OrgConfigRule-s3-bucket-versioning-enabled-dbgzf8ba<br>`keywordValue`: `Custom_OrgConfigRule-s3-bucket-versioning-enabled`<br>Important:<br>The `keywordValue` is case sensitive. If you enter a value incorrectly, Audit Manager might not recognize the data source mapping. As a result, you might not successfully collect evidence from that data source as intended.<br>Keep in mind the following requirements, depending on the data source type that you're using.<br>- For Config:<br>- For managed rules, make sure that the `keywordValue` is the rule identifier in `ALL_CAPS_WITH_UNDERSCORES`. For example, `CLOUDWATCH_LOG_GROUP_ENCRYPTED`. For accuracy, we recommend that you reference the list of [supported Config managed rules](https://docs.aws.amazon.com/audit-manager/latest/userguide/control-data-sources-config.html).<br>- For custom rules, make sure that the `keywordValue` has the `Custom_` prefix followed by the custom rule name. The format of the custom rule name itself may vary. For accuracy, we recommend that you visit the [Config console](https://console.aws.amazon.com/config/) to verify your custom rule name.<br>- For Security Hub CSPM: The format varies for Security Hub CSPM control names. For accuracy, we recommend that you reference the list of [supported Security Hub CSPM controls](https://docs.aws.amazon.com/audit-manager/latest/userguide/control-data-sources-ash.html).<br>- For Amazon Web Services API calls: Make sure that the `keywordValue` is written as `serviceprefix_ActionName`. For example, `iam_ListGroups`. For accuracy, we recommend that you reference the list of [supported API calls](https://docs.aws.amazon.com/audit-manager/latest/userguide/control-data-sources-api.html).<br>- For CloudTrail: Make sure that the `keywordValue` is written as `serviceprefix_ActionName`. For example, `cloudtrail_StartLogging`. For accuracy, we recommend that you review the Amazon Web Services service prefix and action names in the [Service Authorization Reference](https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html). |

### SourceSetUpOption

- Kind: enum

| Value | Description |
|---|---|
| `System_Controls_Mapping` |  |
| `Procedural_Controls_Mapping` |  |

### SourceType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_Cloudtrail` |  |
| `AWS_Config` |  |
| `AWS_Security_Hub` |  |
| `AWS_API_Call` |  |
| `MANUAL` |  |
| `Common_Control` |  |
| `Core_Control` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..2048; pattern `.*` |  |

### URL

- Kind: structure
- Short for uniform resource locator. A URL is used as a unique identifier to locate a resource on the internet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hyperlinkName` | string | no | length 1..200; pattern `^[\w\W\s\S]*$` | The name or word that's used as a hyperlink to the URL. |
| `link` | string | no | length 1..8192; pattern `^(https?:\/\/)?(www\.)?[a-zA-Z0-9-_]+([\.]+[a-zA-Z]+)+[\/\w]*$` | The unique identifier for the internet resource. |

### UpdateAssessmentFrameworkControlSet

- Kind: structure
- A `controlSet` entity that represents a collection of controls in Audit Manager. This doesn't contain the control set ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..300; pattern `^[^\\\_]*$` | The unique identifier for the control set. |
| `name` | string | yes | length 1..300; pattern `^[^\\\_]*$` | The name of the control set. |
| `controls` | list<[CreateAssessmentFrameworkControl](shapes-1.md#createassessmentframeworkcontrol)> | yes | length 1.. | The list of controls that are contained within the control set. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request has invalid or missing parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..2048; pattern `.*` |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | The reason the request failed validation. |
| `fields` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The fields that caused the error, if applicable. |

### ValidationExceptionField

- Kind: structure
- Indicates that the request has invalid or missing parameters for the field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 0..2048; pattern `.*` | The name of the validation error. |
| `message` | string | yes | length 0..2048; pattern `.*` | The body of the error message. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `unknownOperation` |  |
| `cannotParse` |  |
| `fieldValidationFailed` |  |
| `other` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auditmanager/service/2017-07-25/auditmanager-2017-07-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `AssessmentControl`: `description` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This data type will be deprecated on May 19, 2025. To view the assessment control description, use GetControl.", since "2025-05-19").
- Deprecated: members of the data type `Framework`: `controlSources` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use controlSources from the Control", since "2025-07-24").
- Deprecated: members of the data type `Scope`: `awsServices` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "You can't specify services in scope when creating/updating an assessment. If you use the parameter to specify one or more AWS services, Audit Manager ignores the input. Instead the value of the parameter will show as empty indicating that the services are defined and managed by Audit Manager.").

## Related

- [README](README.md)
