---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-guiconnect/service/2021-05-01/ssm-guiconnect-2021-05-01.json
---

# AWS SSM-GUIConnect operations (ssm-guiconnect)

## Signature / Usage

Operations of `ssm-guiconnect` (sdkId `SSM GuiConnect`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DeleteConnectionRecordingPreferences`, built from the `smithy.api#http` trait; no values or body.

```http
POST /DeleteConnectionRecordingPreferences HTTP/1.1
```

## Options / Props

### `DeleteConnectionRecordingPreferences`

- Deletes the preferences for recording RDP connections.
- HTTP: `POST /DeleteConnectionRecordingPreferences`
- CLI: `aws ssm-guiconnect delete-connection-recording-preferences`
- boto3: `delete_connection_recording_preferences` (client `ssm-guiconnect`)
- IAM actions: `ssm-guiconnect:DeleteConnectionRecordingPreferences`
- Idempotent

Request (`DeleteConnectionRecordingPreferencesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientToken` | string | body | no | length 1..64 | User-provided idempotency token. |

Response (`DeleteConnectionRecordingPreferencesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | body | length 1..64 | Service-provided idempotency token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetConnectionRecordingPreferences`

- Returns the preferences specified for recording RDP connections in the requesting Amazon Web Services account and Amazon Web Services Region.
- HTTP: `POST /GetConnectionRecordingPreferences`
- CLI: `aws ssm-guiconnect get-connection-recording-preferences`
- boto3: `get_connection_recording_preferences` (client `ssm-guiconnect`)
- IAM actions: `ssm-guiconnect:GetConnectionRecordingPreferences`
- Read-only

Request: none

Response (`GetConnectionRecordingPreferencesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | body | length 1..64 | Service-provided idempotency token. |
| `ConnectionRecordingPreferences` | [ConnectionRecordingPreferences](shapes-1.md#connectionrecordingpreferences) | body |  | The set of preferences used for recording RDP connections in the requesting Amazon Web Services account and Amazon Web Services Region. This includes details such as which S3 bucket recordings are stored in. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateConnectionRecordingPreferences`

- Updates the preferences for recording RDP connections.
- HTTP: `POST /UpdateConnectionRecordingPreferences`
- CLI: `aws ssm-guiconnect update-connection-recording-preferences`
- boto3: `update_connection_recording_preferences` (client `ssm-guiconnect`)
- IAM actions: `ssm-guiconnect:UpdateConnectionRecordingPreferences`
- Idempotent

Request (`UpdateConnectionRecordingPreferencesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectionRecordingPreferences` | [ConnectionRecordingPreferences](shapes-1.md#connectionrecordingpreferences) | body | yes |  | The set of preferences used for recording RDP connections in the requesting Amazon Web Services account and Amazon Web Services Region. This includes details such as which S3 bucket recordings are stored in. |
| `ClientToken` | string | body | no | length 1..64 | User-provided idempotency token. |

Response (`UpdateConnectionRecordingPreferencesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | body | length 1..64 | Service-provided idempotency token. |
| `ConnectionRecordingPreferences` | [ConnectionRecordingPreferences](shapes-1.md#connectionrecordingpreferences) | body |  | The set of preferences used for recording RDP connections in the requesting Amazon Web Services account and Amazon Web Services Region. This includes details such as which S3 bucket recordings are stored in. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-guiconnect/service/2021-05-01/ssm-guiconnect-2021-05-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-guiconnect.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ssm-guiconnect/2021-05-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 3 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ssm-guiconnect/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
