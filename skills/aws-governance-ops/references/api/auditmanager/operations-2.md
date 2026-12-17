---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auditmanager/service/2017-07-25/auditmanager-2017-07-25.json
---

# AWS Audit Manager operations (auditmanager) (part 2/2)

## Signature / Usage

Operations of `auditmanager` (sdkId `AuditManager`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateSettings`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /settings HTTP/1.1
```

## Options / Props

### `UpdateSettings`

- Updates Audit Manager settings for the current account.
- HTTP: `PUT /settings` (success 200)
- CLI: `aws auditmanager update-settings`
- boto3: `update_settings` (client `auditmanager`)
- IAM actions: `auditmanager:UpdateSettings`

Request (`UpdateSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `snsTopic` | string | body | no | length 4..2048; pattern `^arn:.*:sns:.*\|NONE$` | The Amazon Simple Notification Service (Amazon SNS) topic that Audit Manager sends notifications to. |
| `defaultAssessmentReportsDestination` | [AssessmentReportsDestination](shapes-1.md#assessmentreportsdestination) | body | no | sensitive | The default S3 destination bucket for storing assessment reports. |
| `defaultProcessOwners` | list<[Role](shapes-1.md#role)> | body | no | sensitive | A list of the default audit owners. |
| `kmsKey` | string | body | no | length 7..2048; pattern `^arn:.*:kms:.*\|DEFAULT$` | The KMS key details. |
| `evidenceFinderEnabled` | boolean | body | no |  | Specifies whether the evidence finder feature is enabled. Change this attribute to enable or disable evidence finder.<br>Important:<br>When you use this attribute to disable evidence finder, Audit Manager deletes the event data store that’s used to query your evidence data. As a result, you can’t re-enable evidence finder and use the feature again. Your only alternative is to [deregister](https://docs.aws.amazon.com/audit-manager/latest/APIReference/API_DeregisterAccount.html) and then [re-register](https://docs.aws.amazon.com/audit-manager/latest/APIReference/API_RegisterAccount.html) Audit Manager. |
| `deregistrationPolicy` | [DeregistrationPolicy](shapes-1.md#deregistrationpolicy) | body | no |  | The deregistration policy for your Audit Manager data. You can use this attribute to determine how your data is handled when you deregister Audit Manager. |
| `defaultExportDestination` | [DefaultExportDestination](shapes-1.md#defaultexportdestination) | body | no |  | The default S3 destination bucket for storing evidence finder exports. |

Response (`UpdateSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `settings` | [Settings](shapes-1.md#settings) | body |  | The current list of settings. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ValidateAssessmentReportIntegrity`

- Validates the integrity of an assessment report in Audit Manager.
- HTTP: `POST /assessmentReports/integrity` (success 200)
- CLI: `aws auditmanager validate-assessment-report-integrity`
- boto3: `validate_assessment_report_integrity` (client `auditmanager`)
- IAM actions: `auditmanager:ValidateAssessmentReportIntegrity`

Request (`ValidateAssessmentReportIntegrityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `s3RelativePath` | string | body | yes | length 1..1024; pattern `^(S\|s)3:\/\/[a-zA-Z0-9\-\.\(\)\'\*\_\!\=\+\@\:\s\,\?\/]+$` | The relative path of the Amazon S3 bucket that the assessment report is stored in. |

Response (`ValidateAssessmentReportIntegrityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `signatureValid` | boolean | body |  | Specifies whether the signature key is valid. |
| `signatureAlgorithm` | string | body | length 0..2048; pattern `.*` | The signature algorithm that's used to code sign the assessment report file. |
| `signatureDateTime` | string | body | length 0..2048; pattern `.*` | The date and time signature that specifies when the assessment report was created. |
| `signatureKeyId` | string | body | length 0..2048; pattern `.*` | The unique identifier for the validation signature key. |
| `validationErrors` | list<string> | body |  | Represents any errors that occurred when validating the assessment report. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auditmanager/service/2017-07-25/auditmanager-2017-07-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_auditmanager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/auditmanager/2017-07-25/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/auditmanager/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
