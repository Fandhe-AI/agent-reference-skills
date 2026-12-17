---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra-ranking/service/2022-10-19/kendra-ranking-2022-10-19.json
---

# Amazon Kendra Intelligent Ranking data types (kendra-ranking)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `kendra-ranking`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra-ranking/service/2022-10-19/kendra-ranking-2022-10-19.json#L604-L616 (shape `AccessDeniedException`, lines 604-616 of the model file, verbatim):

```json
    "com.amazonaws.kendraranking#AccessDeniedException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.kendraranking#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You don\u2019t have sufficient access to perform this action. \n            Please ensure you have the required permission policies \n            and user accounts and try again.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don’t have sufficient access to perform this action. Please ensure you have the required permission policies and user accounts and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### CapacityUnitsConfiguration

- Kind: structure
- Sets additional capacity units configured for your rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the `Rescore` API. You can add and remove capacity units to fit your usage requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RescoreCapacityUnits` | integer | yes | range 0.. | The amount of extra capacity for your rescore execution plan.<br>A single extra capacity unit for a rescore execution plan provides 0.01 rescore requests per second. You can add up to 1000 extra capacity units. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- A conflict occurred with the request. Please fix any inconsistencies with your resources and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### Document

- Kind: structure
- Information about a document from a search service such as OpenSearch (self managed). Amazon Kendra Intelligent Ranking uses this information to rank and score on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..2048 | The identifier of the document from the search service. |
| `GroupId` | string | no | length 1..2048 | The optional group identifier of the document from the search service. Documents with the same group identifier are grouped together and processed as one document within the service. |
| `Title` | string | no | length 1..1024 | The title of the search service's document. |
| `Body` | string | no | length 1..2048; pattern `^\P{C}*$` | The body text of the search service's document. |
| `TokenizedTitle` | list<string> | no | length 1.. | The title of the search service's document represented as a list of tokens or words. You must choose to provide `Title` or `TokenizedTitle`. You cannot provide both. |
| `TokenizedBody` | list<string> | no | length 1.. | The body text of the search service's document represented as a list of tokens or words. You must choose to provide `Body` or `TokenizedBody`. You cannot provide both. |
| `OriginalScore` | float | yes | range -100000..100000 | The original document score or rank from the search service. Amazon Kendra Intelligent Ranking gives the document a new score or rank based on its intelligent search algorithms. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An issue occurred with the internal server used for your Amazon Kendra Intelligent Ranking service. Please wait a few minutes and try again, or contact [Support](http://aws.amazon.com/contact-us/) for help.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### RescoreExecutionPlanStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |

### RescoreExecutionPlanSummary

- Kind: structure
- Summary information for a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the `Rescore` API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of the rescore execution plan. |
| `Id` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the rescore execution plan. |
| `CreatedAt` | timestamp | no |  | The Unix timestamp when the rescore execution plan was created. |
| `UpdatedAt` | timestamp | no |  | The Unix timestamp when the rescore execution plan was last updated. |
| `Status` | [RescoreExecutionPlanStatus](shapes-1.md#rescoreexecutionplanstatus) | no |  | The current status of the rescore execution plan. When the value is `ACTIVE`, the rescore execution plan is ready for use. |

### RescoreResultItem

- Kind: structure
- A result item for a document with a new relevancy score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentId` | string | no | length 1..2048 | The identifier of the document from the search service. |
| `Score` | float | no | range -100000..100000 | The relevancy score or rank that Amazon Kendra Intelligent Ranking gives to the result. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource you want to use doesn't exist. Please check you have provided the correct resource and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### ResourceUnavailableException

- Kind: structure (error, client, HTTP 404)
- The resource you want to use is unavailable. Please check you have provided the correct resource information and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You have exceeded the set limits for your Amazon Kendra Intelligent Ranking service. Please see [Quotas](https://docs.aws.amazon.com/kendra/latest/dg/quotas.html) for more information, or contact [Support](http://aws.amazon.com/contact-us/) to inquire about an increase of limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### Tag

- Kind: structure
- A key-value pair that identifies or categorizes a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the `Rescore` API. You can also use a tag to help control access to a rescore execution plan. A tag key and value can consist of Unicode letters, digits, white space, and any of the following symbols: \_ . : / = + - @.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key for the tag. Keys are not case sensitive and must be unique. |
| `Value` | string | yes | length 0..256 | The value associated with the tag. The value can be an empty string but it can't be null. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling. Please reduce the number of requests and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints set by the Amazon Kendra Intelligent Ranking service. Please provide the correct input and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra-ranking/service/2022-10-19/kendra-ranking-2022-10-19.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
