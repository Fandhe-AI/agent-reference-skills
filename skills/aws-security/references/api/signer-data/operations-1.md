---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/signer-data/service/2017-08-25/signer-data-2017-08-25.json
---

# AWS Signer Data Plane operations (signer-data)

## Signature / Usage

Operations of `signer-data` (sdkId `Signer Data`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetRevocationStatus`

- Retrieves the revocation status for a signed artifact by checking if the signing profile, job, or certificate has been revoked.
- HTTP: `GET /revocations`
- CLI: `aws signer-data get-revocation-status`
- boto3: `get_revocation_status` (client `signer-data`)
- IAM actions: `signer:GetRevocationStatus`
- Read-only

Request (`GetRevocationStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `signatureTimestamp` | timestamp | query `signatureTimestamp` | yes |  | The timestamp when the artifact was signed, in ISO 8601 format. |
| `platformId` | string | query `platformId` | yes | pattern `^[a-zA-Z0-9_-]+$` | The platform identifier for the signing platform used. |
| `profileVersionArn` | string | query `profileVersionArn` | yes | length 20..2048 | The ARN of the signing profile version used to sign the artifact. |
| `jobArn` | string | query `jobArn` | yes | length 20..2048 | The ARN of the signing job that produced the signature. |
| `certificateHashes` | list<string> | query `certificateHashes` | yes |  | List of certificate hashes to check for revocation. |

Response (`GetRevocationStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `revokedEntities` | list<string> | body |  | List of entity identifiers that have been revoked. Empty if no revocations found. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetRevocationStatus`, lines 69-84 of the model file, verbatim): Check revocation status for a signed artifact

```json
          {
            "title": "Check revocation status for a signed artifact",
            "documentation": "Checks if a signing profile, job, or certificate has been revoked for a given artifact.",
            "input": {
              "signatureTimestamp": 1700000000,
              "platformId": "Notation-OCI-SHA384-ECDSA",
              "profileVersionArn": "arn:aws:signer:us-east-1:123456789012:/signing-profiles/my-profile/v1",
              "jobArn": "arn:aws:signer:us-east-1:123456789012:/signing-jobs/my-job-id",
              "certificateHashes": [
                "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
              ]
            },
            "output": {
              "revokedEntities": []
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/signer-data/service/2017-08-25/signer-data-2017-08-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_signer.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/signer-data/2017-08-25/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/signer-data/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
