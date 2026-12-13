---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/directory-service-data/service/2023-05-31/directory-service-data-2023-05-31.json
---

# AWS Directory Service Data operations (directory-service-data)

## Signature / Usage

Operations of `directory-service-data` (sdkId `Directory Service Data`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AddGroupMember`

- Adds an existing user, group, or computer as a group member.
- HTTP: `POST /GroupMemberships/AddGroupMember`
- CLI: `aws ds-data add-group-member`
- boto3: `add_group_member` (client `ds-data`)
- IAM actions: `ds-data:AddGroupMember`, `ds:AccessDSData`

Request (`AddGroupMemberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the group. |
| `GroupName` | string | body | yes | length 1..64; pattern `^[^:;\|=+"*?<>/\\,\[\]@]+$` | The name of the group. |
| `MemberName` | string | body | yes | length 1..63; pattern `^[^:;\|=+"*?<>/\\,\[\]@]+$` | The `SAMAccountName` of the user, group, or computer to add as a group member. |
| `MemberRealm` | string | body | no | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name that's associated with the group member. This parameter is required only when adding a member outside of your Managed Microsoft AD domain to a group inside of your Managed Microsoft AD domain. This parameter defaults to the Managed Microsoft AD domain.<br>Note:<br>This parameter is case insensitive. |
| `ClientToken` | string | body | no | length 1..128; pattern `^[\x00-\x7F]+$` | A unique and case-sensitive identifier that you provide to make sure the idempotency of the request, so multiple identical calls have the same effect as one single call.<br>A client token is valid for 8 hours after the first request that uses it completes. After 8 hours, any request with the same client token is treated as a new request. If the request succeeds, any future uses of that token will be idempotent for another 8 hours.<br>If you submit a request with the same client token but change one of the other parameters within the 8-hour idempotency window, Directory Service Data returns an `ConflictException`.<br>Note:<br>This parameter is optional when using the CLI or SDK. |

Response (`AddGroupMemberResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateGroup`

- Creates a new group.
- HTTP: `POST /Groups/CreateGroup`
- CLI: `aws ds-data create-group`
- boto3: `create_group` (client `ds-data`)
- IAM actions: `ds-data:CreateGroup`, `ds:AccessDSData`

Request (`CreateGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the group. |
| `SAMAccountName` | string | body | yes | length 1..64; pattern `^[^:;\|=+"*?<>/\\,\[\]@]+$` | The name of the group. |
| `GroupType` | [GroupType](shapes-1.md#grouptype) | body | no |  | The AD group type. For details, see [Active Directory security group type](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups#how-active-directory-security-groups-work). |
| `GroupScope` | [GroupScope](shapes-1.md#groupscope) | body | no |  | The scope of the AD group. For details, see [Active Directory security group scope](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups#group-scope). |
| `OtherAttributes` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | body | no | length 1..25 | An expression that defines one or more attributes with the data type and value of each attribute. |
| `ClientToken` | string | body | no | length 1..128; pattern `^[\x00-\x7F]+$` | A unique and case-sensitive identifier that you provide to make sure the idempotency of the request, so multiple identical calls have the same effect as one single call.<br>A client token is valid for 8 hours after the first request that uses it completes. After 8 hours, any request with the same client token is treated as a new request. If the request succeeds, any future uses of that token will be idempotent for another 8 hours.<br>If you submit a request with the same client token but change one of the other parameters within the 8-hour idempotency window, Directory Service Data returns an `ConflictException`.<br>Note:<br>This parameter is optional when using the CLI or SDK. |

Response (`CreateGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | body | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the group. |
| `SAMAccountName` | string | body | length 1..64; pattern `^[^:;\|=+"*?<>/\\,\[\]@]+$` | The name of the group. |
| `SID` | string | body | length 1..256 | The unique security identifier (SID) of the group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateUser`

- Creates a new user.
- HTTP: `POST /Users/CreateUser`
- CLI: `aws ds-data create-user`
- boto3: `create_user` (client `ds-data`)
- IAM actions: `ds-data:CreateUser`, `ds:AccessDSData`

Request (`CreateUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that’s associated with the user. |
| `SAMAccountName` | string | body | yes | length 1..20; pattern `^[\w\-.]+$` | The name of the user. |
| `EmailAddress` | string | body | no | length 1..256; sensitive | The email address of the user. |
| `GivenName` | string | body | no | length 1..64; sensitive | The first name of the user. |
| `Surname` | string | body | no | length 1..64; sensitive | The last name of the user. |
| `OtherAttributes` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | body | no | length 1..25 | An expression that defines one or more attribute names with the data type and value of each attribute. A key is an attribute name, and the value is a list of maps. For a list of supported attributes, see [Directory Service Data Attributes](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ad_data_attributes.html).<br>Note:<br>Attribute names are case insensitive. |
| `ClientToken` | string | body | no | length 1..128; pattern `^[\x00-\x7F]+$` | A unique and case-sensitive identifier that you provide to make sure the idempotency of the request, so multiple identical calls have the same effect as one single call.<br>A client token is valid for 8 hours after the first request that uses it completes. After 8 hours, any request with the same client token is treated as a new request. If the request succeeds, any future uses of that token will be idempotent for another 8 hours.<br>If you submit a request with the same client token but change one of the other parameters within the 8-hour idempotency window, Directory Service Data returns an `ConflictException`.<br>Note:<br>This parameter is optional when using the CLI or SDK. |

Response (`CreateUserResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | body | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory where the address block is added. |
| `SID` | string | body | length 1..256 | The unique security identifier (SID) of the user. |
| `SAMAccountName` | string | body | length 1..20; pattern `^[\w\-.]+$` | The name of the user. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteGroup`

- Deletes a group.
- HTTP: `POST /Groups/DeleteGroup`
- CLI: `aws ds-data delete-group`
- boto3: `delete_group` (client `ds-data`)
- IAM actions: `ds-data:DeleteGroup`, `ds:AccessDSData`

Request (`DeleteGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the group. |
| `SAMAccountName` | string | body | yes | length 1..64; pattern `^[^:;\|=+"*?<>/\\,\[\]@]+$` | The name of the group. |
| `ClientToken` | string | body | no | length 1..128; pattern `^[\x00-\x7F]+$` | A unique and case-sensitive identifier that you provide to make sure the idempotency of the request, so multiple identical calls have the same effect as one single call.<br>A client token is valid for 8 hours after the first request that uses it completes. After 8 hours, any request with the same client token is treated as a new request. If the request succeeds, any future uses of that token will be idempotent for another 8 hours.<br>If you submit a request with the same client token but change one of the other parameters within the 8-hour idempotency window, Directory Service Data returns an `ConflictException`.<br>Note:<br>This parameter is optional when using the CLI or SDK. |

Response (`DeleteGroupResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteUser`

- Deletes a user.
- HTTP: `POST /Users/DeleteUser`
- CLI: `aws ds-data delete-user`
- boto3: `delete_user` (client `ds-data`)
- IAM actions: `ds-data:DeleteUser`, `ds:AccessDSData`

Request (`DeleteUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the user. |
| `SAMAccountName` | string | body | yes | length 1..20; pattern `^[\w\-.]+$` | The name of the user. |
| `ClientToken` | string | body | no | length 1..128; pattern `^[\x00-\x7F]+$` | A unique and case-sensitive identifier that you provide to make sure the idempotency of the request, so multiple identical calls have the same effect as one single call.<br>A client token is valid for 8 hours after the first request that uses it completes. After 8 hours, any request with the same client token is treated as a new request. If the request succeeds, any future uses of that token will be idempotent for another 8 hours.<br>If you submit a request with the same client token but change one of the other parameters within the 8-hour idempotency window, Directory Service Data returns an `ConflictException`.<br>Note:<br>This parameter is optional when using the CLI or SDK. |

Response (`DeleteUserResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeGroup`

- Returns information about a specific group.
- HTTP: `POST /Groups/DescribeGroup`
- CLI: `aws ds-data describe-group`
- boto3: `describe_group` (client `ds-data`)
- IAM actions: `ds-data:DescribeGroup`, `ds:AccessDSData`
- Read-only

Request (`DescribeGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The Identifier (ID) of the directory associated with the group. |
| `Realm` | string | body | no | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name that's associated with the group.<br>Note:<br>This parameter is optional, so you can return groups outside of your Managed Microsoft AD domain. When no value is defined, only your Managed Microsoft AD groups are returned.<br>This value is case insensitive. |
| `SAMAccountName` | string | body | yes | length 1..64; pattern `^[^:;\|=+"*?<>/\\,\[\]@]+$` | The name of the group. |
| `OtherAttributes` | list<string> | body | no | length 1..25 | One or more attributes to be returned for the group. For a list of supported attributes, see [Directory Service Data Attributes](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ad_data_attributes.html). |

Response (`DescribeGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | body | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the group. |
| `Realm` | string | body | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name that's associated with the group. |
| `SID` | string | body | length 1..256 | The unique security identifier (SID) of the group. |
| `SAMAccountName` | string | body | length 1..64; pattern `^[^:;\|=+"*?<>/\\,\[\]@]+$` | The name of the group. |
| `DistinguishedName` | string | body | length 1..256; sensitive | The [distinguished name](https://learn.microsoft.com/en-us/windows/win32/ad/object-names-and-identities#distinguished-name) of the object. |
| `GroupType` | [GroupType](shapes-1.md#grouptype) | body |  | The AD group type. For details, see [Active Directory security group type](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups#how-active-directory-security-groups-work). |
| `GroupScope` | [GroupScope](shapes-1.md#groupscope) | body |  | The scope of the AD group. For details, see [Active Directory security groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups#group-scope). |
| `OtherAttributes` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | body | length 1..25 | The attribute values that are returned for the attribute names that are included in the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DescribeGroup`, lines 711-743 of the model file, verbatim): To return the attributes of a group

```json
          {
            "title": "To return the attributes of a group",
            "documentation": "The following command returns the mapped attributes for a group along with the display name, description, and GUID for the group.",
            "input": {
              "DirectoryId": "d-12233abcde",
              "OtherAttributes": [
                "displayName",
                "description",
                "objectGUID"
              ],
              "Realm": "example.domain.com",
              "SAMAccountName": "DevOpsMail"
            },
            "output": {
              "DirectoryId": "d-12233abcde",
              "DistinguishedName": "DevOpsmail",
              "GroupScope": "Global",
              "GroupType": "Distribution",
              "OtherAttributes": {
                "displayName": {
                  "S": "DevOps mailing list"
                },
                "description": {
                  "S": "A group for DevOps email."
                },
                "objectGUID": {
                  "S": "123456789"
                }
              },
              "SAMAccountName": "DevOpsMail",
              "SID": "S-1-5-55-678"
            }
          }
```

### `DescribeUser`

- Returns information about a specific user.
- HTTP: `POST /Users/DescribeUser`
- CLI: `aws ds-data describe-user`
- boto3: `describe_user` (client `ds-data`)
- IAM actions: `ds-data:DescribeUser`, `ds:AccessDSData`
- Read-only

Request (`DescribeUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the user. |
| `SAMAccountName` | string | body | yes | length 1..20; pattern `^[\w\-.]+$` | The name of the user. |
| `OtherAttributes` | list<string> | body | no | length 1..25 | One or more attribute names to be returned for the user. A key is an attribute name, and the value is a list of maps. For a list of supported attributes, see [Directory Service Data Attributes](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ad_data_attributes.html). |
| `Realm` | string | body | no | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name that's associated with the user.<br>Note:<br>This parameter is optional, so you can return users outside your Managed Microsoft AD domain. When no value is defined, only your Managed Microsoft AD users are returned.<br>This value is case insensitive. |

Response (`DescribeUserResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | body | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the user. |
| `Realm` | string | body | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name that's associated with the user. |
| `SID` | string | body | length 1..256 | The unique security identifier (SID) of the user. |
| `SAMAccountName` | string | body | length 1..20; pattern `^[\w\-.]+$` | The name of the user. |
| `DistinguishedName` | string | body | length 1..256; sensitive | The [distinguished name](https://learn.microsoft.com/en-us/windows/win32/ad/object-names-and-identities#distinguished-name) of the object. |
| `UserPrincipalName` | string | body | length 1..256; sensitive | The UPN that is an Internet-style login name for a user and is based on the Internet standard [RFC 822](https://datatracker.ietf.org/doc/html/rfc822). The UPN is shorter than the distinguished name and easier to remember. |
| `EmailAddress` | string | body | length 1..256; sensitive | The email address of the user. |
| `GivenName` | string | body | length 1..64; sensitive | The first name of the user. |
| `Surname` | string | body | length 1..64; sensitive | The last name of the user. |
| `Enabled` | boolean | body |  | Indicates whether the user account is active. |
| `OtherAttributes` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | body | length 1..25 | The attribute values that are returned for the attribute names that are included in the request.<br>Note:<br>Attribute names are case insensitive. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DescribeUser`, lines 892-931 of the model file, verbatim): To return the attributes of a user

```json
          {
            "title": "To return the attributes of a user",
            "documentation": "The following command returns the mapped attributes for a user along with the department, manager, IP phone, and date the user last set a password.",
            "input": {
              "DirectoryId": "d-12233abcde",
              "OtherAttributes": [
                "department",
                "manager",
                "ipPhone",
                "pwdLastSet"
              ],
              "Realm": "examplecorp.com",
              "SAMAccountName": "twhitlock"
            },
            "output": {
              "DirectoryId": "d-12233abcde",
              "DistinguishedName": "Terry Whitlock",
              "EmailAddress": "terry.whitlock@examplecorp.com",
              "Enabled": true,
              "GivenName": "Terry Whitlock",
              "OtherAttributes": {
                "department": {
                  "S": "communications"
                },
                "manager": {
                  "S": "OU=Users,DC=mmajors"
                },
                "ipPhone": {
                  "S": "111.111.111.111"
                },
                "pwdLastSet": {
                  "N": 0
                }
              },
              "SAMAccountName": "twhitlock",
              "SID": "123-456-7890",
              "Surname": "Whitlock",
              "UserPrincipalName": "terry.whitlock"
            }
          }
```

### `DisableUser`

- Deactivates an active user account. For information about how to enable an inactive user account, see [ResetUserPassword](https://docs.aws.amazon.com/directoryservice/latest/devguide/API_ResetUserPassword.html) in the Directory Service API Reference.
- HTTP: `POST /Users/DisableUser`
- CLI: `aws ds-data disable-user`
- boto3: `disable_user` (client `ds-data`)
- IAM actions: `ds-data:DisableUser`, `ds:AccessDSData`

Request (`DisableUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the user. |
| `SAMAccountName` | string | body | yes | length 1..20; pattern `^[\w\-.]+$` | The name of the user. |
| `ClientToken` | string | body | no | length 1..128; pattern `^[\x00-\x7F]+$` | A unique and case-sensitive identifier that you provide to make sure the idempotency of the request, so multiple identical calls have the same effect as one single call.<br>A client token is valid for 8 hours after the first request that uses it completes. After 8 hours, any request with the same client token is treated as a new request. If the request succeeds, any future uses of that token will be idempotent for another 8 hours.<br>If you submit a request with the same client token but change one of the other parameters within the 8-hour idempotency window, Directory Service Data returns an `ConflictException`.<br>Note:<br>This parameter is optional when using the CLI or SDK. |

Response (`DisableUserResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListGroupMembers`

- Returns member information for the specified group.<br>This operation supports pagination with the use of the `NextToken` request and response parameters. If more results are available, the `ListGroupMembers.NextToken` member contains a token that you pass in the next call to `ListGroupMembers`. This retrieves the next set of items.<br>You can also specify a maximum number of return results with the `MaxResults` parameter.
- HTTP: `POST /GroupMemberships/ListGroupMembers`
- CLI: `aws ds-data list-group-members`
- boto3: `list_group_members` (client `ds-data`)
- IAM actions: `ds-data:ListGroupMembers`, `ds:AccessDSData`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Members`
- Read-only

Request (`ListGroupMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the group. |
| `Realm` | string | body | no | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name that's associated with the group.<br>Note:<br>This parameter is optional, so you can return members from a group outside of your Managed Microsoft AD domain. When no value is defined, only members of your Managed Microsoft AD groups are returned.<br>This value is case insensitive. |
| `MemberRealm` | string | body | no | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name that's associated with the group member. This parameter defaults to the Managed Microsoft AD domain.<br>Note:<br>This parameter is optional and case insensitive. |
| `SAMAccountName` | string | body | yes | length 1..64; pattern `^[^:;\|=+"*?<>/\\,\[\]@]+$` | The name of the group. |
| `NextToken` | string | body | no | length 1..6144; sensitive | An encoded paging token for paginated calls that can be passed back to retrieve the next page. |
| `MaxResults` | integer | body | no | range 1..250 | The maximum number of results to be returned per request. |

Response (`ListGroupMembersResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | body | pattern `^d-[0-9a-f]{10}$` | Identifier (ID) of the directory associated with the group. |
| `Realm` | string | body | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name that's associated with the group. |
| `MemberRealm` | string | body | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name that's associated with the member. |
| `Members` | list<[Member](shapes-1.md#member)> | body |  | The member information that the request returns. |
| `NextToken` | string | body | length 1..6144; sensitive | An encoded paging token for paginated calls that can be passed back to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListGroupMembers`, lines 2348-2377 of the model file, verbatim): To list members of a group

```json
          {
            "title": "To list members of a group",
            "documentation": "The following command lists Marketing users in the trusted domain example.local.",
            "input": {
              "DirectoryId": "d-12233abcde",
              "SAMAccountName": "marketing",
              "MemberRealm": "example.local",
              "Realm": "examplecorp.com"
            },
            "output": {
              "DirectoryId": "d-12233abcde",
              "Members": [
                {
                  "SID": "S-1-5-11-111",
                  "SAMAccountName": "twhitlock",
                  "MemberType": "USER"
                },
                {
                  "SID": "S-1-5-11-112",
                  "SAMAccountName": "pcandella",
                  "MemberType": "USER"
                },
                {
                  "SID": "S-1-5-11-113",
                  "SAMAccountName": "jstiles",
                  "MemberType": "USER"
                }
              ]
            }
          }
```

### `ListGroups`

- Returns group information for the specified directory.<br>This operation supports pagination with the use of the `NextToken` request and response parameters. If more results are available, the `ListGroups.NextToken` member contains a token that you pass in the next call to `ListGroups`. This retrieves the next set of items.<br>You can also specify a maximum number of return results with the `MaxResults` parameter.
- HTTP: `POST /Groups/ListGroups`
- CLI: `aws ds-data list-groups`
- boto3: `list_groups` (client `ds-data`)
- IAM actions: `ds-data:ListGroups`, `ds:AccessDSData`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Groups`
- Read-only

Request (`ListGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the group. |
| `Realm` | string | body | no | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name associated with the directory.<br>Note:<br>This parameter is optional, so you can return groups outside of your Managed Microsoft AD domain. When no value is defined, only your Managed Microsoft AD groups are returned.<br>This value is case insensitive. |
| `NextToken` | string | body | no | length 1..6144; sensitive | An encoded paging token for paginated calls that can be passed back to retrieve the next page. |
| `MaxResults` | integer | body | no | range 1..250 | The maximum number of results to be returned per request. |

Response (`ListGroupsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | body | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the group. |
| `Realm` | string | body | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name associated with the group. |
| `Groups` | list<[GroupSummary](shapes-1.md#groupsummary)> | body |  | The group information that the request returns. |
| `NextToken` | string | body | length 1..6144; sensitive | An encoded paging token for paginated calls that can be passed back to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListGroups`, lines 2505-2532 of the model file, verbatim): To list domain groups

```json
          {
            "title": "To list domain groups",
            "documentation": "The following command lists the name and default attributes for groups on the examplecorp.com domain.",
            "input": {
              "DirectoryId": "d-12233abcde",
              "MaxResults": 123,
              "NextToken": "123456",
              "Realm": "examplecorp.com"
            },
            "output": {
              "DirectoryId": "d-12233abcde",
              "Groups": [
                {
                  "GroupScope": "BuiltinLocal",
                  "GroupType": "Security",
                  "SAMAccountName": "Administrators",
                  "SID": "S-1-5-32-544"
                },
                {
                  "GroupScope": "BuiltinLocal",
                  "GroupType": "Security",
                  "SAMAccountName": "Users",
                  "SID": "S-1-5-32-545"
                }
              ],
              "NextToken": "223456"
            }
          }
```

### `ListGroupsForMember`

- Returns group information for the specified member.<br>This operation supports pagination with the use of the `NextToken` request and response parameters. If more results are available, the `ListGroupsForMember.NextToken` member contains a token that you pass in the next call to `ListGroupsForMember`. This retrieves the next set of items.<br>You can also specify a maximum number of return results with the `MaxResults` parameter.
- HTTP: `POST /GroupMemberships/ListGroupsForMember`
- CLI: `aws ds-data list-groups-for-member`
- boto3: `list_groups_for_member` (client `ds-data`)
- IAM actions: `ds-data:ListGroupsForMember`, `ds:AccessDSData`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Groups`
- Read-only

Request (`ListGroupsForMemberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the member. |
| `Realm` | string | body | no | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name that's associated with the group.<br>Note:<br>This parameter is optional, so you can return groups outside of your Managed Microsoft AD domain. When no value is defined, only your Managed Microsoft AD groups are returned.<br>This value is case insensitive and defaults to your Managed Microsoft AD domain. |
| `MemberRealm` | string | body | no | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name that's associated with the group member.<br>Note:<br>This parameter is optional, so you can limit your results to the group members in a specific domain.<br>This parameter is case insensitive and defaults to `Realm` |
| `SAMAccountName` | string | body | yes | length 1..63; pattern `^[^:;\|=+"*?<>/\\,\[\]@]+$` | The `SAMAccountName` of the user, group, or computer that's a member of the group. |
| `NextToken` | string | body | no | length 1..6144; sensitive | An encoded paging token for paginated calls that can be passed back to retrieve the next page. |
| `MaxResults` | integer | body | no | range 1..250 | The maximum number of results to be returned per request. |

Response (`ListGroupsForMemberResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | body | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the member. |
| `Realm` | string | body | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain that's associated with the group. |
| `MemberRealm` | string | body | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain that's associated with the member. |
| `Groups` | list<[GroupSummary](shapes-1.md#groupsummary)> | body |  | The group information that the request returns. |
| `NextToken` | string | body | length 1..6144; sensitive | An encoded paging token for paginated calls that can be passed back to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListGroupsForMember`, lines 2578-2604 of the model file, verbatim): To list groups for a member

```json
          {
            "title": "To list groups for a member",
            "documentation": "The following command",
            "input": {
              "DirectoryId": "d-12233abcde",
              "SAMAccountName": "twhitlock",
              "MemberRealm": "example.local",
              "Realm": "examplecorp.com"
            },
            "output": {
              "DirectoryId": "d-12233abcde",
              "Groups": [
                {
                  "GroupScope": "BuiltinLocal",
                  "GroupType": "Security",
                  "SAMAccountName": "Administrators",
                  "SID": "S-1-5-32-544"
                },
                {
                  "GroupScope": "BuiltinLocal",
                  "GroupType": "Security",
                  "SAMAccountName": "Users",
                  "SID": "S-1-5-32-545"
                }
              ]
            }
          }
```

### `ListUsers`

- Returns user information for the specified directory.<br>This operation supports pagination with the use of the `NextToken` request and response parameters. If more results are available, the `ListUsers.NextToken` member contains a token that you pass in the next call to `ListUsers`. This retrieves the next set of items.<br>You can also specify a maximum number of return results with the `MaxResults` parameter.
- HTTP: `POST /Users/ListUsers`
- CLI: `aws ds-data list-users`
- boto3: `list_users` (client `ds-data`)
- IAM actions: `ds-data:ListUsers`, `ds:AccessDSData`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Users`
- Read-only

Request (`ListUsersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the user. |
| `Realm` | string | body | no | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name that's associated with the user.<br>Note:<br>This parameter is optional, so you can return users outside of your Managed Microsoft AD domain. When no value is defined, only your Managed Microsoft AD users are returned.<br>This value is case insensitive. |
| `NextToken` | string | body | no | length 1..6144; sensitive | An encoded paging token for paginated calls that can be passed back to retrieve the next page. |
| `MaxResults` | integer | body | no | range 1..250 | The maximum number of results to be returned per request. |

Response (`ListUsersResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | body | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the user. |
| `Realm` | string | body | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain that's associated with the user. |
| `Users` | list<[UserSummary](shapes-1.md#usersummary)> | body |  | The user information that the request returns. |
| `NextToken` | string | body | length 1..6144; sensitive | An encoded paging token for paginated calls that can be passed back to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListUsers`, lines 2798-2825 of the model file, verbatim): To list users in a realm

```json
          {
            "title": "To list users in a realm",
            "documentation": "The following command lists users on the examplecorp.com domain.",
            "input": {
              "DirectoryId": "d-12233abcde",
              "Realm": "examplecorp.com"
            },
            "output": {
              "DirectoryId": "d-12233abcde",
              "Users": [
                {
                  "SID": "S-1-5-11-111",
                  "SAMAccountName": "twhitlock",
                  "Enabled": true
                },
                {
                  "SID": "S-1-5-11-112",
                  "SAMAccountName": "pcandella",
                  "Enabled": true
                },
                {
                  "SID": "S-1-5-11-113",
                  "SAMAccountName": "jstiles",
                  "Enabled": true
                }
              ]
            }
          }
```

### `RemoveGroupMember`

- Removes a member from a group.
- HTTP: `POST /GroupMemberships/RemoveGroupMember`
- CLI: `aws ds-data remove-group-member`
- boto3: `remove_group_member` (client `ds-data`)
- IAM actions: `ds-data:RemoveGroupMember`, `ds:AccessDSData`

Request (`RemoveGroupMemberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the member. |
| `GroupName` | string | body | yes | length 1..64; pattern `^[^:;\|=+"*?<>/\\,\[\]@]+$` | The name of the group. |
| `MemberName` | string | body | yes | length 1..63; pattern `^[^:;\|=+"*?<>/\\,\[\]@]+$` | The `SAMAccountName` of the user, group, or computer to remove from the group. |
| `MemberRealm` | string | body | no | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name that's associated with the group member. This parameter defaults to the Managed Microsoft AD domain.<br>Note:<br>This parameter is optional and case insensitive. |
| `ClientToken` | string | body | no | length 1..128; pattern `^[\x00-\x7F]+$` | A unique and case-sensitive identifier that you provide to make sure the idempotency of the request, so multiple identical calls have the same effect as one single call.<br>A client token is valid for 8 hours after the first request that uses it completes. After 8 hours, any request with the same client token is treated as a new request. If the request succeeds, any future uses of that token will be idempotent for another 8 hours.<br>If you submit a request with the same client token but change one of the other parameters within the 8-hour idempotency window, Directory Service Data returns an `ConflictException`.<br>Note:<br>This parameter is optional when using the CLI or SDK. |

Response (`RemoveGroupMemberResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `SearchGroups`

- Searches the specified directory for a group. You can find groups that match the `SearchString` parameter with the value of their attributes included in the `SearchString` parameter.<br>This operation supports pagination with the use of the `NextToken` request and response parameters. If more results are available, the `SearchGroups.NextToken` member contains a token that you pass in the next call to `SearchGroups`. This retrieves the next set of items.<br>You can also specify a maximum number of return results with the `MaxResults` parameter.
- HTTP: `POST /Groups/SearchGroups`
- CLI: `aws ds-data search-groups`
- boto3: `search_groups` (client `ds-data`)
- IAM actions: `ds-data:DescribeGroup`, `ds-data:SearchGroups`, `ds:AccessDSData`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Groups`
- Read-only

Request (`SearchGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the group. |
| `SearchString` | string | body | yes | length 1..64; sensitive | The attribute value that you want to search for.<br>Note:<br>Wildcard `(*)` searches aren't supported. For a list of supported attributes, see [Directory Service Data Attributes](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ad_data_attributes.html). |
| `SearchAttributes` | list<string> | body | yes | length 1..25 | One or more data attributes that are used to search for a group. For a list of supported attributes, see [Directory Service Data Attributes](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ad_data_attributes.html). |
| `Realm` | string | body | no | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name that's associated with the group.<br>Note:<br>This parameter is optional, so you can return groups outside of your Managed Microsoft AD domain. When no value is defined, only your Managed Microsoft AD groups are returned.<br>This value is case insensitive. |
| `NextToken` | string | body | no | length 1..6144; sensitive | An encoded paging token for paginated calls that can be passed back to retrieve the next page. |
| `MaxResults` | integer | body | no | range 1..250 | The maximum number of results to be returned per request. |

Response (`SearchGroupsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | body | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the group. |
| `Realm` | string | body | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain that's associated with the group. |
| `Groups` | list<[Group](shapes-1.md#group)> | body |  | The group information that the request returns. |
| `NextToken` | string | body | length 1..6144; sensitive | An encoded paging token for paginated calls that can be passed back to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `SearchGroups`, lines 3162-3193 of the model file, verbatim): To search for groups

```json
          {
            "title": "To search for groups",
            "documentation": "The following command searches the examplecorp.com domain for groups with the GroupType security.",
            "input": {
              "DirectoryId": "d-12233abcde",
              "MaxResults": 123,
              "NextToken": "123456",
              "Realm": "examplecorp.com",
              "SearchAttributes": [
                "GroupScope"
              ],
              "SearchString": "Security"
            },
            "output": {
              "DirectoryId": "d-12233abcde",
              "Groups": [
                {
                  "GroupScope": "BuiltinLocal",
                  "GroupType": "Security",
                  "SAMAccountName": "Administrators",
                  "SID": "S-1-5-32-544"
                },
                {
                  "GroupScope": "BuiltinLocal",
                  "GroupType": "Security",
                  "SAMAccountName": "Users",
                  "SID": "S-1-5-32-545"
                }
              ],
              "NextToken": "223456"
            }
          }
```

### `SearchUsers`

- Searches the specified directory for a user. You can find users that match the `SearchString` parameter with the value of their attributes included in the `SearchString` parameter.<br>This operation supports pagination with the use of the `NextToken` request and response parameters. If more results are available, the `SearchUsers.NextToken` member contains a token that you pass in the next call to `SearchUsers`. This retrieves the next set of items.<br>You can also specify a maximum number of return results with the `MaxResults` parameter.
- HTTP: `POST /Users/SearchUsers`
- CLI: `aws ds-data search-users`
- boto3: `search_users` (client `ds-data`)
- IAM actions: `ds-data:DescribeUser`, `ds-data:SearchUsers`, `ds:AccessDSData`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Users`
- Read-only

Request (`SearchUsersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the user. |
| `Realm` | string | body | no | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain name that's associated with the user.<br>Note:<br>This parameter is optional, so you can return users outside of your Managed Microsoft AD domain. When no value is defined, only your Managed Microsoft AD users are returned.<br>This value is case insensitive. |
| `SearchString` | string | body | yes | length 1..64; sensitive | The attribute value that you want to search for.<br>Note:<br>Wildcard `(*)` searches aren't supported. For a list of supported attributes, see [Directory Service Data Attributes](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ad_data_attributes.html). |
| `SearchAttributes` | list<string> | body | yes | length 1..25 | One or more data attributes that are used to search for a user. For a list of supported attributes, see [Directory Service Data Attributes](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ad_data_attributes.html). |
| `NextToken` | string | body | no | length 1..6144; sensitive | An encoded paging token for paginated calls that can be passed back to retrieve the next page. |
| `MaxResults` | integer | body | no | range 1..250 | The maximum number of results to be returned per request. |

Response (`SearchUsersResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | body | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory where the address block is added. |
| `Realm` | string | body | length 1..255; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The domain that's associated with the user. |
| `Users` | list<[User](shapes-1.md#user)> | body |  | The user information that the request returns. |
| `NextToken` | string | body | length 1..6144; sensitive | An encoded paging token for paginated calls that can be passed back to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `SearchUsers`, lines 3326-3358 of the model file, verbatim): To search for users

```json
          {
            "title": "To search for users",
            "documentation": "The following command searches for users in the domain based on the SearchAttributes.",
            "input": {
              "DirectoryId": "d-12233abcde",
              "Realm": "examplecorp.com",
              "SearchAttributes": [
                "department"
              ],
              "SearchString": "DevOps"
            },
            "output": {
              "DirectoryId": "d-12233abcde",
              "NextToken": "223456",
              "Users": [
                {
                  "SID": "S-1-5-11-111",
                  "SAMAccountName": "twhitlock",
                  "EmailAddress": "twhitlock@examplecorp.com"
                },
                {
                  "SID": "S-1-5-11-112",
                  "SAMAccountName": "pcandella",
                  "EmailAddress": "pcandella@examplecorp.com"
                },
                {
                  "SID": "S-1-5-11-113",
                  "SAMAccountName": "jstiles",
                  "EmailAddress": "jstiles@examplecorp.com"
                }
              ]
            }
          }
```

### `UpdateGroup`

- Updates group information.
- HTTP: `POST /Groups/UpdateGroup`
- CLI: `aws ds-data update-group`
- boto3: `update_group` (client `ds-data`)
- IAM actions: `ds-data:UpdateGroup`, `ds:AccessDSData`

Request (`UpdateGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the group. |
| `SAMAccountName` | string | body | yes | length 1..64; pattern `^[^:;\|=+"*?<>/\\,\[\]@]+$` | The name of the group. |
| `GroupType` | [GroupType](shapes-1.md#grouptype) | body | no |  | The AD group type. For details, see [Active Directory security group type](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups#how-active-directory-security-groups-work). |
| `GroupScope` | [GroupScope](shapes-1.md#groupscope) | body | no |  | The scope of the AD group. For details, see [Active Directory security groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups#group-scope). |
| `OtherAttributes` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | body | no | length 1..25 | An expression that defines one or more attributes with the data type and the value of each attribute. |
| `UpdateType` | [UpdateType](shapes-1.md#updatetype) | body | no |  | The type of update to be performed. If no value exists for the attribute, use `ADD`. Otherwise, use `REPLACE` to change an attribute value or `REMOVE` to clear the attribute value. |
| `ClientToken` | string | body | no | length 1..128; pattern `^[\x00-\x7F]+$` | A unique and case-sensitive identifier that you provide to make sure the idempotency of the request, so multiple identical calls have the same effect as one single call.<br>A client token is valid for 8 hours after the first request that uses it completes. After 8 hours, any request with the same client token is treated as a new request. If the request succeeds, any future uses of that token will be idempotent for another 8 hours.<br>If you submit a request with the same client token but change one of the other parameters within the 8-hour idempotency window, Directory Service Data returns an `ConflictException`.<br>Note:<br>This parameter is optional when using the CLI or SDK. |

Response (`UpdateGroupResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateUser`

- Updates user information.
- HTTP: `POST /Users/UpdateUser`
- CLI: `aws ds-data update-user`
- boto3: `update_user` (client `ds-data`)
- IAM actions: `ds-data:UpdateUser`, `ds:AccessDSData`

Request (`UpdateUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | query `DirectoryId` | yes | pattern `^d-[0-9a-f]{10}$` | The identifier (ID) of the directory that's associated with the user. |
| `SAMAccountName` | string | body | yes | length 1..20; pattern `^[\w\-.]+$` | The name of the user. |
| `EmailAddress` | string | body | no | length 1..256; sensitive | The email address of the user. |
| `GivenName` | string | body | no | length 1..64; sensitive | The first name of the user. |
| `Surname` | string | body | no | length 1..64; sensitive | The last name of the user. |
| `OtherAttributes` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | body | no | length 1..25 | An expression that defines one or more attribute names with the data type and value of each attribute. A key is an attribute name, and the value is a list of maps. For a list of supported attributes, see [Directory Service Data Attributes](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ad_data_attributes.html).<br>Note:<br>Attribute names are case insensitive. |
| `UpdateType` | [UpdateType](shapes-1.md#updatetype) | body | no |  | The type of update to be performed. If no value exists for the attribute, use `ADD`. Otherwise, use `REPLACE` to change an attribute value or `REMOVE` to clear the attribute value. |
| `ClientToken` | string | body | no | length 1..128; pattern `^[\x00-\x7F]+$` | A unique and case-sensitive identifier that you provide to make sure the idempotency of the request, so multiple identical calls have the same effect as one single call.<br>A client token is valid for 8 hours after the first request that uses it completes. After 8 hours, any request with the same client token is treated as a new request. If the request succeeds, any future uses of that token will be idempotent for another 8 hours.<br>If you submit a request with the same client token but change one of the other parameters within the 8-hour idempotency window, Directory Service Data returns an `ConflictException`.<br>Note:<br>This parameter is optional when using the CLI or SDK. |

Response (`UpdateUserResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/directory-service-data/service/2023-05-31/directory-service-data-2023-05-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds-data.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ds-data/2023-05-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 9 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ds-data/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
