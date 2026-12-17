---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/wellarchitected/service/2020-03-31/wellarchitected-2020-03-31.json
---

# AWS Well-Architected Tool operations (wellarchitected) (part 3/3)

## Signature / Usage

Operations of `wellarchitected` (sdkId `WellArchitected`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpgradeLensReview`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /workloads/{WorkloadId}/lensReviews/{LensAlias}/upgrade HTTP/1.1
```

## Options / Props

### `UpgradeLensReview`

- Upgrade lens review for a particular workload.
- HTTP: `PUT /workloads/{WorkloadId}/lensReviews/{LensAlias}/upgrade` (success 200)
- CLI: `aws wellarchitected upgrade-lens-review`
- boto3: `upgrade_lens_review` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpgradeLensReview`

Request (`UpgradeLensReviewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `MilestoneName` | string | body | yes | length 3..100 |  |
| `ClientRequestToken` | string | body | no | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpgradeProfileVersion`

- Upgrade a profile.
- HTTP: `PUT /workloads/{WorkloadId}/profiles/{ProfileArn}/upgrade` (success 200)
- CLI: `aws wellarchitected upgrade-profile-version`
- boto3: `upgrade_profile_version` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpgradeProfileVersion`

Request (`UpgradeProfileVersionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkloadId` | string | uri | yes | length 32..32; pattern `^[0-9a-f]{32}$` |  |
| `ProfileArn` | string | uri | yes | length ..2084; pattern `^arn:aws[-a-z]*:wellarchitected:[a-z]{2}(-gov)?-[a-z]+-\d:\d{12}:profile/[a-z0-9]+$` | The profile ARN. |
| `MilestoneName` | string | body | no | length 3..100 |  |
| `ClientRequestToken` | string | body | no | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpgradeReviewTemplateLensReview`

- Upgrade the lens review of a review template.
- HTTP: `PUT /reviewTemplates/{TemplateArn}/lensReviews/{LensAlias}/upgrade` (success 200)
- CLI: `aws wellarchitected upgrade-review-template-lens-review`
- boto3: `upgrade_review_template_lens_review` (client `wellarchitected`)
- IAM actions: `wellarchitected:UpgradeReviewTemplateLensReview`

Request (`UpgradeReviewTemplateLensReviewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 50..250; pattern `^arn:aws(-us-gov\|-iso(-[a-z])?\|-cn)?:wellarchitected:[a-z]{2}(-gov\|-iso([a-z])?)?-[a-z]+-\d:\d{12}:(review-template)/[a-f0-9]{32}$` | The ARN of the review template. |
| `LensAlias` | string | uri | yes | length 1..128 |  |
| `ClientRequestToken` | string | body | no | length 1..2048; pattern `^[\x00-\x7F]*$` |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/wellarchitected/service/2020-03-31/wellarchitected-2020-03-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_wellarchitected.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/wellarchitected/2020-03-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/wellarchitected/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
