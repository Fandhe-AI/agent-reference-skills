---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auditmanager/service/2017-07-25/auditmanager-2017-07-25.json
---

# AWS Audit Manager operations (auditmanager) (part 1/2)

## Signature / Usage

Operations of `auditmanager` (sdkId `AuditManager`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateAssessmentReportEvidenceFolder`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /assessments/{assessmentId}/associateToAssessmentReport HTTP/1.1
```

## Options / Props

### `AssociateAssessmentReportEvidenceFolder`

- Associates an evidence folder to an assessment report in an Audit Manager assessment.
- HTTP: `PUT /assessments/{assessmentId}/associateToAssessmentReport` (success 200)
- CLI: `aws auditmanager associate-assessment-report-evidence-folder`
- boto3: `associate_assessment_report_evidence_folder` (client `auditmanager`)
- IAM actions: `auditmanager:AssociateAssessmentReportEvidenceFolder`

Request (`AssociateAssessmentReportEvidenceFolderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the assessment. |
| `evidenceFolderId` | string | body | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the folder that the evidence is stored in. |

Response (`AssociateAssessmentReportEvidenceFolderResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchAssociateAssessmentReportEvidence`

- Associates a list of evidence to an assessment report in an Audit Manager assessment.
- HTTP: `PUT /assessments/{assessmentId}/batchAssociateToAssessmentReport` (success 200)
- CLI: `aws auditmanager batch-associate-assessment-report-evidence`
- boto3: `batch_associate_assessment_report_evidence` (client `auditmanager`)
- IAM actions: `auditmanager:BatchAssociateAssessmentReportEvidence`

Request (`BatchAssociateAssessmentReportEvidenceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the assessment. |
| `evidenceFolderId` | string | body | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the folder that the evidence is stored in. |
| `evidenceIds` | list<string> | body | yes | length 0..50 | The list of evidence identifiers. |

Response (`BatchAssociateAssessmentReportEvidenceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `evidenceIds` | list<string> | body | length 0..50 | The list of evidence identifiers. |
| `errors` | list<[AssessmentReportEvidenceError](shapes-1.md#assessmentreportevidenceerror)> | body |  | A list of errors that the `BatchAssociateAssessmentReportEvidence` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchCreateDelegationByAssessment`

- Creates a batch of delegations for an assessment in Audit Manager.
- HTTP: `POST /assessments/{assessmentId}/delegations` (success 200)
- CLI: `aws auditmanager batch-create-delegation-by-assessment`
- boto3: `batch_create_delegation_by_assessment` (client `auditmanager`)
- IAM actions: `auditmanager:BatchCreateDelegationByAssessment`

Request (`BatchCreateDelegationByAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `createDelegationRequests` | list<[CreateDelegationRequest](shapes-1.md#createdelegationrequest)> | body | yes | length 1..50; sensitive | The API request to batch create delegations in Audit Manager. |
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the assessment. |

Response (`BatchCreateDelegationByAssessmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `delegations` | list<[Delegation](shapes-1.md#delegation)> | body |  | The delegations that are associated with the assessment. |
| `errors` | list<[BatchCreateDelegationByAssessmentError](shapes-1.md#batchcreatedelegationbyassessmenterror)> | body | sensitive | A list of errors that the `BatchCreateDelegationByAssessment` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchDeleteDelegationByAssessment`

- Deletes a batch of delegations for an assessment in Audit Manager.
- HTTP: `PUT /assessments/{assessmentId}/delegations` (success 200)
- CLI: `aws auditmanager batch-delete-delegation-by-assessment`
- boto3: `batch_delete_delegation_by_assessment` (client `auditmanager`)
- IAM actions: `auditmanager:BatchDeleteDelegationByAssessment`

Request (`BatchDeleteDelegationByAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `delegationIds` | list<string> | body | yes | length 1..50 | The identifiers for the delegations. |
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the assessment. |

Response (`BatchDeleteDelegationByAssessmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `errors` | list<[BatchDeleteDelegationByAssessmentError](shapes-1.md#batchdeletedelegationbyassessmenterror)> | body | sensitive | A list of errors that the `BatchDeleteDelegationByAssessment` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchDisassociateAssessmentReportEvidence`

- Disassociates a list of evidence from an assessment report in Audit Manager.
- HTTP: `PUT /assessments/{assessmentId}/batchDisassociateFromAssessmentReport` (success 200)
- CLI: `aws auditmanager batch-disassociate-assessment-report-evidence`
- boto3: `batch_disassociate_assessment_report_evidence` (client `auditmanager`)
- IAM actions: `auditmanager:BatchDisassociateAssessmentReportEvidence`

Request (`BatchDisassociateAssessmentReportEvidenceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the assessment. |
| `evidenceFolderId` | string | body | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the folder that the evidence is stored in. |
| `evidenceIds` | list<string> | body | yes | length 0..50 | The list of evidence identifiers. |

Response (`BatchDisassociateAssessmentReportEvidenceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `evidenceIds` | list<string> | body | length 0..50 | The identifier for the evidence. |
| `errors` | list<[AssessmentReportEvidenceError](shapes-1.md#assessmentreportevidenceerror)> | body |  | A list of errors that the `BatchDisassociateAssessmentReportEvidence` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchImportEvidenceToAssessmentControl`

- Adds one or more pieces of evidence to a control in an Audit Manager assessment.<br>You can import manual evidence from any S3 bucket by specifying the S3 URI of the object. You can also upload a file from your browser, or enter plain text in response to a risk assessment question.<br>The following restrictions apply to this action:<br>- `manualEvidence` can be only one of the following: `evidenceFileName`, `s3ResourcePath`, or `textResponse`<br>- Maximum size of an individual evidence file: 100 MB<br>- Number of daily manual evidence uploads per control: 100<br>- Supported file formats: See [Supported file types for manual evidence](https://docs.aws.amazon.com/audit-manager/latest/userguide/upload-evidence.html#supported-manual-evidence-files) in the Audit Manager User Guide<br>For more information about Audit Manager service restrictions, see [Quotas and restrictions for Audit Manager](https://docs.aws.amazon.com/audit-manager/latest/userguide/service-quotas.html).
- HTTP: `POST /assessments/{assessmentId}/controlSets/{controlSetId}/controls/{controlId}/evidence` (success 200)
- CLI: `aws auditmanager batch-import-evidence-to-assessment-control`
- boto3: `batch_import_evidence_to_assessment_control` (client `auditmanager`)
- IAM actions: `auditmanager:BatchImportEvidenceToAssessmentControl`

Request (`BatchImportEvidenceToAssessmentControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the assessment. |
| `controlSetId` | string | uri | yes | length 1..300; pattern `^[\w\W\s\S]*$` | The identifier for the control set. |
| `controlId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the control. |
| `manualEvidence` | list<[ManualEvidence](shapes-1.md#manualevidence)> | body | yes | length 1..50 | The list of manual evidence objects. |

Response (`BatchImportEvidenceToAssessmentControlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `errors` | list<[BatchImportEvidenceToAssessmentControlError](shapes-1.md#batchimportevidencetoassessmentcontrolerror)> | body |  | A list of errors that the `BatchImportEvidenceToAssessmentControl` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAssessment`

- Creates an assessment in Audit Manager.
- HTTP: `POST /assessments` (success 200)
- CLI: `aws auditmanager create-assessment`
- boto3: `create_assessment` (client `auditmanager`)
- IAM actions: `auditmanager:CreateAssessment`, `auditmanager:TagResource`

Request (`CreateAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..300; pattern `^[^\\]*$`; sensitive | The name of the assessment to be created. |
| `description` | string | body | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The optional description of the assessment to be created. |
| `assessmentReportsDestination` | [AssessmentReportsDestination](shapes-1.md#assessmentreportsdestination) | body | yes | sensitive | The assessment report storage destination for the assessment that's being created. |
| `scope` | [Scope](shapes-1.md#scope) | body | yes | sensitive |  |
| `roles` | list<[Role](shapes-1.md#role)> | body | yes | sensitive | The list of roles for the assessment. |
| `frameworkId` | string | body | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the framework that the assessment will be created from. |
| `tags` | map<string, string> | body | no | length 0..50 | The tags that are associated with the assessment. |

Response (`CreateAssessmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assessment` | [Assessment](shapes-1.md#assessment) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAssessmentFramework`

- Creates a custom framework in Audit Manager.
- HTTP: `POST /assessmentFrameworks` (success 200)
- CLI: `aws auditmanager create-assessment-framework`
- boto3: `create_assessment_framework` (client `auditmanager`)
- IAM actions: `auditmanager:CreateAssessmentFramework`, `auditmanager:TagResource`

Request (`CreateAssessmentFrameworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..300; pattern `^[^\\]*$` | The name of the new custom framework. |
| `description` | string | body | no | length 1..1000; pattern `^[\w\W\s\S]*$` | An optional description for the new custom framework. |
| `complianceType` | string | body | no | length 0..100; pattern `^[\w\W\s\S]*$`; sensitive | The compliance type that the new custom framework supports, such as CIS or HIPAA. |
| `controlSets` | list<[CreateAssessmentFrameworkControlSet](shapes-1.md#createassessmentframeworkcontrolset)> | body | yes | length 1.. | The control sets that are associated with the framework.<br>Note:<br>The `Controls` object returns a partial response when called through Framework APIs. For a complete `Controls` object, use `GetControl`. |
| `tags` | map<string, string> | body | no | length 0..50 | The tags that are associated with the framework. |

Response (`CreateAssessmentFrameworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `framework` | [Framework](shapes-1.md#framework) | body |  | The new framework object that the `CreateAssessmentFramework` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAssessmentReport`

- Creates an assessment report for the specified assessment.
- HTTP: `POST /assessments/{assessmentId}/reports` (success 200)
- CLI: `aws auditmanager create-assessment-report`
- boto3: `create_assessment_report` (client `auditmanager`)
- IAM actions: `auditmanager:CreateAssessmentReport`

Request (`CreateAssessmentReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..300; pattern `^[a-zA-Z0-9-_\.]+$` | The name of the new assessment report. |
| `description` | string | body | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The description of the assessment report. |
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the assessment. |
| `queryStatement` | string | body | no | length 1..10000; pattern `^(?s)` | A SQL statement that represents an evidence finder query.<br>Provide this parameter when you want to generate an assessment report from the results of an evidence finder search query. When you use this parameter, Audit Manager generates a one-time report using only the evidence from the query output. This report does not include any assessment evidence that was manually [added to a report using the console](https://docs.aws.amazon.com/audit-manager/latest/userguide/generate-assessment-report.html#generate-assessment-report-include-evidence), or [associated with a report using the API](https://docs.aws.amazon.com/audit-manager/latest/APIReference/API_BatchAssociateAssessmentReportEvidence.html).<br>To use this parameter, the [enablementStatus](https://docs.aws.amazon.com/audit-manager/latest/APIReference/API_EvidenceFinderEnablement.html#auditmanager-Type-EvidenceFinderEnablement-enablementStatus) of evidence finder must be `ENABLED`.<br>For examples and help resolving `queryStatement` validation exceptions, see [Troubleshooting evidence finder issues](https://docs.aws.amazon.com/audit-manager/latest/userguide/evidence-finder-issues.html#querystatement-exceptions) in the Audit Manager User Guide. |

Response (`CreateAssessmentReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assessmentReport` | [AssessmentReport](shapes-1.md#assessmentreport) | body |  | The new assessment report that the `CreateAssessmentReport` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateControl`

- Creates a new custom control in Audit Manager.
- HTTP: `POST /controls` (success 200)
- CLI: `aws auditmanager create-control`
- boto3: `create_control` (client `auditmanager`)
- IAM actions: `auditmanager:CreateControl`, `auditmanager:TagResource`

Request (`CreateControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..300; pattern `^[^\\]*$` | The name of the control. |
| `description` | string | body | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The description of the control. |
| `testingInformation` | string | body | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The steps to follow to determine if the control is satisfied. |
| `actionPlanTitle` | string | body | no | length 0..300; pattern `^[\w\W\s\S]*$`; sensitive | The title of the action plan for remediating the control. |
| `actionPlanInstructions` | string | body | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The recommended actions to carry out if the control isn't fulfilled. |
| `controlMappingSources` | list<[CreateControlMappingSource](shapes-1.md#createcontrolmappingsource)> | body | yes | length 1.. | The data mapping sources for the control. |
| `tags` | map<string, string> | body | no | length 0..50 | The tags that are associated with the control. |

Response (`CreateControlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `control` | [Control](shapes-1.md#control) | body |  | The new control that the `CreateControl` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAssessment`

- Deletes an assessment in Audit Manager.
- HTTP: `DELETE /assessments/{assessmentId}` (success 200)
- CLI: `aws auditmanager delete-assessment`
- boto3: `delete_assessment` (client `auditmanager`)
- IAM actions: `auditmanager:DeleteAssessment`

Request (`DeleteAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the assessment. |

Response (`DeleteAssessmentResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAssessmentFramework`

- Deletes a custom framework in Audit Manager.
- HTTP: `DELETE /assessmentFrameworks/{frameworkId}` (success 200)
- CLI: `aws auditmanager delete-assessment-framework`
- boto3: `delete_assessment_framework` (client `auditmanager`)
- IAM actions: `auditmanager:DeleteAssessmentFramework`

Request (`DeleteAssessmentFrameworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `frameworkId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the custom framework. |

Response (`DeleteAssessmentFrameworkResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAssessmentFrameworkShare`

- Deletes a share request for a custom framework in Audit Manager.
- HTTP: `DELETE /assessmentFrameworkShareRequests/{requestId}` (success 200)
- CLI: `aws auditmanager delete-assessment-framework-share`
- boto3: `delete_assessment_framework_share` (client `auditmanager`)
- IAM actions: `auditmanager:DeleteAssessmentFrameworkShare`

Request (`DeleteAssessmentFrameworkShareRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `requestId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the share request to be deleted. |
| `requestType` | [ShareRequestType](shapes-1.md#sharerequesttype) | query `requestType` | yes |  | Specifies whether the share request is a sent request or a received request. |

Response (`DeleteAssessmentFrameworkShareResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAssessmentReport`

- Deletes an assessment report in Audit Manager.<br>When you run the `DeleteAssessmentReport` operation, Audit Manager attempts to delete the following data:<br>- The specified assessment report that’s stored in your S3 bucket<br>- The associated metadata that’s stored in Audit Manager<br>If Audit Manager can’t access the assessment report in your S3 bucket, the report isn’t deleted. In this event, the `DeleteAssessmentReport` operation doesn’t fail. Instead, it proceeds to delete the associated metadata only. You must then delete the assessment report from the S3 bucket yourself.<br>This scenario happens when Audit Manager receives a `403 (Forbidden)` or `404 (Not Found)` error from Amazon S3. To avoid this, make sure that your S3 bucket is available, and that you configured the correct permissions for Audit Manager to delete resources in your S3 bucket. For an example permissions policy that you can use, see [Assessment report destination permissions](https://docs.aws.amazon.com/audit-manager/latest/userguide/security_iam_id-based-policy-examples.html#full-administrator-access-assessment-report-destination) in the Audit Manager User Guide. For information about the issues that could cause a `403 (Forbidden)` or `404 (Not Found`) error from Amazon S3, see [List of Error Codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#ErrorCodeList) in the Amazon Simple Storage Service API Reference.
- HTTP: `DELETE /assessments/{assessmentId}/reports/{assessmentReportId}` (success 200)
- CLI: `aws auditmanager delete-assessment-report`
- boto3: `delete_assessment_report` (client `auditmanager`)
- IAM actions: `auditmanager:DeleteAssessmentReport`

Request (`DeleteAssessmentReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |
| `assessmentReportId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment report. |

Response (`DeleteAssessmentReportResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteControl`

- Deletes a custom control in Audit Manager.<br>Important:<br>When you invoke this operation, the custom control is deleted from any frameworks or assessments that it’s currently part of. As a result, Audit Manager will stop collecting evidence for that custom control in all of your assessments. This includes assessments that you previously created before you deleted the custom control.
- HTTP: `DELETE /controls/{controlId}` (success 200)
- CLI: `aws auditmanager delete-control`
- boto3: `delete_control` (client `auditmanager`)
- IAM actions: `auditmanager:DeleteControl`

Request (`DeleteControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `controlId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the control. |

Response (`DeleteControlResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeregisterAccount`

- Deregisters an account in Audit Manager.<br>Note:<br>Before you deregister, you can use the [UpdateSettings](https://docs.aws.amazon.com/audit-manager/latest/APIReference/API_UpdateSettings.html) API operation to set your preferred data retention policy. By default, Audit Manager retains your data. If you want to delete your data, you can use the `DeregistrationPolicy` attribute to request the deletion of your data.<br>For more information about data retention, see [Data Protection](https://docs.aws.amazon.com/audit-manager/latest/userguide/data-protection.html) in the Audit Manager User Guide.
- HTTP: `POST /account/deregisterAccount` (success 200)
- CLI: `aws auditmanager deregister-account`
- boto3: `deregister_account` (client `auditmanager`)
- IAM actions: `auditmanager:DeregisterAccount`

Request (`DeregisterAccountRequest`):

(no members)

Response (`DeregisterAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [AccountStatus](shapes-1.md#accountstatus) | body |  | The registration status of the account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeregisterOrganizationAdminAccount`

- Removes the specified Amazon Web Services account as a delegated administrator for Audit Manager.<br>When you remove a delegated administrator from your Audit Manager settings, you continue to have access to the evidence that you previously collected under that account. This is also the case when you deregister a delegated administrator from Organizations. However, Audit Manager stops collecting and attaching evidence to that delegated administrator account moving forward.<br>Important:<br>Keep in mind the following cleanup task if you use evidence finder:<br>Before you use your management account to remove a delegated administrator, make sure that the current delegated administrator account signs in to Audit Manager and disables evidence finder first. Disabling evidence finder automatically deletes the event data store that was created in their account when they enabled evidence finder. If this task isn’t completed, the event data store remains in their account. In this case, we recommend that the original delegated administrator goes to CloudTrail Lake and manually [deletes the event data store](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/query-eds-disable-termination.html).<br>This cleanup task is necessary to ensure that you don't end up with multiple event data stores. Audit Manager ignores an unused event data store after you remove or change a delegated administrator account. However, the unused event data store continues to incur storage costs from CloudTrail Lake if you don't delete it.<br>When you deregister a delegated administrator account for Audit Manager, the data for that account isn’t deleted. If you want to delete resource data for a delegated administrator account, you must perform that task separately before you deregister the account. Either, you can do this in the Audit Manager console. Or, you can use one of the delete API operations that are provided by Audit Manager.<br>To delete your Audit Manager resource data, see the following instructions:<br>- [DeleteAssessment](https://docs.aws.amazon.com/audit-manager/latest/APIReference/API_DeleteAssessment.html) (see also: [Deleting an assessment](https://docs.aws.amazon.com/audit-manager/latest/userguide/delete-assessment.html) in the Audit Manager User Guide)<br>- [DeleteAssessmentFramework](https://docs.aws.amazon.com/audit-manager/latest/APIReference/API_DeleteAssessmentFramework.html) (see also: [Deleting a custom framework](https://docs.aws.amazon.com/audit-manager/latest/userguide/delete-custom-framework.html) in the Audit Manager User Guide)<br>- [DeleteAssessmentFrameworkShare](https://docs.aws.amazon.com/audit-manager/latest/APIReference/API_DeleteAssessmentFrameworkShare.html) (see also: [Deleting a share request](https://docs.aws.amazon.com/audit-manager/latest/userguide/deleting-shared-framework-requests.html) in the Audit Manager User Guide)<br>- [DeleteAssessmentReport](https://docs.aws.amazon.com/audit-manager/latest/APIReference/API_DeleteAssessmentReport.html) (see also: [Deleting an assessment report](https://docs.aws.amazon.com/audit-manager/latest/userguide/generate-assessment-report.html#delete-assessment-report-steps) in the Audit Manager User Guide)<br>- [DeleteControl](https://docs.aws.amazon.com/audit-manager/latest/APIReference/API_DeleteControl.html) (see also: [Deleting a custom control](https://docs.aws.amazon.com/audit-manager/latest/userguide/delete-controls.html) in the Audit Manager User Guide)<br>At this time, Audit Manager doesn't provide an option to delete evidence for a specific delegated administrator. Instead, when your management account deregisters Audit Manager, we perform a cleanup for the current delegated administrator account at the time of deregistration.
- HTTP: `POST /account/deregisterOrganizationAdminAccount` (success 200)
- CLI: `aws auditmanager deregister-organization-admin-account`
- boto3: `deregister_organization_admin_account` (client `auditmanager`)
- IAM actions: `auditmanager:DeregisterOrganizationAdminAccount`

Request (`DeregisterOrganizationAdminAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `adminAccountId` | string | body | no | length 12..12; pattern `^[0-9]{12}$` | The identifier for the administrator account. |

Response (`DeregisterOrganizationAdminAccountResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateAssessmentReportEvidenceFolder`

- Disassociates an evidence folder from the specified assessment report in Audit Manager.
- HTTP: `PUT /assessments/{assessmentId}/disassociateFromAssessmentReport` (success 200)
- CLI: `aws auditmanager disassociate-assessment-report-evidence-folder`
- boto3: `disassociate_assessment_report_evidence_folder` (client `auditmanager`)
- IAM actions: `auditmanager:DisassociateAssessmentReportEvidenceFolder`

Request (`DisassociateAssessmentReportEvidenceFolderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |
| `evidenceFolderId` | string | body | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the folder that the evidence is stored in. |

Response (`DisassociateAssessmentReportEvidenceFolderResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccountStatus`

- Gets the registration status of an account in Audit Manager.
- HTTP: `GET /account/status` (success 200)
- CLI: `aws auditmanager get-account-status`
- boto3: `get_account_status` (client `auditmanager`)
- IAM actions: `auditmanager:GetAccountStatus`

Request (`GetAccountStatusRequest`):

(no members)

Response (`GetAccountStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [AccountStatus](shapes-1.md#accountstatus) | body |  | The status of the Amazon Web Services account. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception)

### `GetAssessment`

- Gets information about a specified assessment.
- HTTP: `GET /assessments/{assessmentId}` (success 200)
- CLI: `aws auditmanager get-assessment`
- boto3: `get_assessment` (client `auditmanager`)
- IAM actions: `auditmanager:GetAssessment`

Request (`GetAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |

Response (`GetAssessmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assessment` | [Assessment](shapes-1.md#assessment) | body |  |  |
| `userRole` | [Role](shapes-1.md#role) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAssessmentFramework`

- Gets information about a specified framework.
- HTTP: `GET /assessmentFrameworks/{frameworkId}` (success 200)
- CLI: `aws auditmanager get-assessment-framework`
- boto3: `get_assessment_framework` (client `auditmanager`)
- IAM actions: `auditmanager:GetAssessmentFramework`

Request (`GetAssessmentFrameworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `frameworkId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the framework. |

Response (`GetAssessmentFrameworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `framework` | [Framework](shapes-1.md#framework) | body |  | The framework that the `GetAssessmentFramework` API returned.<br>Note:<br>The `Controls` object returns a partial response when called through Framework APIs. For a complete `Controls` object, use `GetControl`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAssessmentReportUrl`

- Gets the URL of an assessment report in Audit Manager.
- HTTP: `GET /assessments/{assessmentId}/reports/{assessmentReportId}/url` (success 200)
- CLI: `aws auditmanager get-assessment-report-url`
- boto3: `get_assessment_report_url` (client `auditmanager`)
- IAM actions: `auditmanager:GetAssessmentReportUrl`

Request (`GetAssessmentReportUrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentReportId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment report. |
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |

Response (`GetAssessmentReportUrlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `preSignedUrl` | [URL](shapes-1.md#url) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetChangeLogs`

- Gets a list of changelogs from Audit Manager.
- HTTP: `GET /assessments/{assessmentId}/changelogs` (success 200)
- CLI: `aws auditmanager get-change-logs`
- boto3: `get_change_logs` (client `auditmanager`)
- IAM actions: `auditmanager:GetChangeLogs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetChangeLogsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |
| `controlSetId` | string | query `controlSetId` | no | length 1..300; pattern `^[\w\W\s\S]*$` | The unique identifier for the control set. |
| `controlId` | string | query `controlId` | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the control. |
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Represents the maximum number of results on a page or for an API request call. |

Response (`GetChangeLogsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `changeLogs` | list<[ChangeLog](shapes-1.md#changelog)> | body |  | The list of user activity for the control. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetControl`

- Gets information about a specified control.
- HTTP: `GET /controls/{controlId}` (success 200)
- CLI: `aws auditmanager get-control`
- boto3: `get_control` (client `auditmanager`)
- IAM actions: `auditmanager:GetControl`

Request (`GetControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `controlId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the control. |

Response (`GetControlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `control` | [Control](shapes-1.md#control) | body |  | The details of the control that the `GetControl` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDelegations`

- Gets a list of delegations from an audit owner to a delegate.
- HTTP: `GET /delegations` (success 200)
- CLI: `aws auditmanager get-delegations`
- boto3: `get_delegations` (client `auditmanager`)
- IAM actions: `auditmanager:GetDelegations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetDelegationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Represents the maximum number of results on a page or for an API request call. |

Response (`GetDelegationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `delegations` | list<[DelegationMetadata](shapes-1.md#delegationmetadata)> | body |  | The list of delegations that the `GetDelegations` API returned. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEvidence`

- Gets information about a specified evidence item.
- HTTP: `GET /assessments/{assessmentId}/controlSets/{controlSetId}/evidenceFolders/{evidenceFolderId}/evidence/{evidenceId}` (success 200)
- CLI: `aws auditmanager get-evidence`
- boto3: `get_evidence` (client `auditmanager`)
- IAM actions: `auditmanager:GetEvidence`

Request (`GetEvidenceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |
| `controlSetId` | string | uri | yes | length 1..300; pattern `^[\w\W\s\S]*$` | The unique identifier for the control set. |
| `evidenceFolderId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the folder that the evidence is stored in. |
| `evidenceId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the evidence. |

Response (`GetEvidenceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `evidence` | [Evidence](shapes-1.md#evidence) | body |  | The evidence that the `GetEvidence` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEvidenceByEvidenceFolder`

- Gets all evidence from a specified evidence folder in Audit Manager.
- HTTP: `GET /assessments/{assessmentId}/controlSets/{controlSetId}/evidenceFolders/{evidenceFolderId}/evidence` (success 200)
- CLI: `aws auditmanager get-evidence-by-evidence-folder`
- boto3: `get_evidence_by_evidence_folder` (client `auditmanager`)
- IAM actions: `auditmanager:GetEvidenceByEvidenceFolder`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetEvidenceByEvidenceFolderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the assessment. |
| `controlSetId` | string | uri | yes | length 1..300; pattern `^[\w\W\s\S]*$` | The identifier for the control set. |
| `evidenceFolderId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the folder that the evidence is stored in. |
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Represents the maximum number of results on a page or for an API request call. |

Response (`GetEvidenceByEvidenceFolderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `evidence` | list<[Evidence](shapes-1.md#evidence)> | body |  | The list of evidence that the `GetEvidenceByEvidenceFolder` API returned. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEvidenceFileUploadUrl`

- Creates a presigned Amazon S3 URL that can be used to upload a file as manual evidence. For instructions on how to use this operation, see [Upload a file from your browser](https://docs.aws.amazon.com/audit-manager/latest/userguide/upload-evidence.html#how-to-upload-manual-evidence-files) in the Audit Manager User Guide.<br>The following restrictions apply to this operation:<br>- Maximum size of an individual evidence file: 100 MB<br>- Number of daily manual evidence uploads per control: 100<br>- Supported file formats: See [Supported file types for manual evidence](https://docs.aws.amazon.com/audit-manager/latest/userguide/upload-evidence.html#supported-manual-evidence-files) in the Audit Manager User Guide<br>For more information about Audit Manager service restrictions, see [Quotas and restrictions for Audit Manager](https://docs.aws.amazon.com/audit-manager/latest/userguide/service-quotas.html).
- HTTP: `GET /evidenceFileUploadUrl` (success 200)
- CLI: `aws auditmanager get-evidence-file-upload-url`
- boto3: `get_evidence_file_upload_url` (client `auditmanager`)
- IAM actions: `auditmanager:GetEvidenceFileUploadUrl`

Request (`GetEvidenceFileUploadUrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `fileName` | string | query `fileName` | yes | length 1..300; pattern `^[^\/]*$`; sensitive | The file that you want to upload. For a list of supported file formats, see [Supported file types for manual evidence](https://docs.aws.amazon.com/audit-manager/latest/userguide/upload-evidence.html#supported-manual-evidence-files) in the Audit Manager User Guide. |

Response (`GetEvidenceFileUploadUrlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `evidenceFileName` | string | body | length 1..2048; pattern `\S` | The name of the uploaded manual evidence file that the presigned URL was generated for. |
| `uploadUrl` | string | body | length 1..2048; pattern `\S` | The presigned URL that was generated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEvidenceFolder`

- Gets an evidence folder from a specified assessment in Audit Manager.
- HTTP: `GET /assessments/{assessmentId}/controlSets/{controlSetId}/evidenceFolders/{evidenceFolderId}` (success 200)
- CLI: `aws auditmanager get-evidence-folder`
- boto3: `get_evidence_folder` (client `auditmanager`)
- IAM actions: `auditmanager:GetEvidenceFolder`

Request (`GetEvidenceFolderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |
| `controlSetId` | string | uri | yes | length 1..300; pattern `^[\w\W\s\S]*$` | The unique identifier for the control set. |
| `evidenceFolderId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the folder that the evidence is stored in. |

Response (`GetEvidenceFolderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `evidenceFolder` | [AssessmentEvidenceFolder](shapes-1.md#assessmentevidencefolder) | body |  | The folder that the evidence is stored in. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEvidenceFoldersByAssessment`

- Gets the evidence folders from a specified assessment in Audit Manager.
- HTTP: `GET /assessments/{assessmentId}/evidenceFolders` (success 200)
- CLI: `aws auditmanager get-evidence-folders-by-assessment`
- boto3: `get_evidence_folders_by_assessment` (client `auditmanager`)
- IAM actions: `auditmanager:GetEvidenceFoldersByAssessment`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetEvidenceFoldersByAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Represents the maximum number of results on a page or for an API request call. |

Response (`GetEvidenceFoldersByAssessmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `evidenceFolders` | list<[AssessmentEvidenceFolder](shapes-1.md#assessmentevidencefolder)> | body |  | The list of evidence folders that the `GetEvidenceFoldersByAssessment` API returned. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEvidenceFoldersByAssessmentControl`

- Gets a list of evidence folders that are associated with a specified control in an Audit Manager assessment.
- HTTP: `GET /assessments/{assessmentId}/evidenceFolders-by-assessment-control/{controlSetId}/{controlId}` (success 200)
- CLI: `aws auditmanager get-evidence-folders-by-assessment-control`
- boto3: `get_evidence_folders_by_assessment_control` (client `auditmanager`)
- IAM actions: `auditmanager:GetEvidenceFoldersByAssessmentControl`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetEvidenceFoldersByAssessmentControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the assessment. |
| `controlSetId` | string | uri | yes | length 1..300; pattern `^[\w\W\s\S]*$` | The identifier for the control set. |
| `controlId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the control. |
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Represents the maximum number of results on a page or for an API request call. |

Response (`GetEvidenceFoldersByAssessmentControlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `evidenceFolders` | list<[AssessmentEvidenceFolder](shapes-1.md#assessmentevidencefolder)> | body |  | The list of evidence folders that the `GetEvidenceFoldersByAssessmentControl` API returned. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetInsights`

- Gets the latest analytics data for all your current active assessments.
- HTTP: `GET /insights` (success 200)
- CLI: `aws auditmanager get-insights`
- boto3: `get_insights` (client `auditmanager`)
- IAM actions: `auditmanager:GetInsights`

Request (`GetInsightsRequest`):

(no members)

Response (`GetInsightsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `insights` | [Insights](shapes-1.md#insights) | body |  | The analytics data that the `GetInsights` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception)

### `GetInsightsByAssessment`

- Gets the latest analytics data for a specific active assessment.
- HTTP: `GET /insights/assessments/{assessmentId}` (success 200)
- CLI: `aws auditmanager get-insights-by-assessment`
- boto3: `get_insights_by_assessment` (client `auditmanager`)
- IAM actions: `auditmanager:GetInsightsByAssessment`

Request (`GetInsightsByAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |

Response (`GetInsightsByAssessmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `insights` | [InsightsByAssessment](shapes-1.md#insightsbyassessment) | body |  | The assessment analytics data that the `GetInsightsByAssessment` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetOrganizationAdminAccount`

- Gets the name of the delegated Amazon Web Services administrator account for a specified organization.
- HTTP: `GET /account/organizationAdminAccount` (success 200)
- CLI: `aws auditmanager get-organization-admin-account`
- boto3: `get_organization_admin_account` (client `auditmanager`)
- IAM actions: `auditmanager:GetOrganizationAdminAccount`

Request (`GetOrganizationAdminAccountRequest`):

(no members)

Response (`GetOrganizationAdminAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `adminAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The identifier for the administrator account. |
| `organizationId` | string | body | length 12..34; pattern `^o-[a-z0-9]{10,32}$` | The identifier for the organization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServicesInScope`

- Gets a list of the Amazon Web Services services from which Audit Manager can collect evidence.<br>Audit Manager defines which Amazon Web Services services are in scope for an assessment. Audit Manager infers this scope by examining the assessment’s controls and their data sources, and then mapping this information to one or more of the corresponding Amazon Web Services services that are in this list.<br>Note:<br>For information about why it's no longer possible to specify services in scope manually, see [I can't edit the services in scope for my assessment](https://docs.aws.amazon.com/audit-manager/latest/userguide/evidence-collection-issues.html#unable-to-edit-services) in the Troubleshooting section of the Audit Manager user guide.
- HTTP: `GET /services` (success 200)
- CLI: `aws auditmanager get-services-in-scope`
- boto3: `get_services_in_scope` (client `auditmanager`)
- IAM actions: `auditmanager:GetServicesInScope`

Request (`GetServicesInScopeRequest`):

(no members)

Response (`GetServicesInScopeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceMetadata` | list<[ServiceMetadata](shapes-1.md#servicemetadata)> | body |  | The metadata that's associated with the Amazon Web Services service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSettings`

- Gets the settings for a specified Amazon Web Services account.
- HTTP: `GET /settings/{attribute}` (success 200)
- CLI: `aws auditmanager get-settings`
- boto3: `get_settings` (client `auditmanager`)
- IAM actions: `auditmanager:GetSettings`

Request (`GetSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `attribute` | [SettingAttribute](shapes-1.md#settingattribute) | uri | yes |  | The list of setting attribute enum values. |

Response (`GetSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `settings` | [Settings](shapes-1.md#settings) | body |  | The settings object that holds all supported Audit Manager settings. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception)

### `ListAssessmentControlInsightsByControlDomain`

- Lists the latest analytics data for controls within a specific control domain and a specific active assessment.<br>Note:<br>Control insights are listed only if the control belongs to the control domain and assessment that was specified. Moreover, the control must have collected evidence on the `lastUpdated` date of `controlInsightsByAssessment`. If neither of these conditions are met, no data is listed for that control.
- HTTP: `GET /insights/controls-by-assessment` (success 200)
- CLI: `aws auditmanager list-assessment-control-insights-by-control-domain`
- boto3: `list_assessment_control_insights_by_control_domain` (client `auditmanager`)
- IAM actions: `auditmanager:ListAssessmentControlInsightsByControlDomain`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAssessmentControlInsightsByControlDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `controlDomainId` | string | query `controlDomainId` | yes | length 13..2048; pattern `^arn:.*:controlcatalog:.*:.*:domain/.*\|UNCATEGORIZED\|^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the control domain.<br>Audit Manager supports the control domains that are provided by Amazon Web Services Control Catalog. For information about how to find a list of available control domains, see [`ListDomains`](https://docs.aws.amazon.com/controlcatalog/latest/APIReference/API_ListDomains.html) in the Amazon Web Services Control Catalog API Reference. |
| `assessmentId` | string | query `assessmentId` | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the active assessment. |
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Represents the maximum number of results on a page or for an API request call. |

Response (`ListAssessmentControlInsightsByControlDomainResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `controlInsightsByAssessment` | list<[ControlInsightsMetadataByAssessmentItem](shapes-1.md#controlinsightsmetadatabyassessmentitem)> | body |  | The assessment control analytics data that the `ListAssessmentControlInsightsByControlDomain` API returned. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAssessmentFrameworkShareRequests`

- Returns a list of sent or received share requests for custom frameworks in Audit Manager.
- HTTP: `GET /assessmentFrameworkShareRequests` (success 200)
- CLI: `aws auditmanager list-assessment-framework-share-requests`
- boto3: `list_assessment_framework_share_requests` (client `auditmanager`)
- IAM actions: `auditmanager:ListAssessmentFrameworkShareRequests`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAssessmentFrameworkShareRequestsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `requestType` | [ShareRequestType](shapes-1.md#sharerequesttype) | query `requestType` | yes |  | Specifies whether the share request is a sent request or a received request. |
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Represents the maximum number of results on a page or for an API request call. |

Response (`ListAssessmentFrameworkShareRequestsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assessmentFrameworkShareRequests` | list<[AssessmentFrameworkShareRequest](shapes-1.md#assessmentframeworksharerequest)> | body |  | The list of share requests that the `ListAssessmentFrameworkShareRequests` API returned. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAssessmentFrameworks`

- Returns a list of the frameworks that are available in the Audit Manager framework library.
- HTTP: `GET /assessmentFrameworks` (success 200)
- CLI: `aws auditmanager list-assessment-frameworks`
- boto3: `list_assessment_frameworks` (client `auditmanager`)
- IAM actions: `auditmanager:ListAssessmentFrameworks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAssessmentFrameworksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `frameworkType` | [FrameworkType](shapes-1.md#frameworktype) | query `frameworkType` | yes |  | The type of framework, such as a standard framework or a custom framework. |
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Represents the maximum number of results on a page or for an API request call. |

Response (`ListAssessmentFrameworksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `frameworkMetadataList` | list<[AssessmentFrameworkMetadata](shapes-1.md#assessmentframeworkmetadata)> | body |  | A list of metadata that the `ListAssessmentFrameworks` API returns for each framework. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAssessmentReports`

- Returns a list of assessment reports created in Audit Manager.
- HTTP: `GET /assessmentReports` (success 200)
- CLI: `aws auditmanager list-assessment-reports`
- boto3: `list_assessment_reports` (client `auditmanager`)
- IAM actions: `auditmanager:ListAssessmentReports`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAssessmentReportsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Represents the maximum number of results on a page or for an API request call. |

Response (`ListAssessmentReportsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assessmentReports` | list<[AssessmentReportMetadata](shapes-1.md#assessmentreportmetadata)> | body |  | The list of assessment reports that the `ListAssessmentReports` API returned. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAssessments`

- Returns a list of current and past assessments from Audit Manager.
- HTTP: `GET /assessments` (success 200)
- CLI: `aws auditmanager list-assessments`
- boto3: `list_assessments` (client `auditmanager`)
- IAM actions: `auditmanager:ListAssessments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAssessmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `status` | [AssessmentStatus](shapes-1.md#assessmentstatus) | query `status` | no |  | The current status of the assessment. |
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Represents the maximum number of results on a page or for an API request call. |

Response (`ListAssessmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assessmentMetadata` | list<[AssessmentMetadataItem](shapes-1.md#assessmentmetadataitem)> | body |  | The metadata that the `ListAssessments` API returns for each assessment. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListControlDomainInsights`

- Lists the latest analytics data for control domains across all of your active assessments.<br>Audit Manager supports the control domains that are provided by Amazon Web Services Control Catalog. For information about how to find a list of available control domains, see [`ListDomains`](https://docs.aws.amazon.com/controlcatalog/latest/APIReference/API_ListDomains.html) in the Amazon Web Services Control Catalog API Reference.<br>Note:<br>A control domain is listed only if at least one of the controls within that domain collected evidence on the `lastUpdated` date of `controlDomainInsights`. If this condition isn’t met, no data is listed for that control domain.
- HTTP: `GET /insights/control-domains` (success 200)
- CLI: `aws auditmanager list-control-domain-insights`
- boto3: `list_control_domain_insights` (client `auditmanager`)
- IAM actions: `auditmanager:ListControlDomainInsights`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListControlDomainInsightsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Represents the maximum number of results on a page or for an API request call. |

Response (`ListControlDomainInsightsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `controlDomainInsights` | list<[ControlDomainInsights](shapes-1.md#controldomaininsights)> | body |  | The control domain analytics data that the `ListControlDomainInsights` API returned. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListControlDomainInsightsByAssessment`

- Lists analytics data for control domains within a specified active assessment.<br>Audit Manager supports the control domains that are provided by Amazon Web Services Control Catalog. For information about how to find a list of available control domains, see [`ListDomains`](https://docs.aws.amazon.com/controlcatalog/latest/APIReference/API_ListDomains.html) in the Amazon Web Services Control Catalog API Reference.<br>Note:<br>A control domain is listed only if at least one of the controls within that domain collected evidence on the `lastUpdated` date of `controlDomainInsights`. If this condition isn’t met, no data is listed for that domain.
- HTTP: `GET /insights/control-domains-by-assessment` (success 200)
- CLI: `aws auditmanager list-control-domain-insights-by-assessment`
- boto3: `list_control_domain_insights_by_assessment` (client `auditmanager`)
- IAM actions: `auditmanager:ListControlDomainInsightsByAssessment`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListControlDomainInsightsByAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | query `assessmentId` | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the active assessment. |
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Represents the maximum number of results on a page or for an API request call. |

Response (`ListControlDomainInsightsByAssessmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `controlDomainInsights` | list<[ControlDomainInsights](shapes-1.md#controldomaininsights)> | body |  | The control domain analytics data that the `ListControlDomainInsightsByAssessment` API returned. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListControlInsightsByControlDomain`

- Lists the latest analytics data for controls within a specific control domain across all active assessments.<br>Note:<br>Control insights are listed only if the control belongs to the control domain that was specified and the control collected evidence on the `lastUpdated` date of `controlInsightsMetadata`. If neither of these conditions are met, no data is listed for that control.
- HTTP: `GET /insights/controls` (success 200)
- CLI: `aws auditmanager list-control-insights-by-control-domain`
- boto3: `list_control_insights_by_control_domain` (client `auditmanager`)
- IAM actions: `auditmanager:ListControlInsightsByControlDomain`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListControlInsightsByControlDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `controlDomainId` | string | query `controlDomainId` | yes | length 13..2048; pattern `^arn:.*:controlcatalog:.*:.*:domain/.*\|UNCATEGORIZED\|^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the control domain.<br>Audit Manager supports the control domains that are provided by Amazon Web Services Control Catalog. For information about how to find a list of available control domains, see [`ListDomains`](https://docs.aws.amazon.com/controlcatalog/latest/APIReference/API_ListDomains.html) in the Amazon Web Services Control Catalog API Reference. |
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Represents the maximum number of results on a page or for an API request call. |

Response (`ListControlInsightsByControlDomainResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `controlInsightsMetadata` | list<[ControlInsightsMetadataItem](shapes-1.md#controlinsightsmetadataitem)> | body |  | The control analytics data that the `ListControlInsightsByControlDomain` API returned. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListControls`

- Returns a list of controls from Audit Manager.
- HTTP: `GET /controls` (success 200)
- CLI: `aws auditmanager list-controls`
- boto3: `list_controls` (client `auditmanager`)
- IAM actions: `auditmanager:ListControls`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListControlsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `controlType` | [ControlType](shapes-1.md#controltype) | query `controlType` | yes |  | A filter that narrows the list of controls to a specific type. |
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results on a page or for an API request call. |
| `controlCatalogId` | string | query `controlCatalogId` | no | length 13..2048; pattern `^arn:.*:controlcatalog:.*\|UNCATEGORIZED$` | A filter that narrows the list of controls to a specific resource from the Amazon Web Services Control Catalog.<br>To use this parameter, specify the ARN of the Control Catalog resource. You can specify either a control domain, a control objective, or a common control. For information about how to find the ARNs for these resources, see [`ListDomains`](https://docs.aws.amazon.com/controlcatalog/latest/APIReference/API_ListDomains.html), [`ListObjectives`](https://docs.aws.amazon.com/controlcatalog/latest/APIReference/API_ListObjectives.html), and [`ListCommonControls`](https://docs.aws.amazon.com/controlcatalog/latest/APIReference/API_ListCommonControls.html).<br>Note:<br>You can only filter by one Control Catalog resource at a time. Specifying multiple resource ARNs isn’t currently supported. If you want to filter by more than one ARN, we recommend that you run the `ListControls` operation separately for each ARN.<br>Alternatively, specify `UNCATEGORIZED` to list controls that aren't mapped to a Control Catalog resource. For example, this operation might return a list of custom controls that don't belong to any control domain or control objective. |

Response (`ListControlsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `controlMetadataList` | list<[ControlMetadata](shapes-1.md#controlmetadata)> | body |  | A list of metadata that the `ListControls` API returns for each control. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListKeywordsForDataSource`

- Returns a list of keywords that are pre-mapped to the specified control data source.
- HTTP: `GET /dataSourceKeywords` (success 200)
- CLI: `aws auditmanager list-keywords-for-data-source`
- boto3: `list_keywords_for_data_source` (client `auditmanager`)
- IAM actions: `auditmanager:ListKeywordsForDataSource`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListKeywordsForDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `source` | [DataSourceType](shapes-1.md#datasourcetype) | query `source` | yes |  | The control mapping data source that the keywords apply to. |
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Represents the maximum number of results on a page or for an API request call. |

Response (`ListKeywordsForDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `keywords` | list<string> | body |  | The list of keywords for the control mapping source. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListNotifications`

- Returns a list of all Audit Manager notifications.
- HTTP: `GET /notifications` (success 200)
- CLI: `aws auditmanager list-notifications`
- boto3: `list_notifications` (client `auditmanager`)
- IAM actions: `auditmanager:ListNotifications`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListNotificationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Represents the maximum number of results on a page or for an API request call. |

Response (`ListNotificationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `notifications` | list<[Notification](shapes-1.md#notification)> | body |  | The returned list of notifications. |
| `nextToken` | string | body | length 1..1000; pattern `^[A-Za-z0-9+\/=]*$` | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns a list of tags for the specified resource in Audit Manager.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws auditmanager list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `auditmanager`)
- IAM actions: `auditmanager:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:.*:auditmanager:` | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..50 | The list of tags that the `ListTagsForResource` API returned. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `RegisterAccount`

- Enables Audit Manager for the specified Amazon Web Services account.
- HTTP: `POST /account/registerAccount` (success 200)
- CLI: `aws auditmanager register-account`
- boto3: `register_account` (client `auditmanager`)
- IAM actions: `auditmanager:RegisterAccount`

Request (`RegisterAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `kmsKey` | string | body | no | length 7..2048; pattern `^arn:.*:kms:.*\|DEFAULT$` | The KMS key details. |
| `delegatedAdminAccount` | string | body | no | length 12..12; pattern `^[0-9]{12}$` | The delegated administrator account for Audit Manager. |

Response (`RegisterAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [AccountStatus](shapes-1.md#accountstatus) | body |  | The status of the account registration request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RegisterOrganizationAdminAccount`

- Enables an Amazon Web Services account within the organization as the delegated administrator for Audit Manager.
- HTTP: `POST /account/registerOrganizationAdminAccount` (success 200)
- CLI: `aws auditmanager register-organization-admin-account`
- boto3: `register_organization_admin_account` (client `auditmanager`)
- IAM actions: `auditmanager:RegisterOrganizationAdminAccount`

Request (`RegisterOrganizationAdminAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `adminAccountId` | string | body | yes | length 12..12; pattern `^[0-9]{12}$` | The identifier for the delegated administrator account. |

Response (`RegisterOrganizationAdminAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `adminAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The identifier for the delegated administrator account. |
| `organizationId` | string | body | length 12..34; pattern `^o-[a-z0-9]{10,32}$` | The identifier for the organization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartAssessmentFrameworkShare`

- Creates a share request for a custom framework in Audit Manager.<br>The share request specifies a recipient and notifies them that a custom framework is available. Recipients have 120 days to accept or decline the request. If no action is taken, the share request expires.<br>When you create a share request, Audit Manager stores a snapshot of your custom framework in the US East (N. Virginia) Amazon Web Services Region. Audit Manager also stores a backup of the same snapshot in the US West (Oregon) Amazon Web Services Region.<br>Audit Manager deletes the snapshot and the backup snapshot when one of the following events occurs:<br>- The sender revokes the share request.<br>- The recipient declines the share request.<br>- The recipient encounters an error and doesn't successfully accept the share request.<br>- The share request expires before the recipient responds to the request.<br>When a sender [resends a share request](https://docs.aws.amazon.com/audit-manager/latest/userguide/framework-sharing.html#framework-sharing-resend), the snapshot is replaced with an updated version that corresponds with the latest version of the custom framework.<br>When a recipient accepts a share request, the snapshot is replicated into their Amazon Web Services account under the Amazon Web Services Region that was specified in the share request.<br>Important:<br>When you invoke the `StartAssessmentFrameworkShare` API, you are about to share a custom framework with another Amazon Web Services account. You may not share a custom framework that is derived from a standard framework if the standard framework is designated as not eligible for sharing by Amazon Web Services, unless you have obtained permission to do so from the owner of the standard framework. To learn more about which standard frameworks are eligible for sharing, see [Framework sharing eligibility](https://docs.aws.amazon.com/audit-manager/latest/userguide/share-custom-framework-concepts-and-terminology.html#eligibility) in the Audit Manager User Guide.
- HTTP: `POST /assessmentFrameworks/{frameworkId}/shareRequests` (success 200)
- CLI: `aws auditmanager start-assessment-framework-share`
- boto3: `start_assessment_framework_share` (client `auditmanager`)
- IAM actions: `auditmanager:StartAssessmentFrameworkShare`

Request (`StartAssessmentFrameworkShareRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `frameworkId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the custom framework to be shared. |
| `destinationAccount` | string | body | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account of the recipient. |
| `destinationRegion` | string | body | yes | pattern `^[a-z]{2}-[a-z]+-[0-9]{1}$` | The Amazon Web Services Region of the recipient. |
| `comment` | string | body | no | length 0..500; pattern `^[\w\W\s\S]*$` | An optional comment from the sender about the share request. |

Response (`StartAssessmentFrameworkShareResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assessmentFrameworkShareRequest` | [AssessmentFrameworkShareRequest](shapes-1.md#assessmentframeworksharerequest) | body |  | The share request that's created by the `StartAssessmentFrameworkShare` API. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Tags the specified resource in Audit Manager.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws auditmanager tag-resource`
- boto3: `tag_resource` (client `auditmanager`)
- IAM actions: `auditmanager:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:.*:auditmanager:` | The Amazon Resource Name (ARN) of the resource. |
| `tags` | map<string, string> | body | yes | length 0..50 | The tags that are associated with the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes a tag from a resource in Audit Manager.
- HTTP: `DELETE /tags/{resourceArn}` (success 200)
- CLI: `aws auditmanager untag-resource`
- boto3: `untag_resource` (client `auditmanager`)
- IAM actions: `auditmanager:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:.*:auditmanager:` | The Amazon Resource Name (ARN) of the specified resource. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | The name or key of the tag. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAssessment`

- Edits an Audit Manager assessment.
- HTTP: `PUT /assessments/{assessmentId}` (success 200)
- CLI: `aws auditmanager update-assessment`
- boto3: `update_assessment` (client `auditmanager`)
- IAM actions: `auditmanager:UpdateAssessment`

Request (`UpdateAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |
| `assessmentName` | string | body | no | length 1..300; pattern `^[^\\]*$`; sensitive | The name of the assessment to be updated. |
| `assessmentDescription` | string | body | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The description of the assessment. |
| `scope` | [Scope](shapes-1.md#scope) | body | yes | sensitive | The scope of the assessment. |
| `assessmentReportsDestination` | [AssessmentReportsDestination](shapes-1.md#assessmentreportsdestination) | body | no | sensitive | The assessment report storage destination for the assessment that's being updated. |
| `roles` | list<[Role](shapes-1.md#role)> | body | no | sensitive | The list of roles for the assessment. |

Response (`UpdateAssessmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assessment` | [Assessment](shapes-1.md#assessment) | body |  | The response object for the `UpdateAssessment` API. This is the name of the updated assessment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAssessmentControl`

- Updates a control within an assessment in Audit Manager.
- HTTP: `PUT /assessments/{assessmentId}/controlSets/{controlSetId}/controls/{controlId}` (success 200)
- CLI: `aws auditmanager update-assessment-control`
- boto3: `update_assessment_control` (client `auditmanager`)
- IAM actions: `auditmanager:UpdateAssessmentControl`

Request (`UpdateAssessmentControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |
| `controlSetId` | string | uri | yes | length 1..300; pattern `^[\w\W\s\S]*$` | The unique identifier for the control set. |
| `controlId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the control. |
| `controlStatus` | [ControlStatus](shapes-1.md#controlstatus) | body | no |  | The status of the control. |
| `commentBody` | string | body | no | length 0..500; pattern `^[\w\W\s\S]*$`; sensitive | The comment body text for the control. |

Response (`UpdateAssessmentControlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `control` | [AssessmentControl](shapes-1.md#assessmentcontrol) | body |  | The name of the updated control set that the `UpdateAssessmentControl` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAssessmentControlSetStatus`

- Updates the status of a control set in an Audit Manager assessment.
- HTTP: `PUT /assessments/{assessmentId}/controlSets/{controlSetId}/status` (success 200)
- CLI: `aws auditmanager update-assessment-control-set-status`
- boto3: `update_assessment_control_set_status` (client `auditmanager`)
- IAM actions: `auditmanager:UpdateAssessmentControlSetStatus`

Request (`UpdateAssessmentControlSetStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |
| `controlSetId` | string | uri | yes | length 0..2048; pattern `.*` | The unique identifier for the control set. |
| `status` | [ControlSetStatus](shapes-1.md#controlsetstatus) | body | yes |  | The status of the control set that's being updated. |
| `comment` | string | body | yes | length 0..350; pattern `^[\w\W\s\S]*$`; sensitive | The comment that's related to the status update. |

Response (`UpdateAssessmentControlSetStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `controlSet` | [AssessmentControlSet](shapes-1.md#assessmentcontrolset) | body |  | The name of the updated control set that the `UpdateAssessmentControlSetStatus` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAssessmentFramework`

- Updates a custom framework in Audit Manager.
- HTTP: `PUT /assessmentFrameworks/{frameworkId}` (success 200)
- CLI: `aws auditmanager update-assessment-framework`
- boto3: `update_assessment_framework` (client `auditmanager`)
- IAM actions: `auditmanager:UpdateAssessmentFramework`

Request (`UpdateAssessmentFrameworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `frameworkId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the framework. |
| `name` | string | body | yes | length 1..300; pattern `^[^\\]*$` | The name of the framework to be updated. |
| `description` | string | body | no | length 1..1000; pattern `^[\w\W\s\S]*$` | The description of the updated framework. |
| `complianceType` | string | body | no | length 0..100; pattern `^[\w\W\s\S]*$`; sensitive | The compliance type that the new custom framework supports, such as CIS or HIPAA. |
| `controlSets` | list<[UpdateAssessmentFrameworkControlSet](shapes-1.md#updateassessmentframeworkcontrolset)> | body | yes | length 1.. | The control sets that are associated with the framework.<br>Note:<br>The `Controls` object returns a partial response when called through Framework APIs. For a complete `Controls` object, use `GetControl`. |

Response (`UpdateAssessmentFrameworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `framework` | [Framework](shapes-1.md#framework) | body |  | The framework object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAssessmentFrameworkShare`

- Updates a share request for a custom framework in Audit Manager.
- HTTP: `PUT /assessmentFrameworkShareRequests/{requestId}` (success 200)
- CLI: `aws auditmanager update-assessment-framework-share`
- boto3: `update_assessment_framework_share` (client `auditmanager`)
- IAM actions: `auditmanager:UpdateAssessmentFrameworkShare`

Request (`UpdateAssessmentFrameworkShareRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `requestId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the share request. |
| `requestType` | [ShareRequestType](shapes-1.md#sharerequesttype) | body | yes |  | Specifies whether the share request is a sent request or a received request. |
| `action` | [ShareRequestAction](shapes-1.md#sharerequestaction) | body | yes |  | Specifies the update action for the share request. |

Response (`UpdateAssessmentFrameworkShareResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assessmentFrameworkShareRequest` | [AssessmentFrameworkShareRequest](shapes-1.md#assessmentframeworksharerequest) | body |  | The updated share request that's returned by the `UpdateAssessmentFrameworkShare` operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAssessmentStatus`

- Updates the status of an assessment in Audit Manager.
- HTTP: `PUT /assessments/{assessmentId}/status` (success 200)
- CLI: `aws auditmanager update-assessment-status`
- boto3: `update_assessment_status` (client `auditmanager`)
- IAM actions: `auditmanager:UpdateAssessmentStatus`

Request (`UpdateAssessmentStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier for the assessment. |
| `status` | [AssessmentStatus](shapes-1.md#assessmentstatus) | body | yes |  | The current status of the assessment. |

Response (`UpdateAssessmentStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assessment` | [Assessment](shapes-1.md#assessment) | body |  | The name of the updated assessment that the `UpdateAssessmentStatus` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateControl`

- Updates a custom control in Audit Manager.
- HTTP: `PUT /controls/{controlId}` (success 200)
- CLI: `aws auditmanager update-control`
- boto3: `update_control` (client `auditmanager`)
- IAM actions: `auditmanager:UpdateControl`

Request (`UpdateControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `controlId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the control. |
| `name` | string | body | yes | length 1..300; pattern `^[^\\]*$` | The name of the updated control. |
| `description` | string | body | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The optional description of the control. |
| `testingInformation` | string | body | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The steps that you should follow to determine if the control is met. |
| `actionPlanTitle` | string | body | no | length 0..300; pattern `^[\w\W\s\S]*$`; sensitive | The title of the action plan for remediating the control. |
| `actionPlanInstructions` | string | body | no | length 0..1000; pattern `^[\w\W\s\S]*$`; sensitive | The recommended actions to carry out if the control isn't fulfilled. |
| `controlMappingSources` | list<[ControlMappingSource](shapes-1.md#controlmappingsource)> | body | yes | length 1.. | The data mapping sources for the control. |

Response (`UpdateControlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `control` | [Control](shapes-1.md#control) | body |  | The name of the updated control set that the `UpdateControl` API returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auditmanager/service/2017-07-25/auditmanager-2017-07-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_auditmanager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/auditmanager/2017-07-25/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/auditmanager/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
