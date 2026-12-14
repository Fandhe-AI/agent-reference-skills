---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53profiles/service/2018-05-10/route53profiles-2018-05-10.json
---

# Route 53 Profiles data types (route53profiles)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `route53profiles`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53profiles/service/2018-05-10/route53profiles-2018-05-10.json#L4-L15 (shape `AccessDeniedException`, lines 4-15 of the model file, verbatim):

```json
    "com.amazonaws.route53profiles#AccessDeniedException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.route53profiles#ExceptionMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client)
- The current account doesn't have the IAM permissions required to perform the specified operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ConflictException

- Kind: structure (error, client)
- The request you submitted conflicts with an existing request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InternalServiceErrorException

- Kind: structure (error, client)
- An internal server error occured. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidNextTokenException

- Kind: structure (error, client)
- The `NextToken` you provided isn;t valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidParameterException

- Kind: structure (error, client)
- One or more parameters in this request are not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `FieldName` | string | no |  | The parameter field name for the invalid parameter exception. |

### LimitExceededException

- Kind: structure (error, client)
- The request caused one or more limits to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceType` | string | no |  | The resource type that caused the limits to be exceeded. |

### Profile

- Kind: structure
- A complex type that includes settings for a Route 53 Profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | ID of the Profile. |
| `Arn` | string | no | length 1..255 | The Amazon Resource Name (ARN) of the Profile. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | Name of the Profile. |
| `OwnerId` | string | no | length 12..32 | Amazon Web Services account ID of the Profile owner. |
| `Status` | [ProfileStatus](shapes-1.md#profilestatus) | no |  | The status for the Profile. |
| `StatusMessage` | string | no |  | Status message that includes additiona information about the Profile. |
| `ShareStatus` | [ShareStatus](shapes-1.md#sharestatus) | no |  | Sharing status for the Profile. |
| `CreationTime` | timestamp | no |  | The date and time that the Profile was created, in Unix time format and Coordinated Universal Time (UTC). |
| `ModificationTime` | timestamp | no |  | The date and time that the Profile was modified, in Unix time format and Coordinated Universal Time (UTC). |
| `ClientToken` | string | no | length 1..255 | The `ClientToken` value that was assigned when the Profile was created. |

### ProfileAssociation

- Kind: structure
- An association between a Route 53 Profile and a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | ID of the Profile association. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | Name of the Profile association. |
| `OwnerId` | string | no | length 12..32 | Amazon Web Services account ID of the Profile association owner. |
| `ProfileId` | string | no | length 1..64 | ID of the Profile. |
| `ResourceId` | string | no | length 1..64 | The Amazon Resource Name (ARN) of the VPC. |
| `Status` | [ProfileStatus](shapes-1.md#profilestatus) | no |  | Status of the Profile association. |
| `StatusMessage` | string | no |  | Additional information about the Profile association. |
| `CreationTime` | timestamp | no |  | The date and time that the Profile association was created, in Unix time format and Coordinated Universal Time (UTC). |
| `ModificationTime` | timestamp | no |  | The date and time that the Profile association was modified, in Unix time format and Coordinated Universal Time (UTC). |
| `Priority` | integer | no | range 100..9900 | The priority of the Profile association. Route 53 VPC Resolver evaluates the Profile associations for a VPC in priority order, starting with the lowest value. Associations created without a priority have priority 100. |

### ProfileResourceAssociation

- Kind: structure
- The association between a Route 53 Profile and resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | ID of the Profile resource association. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | Name of the Profile resource association. |
| `OwnerId` | string | no | length 12..32 | Amazon Web Services account ID of the Profile resource association owner. |
| `ProfileId` | string | no | length 1..64 | Profile ID of the Profile that the resources are associated with. |
| `ResourceArn` | string | no | length 1..255 | The Amazon Resource Name (ARN) of the resource association. |
| `ResourceType` | string | no |  | Resource type, such as a private hosted zone, interface VPC endpoint, Resolver query log configuration, or DNS Firewall rule group. |
| `ResourceProperties` | string | no |  | If the DNS resource is a DNS Firewall rule group, this indicates the priority. |
| `Status` | [ProfileStatus](shapes-1.md#profilestatus) | no |  | Status of the Profile resource association. |
| `StatusMessage` | string | no |  | Additional information about the Profile resource association. |
| `CreationTime` | timestamp | no |  | The date and time that the Profile resource association was created, in Unix time format and Coordinated Universal Time (UTC). |
| `ModificationTime` | timestamp | no |  | The date and time that the Profile resource association was modified, in Unix time format and Coordinated Universal Time (UTC). |

### ProfileStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `DELETING` |  |
| `UPDATING` |  |
| `CREATING` |  |
| `DELETED` |  |
| `FAILED` |  |

### ProfileSummary

- Kind: structure
- Summary information about a Route 53 Profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | ID of the Profile. |
| `Arn` | string | no | length 1..255 | The Amazon Resource Name (ARN) of the Profile. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | Name of the Profile. |
| `ShareStatus` | [ShareStatus](shapes-1.md#sharestatus) | no |  | Share status of the Profile. |

### ResourceExistsException

- Kind: structure (error, client)
- The resource you are trying to associate, has already been associated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceType` | string | no |  | The resource type that caused the resource exists exception. |

### ResourceNotFoundException

- Kind: structure (error, client)
- The resource you are associating is not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceType` | string | no |  | The resource type that caused the resource not found exception. |

### ShareStatus

- Kind: enum

| Value | Description |
|---|---|
| `NOT_SHARED` |  |
| `SHARED_WITH_ME` |  |
| `SHARED_BY_ME` |  |

### Tag

- Kind: structure
- Tag for the Profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | Key associated with the `Tag`. |
| `Value` | string | yes | length 0..256 | Value for the Tag. |

### ThrottlingException

- Kind: structure (error, client)
- The request was throttled. Try again in a few minutes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client)
- You have provided an invalid command.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53profiles/service/2018-05-10/route53profiles-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
