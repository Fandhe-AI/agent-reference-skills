---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/freetier/service/2023-09-07/freetier-2023-09-07.json
---

# AWS Free Tier operations (freetier)

## Signature / Usage

Operations of `freetier` (sdkId `FreeTier`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetAccountActivity`

- Returns a specific activity record that is available to the customer.
- HTTP: `POST /` with `X-Amz-Target: AWSFreeTierService.GetAccountActivity`
- CLI: `aws freetier get-account-activity`
- boto3: `get_account_activity` (client `freetier`)
- IAM actions: `freetier:GetAccountActivity`
- Read-only

Request (`GetAccountActivityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activityId` | string | yes | length 32..32; pattern `^[a-zA-Z0-9]+$` | A unique identifier that identifies the activity. |
| `languageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code used to return translated title and description fields. |

Response (`GetAccountActivityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `activityId` | string | length 32..32; pattern `^[a-zA-Z0-9]+$` | A unique identifier that identifies the activity. |
| `title` | string | length 0..1024; pattern `^[\S\s]*$` | A short activity title. |
| `description` | string | length 0..1024; pattern `^[\S\s]*$` | Provides detailed information about the activity and its expected outcomes. |
| `status` | [ActivityStatus](shapes-1.md#activitystatus) |  | The current activity status. |
| `instructionsUrl` | string | length 0..1024; pattern `^[\S\s]*$` | The URL resource that provides guidance on activity requirements and completion. |
| `reward` | [ActivityReward](shapes-1.md#activityreward) |  | A reward granted upon activity completion. |
| `estimatedTimeToCompleteInMinutes` | integer |  | The estimated time to complete the activity. This is the duration in minutes. |
| `expiresAt` | timestamp |  | The time by which the activity must be completed to receive a reward. |
| `startedAt` | timestamp |  | The timestamp when the activity started. This field appears only for activities in the `IN_PROGRESS` or `COMPLETED` states. |
| `completedAt` | timestamp |  | The timestamp when the activity is completed. This field appears only for activities in the `COMPLETED` state. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetAccountActivity`, lines 1229-1252 of the model file, verbatim): Fetching an Account activity by id

```json
          {
            "title": "Fetching an Account activity by id",
            "input": {
              "activityId": "d622f48bf4014286a2686ab10cacfb2e",
              "languageCode": "en-US"
            },
            "output": {
              "activityId": "d622f48bf4014286a2686ab10cacfb2e",
              "title": "Configure Your Access in the AWS Identity and Access Management (IAM) center",
              "description": "Set up three notifications: one for your costs reach ...",
              "status": "COMPLETED",
              "instructionsUrl": "https://catalog.us-east-1.prod.workshops.aws/workshops/2a5fc82d-2b5f-4105-83c2-91a1b4d7abfe/en-US/2-foundation/lab1-create",
              "reward": {
                "credit": {
                  "amount": 20.0,
                  "unit": "USD"
                }
              },
              "estimatedTimeToCompleteInMinutes": 15,
              "expiresAt": "1985-10-12T23:20:50.520Z",
              "startedAt": "1985-04-12T23:20:50.520Z",
              "completedAt": "1985-06-12T23:20:50.520Z"
            }
          }
```

### `GetAccountPlanState`

- This returns all of the information related to the state of the account plan related to Free Tier.
- HTTP: `POST /` with `X-Amz-Target: AWSFreeTierService.GetAccountPlanState`
- CLI: `aws freetier get-account-plan-state`
- boto3: `get_account_plan_state` (client `freetier`)
- IAM actions: `freetier:GetAccountPlanState`
- Read-only

Request (`GetAccountPlanStateRequest`):

(no members)

Response (`GetAccountPlanStateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accountId` | string | pattern `^[0-9]{12}$` | A unique identifier that identifies the account. |
| `accountPlanType` | [AccountPlanType](shapes-1.md#accountplantype) |  | The plan type for the account. |
| `accountPlanStatus` | [AccountPlanStatus](shapes-1.md#accountplanstatus) |  | The current status for the account plan. |
| `accountPlanRemainingCredits` | [MonetaryAmount](shapes-1.md#monetaryamount) |  | The amount of credits remaining for the account. |
| `accountPlanExpirationDate` | timestamp |  | The timestamp for when the current account plan expires. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetAccountPlanState`, lines 1399-1412 of the model file, verbatim): Fetching account plan state by id

```json
          {
            "title": "Fetching account plan state by id",
            "input": {},
            "output": {
              "accountId": "111122223333",
              "accountPlanType": "FREE",
              "accountPlanStatus": "ACTIVE",
              "accountPlanExpirationDate": "2025-06-30T23:59:59Z",
              "accountPlanRemainingCredits": {
                "amount": 25.0,
                "unit": "USD"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `GetAccountPlanState`, lines 1413-1422 of the model file, verbatim): Attempt to fetch account plan state by id with insufficient permissions

```json
          {
            "title": "Attempt to fetch account plan state by id with insufficient permissions",
            "input": {},
            "error": {
              "shapeId": "com.amazonaws.freetier#AccessDeniedException",
              "content": {
                "message": "Access denied"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `GetAccountPlanState`, lines 1423-1432 of the model file, verbatim): Internal service error

```json
          {
            "title": "Internal service error",
            "input": {},
            "error": {
              "shapeId": "com.amazonaws.freetier#InternalServerException",
              "content": {
                "message": "An internal error occurred while processing your request"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `GetAccountPlanState`, lines 1433-1442 of the model file, verbatim): Attempt to fetch plan state by id for an account without account plan

```json
          {
            "title": "Attempt to fetch plan state by id for an account without account plan",
            "input": {},
            "error": {
              "shapeId": "com.amazonaws.freetier#ResourceNotFoundException",
              "content": {
                "message": "Account plan state could not be found"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `GetAccountPlanState`, lines 1443-1452 of the model file, verbatim): Request rate exceeds limits

```json
          {
            "title": "Request rate exceeds limits",
            "input": {},
            "error": {
              "shapeId": "com.amazonaws.freetier#ThrottlingException",
              "content": {
                "message": "Request rate limit exceeded"
              }
            }
          }
```

### `GetFreeTierUsage`

- Returns a list of all Free Tier usage objects that match your filters.
- HTTP: `POST /` with `X-Amz-Target: AWSFreeTierService.GetFreeTierUsage`
- CLI: `aws freetier get-free-tier-usage`
- boto3: `get_free_tier_usage` (client `freetier`)
- IAM actions: `freetier:GetFreeTierUsage`, `aws-portal:ViewBilling`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `freeTierUsages`

Request (`GetFreeTierUsageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | [Expression](shapes-1.md#expression) | no |  | An expression that specifies the conditions that you want each `FreeTierUsage` object to meet. |
| `maxResults` | integer | no | range 1..1000; model default `10` | The maximum number of results to return in the response. `MaxResults` means that there can be up to the specified number of values, but there might be fewer results based on your filters. |
| `nextToken` | string | no | length 1..8192; pattern `^[\S\s]*$` | The pagination token that indicates the next set of results to retrieve. |

Response (`GetFreeTierUsageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `freeTierUsages` | list<[FreeTierUsage](shapes-1.md#freetierusage)> |  | The list of Free Tier usage objects that meet your filter expression. |
| `nextToken` | string | length 1..8192; pattern `^[\S\s]*$` | The pagination token that indicates the next set of results to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAccountActivities`

- Returns a list of activities that are available. This operation supports pagination and filtering by status.
- HTTP: `POST /` with `X-Amz-Target: AWSFreeTierService.ListAccountActivities`
- CLI: `aws freetier list-account-activities`
- boto3: `list_account_activities` (client `freetier`)
- IAM actions: `freetier:ListAccountActivities`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `activities`
- Read-only

Request (`ListAccountActivitiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filterActivityStatuses` | list<[ActivityStatus](shapes-1.md#activitystatus)> | no |  | The activity status filter. This field can be used to filter the response by activities status. |
| `nextToken` | string | no | length 1..8192; pattern `^[\S\s]*$` | A token from a previous paginated response. If this is specified, the response includes records beginning from this token (inclusive), up to the number specified by `maxResults`. |
| `maxResults` | integer | no | range 1..1000; model default `10` | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. |
| `languageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code used to return translated titles. |

Response (`ListAccountActivitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `activities` | list<[ActivitySummary](shapes-1.md#activitysummary)> |  | A brief information about the activities. |
| `nextToken` | string | length 1..8192; pattern `^[\S\s]*$` | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpgradeAccountPlan`

- The account plan type for the Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: AWSFreeTierService.UpgradeAccountPlan`
- CLI: `aws freetier upgrade-account-plan`
- boto3: `upgrade_account_plan` (client `freetier`)
- IAM actions: `freetier:UpgradeAccountPlan`

Request (`UpgradeAccountPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountPlanType` | [AccountPlanType](shapes-1.md#accountplantype) | yes |  | The target account plan type. This makes it explicit about the change and latest value of the `accountPlanType`. |

Response (`UpgradeAccountPlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accountId` | string | pattern `^[0-9]{12}$` | A unique identifier that identifies the account. |
| `accountPlanType` | [AccountPlanType](shapes-1.md#accountplantype) |  | The type of plan for the account. |
| `accountPlanStatus` | [AccountPlanStatus](shapes-1.md#accountplanstatus) |  | This indicates the latest state of the account plan within its lifecycle. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpgradeAccountPlan`, lines 1953-1963 of the model file, verbatim): Upgrading an account plan to PAID

```json
          {
            "title": "Upgrading an account plan to PAID",
            "input": {
              "accountPlanType": "PAID"
            },
            "output": {
              "accountId": "111122223333",
              "accountPlanType": "PAID",
              "accountPlanStatus": "NOT_STARTED"
            }
          },
```

Example from the model (`smithy.api#examples` of `UpgradeAccountPlan`, lines 1964-1975 of the model file, verbatim): Attempt to upgrade an account with insufficient permissions

```json
          {
            "title": "Attempt to upgrade an account with insufficient permissions",
            "input": {
              "accountPlanType": "PAID"
            },
            "error": {
              "shapeId": "com.amazonaws.freetier#AccessDeniedException",
              "content": {
                "message": "Access denied"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `UpgradeAccountPlan`, lines 1976-1987 of the model file, verbatim): Attempt to downgrade an account from PAID to FREE

```json
          {
            "title": "Attempt to downgrade an account from PAID to FREE",
            "input": {
              "accountPlanType": "FREE"
            },
            "error": {
              "shapeId": "com.amazonaws.freetier#ValidationException",
              "content": {
                "message": "The Account Plan can not be updated from to PAID to FREE"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `UpgradeAccountPlan`, lines 1988-1999 of the model file, verbatim): Internal service error

```json
          {
            "title": "Internal service error",
            "input": {
              "accountPlanType": "PAID"
            },
            "error": {
              "shapeId": "com.amazonaws.freetier#InternalServerException",
              "content": {
                "message": "An internal error occurred while processing your request"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `UpgradeAccountPlan`, lines 2000-2011 of the model file, verbatim): Attempt to upgrade a non-existent account plan

```json
          {
            "title": "Attempt to upgrade a non-existent account plan",
            "input": {
              "accountPlanType": "PAID"
            },
            "error": {
              "shapeId": "com.amazonaws.freetier#ResourceNotFoundException",
              "content": {
                "message": "Unable to upgrade account plan: account plan state could not be found"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `UpgradeAccountPlan`, lines 2012-2023 of the model file, verbatim): Request rate exceeds limits

```json
          {
            "title": "Request rate exceeds limits",
            "input": {
              "accountPlanType": "PAID"
            },
            "error": {
              "shapeId": "com.amazonaws.freetier#ThrottlingException",
              "content": {
                "message": "Request rate limit exceeded"
              }
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/freetier/service/2023-09-07/freetier-2023-09-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_freetier.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/freetier/2023-09-07/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/freetier/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
