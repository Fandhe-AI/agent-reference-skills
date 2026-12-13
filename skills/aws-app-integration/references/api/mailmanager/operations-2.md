---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json
---

# MailManager operations (mailmanager) (part 2/2)

## Signature / Usage

Operations of `mailmanager` (sdkId `MailManager`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `RegisterMemberToAddressList`

- Adds a member to an address list.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.RegisterMemberToAddressList`
- CLI: `aws mailmanager register-member-to-address-list`
- boto3: `register_member_to_address_list` (client `mailmanager`)
- IAM actions: `ses:RegisterMemberToAddressList`
- Idempotent

Request (`RegisterMemberToAddressListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressListId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The unique identifier of the address list where the address should be added. |
| `Address` | string | yes | length 3..320; sensitive | The address to be added to the address list. |

Response (`RegisterMemberToAddressListResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartAddressListImportJob`

- Starts an import job for an address list.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.StartAddressListImportJob`
- CLI: `aws mailmanager start-address-list-import-job`
- boto3: `start_address_list_import_job` (client `mailmanager`)
- IAM actions: `ses:StartAddressListImportJob`
- Idempotent

Request (`StartAddressListImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The identifier of the import job that needs to be started. |

Response (`StartAddressListImportJobResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartArchiveExport`

- Initiates an export of emails from the specified archive.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.StartArchiveExport`
- CLI: `aws mailmanager start-archive-export`
- boto3: `start_archive_export` (client `mailmanager`)
- IAM actions: `ses:StartArchiveExport`

Request (`StartArchiveExportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchiveId` | string | yes | length 3..66; pattern `^a-[\w]{1,64}$` | The identifier of the archive to export emails from. |
| `Filters` | [ArchiveFilters](shapes-1.md#archivefilters) | no |  | Criteria to filter which emails are included in the export. |
| `FromTimestamp` | timestamp | yes |  | The start of the timestamp range to include emails from. |
| `ToTimestamp` | timestamp | yes |  | The end of the timestamp range to include emails from. |
| `MaxResults` | integer | no |  | The maximum number of email items to include in the export. |
| `ExportDestinationConfiguration` | [ExportDestinationConfiguration](shapes-1.md#exportdestinationconfiguration) | yes |  | Details on where to deliver the exported email data. |
| `IncludeMetadata` | boolean | no |  | Whether to include message metadata as JSON files in the export. |

Response (`StartArchiveExportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExportId` | string | length 1..64 | The unique identifier for the initiated export job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartArchiveSearch`

- Initiates a search across emails in the specified archive.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.StartArchiveSearch`
- CLI: `aws mailmanager start-archive-search`
- boto3: `start_archive_search` (client `mailmanager`)
- IAM actions: `ses:StartArchiveSearch`

Request (`StartArchiveSearchRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchiveId` | string | yes | length 3..66; pattern `^a-[\w]{1,64}$` | The identifier of the archive to search emails in. |
| `Filters` | [ArchiveFilters](shapes-1.md#archivefilters) | no |  | Criteria to filter which emails are included in the search results. |
| `FromTimestamp` | timestamp | yes |  | The start timestamp of the range to search emails from. |
| `ToTimestamp` | timestamp | yes |  | The end timestamp of the range to search emails from. |
| `MaxResults` | integer | yes | range 0..1000 | The maximum number of search results to return. |

Response (`StartArchiveSearchResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SearchId` | string | length 1..64 | The unique identifier for the initiated search job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StopAddressListImportJob`

- Stops an ongoing import job for an address list.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.StopAddressListImportJob`
- CLI: `aws mailmanager stop-address-list-import-job`
- boto3: `stop_address_list_import_job` (client `mailmanager`)
- IAM actions: `ses:StopAddressListImportJob`
- Idempotent

Request (`StopAddressListImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The identifier of the import job that needs to be stopped. |

Response (`StopAddressListImportJobResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StopArchiveExport`

- Stops an in-progress export of emails from an archive.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.StopArchiveExport`
- CLI: `aws mailmanager stop-archive-export`
- boto3: `stop_archive_export` (client `mailmanager`)
- IAM actions: `ses:StopArchiveExport`

Request (`StopArchiveExportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportId` | string | yes | length 1..64 | The identifier of the export job to stop. |

Response (`StopArchiveExportResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StopArchiveSearch`

- Stops an in-progress archive search job.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.StopArchiveSearch`
- CLI: `aws mailmanager stop-archive-search`
- boto3: `stop_archive_search` (client `mailmanager`)
- IAM actions: `ses:StopArchiveSearch`
- Idempotent

Request (`StopArchiveSearchRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SearchId` | string | yes | length 1..64 | The identifier of the search job to stop. |

Response (`StopArchiveSearchResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `TagResource`

- Adds one or more tags (keys and values) to a specified resource.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.TagResource`
- CLI: `aws mailmanager tag-resource`
- boto3: `tag_resource` (client `mailmanager`)
- IAM actions: `ses:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..1011; pattern `^arn:aws(\|-cn\|-us-gov\|-eusc):ses:[a-z0-9-]{1,20}:[0-9]{12}:(mailmanager-\|addon-).+$` | The Amazon Resource Name (ARN) of the resource that you want to tag. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `UntagResource`

- Remove one or more tags (keys and values) from a specified resource.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.UntagResource`
- CLI: `aws mailmanager untag-resource`
- boto3: `untag_resource` (client `mailmanager`)
- IAM actions: `ses:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..1011; pattern `^arn:aws(\|-cn\|-us-gov\|-eusc):ses:[a-z0-9-]{1,20}:[0-9]{12}:(mailmanager-\|addon-).+$` | The Amazon Resource Name (ARN) of the resource that you want to untag. |
| `TagKeys` | list<string> | yes | length 0..200 | The keys of the key-value pairs for the tag or tags you want to remove from the specified resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateArchive`

- Updates the attributes of an existing email archive.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.UpdateArchive`
- CLI: `aws mailmanager update-archive`
- boto3: `update_archive` (client `mailmanager`)
- IAM actions: `ses:UpdateArchive`
- Idempotent

Request (`UpdateArchiveRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchiveId` | string | yes | length 1..66 | The identifier of the archive to update. |
| `ArchiveName` | string | no | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*[a-zA-Z0-9]$` | A new, unique name for the archive. |
| `Retention` | [ArchiveRetention](shapes-1.md#archiveretention) | no |  | A new retention period for emails in the archive. |

Response (`UpdateArchiveResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateIngressPoint`

- Update attributes of a provisioned ingress endpoint resource.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.UpdateIngressPoint`
- CLI: `aws mailmanager update-ingress-point`
- boto3: `update_ingress_point` (client `mailmanager`)
- IAM actions: `ses:UpdateIngressPoint`
- Idempotent

Request (`UpdateIngressPointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IngressPointId` | string | yes | length 1..100 | The identifier for the ingress endpoint you want to update. |
| `IngressPointName` | string | no | length 3..63; pattern `^[A-Za-z0-9_\-]+$` | A user friendly name for the ingress endpoint resource. |
| `StatusToUpdate` | [IngressPointStatusToUpdate](shapes-1.md#ingresspointstatustoupdate) | no |  | The update status of an ingress endpoint. |
| `RuleSetId` | string | no | length 1..100 | The identifier of an existing rule set that you attach to an ingress endpoint resource. |
| `TrafficPolicyId` | string | no | length 1..100 | The identifier of an existing traffic policy that you attach to an ingress endpoint resource. |
| `IngressPointConfiguration` | [IngressPointConfiguration](shapes-1.md#ingresspointconfiguration) | no |  | If you choose an Authenticated ingress endpoint, you must configure either an SMTP password or a secret ARN. |
| `TlsPolicy` | [TlsPolicy](shapes-1.md#tlspolicy) | no |  | The Transport Layer Security (TLS) policy for the ingress point. Valid values are REQUIRED, OPTIONAL. Only ingress endpoints using REQUIRED or OPTIONAL as TlsPolicy can be updated. |

Response (`UpdateIngressPointResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateIngressPoint`, lines 10046-10053 of the model file, verbatim): Update Open/Auth IngressPoint with new Name

```json
          {
            "title": "Update Open/Auth IngressPoint with new Name",
            "input": {
              "IngressPointId": "inp-12345",
              "IngressPointName": "ingressPointNewName"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateIngressPoint`, lines 10054-10062 of the model file, verbatim): Update Open/Auth IngressPoint with new RuleSetId / TrafficPolicyId

```json
          {
            "title": "Update Open/Auth IngressPoint with new RuleSetId / TrafficPolicyId",
            "input": {
              "IngressPointId": "inp-12345",
              "RuleSetId": "rs-12345",
              "TrafficPolicyId": "tp-12345"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateIngressPoint`, lines 10073-10082 of the model file, verbatim): Update Auth IngressPoint with new SecretArn

```json
          {
            "title": "Update Auth IngressPoint with new SecretArn",
            "input": {
              "IngressPointId": "inp-12345",
              "IngressPointConfiguration": {
                "SecretArn": "arn:aws:secretsmanager:us-west-2:123456789012:secret:abcde"
              }
            },
            "output": {}
          }
```

### `UpdateRelay`

- Updates the attributes of an existing relay resource.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.UpdateRelay`
- CLI: `aws mailmanager update-relay`
- boto3: `update_relay` (client `mailmanager`)
- IAM actions: `ses:UpdateRelay`
- Idempotent

Request (`UpdateRelayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RelayId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9-]+$` | The unique relay identifier. |
| `RelayName` | string | no | length 1..100; pattern `^[a-zA-Z0-9-_]+$` | The name of the relay resource. |
| `ServerName` | string | no | length 1..100; pattern `^[a-zA-Z0-9-\.]+$` | The destination relay server address. |
| `ServerPort` | integer | no | range 1..65535 | The destination relay server port. |
| `Authentication` | [RelayAuthentication](shapes-1.md#relayauthentication) | no |  | Authentication for the relay destination server—specify the secretARN where the SMTP credentials are stored. |

Response (`UpdateRelayResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateRuleSet`

- Update attributes of an already provisioned rule set.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.UpdateRuleSet`
- CLI: `aws mailmanager update-rule-set`
- boto3: `update_rule_set` (client `mailmanager`)
- IAM actions: `ses:UpdateRuleSet`, `iam:PassRole`
- Idempotent

Request (`UpdateRuleSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSetId` | string | yes | length 1..100 | The identifier of a rule set you want to update. |
| `RuleSetName` | string | no | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | A user-friendly name for the rule set resource. |
| `Rules` | list<[Rule](shapes-1.md#rule)> | no | length 0..40 | A new set of rules to replace the current rules of the rule set—these rules will override all the rules of the rule set. |

Response (`UpdateRuleSetResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateTrafficPolicy`

- Update attributes of an already provisioned traffic policy resource.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.UpdateTrafficPolicy`
- CLI: `aws mailmanager update-traffic-policy`
- boto3: `update_traffic_policy` (client `mailmanager`)
- IAM actions: `ses:UpdateTrafficPolicy`
- Idempotent

Request (`UpdateTrafficPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicyId` | string | yes | length 1..100 | The identifier of the traffic policy that you want to update. |
| `TrafficPolicyName` | string | no | length 3..63; pattern `^[A-Za-z0-9_\-]+$` | A user-friendly name for the traffic policy resource. |
| `PolicyStatements` | list<[PolicyStatement](shapes-1.md#policystatement)> | no |  | The list of conditions to be updated for filtering email traffic. |
| `DefaultAction` | [AcceptAction](shapes-1.md#acceptaction) | no |  | Default action instructs the traﬃc policy to either Allow or Deny (block) messages that fall outside of (or not addressed by) the conditions of your policy statements |
| `MaxMessageSizeBytes` | integer | no | range 1.. | The maximum message size in bytes of email which is allowed in by this traffic policy—anything larger will be blocked. |

Response (`UpdateTrafficPolicyResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateTrafficPolicy`, lines 10295-10302 of the model file, verbatim): Update TrafficPolicy with new Name

```json
          {
            "title": "Update TrafficPolicy with new Name",
            "input": {
              "TrafficPolicyId": "tp-12345",
              "TrafficPolicyName": "trafficPolicyNewName"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateTrafficPolicy`, lines 10303-10328 of the model file, verbatim): Update TrafficPolicy with new PolicyStatements

```json
          {
            "title": "Update TrafficPolicy with new PolicyStatements",
            "input": {
              "TrafficPolicyId": "tp-12345",
              "PolicyStatements": [
                {
                  "Conditions": [
                    {
                      "StringExpression": {
                        "Evaluate": {
                          "Attribute": "RECIPIENT"
                        },
                        "Operator": "EQUALS",
                        "Values": [
                          "example@amazon.com",
                          "example@gmail.com"
                        ]
                      }
                    }
                  ],
                  "Action": "ALLOW"
                }
              ]
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateTrafficPolicy`, lines 10329-10336 of the model file, verbatim): Update TrafficPolicy with new DefaultAction

```json
          {
            "title": "Update TrafficPolicy with new DefaultAction",
            "input": {
              "TrafficPolicyId": "tp-12345",
              "DefaultAction": "ALLOW"
            },
            "output": {}
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_mailmanager.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_sesv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/mailmanager/2023-10-17/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/mailmanager/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
