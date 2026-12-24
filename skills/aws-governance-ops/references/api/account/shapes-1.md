---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/account/service/2021-02-01/account-2021-02-01.json
---

# AWS Account data types (account)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `account`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/account/service/2021-02-01/account-2021-02-01.json#L2817-L2836 (shape `PrimaryEmailMpaStatus`, lines 2817-2836 of the model file, verbatim):

```json
    "com.amazonaws.account#PrimaryEmailMpaStatus": {
      "type": "structure",
      "members": {
        "SessionArn": {
          "target": "com.amazonaws.account#MpaSessionArn",
          "traits": {
            "smithy.api#documentation": "<p>The Amazon Resource Name (ARN) of the approval session.</p>"
          }
        },
        "Status": {
          "target": "com.amazonaws.account#PrimaryEmailMpaSessionStatus",
          "traits": {
            "smithy.api#documentation": "<p>The status of the approval session. Valid values:</p> <ul> <li> <p> <code>PENDING_APPROVAL</code>: The approval session is waiting for a decision from the account's multi-party approval team.</p> </li> <li> <p> <code>APPROVED</code>: The approval session ended with the team's approval.</p> </li> <li> <p> <code>CANCELLED</code>: The approval session was canceled.</p> </li> <li> <p> <code>FAILED</code>: The approval session failed.</p> </li> </ul>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Describes the multi-party approval status of a primary email update. This structure is present only when the update required multi-party approval.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The operation failed because the calling identity doesn't have the minimum required permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `errorType` | string | no |  | The value populated to the `x-amzn-ErrorType` response header by API Gateway. |

### AlternateContact

- Kind: structure
- A structure that contains the details of an alternate contact associated with an Amazon Web Services account

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64; sensitive | The name associated with this alternate contact. |
| `Title` | string | no | length 1..50; sensitive | The title associated with this alternate contact. |
| `EmailAddress` | string | no | length 1..254; pattern `^[\s]*[\w+=.#\|!&-]+@[\w.-]+\.[\w]+[\s]*$`; sensitive | The email address associated with this alternate contact. |
| `PhoneNumber` | string | no | length 1..25; pattern `^[\s0-9()+-]+$`; sensitive | The phone number associated with this alternate contact. |
| `AlternateContactType` | string | no |  | The type of alternate contact. |

### ConfigurationRequestDetails

- Kind: structure
- Describes a request to change the multi-party approval configuration of an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentTeamSessionArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:session/[a-zA-Z0-9._-]+/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of the approval session for the team that was associated with the account when the request started. This member is omitted when the request enables multi-party approval. |
| `NewTeamSessionArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:session/[a-zA-Z0-9._-]+/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of the approval session for the requested team. This member is omitted for `DeleteMpaConfiguration`. |
| `Operation` | string | no |  | The operation that created the request, either `PutMpaConfiguration` or `DeleteMpaConfiguration`. |
| `Status` | string | no |  | The status of the configuration request. Valid values:<br>- `PENDING`: The request is waiting for one or more approvals.<br>- `APPROVED`: The request received every required approval, and the change took effect.<br>- `FAILED` or `CANCELLED`: The request ended without the change taking effect. |
| `RequestedTeamArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:approval-team/[a-zA-Z0-9._-]+$` | For `PutMpaConfiguration`, the Amazon Resource Name (ARN) of the team that the request associates with the account. This member is omitted for `DeleteMpaConfiguration`. |
| `RequestedProtectedActionsVersion` | string | no |  | For `PutMpaConfiguration`, the version of protected actions that the request applies. |
| `StartedAt` | timestamp | no |  | The date and time when the request started, in ISO 8601 format. |
| `CompletedAt` | timestamp | no |  | The date and time when the request ended, in ISO 8601 format. This member is omitted while the request is pending. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:<br>- You try to enable a Region that is currently being disabled (in a status of DISABLING).<br>- You try to change an account’s root user email to an email address that is already in use.<br>- The primary contact phone number changes after you call `SendPhoneNumberVerification` and before you call `VerifyPhoneNumber`.<br>- You call `PutMpaConfiguration` or `DeleteMpaConfiguration` while the account has a pending multi-party approval configuration request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `errorType` | string | no |  | The value populated to the `x-amzn-ErrorType` response header by API Gateway. |

### ContactInformation

- Kind: structure
- Contains the details of the primary contact information associated with an Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FullName` | string | yes | length 1..50; sensitive | The full name of the primary contact address. |
| `AddressLine1` | string | yes | length 1..60; sensitive | The first line of the primary contact address. |
| `AddressLine2` | string | no | length 1..60; sensitive | The second line of the primary contact address, if any. |
| `AddressLine3` | string | no | length 1..60; sensitive | The third line of the primary contact address, if any. |
| `City` | string | yes | length 1..50; sensitive | The city of the primary contact address. |
| `StateOrRegion` | string | no | length 1..50; sensitive | The state or region of the primary contact address. If the mailing address is within the United States (US), the value in this field can be either a two character state code (for example, `NJ`) or the full state name (for example, `New Jersey`). This field is required in the following countries: `US`, `CA`, `GB`, `DE`, `JP`, `IN`, and `BR`. |
| `DistrictOrCounty` | string | no | length 1..50; sensitive | The district or county of the primary contact address, if any. |
| `PostalCode` | string | yes | length 1..20; sensitive | The postal code of the primary contact address. |
| `CountryCode` | string | yes | length 2..2; sensitive | The ISO-3166 two-letter country code for the primary contact address. |
| `PhoneNumber` | string | yes | length 1..20; pattern `^[+][\s0-9()-]+$`; sensitive | The phone number of the primary contact information. The number will be validated and, in some countries, checked for activation. |
| `CompanyName` | string | no | length 1..50; sensitive | The name of the company associated with the primary contact information, if any. |
| `WebsiteUrl` | string | no | length 1..256; sensitive | The URL of the website associated with the primary contact information, if any. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The operation failed because of an error internal to Amazon Web Services. Try your operation again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `errorType` | string | no |  | The value populated to the `x-amzn-ErrorType` response header by API Gateway. |

### PrimaryEmailMpaStatus

- Kind: structure
- Describes the multi-party approval status of a primary email update. This structure is present only when the update required multi-party approval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:session/[a-zA-Z0-9._-]+/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of the approval session. |
| `Status` | string | no |  | The status of the approval session. Valid values:<br>- `PENDING_APPROVAL`: The approval session is waiting for a decision from the account's multi-party approval team.<br>- `APPROVED`: The approval session ended with the team's approval.<br>- `CANCELLED`: The approval session was canceled.<br>- `FAILED`: The approval session failed. |

### Region

- Kind: structure
- This is a structure that expresses the Region for a given account, consisting of a name and opt-in status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | no | length 1..50 | The Region code of a given Region (for example, `us-east-1`). |
| `RegionOptStatus` | string | no |  | One of potential statuses a Region can undergo (Enabled, Enabling, Disabled, Disabling, Enabled_By_Default). |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The operation failed because it specified a resource that can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `errorType` | string | no |  | The value populated to the `x-amzn-ErrorType` response header by API Gateway. |

### ResourceUnavailableException

- Kind: structure (error, client, HTTP 424)
- The operation failed because it specified a resource that is not currently available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `errorType` | string | no |  | The value populated to the `x-amzn-ErrorType` response header by API Gateway. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- The operation failed because it was called too frequently and exceeded a throttle limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `errorType` | string | no |  | The value populated to the `x-amzn-ErrorType` response header by API Gateway. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The operation failed because one of the input parameters was invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | sensitive | The message that informs you about what was invalid about the request. |
| `reason` | string | no |  | The reason that validation failed. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The field where the invalid entry was detected. |

### ValidationExceptionField

- Kind: structure
- The input failed to meet the constraints specified by the Amazon Web Services service in a specified field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The field name where the invalid entry was detected. |
| `message` | string | yes | sensitive | A message about the validation exception. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/account/service/2021-02-01/account-2021-02-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
