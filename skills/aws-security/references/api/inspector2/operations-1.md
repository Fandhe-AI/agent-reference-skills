---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/inspector2/service/2020-06-08/inspector2-2020-06-08.json
---

# Inspector2 operations (inspector2) (part 1/2)

## Signature / Usage

Operations of `inspector2` (sdkId `Inspector2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssociateMember`

- Associates an Amazon Web Services account with an Amazon Inspector delegated administrator. An HTTP 200 response indicates the association was successfully started, but doesn’t indicate whether it was completed. You can check if the association completed by using [ListMembers](https://docs.aws.amazon.com/inspector/v2/APIReference/API_ListMembers.html) for multiple accounts or [GetMembers](https://docs.aws.amazon.com/inspector/v2/APIReference/API_GetMember.html) for a single account.
- HTTP: `POST /members/associate` (success 200)
- CLI: `aws inspector2 associate-member`
- boto3: `associate_member` (client `inspector2`)
- IAM actions: `inspector2:AssociateMember`

Request (`AssociateMemberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | body | yes | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the member account to be associated. |

Response (`AssociateMemberResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | body | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the successfully associated member account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `BatchAssociateCodeSecurityScanConfiguration`

- Associates multiple code repositories with an Amazon Inspector code security scan configuration.
- HTTP: `POST /codesecurity/scan-configuration/batch/associate` (success 200)
- CLI: `aws inspector2 batch-associate-code-security-scan-configuration`
- boto3: `batch_associate_code_security_scan_configuration` (client `inspector2`)
- IAM actions: `inspector2:BatchAssociateCodeSecurityScanConfiguration`

Request (`BatchAssociateCodeSecurityScanConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `associateConfigurationRequests` | list<[AssociateConfigurationRequest](shapes-1.md#associateconfigurationrequest)> | body | yes | length 1..25 | A list of code repositories to associate with the specified scan configuration. |

Response (`BatchAssociateCodeSecurityScanConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `failedAssociations` | list<[FailedAssociationResult](shapes-1.md#failedassociationresult)> | body |  | Details of any code repositories that failed to be associated with the scan configuration. |
| `successfulAssociations` | list<[SuccessfulAssociationResult](shapes-3.md#successfulassociationresult)> | body |  | Details of code repositories that were successfully associated with the scan configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `BatchDisassociateCodeSecurityScanConfiguration`

- Disassociates multiple code repositories from an Amazon Inspector code security scan configuration.
- HTTP: `POST /codesecurity/scan-configuration/batch/disassociate` (success 200)
- CLI: `aws inspector2 batch-disassociate-code-security-scan-configuration`
- boto3: `batch_disassociate_code_security_scan_configuration` (client `inspector2`)
- IAM actions: `inspector2:BatchDisassociateCodeSecurityScanConfiguration`

Request (`BatchDisassociateCodeSecurityScanConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `disassociateConfigurationRequests` | list<[DisassociateConfigurationRequest](shapes-1.md#disassociateconfigurationrequest)> | body | yes | length 1..25 | A list of code repositories to disassociate from the specified scan configuration. |

Response (`BatchDisassociateCodeSecurityScanConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `failedAssociations` | list<[FailedAssociationResult](shapes-1.md#failedassociationresult)> | body |  | Details of any code repositories that failed to be disassociated from the scan configuration. |
| `successfulAssociations` | list<[SuccessfulAssociationResult](shapes-3.md#successfulassociationresult)> | body |  | Details of code repositories that were successfully disassociated from the scan configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `BatchGetAccountStatus`

- Retrieves the Amazon Inspector status of multiple Amazon Web Services accounts within your environment.
- HTTP: `POST /status/batch/get` (success 200)
- CLI: `aws inspector2 batch-get-account-status`
- boto3: `batch_get_account_status` (client `inspector2`)
- IAM actions: `inspector2:BatchGetAccountStatus`

Request (`BatchGetAccountStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountIds` | list<string> | body | no | length 0..100 | The 12-digit Amazon Web Services account IDs of the accounts to retrieve Amazon Inspector status for. |

Response (`BatchGetAccountStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accounts` | list<[AccountState](shapes-2.md#accountstate)> | body | length 0..100 | An array of objects that provide details on the status of Amazon Inspector for each of the requested accounts. |
| `failedAccounts` | list<[FailedAccount](shapes-2.md#failedaccount)> | body | length 0..100 | An array of objects detailing any accounts that failed to enable Amazon Inspector and why. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `BatchGetCodeSnippet`

- Retrieves code snippets from findings that Amazon Inspector detected code vulnerabilities in.
- HTTP: `POST /codesnippet/batchget` (success 200)
- CLI: `aws inspector2 batch-get-code-snippet`
- boto3: `batch_get_code_snippet` (client `inspector2`)
- IAM actions: `inspector2:BatchGetCodeSnippet`

Request (`BatchGetCodeSnippetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `findingArns` | list<string> | body | yes | length 1..10 | An array of finding ARNs for the findings you want to retrieve code snippets from. |

Response (`BatchGetCodeSnippetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeSnippetResults` | list<[CodeSnippetResult](shapes-3.md#codesnippetresult)> | body |  | The retrieved code snippets associated with the provided finding ARNs. |
| `errors` | list<[CodeSnippetError](shapes-1.md#codesnippeterror)> | body |  | Any errors Amazon Inspector encountered while trying to retrieve the requested code snippets. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `BatchGetFindingDetails`

- Gets vulnerability details for findings.
- HTTP: `POST /findings/details/batch/get` (success 200)
- CLI: `aws inspector2 batch-get-finding-details`
- boto3: `batch_get_finding_details` (client `inspector2`)
- IAM actions: `inspector2:BatchGetFindingDetails`

Request (`BatchGetFindingDetailsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `findingArns` | list<string> | body | yes | length 1..10 | A list of finding ARNs. |

Response (`BatchGetFindingDetailsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findingDetails` | list<[FindingDetail](shapes-1.md#findingdetail)> | body | length 0.. | A finding's vulnerability details. |
| `errors` | list<[FindingDetailsError](shapes-1.md#findingdetailserror)> | body |  | Error information for findings that details could not be returned for. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `BatchGetFindingDetails`, lines 2128-2181 of the model file, verbatim): Sample BatchGetFindingDetails Call

```json
          {
            "title": "Sample BatchGetFindingDetails Call",
            "input": {
              "findingArns": [
                "arn:aws:inspector2:eu-west-1:123456789012:finding/78b88cc9aa1d78b6e14fde90d774dde7",
                "arn:aws:inspector2:eu-west-1:111111111111:finding/78b88cc9aa1d78b6e14fde90d874dde7"
              ]
            },
            "output": {
              "findingDetails": [
                {
                  "findingArn": "arn:aws:inspector2:eu-west-1:123456789012:finding/78b88cc9aa1d78b6e14fde90d774dde7",
                  "cisaData": {
                    "dateAdded": 1688580990,
                    "dateDue": 1688580999,
                    "action": "For all affected software assets for which updates exist, the only acceptable remediation actions are: 1) Apply updates; OR 2) remove affected assets from agency networks."
                  },
                  "riskScore": 66,
                  "evidences": [
                    {
                      "evidenceRule": "Historically Linked to Penetration Testing Tools",
                      "evidenceDetail": "2 sightings on 1 source",
                      "severity": "Low"
                    }
                  ],
                  "ttps": [
                    "TA0001",
                    "TA0002"
                  ],
                  "tools": [
                    "Metasploit"
                  ],
                  "exploitObserved": {
                    "lastSeen": 1688580990,
                    "firstSeen": 1688580800
                  },
                  "referenceUrls": [
                    "https://nvd.nist.gov/vuln/detail/CVE-2019-20367"
                  ],
                  "cwes": [
                    "cwe-1234"
                  ],
                  "epssScore": 0.85
                }
              ],
              "errors": [
                {
                  "findingArn": "arn:aws:inspector2:eu-west-1:111111111111:finding/78b88cc9aa1d78b6e14fde90d874dde7",
                  "errorCode": "ACCESS_DENIED",
                  "errorMessage": "You don't have permission to access this finding"
                }
              ]
            }
          }
```

### `BatchGetFreeTrialInfo`

- Gets free trial status for multiple Amazon Web Services accounts.
- HTTP: `POST /freetrialinfo/batchget` (success 200)
- CLI: `aws inspector2 batch-get-free-trial-info`
- boto3: `batch_get_free_trial_info` (client `inspector2`)
- IAM actions: `inspector2:BatchGetFreeTrialInfo`

Request (`BatchGetFreeTrialInfoRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountIds` | list<string> | body | yes | length 1..100 | The account IDs to get free trial status for. |

Response (`BatchGetFreeTrialInfoResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accounts` | list<[FreeTrialAccountInfo](shapes-1.md#freetrialaccountinfo)> | body |  | An array of objects that provide Amazon Inspector free trial details for each of the requested accounts. |
| `failedAccounts` | list<[FreeTrialInfoError](shapes-1.md#freetrialinfoerror)> | body |  | An array of objects detailing any accounts that free trial data could not be returned for. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `BatchGetMemberEc2DeepInspectionStatus`

- Retrieves Amazon Inspector deep inspection activation status of multiple member accounts within your organization. You must be the delegated administrator of an organization in Amazon Inspector to use this API.
- HTTP: `POST /ec2deepinspectionstatus/member/batch/get` (success 200)
- CLI: `aws inspector2 batch-get-member-ec2-deep-inspection-status`
- boto3: `batch_get_member_ec2_deep_inspection_status` (client `inspector2`)
- IAM actions: `inspector2:BatchGetMemberEc2DeepInspectionStatus`

Request (`BatchGetMemberEc2DeepInspectionStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountIds` | list<string> | body | no | length 0..100 | The unique identifiers for the Amazon Web Services accounts to retrieve Amazon Inspector deep inspection activation status for. |

Response (`BatchGetMemberEc2DeepInspectionStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<[MemberAccountEc2DeepInspectionStatusState](shapes-2.md#memberaccountec2deepinspectionstatusstate)> | body | length 0..100 | An array of objects that provide details on the activation status of Amazon Inspector deep inspection for each of the requested accounts. |
| `failedAccountIds` | list<[FailedMemberAccountEc2DeepInspectionStatusState](shapes-1.md#failedmemberaccountec2deepinspectionstatusstate)> | body | length 0..100 | An array of objects that provide details on any accounts that failed to activate Amazon Inspector deep inspection and why. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `BatchUpdateMemberEc2DeepInspectionStatus`

- Activates or deactivates Amazon Inspector deep inspection for the provided member accounts in your organization. You must be the delegated administrator of an organization in Amazon Inspector to use this API.
- HTTP: `POST /ec2deepinspectionstatus/member/batch/update` (success 200)
- CLI: `aws inspector2 batch-update-member-ec2-deep-inspection-status`
- boto3: `batch_update_member_ec2_deep_inspection_status` (client `inspector2`)
- IAM actions: `inspector2:BatchUpdateMemberEc2DeepInspectionStatus`

Request (`BatchUpdateMemberEc2DeepInspectionStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountIds` | list<[MemberAccountEc2DeepInspectionStatus](shapes-2.md#memberaccountec2deepinspectionstatus)> | body | yes | length 0..100 | The unique identifiers for the Amazon Web Services accounts to change Amazon Inspector deep inspection status for. |

Response (`BatchUpdateMemberEc2DeepInspectionStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<[MemberAccountEc2DeepInspectionStatusState](shapes-2.md#memberaccountec2deepinspectionstatusstate)> | body | length 0..100 | An array of objects that provide details for each of the accounts that Amazon Inspector deep inspection status was successfully changed for. |
| `failedAccountIds` | list<[FailedMemberAccountEc2DeepInspectionStatusState](shapes-1.md#failedmemberaccountec2deepinspectionstatusstate)> | body | length 0..100 | An array of objects that provide details for each of the accounts that Amazon Inspector deep inspection status could not be successfully changed for. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CancelFindingsReport`

- Cancels the given findings report.
- HTTP: `POST /reporting/cancel` (success 200)
- CLI: `aws inspector2 cancel-findings-report`
- boto3: `cancel_findings_report` (client `inspector2`)
- IAM actions: `inspector2:CancelFindingsReport`

Request (`CancelFindingsReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | body | yes | pattern `\b[a-f0-9]{8}\b-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-\b[a-f0-9]{12}\b` | The ID of the report to be canceled. |

Response (`CancelFindingsReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | body | pattern `\b[a-f0-9]{8}\b-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-\b[a-f0-9]{12}\b` | The ID of the canceled report. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CancelSbomExport`

- Cancels a software bill of materials (SBOM) report.
- HTTP: `POST /sbomexport/cancel` (success 200)
- CLI: `aws inspector2 cancel-sbom-export`
- boto3: `cancel_sbom_export` (client `inspector2`)
- IAM actions: `inspector2:CancelSbomExport`
- Idempotent

Request (`CancelSbomExportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | body | yes | pattern `\b[a-f0-9]{8}\b-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-\b[a-f0-9]{12}\b` | The report ID of the SBOM export to cancel. |

Response (`CancelSbomExportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | body | pattern `\b[a-f0-9]{8}\b-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-\b[a-f0-9]{12}\b` | The report ID of the canceled SBOM export. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateCisScanConfiguration`

- Creates a CIS scan configuration.
- HTTP: `POST /cis/scan-configuration/create` (success 200)
- CLI: `aws inspector2 create-cis-scan-configuration`
- boto3: `create_cis_scan_configuration` (client `inspector2`)
- IAM actions: `inspector2:CreateCisScanConfiguration`, `inspector2:TagResource`

Request (`CreateCisScanConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanName` | string | body | yes | length 1..128 | The scan name for the CIS scan configuration. |
| `securityLevel` | [CisSecurityLevel](shapes-1.md#cissecuritylevel) | body | yes |  | The security level for the CIS scan configuration. Security level refers to the Benchmark levels that CIS assigns to a profile. |
| `schedule` | [Schedule](shapes-3.md#schedule) | body | yes |  | The schedule for the CIS scan configuration. |
| `targets` | [CreateCisTargets](shapes-1.md#createcistargets) | body | yes |  | The targets for the CIS scan configuration. |
| `tags` | map<string, string> | body | no |  | The tags for the CIS scan configuration. |

Response (`CreateCisScanConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanConfigurationArn` | string | body | pattern `^arn:aws(-us-gov\|-cn)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-[0-9]{1}:[0-9]{12}:owner/(o-[a-z0-9]+\|[0-9]{12})/cis-configuration/[0-9a-fA-F-]+$` | The scan configuration ARN for the CIS scan configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateCisScanConfiguration`, lines 6570-6597 of the model file, verbatim): Sample CreateCisScanConfiguration Call

```json
          {
            "title": "Sample CreateCisScanConfiguration Call",
            "input": {
              "scanName": "sample",
              "securityLevel": "LEVEL_1",
              "schedule": {
                "daily": {
                  "startTime": {
                    "timeOfDay": "12:34",
                    "timezone": "UTC"
                  }
                }
              },
              "targets": {
                "accountIds": [
                  "SELF"
                ],
                "targetResourceTags": {
                  "key": [
                    "value"
                  ]
                }
              }
            },
            "output": {
              "scanConfigurationArn": "arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-configuration/624b746d-e080-44ae-8c1d-48e653365a38"
            }
          }
```

### `CreateCodeSecurityIntegration`

- Creates a code security integration with a source code repository provider.<br>After calling the `CreateCodeSecurityIntegration` operation, you complete authentication and authorization with your provider. Next you call the `UpdateCodeSecurityIntegration` operation to provide the `details` to complete the integration setup
- HTTP: `POST /codesecurity/integration/create` (success 200)
- CLI: `aws inspector2 create-code-security-integration`
- boto3: `create_code_security_integration` (client `inspector2`)
- IAM actions: `inspector2:CreateCodeSecurityIntegration`, `inspector2:TagResource`

Request (`CreateCodeSecurityIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..60; pattern `^[a-zA-Z0-9-_$:.]*$` | The name of the code security integration. |
| `type` | [IntegrationType](shapes-2.md#integrationtype) | body | yes |  | The type of repository provider for the integration. |
| `details` | [CreateIntegrationDetail](shapes-1.md#createintegrationdetail) | body | no |  | The integration details specific to the repository provider type. |
| `tags` | map<string, string> | body | no |  | The tags to apply to the code security integration. |

Response (`CreateCodeSecurityIntegrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integrationArn` | string | body | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the created code security integration. |
| `status` | [IntegrationStatus](shapes-2.md#integrationstatus) | body |  | The current status of the code security integration. |
| `authorizationUrl` | string | body | sensitive | The URL used to authorize the integration with the repository provider. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateCodeSecurityScanConfiguration`

- Creates a scan configuration for code security scanning.
- HTTP: `POST /codesecurity/scan-configuration/create` (success 200)
- CLI: `aws inspector2 create-code-security-scan-configuration`
- boto3: `create_code_security_scan_configuration` (client `inspector2`)
- IAM actions: `inspector2:CreateCodeSecurityScanConfiguration`, `inspector2:TagResource`

Request (`CreateCodeSecurityScanConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..60; pattern `^[a-zA-Z0-9-_$:.]*$` | The name of the scan configuration. |
| `level` | [ConfigurationLevel](shapes-1.md#configurationlevel) | body | yes |  | The security level for the scan configuration. |
| `configuration` | [CodeSecurityScanConfiguration](shapes-2.md#codesecurityscanconfiguration) | body | yes |  | The configuration settings for the code security scan. |
| `scopeSettings` | [ScopeSettings](shapes-2.md#scopesettings) | body | no |  | The scope settings that define which repositories will be scanned. Include this parameter to create a default scan configuration. Otherwise Amazon Inspector creates a general scan configuration.<br>A default scan configuration automatically applies to all existing and future projects imported into Amazon Inspector. Use the `BatchAssociateCodeSecurityScanConfiguration` operation to associate a general scan configuration with projects. |
| `tags` | map<string, string> | body | no |  | The tags to apply to the scan configuration. |

Response (`CreateCodeSecurityScanConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanConfigurationArn` | string | body | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/codesecurity-configuration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the created scan configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateConnector`

- Creates a connector that links an external cloud provider to Amazon Inspector for vulnerability scanning.
- HTTP: `POST /connector/create` (success 200)
- CLI: `aws inspector2 create-connector`
- boto3: `create_connector` (client `inspector2`)
- IAM actions: `inspector2:CreateConnector`, `inspector2:TagResource`

Request (`CreateConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error. |
| `name` | string | body | yes | length 1..50; pattern `^[\p{L}\p{N}_-]+$` | The name of the connector. |
| `provider` | [ConnectorCloudProvider](shapes-1.md#connectorcloudprovider) | body | yes |  | The cloud provider for the connector. |
| `description` | string | body | no | length 0..200; pattern `^[^\p{C}]*$` | A description of the connector. |
| `providerDetail` | [ProviderDetailCreate](shapes-2.md#providerdetailcreate) | body | yes |  | The provider-specific configuration details for the connector. |
| `tags` | map<string, string> | body | no | length ..50 | The tags to apply to the connector. |

Response (`CreateConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorArn` | string | body | length 1..256; pattern `^arn:aws(-[a-z]+)*:inspector2:[a-z0-9-]+:[0-9]{12}:connector/([a-f0-9-]+\|aws-service-connector/.+/[a-f0-9-]+)$` | The Amazon Resource Name (ARN) of the created connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateConnector`, lines 6907-6938 of the model file, verbatim): Create an Azure customer-managed connector for VM scanning at SUBSCRIPTION scope

```json
          {
            "title": "Create an Azure customer-managed connector for VM scanning at SUBSCRIPTION scope",
            "input": {
              "name": "my-azure-connector",
              "description": "Azure subscription scanner",
              "provider": "AZURE",
              "providerDetail": {
                "azure": {
                  "awsConfigConnectorArn": "arn:aws:config:us-east-1:123456789012:connector/azure/a7bc5463-04ce-4b52-901e-f26f7292a4a7/2fbed4bd-5b95-4947-a751-8defc76ecdae",
                  "scopeConfiguration": {
                    "vmScanning": {
                      "scopeType": "SUBSCRIPTION",
                      "scopeValues": [
                        "552802f5-1492-4184-bbae-7291c9939b16"
                      ]
                    }
                  },
                  "azureRegions": [
                    "eastus"
                  ],
                  "autoInstallVMScanner": true
                }
              },
              "tags": {
                "env": "prod",
                "owner": "security-team"
              }
            },
            "output": {
              "connectorArn": "arn:aws:inspector2:us-east-1:123456789012:connector/6ccf8549-b52b-57ca-bf52-a2266da3c53a"
            }
          }
```

### `CreateFilter`

- Creates a filter resource using specified filter criteria. When the filter action is set to `SUPPRESS` this action creates a suppression rule.
- HTTP: `POST /filters/create` (success 200)
- CLI: `aws inspector2 create-filter`
- boto3: `create_filter` (client `inspector2`)
- IAM actions: `inspector2:CreateFilter`, `inspector2:TagResource`

Request (`CreateFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `action` | string | body | yes |  | Defines the action that is to be applied to the findings that match the filter. |
| `description` | string | body | no | length 1..512 | A description of the filter. |
| `filterCriteria` | [FilterCriteria](shapes-3.md#filtercriteria) | body | yes |  | Defines the criteria to be used in the filter for querying findings. |
| `name` | string | body | yes | length 1..128 | The name of the filter. Minimum length of 3. Maximum length of 64. Valid characters include alphanumeric characters, dot (.), underscore (\_), and dash (-). Spaces are not allowed. |
| `tags` | map<string, string> | body | no |  | A list of tags for the filter. |
| `reason` | string | body | no | length 1..512 | The reason for creating the filter. |

Response (`CreateFilterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..128 | The Amazon Resource Number (ARN) of the successfully created filter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateFindingsReport`

- Creates a finding report. By default only `ACTIVE` findings are returned in the report. To see `SUPRESSED` or `CLOSED` findings you must specify a value for the `findingStatus` filter criteria.
- HTTP: `POST /reporting/create` (success 200)
- CLI: `aws inspector2 create-findings-report`
- boto3: `create_findings_report` (client `inspector2`)
- IAM actions: `inspector2:CreateFindingsReport`

Request (`CreateFindingsReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filterCriteria` | [FilterCriteria](shapes-3.md#filtercriteria) | body | no |  | The filter criteria to apply to the results of the finding report. |
| `reportFormat` | string | body | yes |  | The format to generate the report in. |
| `s3Destination` | [Destination](shapes-1.md#destination) | body | yes |  | The Amazon S3 export destination for the report. |

Response (`CreateFindingsReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | body | pattern `\b[a-f0-9]{8}\b-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-\b[a-f0-9]{12}\b` | The ID of the report. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateSbomExport`

- Creates a software bill of materials (SBOM) report.
- HTTP: `POST /sbomexport/create` (success 200)
- CLI: `aws inspector2 create-sbom-export`
- boto3: `create_sbom_export` (client `inspector2`)
- IAM actions: `inspector2:CreateSbomExport`
- Idempotent

Request (`CreateSbomExportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceFilterCriteria` | [ResourceFilterCriteria](shapes-2.md#resourcefiltercriteria) | body | no |  | The resource filter criteria for the software bill of materials (SBOM) report. |
| `reportFormat` | string | body | yes |  | The output format for the software bill of materials (SBOM) report. |
| `s3Destination` | [Destination](shapes-1.md#destination) | body | yes |  | Contains details of the Amazon S3 bucket and KMS key used to export findings. |

Response (`CreateSbomExportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | body | pattern `\b[a-f0-9]{8}\b-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-\b[a-f0-9]{12}\b` | The report ID for the software bill of materials (SBOM) report. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteCisScanConfiguration`

- Deletes a CIS scan configuration.
- HTTP: `POST /cis/scan-configuration/delete` (success 200)
- CLI: `aws inspector2 delete-cis-scan-configuration`
- boto3: `delete_cis_scan_configuration` (client `inspector2`)
- IAM actions: `inspector2:DeleteCisScanConfiguration`

Request (`DeleteCisScanConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanConfigurationArn` | string | body | yes | pattern `^arn:aws(-us-gov\|-cn)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-[0-9]{1}:[0-9]{12}:owner/(o-[a-z0-9]+\|[0-9]{12})/cis-configuration/[0-9a-fA-F-]+$` | The ARN of the CIS scan configuration. |

Response (`DeleteCisScanConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanConfigurationArn` | string | body | pattern `^arn:aws(-us-gov\|-cn)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-[0-9]{1}:[0-9]{12}:owner/(o-[a-z0-9]+\|[0-9]{12})/cis-configuration/[0-9a-fA-F-]+$` | The ARN of the CIS scan configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteCisScanConfiguration`, lines 7761-7769 of the model file, verbatim): Sample DeleteCisScanConfiguration Call

```json
          {
            "title": "Sample DeleteCisScanConfiguration Call",
            "input": {
              "scanConfigurationArn": "arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-configuration/624b746d-e080-44ae-8c1d-48e653365a38"
            },
            "output": {
              "scanConfigurationArn": "arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-configuration/624b746d-e080-44ae-8c1d-48e653365a38"
            }
          }
```

### `DeleteCodeSecurityIntegration`

- Deletes a code security integration.
- HTTP: `POST /codesecurity/integration/delete` (success 200)
- CLI: `aws inspector2 delete-code-security-integration`
- boto3: `delete_code_security_integration` (client `inspector2`)
- IAM actions: `inspector2:DeleteCodeSecurityIntegration`

Request (`DeleteCodeSecurityIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `integrationArn` | string | body | yes | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the code security integration to delete. |

Response (`DeleteCodeSecurityIntegrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integrationArn` | string | body | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the deleted code security integration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteCodeSecurityScanConfiguration`

- Deletes a code security scan configuration.
- HTTP: `POST /codesecurity/scan-configuration/delete` (success 200)
- CLI: `aws inspector2 delete-code-security-scan-configuration`
- boto3: `delete_code_security_scan_configuration` (client `inspector2`)
- IAM actions: `inspector2:DeleteCodeSecurityScanConfiguration`

Request (`DeleteCodeSecurityScanConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanConfigurationArn` | string | body | yes | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/codesecurity-configuration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the scan configuration to delete. |

Response (`DeleteCodeSecurityScanConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanConfigurationArn` | string | body | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/codesecurity-configuration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the deleted scan configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteConnector`

- Deletes a connector from your account.
- HTTP: `POST /connector/delete` (success 200)
- CLI: `aws inspector2 delete-connector`
- boto3: `delete_connector` (client `inspector2`)
- IAM actions: `inspector2:DeleteConnector`
- Idempotent

Request (`DeleteConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorArn` | string | body | yes | length 1..256; pattern `^arn:aws(-[a-z]+)*:inspector2:[a-z0-9-]+:[0-9]{12}:connector/([a-f0-9-]+\|aws-service-connector/.+/[a-f0-9-]+)$` | The Amazon Resource Name (ARN) of the connector to delete. |

Response (`DeleteConnectorResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteConnector`, lines 7965-7971 of the model file, verbatim): Delete a customer-managed connector

```json
          {
            "title": "Delete a customer-managed connector",
            "input": {
              "connectorArn": "arn:aws:inspector2:us-east-1:123456789012:connector/6ccf8549-b52b-57ca-bf52-a2266da3c53a"
            },
            "output": {}
          }
```

### `DeleteFilter`

- Deletes a filter resource.
- HTTP: `POST /filters/delete` (success 200)
- CLI: `aws inspector2 delete-filter`
- boto3: `delete_filter` (client `inspector2`)
- IAM actions: `inspector2:DeleteFilter`

Request (`DeleteFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | body | yes | length 1..128 | The Amazon Resource Number (ARN) of the filter to be deleted. |

Response (`DeleteFilterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..128 | The Amazon Resource Number (ARN) of the filter that has been deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeOrganizationConfiguration`

- Describe Amazon Inspector configuration settings for an Amazon Web Services organization.
- HTTP: `POST /organizationconfiguration/describe` (success 200)
- CLI: `aws inspector2 describe-organization-configuration`
- boto3: `describe_organization_configuration` (client `inspector2`)
- IAM actions: `inspector2:DescribeOrganizationConfiguration`

Request (`DescribeOrganizationConfigurationRequest`):

(no members)

Response (`DescribeOrganizationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `autoEnable` | [AutoEnable](shapes-1.md#autoenable) | body |  | The scan types are automatically enabled for new members of your organization. |
| `maxAccountLimitReached` | boolean | body |  | Represents whether your organization has reached the maximum Amazon Web Services account limit for Amazon Inspector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `Disable`

- Disables Amazon Inspector scans for one or more Amazon Web Services accounts. Disabling all scan types in an account disables the Amazon Inspector service.
- HTTP: `POST /disable` (success 200)
- CLI: `aws inspector2 disable`
- boto3: `disable` (client `inspector2`)
- IAM actions: `inspector2:Disable`

Request (`DisableRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountIds` | list<string> | body | no | length 0..100 | An array of account IDs you want to disable Amazon Inspector scans for. |
| `resourceTypes` | list<string> | body | no | length 0..6 | The resource scan types you want to disable. |

Response (`DisableResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accounts` | list<[Account](shapes-2.md#account)> | body |  | Information on the accounts that have had Amazon Inspector scans successfully disabled. Details are provided for each account. |
| `failedAccounts` | list<[FailedAccount](shapes-2.md#failedaccount)> | body | length 0..100 | Information on any accounts for which Amazon Inspector scans could not be disabled. Details are provided for each account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DisableDelegatedAdminAccount`

- Disables the Amazon Inspector delegated administrator for your organization.
- HTTP: `POST /delegatedadminaccounts/disable` (success 200)
- CLI: `aws inspector2 disable-delegated-admin-account`
- boto3: `disable_delegated_admin_account` (client `inspector2`)
- IAM actions: `inspector2:DisableDelegatedAdminAccount`

Request (`DisableDelegatedAdminAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `delegatedAdminAccountId` | string | body | yes | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the current Amazon Inspector delegated administrator. |

Response (`DisableDelegatedAdminAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `delegatedAdminAccountId` | string | body | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the successfully disabled delegated administrator. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DisassociateMember`

- Disassociates a member account from an Amazon Inspector delegated administrator.
- HTTP: `POST /members/disassociate` (success 200)
- CLI: `aws inspector2 disassociate-member`
- boto3: `disassociate_member` (client `inspector2`)
- IAM actions: `inspector2:DisassociateMember`

Request (`DisassociateMemberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | body | yes | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the member account to disassociate. |

Response (`DisassociateMemberResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | body | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the successfully disassociated member. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `Enable`

- Enables Amazon Inspector scans for one or more Amazon Web Services accounts.
- HTTP: `POST /enable` (success 200)
- CLI: `aws inspector2 enable`
- boto3: `enable` (client `inspector2`)
- IAM actions: `inspector2:Enable`

Request (`EnableRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountIds` | list<string> | body | no | length 0..100 | A list of account IDs you want to enable Amazon Inspector scans for. |
| `resourceTypes` | list<string> | body | yes | length 1..6 | The resource scan types you want to enable. |
| `clientToken` | string | body | no | length 1..64 | The idempotency token for the request. |

Response (`EnableResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accounts` | list<[Account](shapes-2.md#account)> | body |  | Information on the accounts that have had Amazon Inspector scans successfully enabled. Details are provided for each account. |
| `failedAccounts` | list<[FailedAccount](shapes-2.md#failedaccount)> | body | length 0..100 | Information on any accounts for which Amazon Inspector scans could not be enabled. Details are provided for each account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `EnableDelegatedAdminAccount`

- Enables the Amazon Inspector delegated administrator for your Organizations organization.
- HTTP: `POST /delegatedadminaccounts/enable` (success 200)
- CLI: `aws inspector2 enable-delegated-admin-account`
- boto3: `enable_delegated_admin_account` (client `inspector2`)
- IAM actions: `inspector2:EnableDelegatedAdminAccount`

Request (`EnableDelegatedAdminAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `delegatedAdminAccountId` | string | body | yes | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the Amazon Inspector delegated administrator. |
| `clientToken` | string | body | no | length 1..64 | The idempotency token for the request. |

Response (`EnableDelegatedAdminAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `delegatedAdminAccountId` | string | body | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the successfully Amazon Inspector delegated administrator. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetCisScanReport`

- Retrieves a CIS scan report.
- HTTP: `POST /cis/scan/report/get` (success 200)
- CLI: `aws inspector2 get-cis-scan-report`
- boto3: `get_cis_scan_report` (client `inspector2`)
- IAM actions: `inspector2:GetCisScanReport`

Request (`GetCisScanReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanArn` | string | body | yes | pattern `^arn:aws(-us-gov\|-cn)?:inspector2:[-.a-z0-9]{0,20}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/cis-scan/[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The scan ARN. |
| `targetAccounts` | list<string> | body | no | length 0..1 | The target accounts. |
| `reportFormat` | [CisReportFormat](shapes-1.md#cisreportformat) | body | no | model default `"PDF"` | The format of the report. Valid values are `PDF` and `CSV`. If no value is specified, the report format defaults to `PDF`. |

Response (`GetCisScanReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `url` | string | body |  | The URL where a PDF or CSV of the CIS scan report can be downloaded. |
| `status` | [CisReportStatus](shapes-1.md#cisreportstatus) | body |  | The status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `GetCisScanReport`, lines 11053-11063 of the model file, verbatim): Sample GetCisScanReport Call

```json
          {
            "title": "Sample GetCisScanReport Call",
            "input": {
              "scanArn": "arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
              "reportFormat": "PDF"
            },
            "output": {
              "url": "www.s3.amazon.com/abcdef",
              "status": "SUCCEEDED"
            }
          }
```

### `GetCisScanResultDetails`

- Retrieves CIS scan result details.
- HTTP: `POST /cis/scan-result/details/get` (success 200)
- CLI: `aws inspector2 get-cis-scan-result-details`
- boto3: `get_cis_scan_result_details` (client `inspector2`)
- IAM actions: `inspector2:GetCisScanResultDetails`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `scanResultDetails`, pageSize `maxResults`

Request (`GetCisScanResultDetailsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanArn` | string | body | yes | pattern `^arn:aws(-us-gov\|-cn)?:inspector2:[-.a-z0-9]{0,20}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/cis-scan/[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The scan ARN. |
| `targetResourceId` | string | body | yes | length 10..1024; pattern `(^arn:.*:ecr:.*:\d{12}:repository\/[a-zA-Z0-9._\/-]+(\/sha256:[a-z0-9]{64})?$)\|(^i-([a-z0-9]{8}\|[a-z0-9]{17}\|\\*)$\|(^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$)\|(^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration\/[a-f0-9-]{36}\/project-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$))\|(^\/subscriptions\/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}\/resourcegroups\/[a-z0-9_\-\.()]+\/providers\/(microsoft\.compute\/virtualmachines\/[a-z0-9_\-]+\|microsoft\.web\/sites\/[a-z0-9_\-]+\|microsoft\.containerregistry\/registries\/[a-z0-9_\-]+(\/repositories\/[a-z0-9_\-\/]+\/images?\/sha256:[a-f0-9]{64})?)$)` | The target resource ID. |
| `accountId` | string | body | yes | length 12..12; pattern `^\d{12}$` | The account ID. |
| `filterCriteria` | [CisScanResultDetailsFilterCriteria](shapes-1.md#cisscanresultdetailsfiltercriteria) | body | no |  | The filter criteria. |
| `sortBy` | [CisScanResultDetailsSortBy](shapes-1.md#cisscanresultdetailssortby) | body | no | model default `"CHECK_ID"` | The sort by order. |
| `sortOrder` | [CisSortOrder](shapes-1.md#cissortorder) | body | no |  | The sort order. |
| `nextToken` | string | body | no | length ..1000000 | The pagination token from a previous request that's used to retrieve the next page of results. |
| `maxResults` | integer | body | no | range 1..1000; model default `300` | The maximum number of CIS scan result details to be returned in a single page of results. |

Response (`GetCisScanResultDetailsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanResultDetails` | list<[CisScanResultDetails](shapes-1.md#cisscanresultdetails)> | body | length 1..1000 | The scan result details. |
| `nextToken` | string | body | length ..1000000 | The pagination token from a previous request that's used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `GetCisScanResultDetails`, lines 11145-11168 of the model file, verbatim): Sample GetCisScanResultDetails Call

```json
          {
            "title": "Sample GetCisScanResultDetails Call",
            "input": {
              "scanArn": "arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
              "targetResourceId": "i-12341234",
              "accountId": "123412341234"
            },
            "output": {
              "scanResultDetails": [
                {
                  "scanArn": "arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
                  "accountId": "123412341234",
                  "targetResourceId": "i-12341234",
                  "platform": "AMAZON_LINUX_2",
                  "status": "PASSED",
                  "checkId": "1.1.1.1",
                  "title": "title1",
                  "checkDescription": "description",
                  "remediation": "fix",
                  "level": "LEVEL_1"
                }
              ]
            }
          }
```

### `GetClustersForImage`

- Returns a list of clusters and metadata associated with an image.
- HTTP: `POST /cluster/get` (success 200)
- CLI: `aws inspector2 get-clusters-for-image`
- boto3: `get_clusters_for_image` (client `inspector2`)
- IAM actions: `inspector2:GetClustersForImage`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `cluster`

Request (`GetClustersForImageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filter` | [ClusterForImageFilterCriteria](shapes-1.md#clusterforimagefiltercriteria) | body | yes |  | The resource Id for the Amazon ECR image. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of results to be returned in a single page of results. |
| `nextToken` | string | body | no | length 1..3000 | The pagination token from a previous request used to retrieve the next page of results. |

Response (`GetClustersForImageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `cluster` | list<[ClusterInformation](shapes-1.md#clusterinformation)> | body | length 1..100 | A unit of work inside of a cluster, which can include metadata about the cluster. |
| `nextToken` | string | body | length 1..3000 | The pagination token from a previous request used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetCodeSecurityIntegration`

- Retrieves information about a code security integration.
- HTTP: `POST /codesecurity/integration/get` (success 200)
- CLI: `aws inspector2 get-code-security-integration`
- boto3: `get_code_security_integration` (client `inspector2`)
- IAM actions: `inspector2:GetCodeSecurityIntegration`

Request (`GetCodeSecurityIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `integrationArn` | string | body | yes | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the code security integration to retrieve. |
| `tags` | map<string, string> | body | no |  | The tags associated with the code security integration. |

Response (`GetCodeSecurityIntegrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integrationArn` | string | body | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the code security integration. |
| `name` | string | body | length 1..60; pattern `^[a-zA-Z0-9-_$:.]*$` | The name of the code security integration. |
| `type` | [IntegrationType](shapes-2.md#integrationtype) | body |  | The type of repository provider for the integration. |
| `status` | [IntegrationStatus](shapes-2.md#integrationstatus) | body |  | The current status of the code security integration. |
| `statusReason` | string | body |  | The reason for the current status of the code security integration. |
| `createdOn` | timestamp | body |  | The timestamp when the code security integration was created. |
| `lastUpdateOn` | timestamp | body |  | The timestamp when the code security integration was last updated. |
| `authorizationUrl` | string | body | sensitive | The URL used to authorize the integration with the repository provider. This is only returned if reauthorization is required to fix a connection issue. Otherwise, it is null. |
| `vpcConfiguration` | [CodeSecurityIntegrationVpcConfiguration](shapes-1.md#codesecurityintegrationvpcconfiguration) | body |  | The VPC configuration associated with the integration, if it connects to a repository provider in a private network. |
| `instanceUrl` | string | body | pattern `^https://[-a-zA-Z0-9()@:%_+.~#?&//=]{1,1024}$`; sensitive | The URL of the self-managed GitLab or GitHub Enterprise Server instance associated with the integration. |
| `tags` | map<string, string> | body |  | The tags associated with the code security integration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetCodeSecurityScan`

- Retrieves information about a specific code security scan.
- HTTP: `POST /codesecurity/scan/get` (success 200)
- CLI: `aws inspector2 get-code-security-scan`
- boto3: `get_code_security_scan` (client `inspector2`)
- IAM actions: `inspector2:GetCodeSecurityScan`
- Read-only

Request (`GetCodeSecurityScanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resource` | [CodeSecurityResource](shapes-1.md#codesecurityresource) | body | yes |  | The resource identifier for the code repository that was scanned. |
| `scanId` | string | body | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the scan to retrieve. |

Response (`GetCodeSecurityScanResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the scan. |
| `resource` | [CodeSecurityResource](shapes-1.md#codesecurityresource) | body |  | The resource identifier for the code repository that was scanned. |
| `accountId` | string | body |  | The Amazon Web Services account ID associated with the scan. |
| `status` | [CodeScanStatus](shapes-1.md#codescanstatus) | body |  | The current status of the scan. |
| `statusReason` | string | body |  | The reason for the current status of the scan. |
| `createdAt` | timestamp | body |  | The timestamp when the scan was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the scan was last updated. |
| `lastCommitId` | string | body |  | The identifier of the last commit that was scanned. This is only returned if the scan was successful or skipped. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetCodeSecurityScanConfiguration`

- Retrieves information about a code security scan configuration.
- HTTP: `POST /codesecurity/scan-configuration/get` (success 200)
- CLI: `aws inspector2 get-code-security-scan-configuration`
- boto3: `get_code_security_scan_configuration` (client `inspector2`)
- IAM actions: `inspector2:GetCodeSecurityScanConfiguration`

Request (`GetCodeSecurityScanConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanConfigurationArn` | string | body | yes | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/codesecurity-configuration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the scan configuration to retrieve. |

Response (`GetCodeSecurityScanConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanConfigurationArn` | string | body | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/codesecurity-configuration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the scan configuration. |
| `name` | string | body | length 1..60; pattern `^[a-zA-Z0-9-_$:.]*$` | The name of the scan configuration. |
| `configuration` | [CodeSecurityScanConfiguration](shapes-2.md#codesecurityscanconfiguration) | body |  | The configuration settings for the code security scan. |
| `level` | [ConfigurationLevel](shapes-1.md#configurationlevel) | body |  | The security level for the scan configuration. |
| `scopeSettings` | [ScopeSettings](shapes-2.md#scopesettings) | body |  | The scope settings that define which repositories will be scanned. If the `ScopeSetting` parameter is `ALL` the scan configuration applies to all existing and future projects imported into Amazon Inspector. |
| `createdAt` | timestamp | body |  | The timestamp when the scan configuration was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp when the scan configuration was last updated. |
| `tags` | map<string, string> | body |  | The tags associated with the scan configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetConfiguration`

- Retrieves setting configurations for Amazon Inspector scans. If you specify an `accountId`, this operation returns the scan configuration for that member account. You must be the delegated administrator for the specified member account. If you do not specify an `accountId`, this operation returns your own scan configuration.
- HTTP: `POST /configuration/get` (success 200)
- CLI: `aws inspector2 get-configuration`
- boto3: `get_configuration` (client `inspector2`)
- IAM actions: `inspector2:GetConfiguration`

Request (`GetConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | body | no | length 12..12; pattern `^\d{12}$` | The 12-digit Amazon Web Services account ID of the member account whose scan configuration you want to retrieve. When specified, you must be the delegated administrator for this member account. If not specified, the operation returns your own configuration. |

Response (`GetConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ecrConfiguration` | [EcrConfigurationState](shapes-1.md#ecrconfigurationstate) | body |  | Specifies how the ECR automated re-scan duration is currently configured for your environment. |
| `ec2Configuration` | [Ec2ConfigurationState](shapes-3.md#ec2configurationstate) | body |  | Specifies how the Amazon EC2 automated scan mode is currently configured for your environment. |
| `amiConfiguration` | [AmiConfigurationState](shapes-1.md#amiconfigurationstate) | body |  | The current state of the Amazon Machine Image (AMI) scan configuration for the account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetDelegatedAdminAccount`

- Retrieves information about the Amazon Inspector delegated administrator for your organization.
- HTTP: `POST /delegatedadminaccounts/get` (success 200)
- CLI: `aws inspector2 get-delegated-admin-account`
- boto3: `get_delegated_admin_account` (client `inspector2`)
- IAM actions: `inspector2:GetDelegatedAdminAccount`

Request (`GetDelegatedAdminAccountRequest`):

(no members)

Response (`GetDelegatedAdminAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `delegatedAdmin` | [DelegatedAdmin](shapes-1.md#delegatedadmin) | body |  | The Amazon Web Services account ID of the Amazon Inspector delegated administrator. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetEc2DeepInspectionConfiguration`

- Retrieves the activation status of Amazon Inspector deep inspection and custom paths associated with your account.
- HTTP: `POST /ec2deepinspectionconfiguration/get` (success 200)
- CLI: `aws inspector2 get-ec2-deep-inspection-configuration`
- boto3: `get_ec2_deep_inspection_configuration` (client `inspector2`)
- IAM actions: `inspector2:GetEc2DeepInspectionConfiguration`

Request (`GetEc2DeepInspectionConfigurationRequest`):

(no members)

Response (`GetEc2DeepInspectionConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packagePaths` | list<string> | body | length ..5 | The Amazon Inspector deep inspection custom paths for your account. |
| `orgPackagePaths` | list<string> | body | length ..5 | The Amazon Inspector deep inspection custom paths for your organization. |
| `status` | string | body |  | The activation status of Amazon Inspector deep inspection in your account. |
| `errorMessage` | string | body | length 1.. | An error message explaining why Amazon Inspector deep inspection configurations could not be retrieved for your account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception)

### `GetEncryptionKey`

- Gets an encryption key.
- HTTP: `GET /encryptionkey/get` (success 200)
- CLI: `aws inspector2 get-encryption-key`
- boto3: `get_encryption_key` (client `inspector2`)
- IAM actions: `inspector2:GetEncryptionKey`
- Read-only

Request (`GetEncryptionKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanType` | string | query `scanType` | yes |  | The scan type the key encrypts. |
| `resourceType` | string | query `resourceType` | yes |  | The resource type the key encrypts. |

Response (`GetEncryptionKeyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyId` | string | body | pattern `^arn:aws(-(us-gov\|cn))?:kms:([a-z0-9][-.a-z0-9]{0,62})?:[0-9]{12}?:key/(([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})\|(mrk-[0-9a-zA-Z]{32}))$` | A kms key ID. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetFindingsReportStatus`

- Gets the status of a findings report.
- HTTP: `POST /reporting/status/get` (success 200)
- CLI: `aws inspector2 get-findings-report-status`
- boto3: `get_findings_report_status` (client `inspector2`)
- IAM actions: `inspector2:GetFindingsReportStatus`

Request (`GetFindingsReportStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | body | no | pattern `\b[a-f0-9]{8}\b-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-\b[a-f0-9]{12}\b` | The ID of the report to retrieve the status of. |

Response (`GetFindingsReportStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | body | pattern `\b[a-f0-9]{8}\b-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-\b[a-f0-9]{12}\b` | The ID of the report. |
| `status` | string | body |  | The status of the report. |
| `errorCode` | string | body |  | The error code of the report. |
| `errorMessage` | string | body |  | The error message of the report. |
| `destination` | [Destination](shapes-1.md#destination) | body |  | The destination of the report. |
| `filterCriteria` | [FilterCriteria](shapes-3.md#filtercriteria) | body |  | The filter criteria associated with the report. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetMember`

- Gets member information for your organization.
- HTTP: `POST /members/get` (success 200)
- CLI: `aws inspector2 get-member`
- boto3: `get_member` (client `inspector2`)
- IAM actions: `inspector2:GetMember`

Request (`GetMemberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | body | yes | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the member account to retrieve information on. |

Response (`GetMemberResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `member` | [Member](shapes-2.md#member) | body |  | Details of the retrieved member account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetOnDemandScanStatus`

- Retrieves the status of a specific on-demand scan for a resource.
- HTTP: `POST /ondemand/scan/status` (success 200)
- CLI: `aws inspector2 get-on-demand-scan-status`
- boto3: `get_on_demand_scan_status` (client `inspector2`)
- IAM actions: `inspector2:GetOnDemandScanStatus`
- Read-only

Request (`GetOnDemandScanStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceId` | string | body | yes | length 10..1024; pattern `(^arn:.*:ecr:.*:\d{12}:repository\/[a-zA-Z0-9._\/-]+(\/sha256:[a-z0-9]{64})?$)\|(^i-([a-z0-9]{8}\|[a-z0-9]{17}\|\\*)$\|(^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$)\|(^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration\/[a-f0-9-]{36}\/project-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$))\|(^\/subscriptions\/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}\/resourcegroups\/[a-z0-9_\-\.()]+\/providers\/(microsoft\.compute\/virtualmachines\/[a-z0-9_\-]+\|microsoft\.web\/sites\/[a-z0-9_\-]+\|microsoft\.containerregistry\/registries\/[a-z0-9_\-]+(\/repositories\/[a-z0-9_\-\/]+\/images?\/sha256:[a-f0-9]{64})?)$)` | The ID of the resource whose on-demand scan status is being requested. |
| `scanId` | string | body | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the on-demand scan whose status is being requested. |
| `resourceType` | [OnDemandResourceType](shapes-2.md#ondemandresourcetype) | body | yes |  | The type of the resource whose on-demand scan status is being requested. |

Response (`GetOnDemandScanStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the on-demand scan. |
| `resourceId` | string | body | length 10..1024; pattern `(^arn:.*:ecr:.*:\d{12}:repository\/[a-zA-Z0-9._\/-]+(\/sha256:[a-z0-9]{64})?$)\|(^i-([a-z0-9]{8}\|[a-z0-9]{17}\|\\*)$\|(^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$)\|(^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration\/[a-f0-9-]{36}\/project-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$))\|(^\/subscriptions\/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}\/resourcegroups\/[a-z0-9_\-\.()]+\/providers\/(microsoft\.compute\/virtualmachines\/[a-z0-9_\-]+\|microsoft\.web\/sites\/[a-z0-9_\-]+\|microsoft\.containerregistry\/registries\/[a-z0-9_\-]+(\/repositories\/[a-z0-9_\-\/]+\/images?\/sha256:[a-f0-9]{64})?)$)` | The ID of the resource that was scanned. |
| `resourceType` | [OnDemandResourceType](shapes-2.md#ondemandresourcetype) | body |  | The type of the resource that was scanned. |
| `scanStatus` | [OnDemandScanStatus](shapes-2.md#ondemandscanstatus) | body |  | The current status of the on-demand scan. |
| `scanStatusReason` | [OnDemandScanStatusReason](shapes-2.md#ondemandscanstatusreason) | body |  | The reason associated with the current on-demand scan status. |
| `startedAt` | timestamp | body |  | The date and time, in ISO 8601 format, when the on-demand scan started. |
| `completedAt` | timestamp | body |  | The date and time, in ISO 8601 format, when the on-demand scan completed. This field is absent if the scan has not completed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetSbomExport`

- Gets details of a software bill of materials (SBOM) report.
- HTTP: `POST /sbomexport/get` (success 200)
- CLI: `aws inspector2 get-sbom-export`
- boto3: `get_sbom_export` (client `inspector2`)
- IAM actions: `inspector2:GetSbomExport`
- Idempotent

Request (`GetSbomExportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | body | yes | pattern `\b[a-f0-9]{8}\b-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-\b[a-f0-9]{12}\b` | The report ID of the SBOM export to get details for. |

Response (`GetSbomExportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | body | pattern `\b[a-f0-9]{8}\b-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-\b[a-f0-9]{12}\b` | The report ID of the software bill of materials (SBOM) report. |
| `format` | string | body |  | The format of the software bill of materials (SBOM) report. |
| `status` | string | body |  | The status of the software bill of materials (SBOM) report. |
| `errorCode` | string | body |  | An error code. |
| `errorMessage` | string | body | length 1.. | An error message. |
| `s3Destination` | [Destination](shapes-1.md#destination) | body |  | Contains details of the Amazon S3 bucket and KMS key used to export findings |
| `filterCriteria` | [ResourceFilterCriteria](shapes-2.md#resourcefiltercriteria) | body |  | Contains details about the resource filter criteria used for the software bill of materials (SBOM) report. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListAccountPermissions`

- Lists the permissions an account has to configure Amazon Inspector. If the account is a member account or standalone account with resources managed by an Organizations policy, the operation returns fewer permissions.
- HTTP: `POST /accountpermissions/list` (success 200)
- CLI: `aws inspector2 list-account-permissions`
- boto3: `list_account_permissions` (client `inspector2`)
- IAM actions: `inspector2:ListAccountPermissions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `permissions`

Request (`ListAccountPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `service` | string | body | no |  | The service scan type to check permissions for. |
| `maxResults` | integer | body | no | range 1..1024 | The maximum number of results the response can return. If your request would return more than the maximum the response will return a `nextToken` value, use this value when you call the action again to get the remaining results. |
| `nextToken` | string | body | no | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. If your response returns more than the `maxResults` maximum value it will also return a `nextToken` value. For subsequent calls, use the NextToken value returned from the previous request to continue listing results after the first page. |

Response (`ListAccountPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `permissions` | list<[Permission](shapes-2.md#permission)> | body | length 0..1024 | Contains details on the permissions an account has to configure Amazon Inspector. |
| `nextToken` | string | body | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the `NextToken` value returned from the previous request to continue listing results after the first page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListCisScanConfigurations`

- Lists CIS scan configurations.
- HTTP: `POST /cis/scan-configuration/list` (success 200)
- CLI: `aws inspector2 list-cis-scan-configurations`
- boto3: `list_cis_scan_configurations` (client `inspector2`)
- IAM actions: `inspector2:ListCisScanConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `scanConfigurations`, pageSize `maxResults`

Request (`ListCisScanConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filterCriteria` | [ListCisScanConfigurationsFilterCriteria](shapes-3.md#listcisscanconfigurationsfiltercriteria) | body | no |  | The CIS scan configuration filter criteria. |
| `sortBy` | [CisScanConfigurationsSortBy](shapes-1.md#cisscanconfigurationssortby) | body | no | model default `"SCAN_NAME"` | The CIS scan configuration sort by order. |
| `sortOrder` | [CisSortOrder](shapes-1.md#cissortorder) | body | no |  | The CIS scan configuration sort order order. |
| `nextToken` | string | body | no | length ..1000000 | The pagination token from a previous request that's used to retrieve the next page of results. |
| `maxResults` | integer | body | no | range 1..100; model default `100` | The maximum number of CIS scan configurations to be returned in a single page of results. |

Response (`ListCisScanConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanConfigurations` | list<[CisScanConfiguration](shapes-3.md#cisscanconfiguration)> | body | length ..100 | The CIS scan configuration scan configurations. |
| `nextToken` | string | body | length ..1000000 | The pagination token from a previous request that's used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `ListCisScanConfigurations`, lines 14613-14644 of the model file, verbatim): Sample ListCisScanConfigurations Call

```json
          {
            "title": "Sample ListCisScanConfigurations Call",
            "input": {},
            "output": {
              "scanConfigurations": [
                {
                  "scanConfigurationArn": "arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-configuration/624b746d-e080-44ae-8c1d-48e653365a38",
                  "ownerId": "123412341234",
                  "scanName": "sample",
                  "securityLevel": "LEVEL_1",
                  "schedule": {
                    "daily": {
                      "startTime": {
                        "timeOfDay": "12:34",
                        "timezone": "UTC"
                      }
                    }
                  },
                  "targets": {
                    "accountIds": [
                      "123412341234"
                    ],
                    "targetResourceTags": {
                      "key": [
                        "value"
                      ]
                    }
                  }
                }
              ]
            }
          }
```

### `ListCisScanResultsAggregatedByChecks`

- Lists scan results aggregated by checks.
- HTTP: `POST /cis/scan-result/check/list` (success 200)
- CLI: `aws inspector2 list-cis-scan-results-aggregated-by-checks`
- boto3: `list_cis_scan_results_aggregated_by_checks` (client `inspector2`)
- IAM actions: `inspector2:ListCisScanResultsAggregatedByChecks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `checkAggregations`, pageSize `maxResults`

Request (`ListCisScanResultsAggregatedByChecksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanArn` | string | body | yes | pattern `^arn:aws(-us-gov\|-cn)?:inspector2:[-.a-z0-9]{0,20}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/cis-scan/[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The scan ARN. |
| `filterCriteria` | [CisScanResultsAggregatedByChecksFilterCriteria](shapes-1.md#cisscanresultsaggregatedbychecksfiltercriteria) | body | no |  | The filter criteria. |
| `sortBy` | [CisScanResultsAggregatedByChecksSortBy](shapes-1.md#cisscanresultsaggregatedbycheckssortby) | body | no | model default `"FAILED_COUNTS"` | The sort by order. |
| `sortOrder` | [CisSortOrder](shapes-1.md#cissortorder) | body | no |  | The sort order. |
| `nextToken` | string | body | no | length ..1000000 | The pagination token from a previous request that's used to retrieve the next page of results. |
| `maxResults` | integer | body | no | range 1..100; model default `100` | The maximum number of scan results aggregated by checks to be returned in a single page of results. |

Response (`ListCisScanResultsAggregatedByChecksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `checkAggregations` | list<[CisCheckAggregation](shapes-2.md#cischeckaggregation)> | body | length 1..1000 | The check aggregations. |
| `nextToken` | string | body | length ..1000000 | The pagination token from a previous request that's used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `ListCisScanResultsAggregatedByChecks`, lines 14779-14802 of the model file, verbatim): Sample ListCisScanResultsAggregatedByChecks Call

```json
          {
            "title": "Sample ListCisScanResultsAggregatedByChecks Call",
            "input": {
              "scanArn": "arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38"
            },
            "output": {
              "checkAggregations": [
                {
                  "scanArn": "arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
                  "checkId": "1.1.1.1",
                  "title": "title1",
                  "checkDescription": "description",
                  "level": "LEVEL_1",
                  "accountId": "123412341234",
                  "statusCounts": {
                    "failed": 0,
                    "skipped": 1,
                    "passed": 2
                  },
                  "platform": "AMAZON_LINUX_2"
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/inspector2/service/2020-06-08/inspector2-2020-06-08.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/inspector2/2020-06-08/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/inspector2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
