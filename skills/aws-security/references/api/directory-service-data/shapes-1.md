---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/directory-service-data/service/2023-05-31/directory-service-data-2023-05-31.json
---

# AWS Directory Service Data data types (directory-service-data)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `directory-service-data`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/directory-service-data/service/2023-05-31/directory-service-data-2023-05-31.json#L212-L224 (shape `ConflictException`, lines 212-224 of the model file, verbatim):

```json
    "com.amazonaws.directoryservicedata#ConflictException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.directoryservicedata#ExceptionMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p> This error will occur when you try to create a resource that conflicts with an existing\n      object. It can also occur when adding a member to a group that the member is already\n      in.</p>\n         <p> This error can be caused by a request sent within the 8-hour idempotency window with the\n      same client token but different input parameters. Client tokens should not be re-used across\n      different requests. After 8 hours, any request with the same client token is treated as a new\n      request. </p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 409
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have permission to perform the request or access the directory. It can also occur when the `DirectoryId` doesn't exist or the user, member, or group might be outside of your organizational unit (OU).<br>Make sure that you have the authentication and authorization to perform the action. Review the directory information in the request, and make sure that the object isn't outside of your OU.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [AccessDeniedReason](shapes-1.md#accessdeniedreason) | no |  | Reason the request was unauthorized. |

### AccessDeniedReason

- Kind: enum

| Value | Description |
|---|---|
| `IAM_AUTH` |  |
| `DIRECTORY_AUTH` |  |
| `DATA_DISABLED` |  |

### AttributeValue

- Kind: union
- The data type for an attribute. Each attribute value is described as a name-value pair. The name is the AD schema name, and the value is the data itself. For a list of supported attributes, see [Directory Service Data Attributes](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ad_data_attributes.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S` | string | no | length 1..1024; sensitive | Indicates that the attribute type value is a string. For example:<br>`"S": "S Group"` |
| `N` | long | no | sensitive | Indicates that the attribute type value is a number. For example:<br>`"N": "16"` |
| `BOOL` | boolean | no | sensitive | Indicates that the attribute type value is a boolean. For example:<br>`"BOOL": true` |
| `SS` | list<string> | no | length 0..25; sensitive | Indicates that the attribute type value is a string set. For example:<br>`"SS": ["sample_service_class/host.sample.com:1234/sample_service_name_1", "sample_service_class/host.sample.com:1234/sample_service_name_2"]` |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- This error will occur when you try to create a resource that conflicts with an existing object. It can also occur when adding a member to a group that the member is already in.<br>This error can be caused by a request sent within the 8-hour idempotency window with the same client token but different input parameters. Client tokens should not be re-used across different requests. After 8 hours, any request with the same client token is treated as a new request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DirectoryUnavailableException

