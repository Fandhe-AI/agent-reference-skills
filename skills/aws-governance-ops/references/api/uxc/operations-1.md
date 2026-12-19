---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/uxc/service/2024-07-01/uxc-2024-07-01.json
---

# AWS User Experience Customization operations (uxc)

## Signature / Usage

Operations of `uxc` (sdkId `uxc`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetAccountCustomizations`

- Returns the current account customization settings, including account color, visible services, and visible Regions. Settings that you have not configured return their default values: visible Regions and visible services return `null`, and account color returns `none`.<br>Note:<br>The `visibleServices` and `visibleRegions` settings control only the appearance of services and Regions in the Amazon Web Services Management Console. They do not restrict access through the CLI, SDKs, or other APIs.
- HTTP: `GET /v1/account-customizations`
- CLI: `aws uxc get-account-customizations`
- boto3: `get_account_customizations` (client `uxc`)
- IAM actions: `uxc:GetAccountColor`, `uxc:GetAccountCustomizations`
- Read-only

Request (`GetAccountCustomizationsInput`):

(no members)

Response (`GetAccountCustomizationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accountColor` | [AccountColor](shapes-1.md#accountcolor) | body |  | The account color preference. A value of `none` indicates that you have not set a color. |
| `visibleServices` | list<string> | body | length ..500 | The list of Amazon Web Services service identifiers that are visible to the account in the Amazon Web Services Management Console. A value of `null` indicates that you have not configured this feature and all services are visible. For valid service identifiers, call [ListServices](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/APIReference/API_ListServices.html). |
| `visibleRegions` | list<string> | body | length ..100 | The list of Amazon Web Services Region codes that are visible to the account in the Amazon Web Services Management Console. A value of `null` indicates that you have not configured this feature and all Regions are visible. For a list of valid Region codes, see [Amazon Web Services Regions](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetAccountCustomizations`, lines 505-520 of the model file, verbatim): Get account customizations

```json
          {
            "title": "Get account customizations",
            "documentation": "Retrieves all account customization settings",
            "input": {},
            "output": {
              "accountColor": "green",
              "visibleServices": [
                "s3",
                "ec2"
              ],
              "visibleRegions": [
                "us-east-1",
                "us-west-2"
              ]
            }
          }
```

### `ListServices`

- Returns a paginated list of Amazon Web Services service identifiers that you can use as values for the `visibleServices` setting in [UpdateAccountCustomizations](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/APIReference/API_UpdateAccountCustomizations.html). The available services vary by Amazon Web Services partition. Use pagination to retrieve all results.<br>Note:<br>The `visibleServices` setting controls only the appearance of services in the Amazon Web Services Management Console. It does not restrict access through the CLI, SDKs, or other APIs.
- HTTP: `GET /v1/services`
- CLI: `aws uxc list-services`
- boto3: `list_services` (client `uxc`)
- IAM actions: `uxc:ListServices`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `services`
- Read-only

Request (`ListServicesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 32..512; pattern `^[-A-Za-z0-9+/_]+=*$` | The token for retrieving the next page of results. Use the `nextToken` value from a previous response. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return per page. |

Response (`ListServicesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 32..512; pattern `^[-A-Za-z0-9+/_]+=*$` | The token for retrieving the next page of results. This value is `null` when no more results are available. |
| `services` | list<string> | body | length ..500 | The list of available Amazon Web Services service identifiers. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAccountCustomizations`

- Updates one or more account customization settings. You can update account color, visible services, and visible Regions in a single request. Only the settings that you include in the request body are modified. Omitted settings remain unchanged. To reset a setting to its default behavior, set the value to `null` for visible Regions and visible services, or `none` for account color. This operation is idempotent.<br>Note:<br>The `visibleServices` and `visibleRegions` settings control only the appearance of services and Regions in the Amazon Web Services Management Console. They do not restrict access through the CLI, SDKs, or other APIs.
- HTTP: `PATCH /v1/account-customizations`
- CLI: `aws uxc update-account-customizations`
- boto3: `update_account_customizations` (client `uxc`)
- IAM actions: `uxc:DeleteAccountColor`, `uxc:PutAccountColor`, `uxc:UpdateAccountCustomizations`
- Idempotent

Request (`UpdateAccountCustomizationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountColor` | [AccountColor](shapes-1.md#accountcolor) | body | no |  | The account color preference to set. Set to `none` to reset to the default (no color). |
| `visibleServices` | list<string> | body | no | length ..500 | The list of Amazon Web Services service identifiers to make visible in the Amazon Web Services Management Console. Set to `null` to reset to the default, which makes all services visible. For valid service identifiers, call [ListServices](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/APIReference/API_ListServices.html). |
| `visibleRegions` | list<string> | body | no | length ..100 | The list of Amazon Web Services Region codes to make visible in the Amazon Web Services Management Console. Set to `null` to reset to the default, which makes all Regions visible. For a list of valid Region codes, see [Amazon Web Services Regions](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html). |

Response (`UpdateAccountCustomizationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accountColor` | [AccountColor](shapes-1.md#accountcolor) | body |  | The current account color preference after the update. |
| `visibleServices` | list<string> | body | length ..500 | The current list of visible service identifiers after the update. |
| `visibleRegions` | list<string> | body | length ..100 | The current list of visible Region codes after the update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateAccountCustomizations`, lines 801-824 of the model file, verbatim): Update account customizations

```json
          {
            "title": "Update account customizations",
            "documentation": "Updates account customization settings with new values",
            "input": {
              "accountColor": "green",
              "visibleServices": [
                "s3",
                "ec2",
                "lambda"
              ]
            },
            "output": {
              "accountColor": "green",
              "visibleServices": [
                "s3",
                "ec2",
                "lambda"
              ],
              "visibleRegions": [
                "us-east-1",
                "us-west-2"
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/uxc/service/2024-07-01/uxc-2024-07-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_uxc.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/uxc/2024-07-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/uxc/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
