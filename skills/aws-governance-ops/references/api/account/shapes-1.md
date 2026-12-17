---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account/service/2021-02-01/account-2021-02-01.json
---

# AWS Account data types (account)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `account`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account/service/2021-02-01/account-2021-02-01.json#L2758-L2777 (shape `Region`, lines 2758-2777 of the model file, verbatim):

```json
    "com.amazonaws.account#Region": {
      "type": "structure",
      "members": {
        "RegionName": {
          "target": "com.amazonaws.account#RegionName",
          "traits": {
            "smithy.api#documentation": "<p>The Region code of a given Region (for example, <code>us-east-1</code>).</p>"
          }
        },
        "RegionOptStatus": {
          "target": "com.amazonaws.account#RegionOptStatus",
          "traits": {
            "smithy.api#documentation": "<p>One of potential statuses a Region can undergo (Enabled, Enabling, Disabled, Disabling, Enabled_By_Default).</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>This is a structure that expresses the Region for a given account, consisting of a name and opt-in status.</p>"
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

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request could not be processed because of a conflict in the current status of the resource. For example, this happens if you try to enable a Region that is currently being disabled (in a status of DISABLING) or if you try to change an account’s root user email to an email address which is already in use.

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

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account/service/2021-02-01/account-2021-02-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
