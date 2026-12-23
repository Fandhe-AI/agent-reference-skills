---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/coda-access/service/2026-10-07/coda-access-2026-10-07.json
---

# AWS IAM CODA Access data types (coda-access)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `coda-access`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/coda-access/service/2026-10-07/coda-access-2026-10-07.json#L4-L19 (shape `AccessDeniedException`, lines 4-19 of the model file, verbatim):

```json
    "com.amazonaws.codaaccess#AccessDeniedException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.codaaccess#errorMessage",
          "traits": {
            "smithy.api#documentation": "<p>The error description.</p>",
            "smithy.api#required": {}
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You don't have permission to perform this action.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client)
- You don't have permission to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The error description. |

### GrantContext

- Kind: structure
- The values that you present to the STS AssumeRole operation to assume a capability grant's role, with the role that they are bound to and their expiration time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 20..1011; pattern `^arn:aws[a-z0-9-]*:iam::[0-9]{12}:role/.+$` | The ARN of the role to assume. The grant context is valid only for this role. |
| `ProvidedContext` | [ProvidedContext](shapes-1.md#providedcontext) | yes |  | The entry to pass in `ProvidedContexts` on AssumeRole. |
| `ExpiresAt` | timestamp | yes |  | The date and time when the grant context expires. Present the grant context to AssumeRole before this time. |
| `RequestId` | string | yes | length 1..64; pattern `^[a-z0-9-]{1,64}$` | The request ID of the IssueGrantContext call, which is also the `x-amzn-RequestId` response header and the `requestID` of the call's CloudTrail event. Use this value to correlate the AssumeRole call with that event. |

### InternalServerException

- Kind: structure (error, server)
- The request failed because of an unexpected server-side error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The error description. |

### ProvidedContext

- Kind: structure
- A context assertion and the context provider that issued it. Pass the two values together as an entry of `ProvidedContexts` on AssumeRole, under the same member names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProviderArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:iam::[a-z0-9]*:contextProvider/[\w+=,.@-]+$` | The ARN of the IAM CODA context provider for STS. |
| `ContextAssertion` | string | yes | length 1..8192; sensitive | The signed, opaque assertion. Pass it through unaltered; any change invalidates it. |

### ThrottlingException

- Kind: structure (error, client)
- The request was rejected because of throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The error description. |

### ValidationException

- Kind: structure (error, client)
- The request was rejected because the input is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The error description. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/coda-access/service/2026-10-07/coda-access-2026-10-07.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
