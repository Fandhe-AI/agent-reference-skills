---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeguru-security/service/2018-05-10/codeguru-security-2018-05-10.json
---

# Amazon CodeGuru Security data types (codeguru-security)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `codeguru-security`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeguru-security/service/2018-05-10/codeguru-security-2018-05-10.json#L1405-L1418 (shape `EncryptionConfig`, lines 1405-1418 of the model file, verbatim):

```json
    "com.amazonaws.codegurusecurity#EncryptionConfig": {
      "type": "structure",
      "members": {
        "kmsKeyArn": {
          "target": "com.amazonaws.codegurusecurity#KmsKeyArn",
          "traits": {
            "smithy.api#documentation": "<p>The KMS key ARN that is used for encryption. If an AWS-managed key is used for encryption, returns empty.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Information about the encryption configuration for an account. Required to call <code>UpdateAccountConfiguration</code>.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | string | yes |  | The identifier for the error. |
| `message` | string | yes |  | Description of the error. |
| `resourceId` | string | no |  | The identifier for the resource you don't have access to. |
| `resourceType` | string | no |  | The type of resource you don't have access to. |

### AccountFindingsMetric

- Kind: structure
- A summary of findings metrics for an account on a specified date.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `date` | timestamp | no |  | The date from which the findings metrics were retrieved. |
| `newFindings` | [FindingMetricsValuePerSeverity](shapes-1.md#findingmetricsvalueperseverity) | no |  | The number of new findings of each severity on the specified date. |
| `closedFindings` | [FindingMetricsValuePerSeverity](shapes-1.md#findingmetricsvalueperseverity) | no |  | The number of closed findings of each severity on the specified date. |
| `openFindings` | [FindingMetricsValuePerSeverity](shapes-1.md#findingmetricsvalueperseverity) | no |  | The number of open findings of each severity as of the specified date. |
| `meanTimeToClose` | [FindingMetricsValuePerSeverity](shapes-1.md#findingmetricsvalueperseverity) | no |  | The average time in days it takes to close findings of each severity as of a specified date. |

### AnalysisType

- Kind: enum

| Value | Description |
|---|---|
| `Security` |  |
| `All` |  |

### BatchGetFindingsError

- Kind: structure
- Contains information about the error that caused a finding to fail to be retrieved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanName` | string | yes | length 1..140; pattern `^[a-zA-Z0-9-_$:.]*$` | The name of the scan that generated the finding. |
| `findingId` | string | yes |  | The finding ID of the finding that was not fetched. |
| `errorCode` | [ErrorCode](shapes-1.md#errorcode) | yes |  | A code associated with the type of error. |
| `message` | string | yes |  | Describes the error. |

### CategoryWithFindingNum

- Kind: structure
- Information about a finding category with open findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `categoryName` | string | no |  | The name of the finding category. A finding category is determined by the detector that detected the finding. |
| `findingNumber` | integer | no |  | The number of open findings in the category. |

### CodeLine

- Kind: structure
- The line of code where a finding was detected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `number` | integer | no |  | The code line number. |
| `content` | string | no |  | The code that contains a vulnerability. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | string | yes |  | The identifier for the error. |
| `message` | string | yes |  | Description of the error. |
| `resourceId` | string | yes |  | The identifier for the service resource associated with the request. |
| `resourceType` | string | yes |  | The type of resource associated with the request. |

### EncryptionConfig

- Kind: structure
- Information about the encryption configuration for an account. Required to call `UpdateAccountConfiguration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyArn` | string | no | length 1..2048; pattern `^arn:aws:kms:[\S]+:[\d]{12}:key\/(([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})\|(mrk-[0-9a-zA-Z]{32}))$` | The KMS key ARN that is used for encryption. If an AWS-managed key is used for encryption, returns empty. |

### ErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `DUPLICATE_IDENTIFIER` |  |
| `ITEM_DOES_NOT_EXIST` |  |
| `INTERNAL_ERROR` |  |
| `INVALID_FINDING_ID` |  |
| `INVALID_SCAN_NAME` |  |

### FilePath

- Kind: structure
- Information about the location of security vulnerabilities that Amazon CodeGuru Security detected in your code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the file. |
| `path` | string | no |  | The path to the resource with the security vulnerability. |
| `startLine` | integer | no |  | The first line number of the code snippet where the security vulnerability appears in your code. |
| `endLine` | integer | no |  | The last line number of the code snippet where the security vulnerability appears in your code. |
| `codeSnippet` | list<[CodeLine](shapes-1.md#codeline)> | no |  | A list of `CodeLine` objects that describe where the security vulnerability appears in your code. |

### Finding

- Kind: structure
- Information about a finding that was detected in your code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createdAt` | timestamp | no |  | The time when the finding was created. |
| `description` | string | no |  | A description of the finding. |
| `generatorId` | string | no |  | The identifier for the component that generated a finding such as AmazonCodeGuruSecurity. |
| `id` | string | no |  | The identifier for a finding. |
| `updatedAt` | timestamp | no |  | The time when the finding was last updated. Findings are updated when you remediate them or when the finding code location changes. |
| `type` | string | no |  | The type of finding. |
| `status` | [Status](shapes-1.md#status) | no |  | The status of the finding. A finding status can be open or closed. |
| `resource` | [Resource](shapes-1.md#resource) | no |  | The resource where Amazon CodeGuru Security detected a finding. |
| `vulnerability` | [Vulnerability](shapes-1.md#vulnerability) | no |  | An object that describes the detected security vulnerability. |
| `severity` | [Severity](shapes-1.md#severity) | no |  | The severity of the finding. Severity can be critical, high, medium, low, or informational. For information on severity levels, see [Finding severity](https://docs.aws.amazon.com/codeguru/latest/security-ug/findings-overview.html#severity-distribution) in the Amazon CodeGuru Security User Guide. |
| `remediation` | [Remediation](shapes-1.md#remediation) | no |  | An object that contains the details about how to remediate a finding. |
| `title` | string | no |  | The title of the finding. |
| `detectorTags` | list<string> | no |  | One or more tags or categorizations that are associated with a detector. These tags are defined by type, programming language, or other classification such as maintainability or consistency. |
| `detectorId` | string | no |  | The identifier for the detector that detected the finding in your code. A detector is a defined rule based on industry standards and AWS best practices. |
| `detectorName` | string | no |  | The name of the detector that identified the security vulnerability in your code. |
| `ruleId` | string | no |  | The identifier for the rule that generated the finding. |

### FindingIdentifier

- Kind: structure
- An object that contains information about a finding and the scan that generated it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanName` | string | yes |  | The name of the scan that generated the finding. |
| `findingId` | string | yes |  | The identifier for a finding. |

### FindingMetricsValuePerSeverity

- Kind: structure
- A numeric value corresponding to the severity of a finding, such as the number of open findings or the average time it takes to close findings of a given severity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `info` | double | no |  | A numeric value corresponding to an informational finding. |
| `low` | double | no |  | A numeric value corresponding to a low severity finding. |
| `medium` | double | no |  | A numeric value corresponding to a medium severity finding. |
| `high` | double | no |  | A numeric value corresponding to a high severity finding. |
| `critical` | double | no |  | A numeric value corresponding to a critical finding. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The server encountered an internal error and is unable to complete the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | The internal error encountered by the server. |
| `message` | string | no |  | Description of the error. |

### MetricsSummary

- Kind: structure
- A summary of metrics for an account as of a specified date.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `date` | timestamp | no |  | The date from which the metrics summary information was retrieved. |
| `openFindings` | [FindingMetricsValuePerSeverity](shapes-1.md#findingmetricsvalueperseverity) | no |  | The number of open findings of each severity. |
| `categoriesWithMostFindings` | list<[CategoryWithFindingNum](shapes-1.md#categorywithfindingnum)> | no | length ..5 | A list of `CategoryWithFindingNum` objects for the top 5 finding categories with the most findings. |
| `scansWithMostOpenFindings` | list<[ScanNameWithFindingNum](shapes-1.md#scannamewithfindingnum)> | no | length ..3 | A list of `ScanNameWithFindingNum` objects for the top 3 scans with the most number of open findings. |
| `scansWithMostOpenCriticalFindings` | list<[ScanNameWithFindingNum](shapes-1.md#scannamewithfindingnum)> | no | length ..3 | A list of `ScanNameWithFindingNum` objects for the top 3 scans with the most number of open critical findings. |

### Recommendation

- Kind: structure
- Information about the recommended course of action to remediate a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The recommended course of action to remediate the finding. |
| `url` | string | no |  | The URL address to the recommendation for remediating the finding. |

### Remediation

- Kind: structure
- Information about how to remediate a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendation` | [Recommendation](shapes-1.md#recommendation) | no |  | An object that contains information about the recommended course of action to remediate a finding. |
| `suggestedFixes` | list<[SuggestedFix](shapes-1.md#suggestedfix)> | no |  | A list of `SuggestedFix` objects. Each object contains information about a suggested code fix to remediate the finding. |

### Resource

- Kind: structure
- Information about a resource that contains a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The `scanName` of the scan that was run on the resource. |
| `subResourceId` | string | no |  | The identifier for a section of the resource. |

### ResourceId

- Kind: union
- The identifier for a resource object that contains resources to scan. Specifying a codeArtifactId is required to create a scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeArtifactId` | string | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the code file uploaded to the resource object. Returned by `CreateUploadUrl` when you upload resources to be scanned. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource specified in the request was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | string | yes |  | The identifier for the error. |
| `message` | string | yes |  | Description of the error. |
| `resourceId` | string | yes |  | The identifier for the resource that was not found. |
| `resourceType` | string | yes |  | The type of resource that was not found. |

### ScanNameWithFindingNum

- Kind: structure
- Information about the number of findings generated by a scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanName` | string | no |  | The name of the scan. |
| `findingNumber` | integer | no |  | The number of findings generated by a scan. |

### ScanState

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Successful` |  |
| `Failed` |  |

### ScanSummary

- Kind: structure
- Information about a scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanState` | [ScanState](shapes-1.md#scanstate) | yes |  | The state of the scan. A scan can be `In Progress`, `Complete`, or `Failed`. |
| `createdAt` | timestamp | yes |  | The time when the scan was created. |
| `updatedAt` | timestamp | no |  | The time the scan was last updated. A scan is updated when it is re-run. |
| `scanName` | string | yes | length 1..140; pattern `^[a-zA-Z0-9-_$:.]*$` | The name of the scan. |
| `runId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the scan run. |
| `scanNameArn` | string | no | length 1..300; pattern `^arn:aws:codeguru-security:[\S]+:[\d]{12}:scans\/[a-zA-Z0-9-_$:.]*$` | The ARN for the scan name. |

### ScanType

- Kind: enum

| Value | Description |
|---|---|
| `Standard` |  |
| `Express` |  |

### Severity

- Kind: enum

| Value | Description |
|---|---|
| `Critical` |  |
| `High` |  |
| `Medium` |  |
| `Low` |  |
| `Info` |  |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `Closed` |  |
| `Open` |  |
| `All` |  |

### SuggestedFix

- Kind: structure
- Information about the suggested code fix to remediate a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no |  | A description of the suggested code fix and why it is being suggested. |
| `code` | string | no |  | The suggested code fix. If applicable, includes code patch to replace your source code. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | string | yes |  | The identifier for the error. |
| `message` | string | yes |  | Description of the error. |
| `serviceCode` | string | no |  | The identifier for the originating service. |
| `quotaCode` | string | no |  | The identifier for the originating quota. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the specified constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | string | yes |  | The identifier for the error. |
| `message` | string | yes |  | Description of the error. |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | The reason the request failed validation. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The field that caused the error, if applicable. |

### ValidationExceptionField

- Kind: structure
- Information about a validation exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the exception. |
| `message` | string | yes |  | Describes the exception. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `unknownOperation` |  |
| `cannotParse` |  |
| `fieldValidationFailed` |  |
| `other` |  |
| `lambdaCodeShaMisMatch` |  |

### Vulnerability

- Kind: structure
- Information about a security vulnerability that Amazon CodeGuru Security detected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `referenceUrls` | list<string> | no |  | One or more URL addresses that contain details about a vulnerability. |
| `relatedVulnerabilities` | list<string> | no |  | One or more vulnerabilities that are related to the vulnerability being described. |
| `id` | string | no |  | The identifier for the vulnerability. |
| `filePath` | [FilePath](shapes-1.md#filepath) | no |  | An object that describes the location of the detected security vulnerability in your code. |
| `itemCount` | integer | no | deprecated: This shape is not used. | The number of times the vulnerability appears in your code. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeguru-security/service/2018-05-10/codeguru-security-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `Vulnerability`: `itemCount` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This shape is not used.").

## Related

- [README](README.md)