- Kind: structure (error, client, HTTP 400)
- The request could not be completed due to a problem in the configuration or current state of the specified directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [DirectoryUnavailableReason](shapes-1.md#directoryunavailablereason) | no |  | Reason the request failed for the specified directory. |

### DirectoryUnavailableReason

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_DIRECTORY_STATE` |  |
| `DIRECTORY_TIMEOUT` |  |
| `DIRECTORY_RESOURCES_EXCEEDED` |  |
| `NO_DISK_SPACE` |  |
| `TRUST_AUTH_FAILURE` |  |

### Group

- Kind: structure
- A group object that contains identifying information and attributes for a specified group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SID` | string | no | length 1..256 | The unique security identifier (SID) of the group. |
| `SAMAccountName` | string | yes | length 1..64; pattern `^[^:;\|=+"*?<>/\\,\[\]@]+$` | The name of the group. |
| `DistinguishedName` | string | no | length 1..256; sensitive | The [distinguished name](https://learn.microsoft.com/en-us/windows/win32/ad/object-names-and-identities#distinguished-name) of the object. |
| `GroupType` | [GroupType](shapes-1.md#grouptype) | no |  | The AD group type. For details, see [Active Directory security group type](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups#how-active-directory-security-groups-work). |
| `GroupScope` | [GroupScope](shapes-1.md#groupscope) | no |  | The scope of the AD group. For details, see [Active Directory security groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups#group-scope) |
| `OtherAttributes` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no | length 1..25 | An expression of one or more attributes, data types, and the values of a group. |

### GroupScope

- Kind: enum

| Value | Description |
|---|---|
| `DomainLocal` |  |
| `Global` |  |
| `Universal` |  |
| `BuiltinLocal` |  |

### GroupSummary

- Kind: structure
- A structure containing a subset of fields of a group object from a directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SID` | string | yes | length 1..256 | The unique security identifier (SID) of the group. |
| `SAMAccountName` | string | yes | length 1..64; pattern `^[^:;\|=+"*?<>/\\,\[\]@]+$` | The name of the group. |
| `GroupType` | [GroupType](shapes-1.md#grouptype) | yes |  | The AD group type. For details, see [Active Directory security group type](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups#how-active-directory-security-groups-work). |
| `GroupScope` | [GroupScope](shapes-1.md#groupscope) | yes |  | The scope of the AD group. For details, see [Active Directory security groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups#group-scope). |

### GroupType

- Kind: enum

| Value | Description |
|---|---|
| `Distribution` |  |
| `Security` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The operation didn't succeed because an internal error occurred. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Member

- Kind: structure
- A member object that contains identifying information for a specified member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SID` | string | yes | length 1..256 | The unique security identifier (SID) of the group member. |
| `SAMAccountName` | string | yes | length 1..63; pattern `^[^:;\|=+"*?<>/\\,\[\]@]+$` | The name of the group member. |
| `MemberType` | [MemberType](shapes-1.md#membertype) | yes |  | The AD type of the member object. |

### MemberType

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `GROUP` |  |
| `COMPUTER` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource couldn't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The limit on the number of requests per second has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `RetryAfterSeconds` | integer | no |  | The recommended amount of seconds to retry after a throttling exception. |

### UpdateType

- Kind: enum

| Value | Description |
|---|---|
| `ADD` |  |
| `REPLACE` |  |
| `REMOVE` |  |

### User

- Kind: structure
- A user object that contains identifying information and attributes for a specified user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SID` | string | no | length 1..256 | The unique security identifier (SID) of the user. |
| `SAMAccountName` | string | yes | length 1..20; pattern `^[\w\-.]+$` | The name of the user. |
| `DistinguishedName` | string | no | length 1..256; sensitive | The [distinguished name](https://learn.microsoft.com/en-us/windows/win32/ad/object-names-and-identities#distinguished-name) of the object. |
| `UserPrincipalName` | string | no | length 1..256; sensitive | The UPN that is an internet-style login name for a user and based on the internet standard [RFC 822](https://datatracker.ietf.org/doc/html/rfc822). The UPN is shorter than the distinguished name and easier to remember. |
| `EmailAddress` | string | no | length 1..256; sensitive | The email address of the user. |
| `GivenName` | string | no | length 1..64; sensitive | The first name of the user. |
| `Surname` | string | no | length 1..64; sensitive | The last name of the user. |
| `Enabled` | boolean | no |  | Indicates whether the user account is active. |
| `OtherAttributes` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no | length 1..25 | An expression that includes one or more attributes, data types, and values of a user. |

### UserSummary

- Kind: structure
- A structure containing a subset of the fields of a user object from a directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SID` | string | yes | length 1..256 | The unique security identifier (SID) of the user. |
| `SAMAccountName` | string | yes | length 1..20; pattern `^[\w\-.]+$` | The name of the user. |
| `GivenName` | string | no | length 1..64; sensitive | The first name of the user. |
| `Surname` | string | no | length 1..64; sensitive | The last name of the user. |
| `Enabled` | boolean | yes |  | Indicates whether the user account is active. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request isn't valid. Review the details in the error message to update the invalid parameters or values in your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | Reason the request failed validation. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_REALM` |  |
| `INVALID_DIRECTORY_TYPE` |  |
| `INVALID_SECONDARY_REGION` |  |
| `INVALID_NEXT_TOKEN` |  |
| `INVALID_ATTRIBUTE_VALUE` |  |
| `INVALID_ATTRIBUTE_NAME` |  |
| `INVALID_ATTRIBUTE_FOR_USER` |  |
| `INVALID_ATTRIBUTE_FOR_GROUP` |  |
| `INVALID_ATTRIBUTE_FOR_SEARCH` |  |
| `INVALID_ATTRIBUTE_FOR_MODIFY` |  |
| `DUPLICATE_ATTRIBUTE` |  |
| `MISSING_ATTRIBUTE` |  |
| `ATTRIBUTE_EXISTS` |  |
| `LDAP_SIZE_LIMIT_EXCEEDED` |  |
| `LDAP_UNSUPPORTED_OPERATION` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/directory-service-data/service/2023-05-31/directory-service-data-2023-05-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
