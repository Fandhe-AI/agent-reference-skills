---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam/service/2010-05-08/iam-2010-05-08.json
---

# AWS Identity and Access Management operations (iam) (part 3/5)

## Signature / Usage

Operations of `iam` (sdkId `IAM`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListAccessKeys`

- Returns information about the access key IDs associated with the specified IAM user. If there is none, the operation returns an empty list.<br>Although each user is limited to a small number of keys, you can still paginate the results using the `MaxItems` and `Marker` parameters.<br>If the `UserName` is not specified, the user name is determined implicitly based on the Amazon Web Services access key ID used to sign the request. If a temporary access key is used, then `UserName` is required. If a long-term key is assigned to the user, then `UserName` is not required.<br>This operation works for access keys under the Amazon Web Services account. If the Amazon Web Services account has no associated users, the root user returns it's own access key IDs by running this command.<br>Note:<br>To ensure the security of your Amazon Web Services account, the secret access key is accessible only during key and user creation.
- HTTP: `POST /` with `Action=ListAccessKeys`
- CLI: `aws iam list-access-keys`
- boto3: `list_access_keys` (client `iam`)
- IAM actions: `iam:ListAccessKeys`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `AccessKeyMetadata`, pageSize `MaxItems`

Request (`ListAccessKeysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListAccessKeysResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccessKeyMetadata` | list<[AccessKeyMetadata](shapes-1.md#accesskeymetadata)> |  | A list of objects containing metadata about the access keys. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `ListAccessKeys`, lines 11641-11663 of the model file, verbatim): To list the access key IDs for an IAM user

```json
          {
            "title": "To list the access key IDs for an IAM user",
            "documentation": "The following command lists the access keys IDs for the IAM user named Alice.",
            "input": {
              "UserName": "Alice"
            },
            "output": {
              "AccessKeyMetadata": [
                {
                  "UserName": "Alice",
                  "Status": "Active",
                  "CreateDate": "2016-12-01T22:19:58Z",
                  "AccessKeyId": "AKIA111111111EXAMPLE"
                },
                {
                  "UserName": "Alice",
                  "Status": "Active",
                  "CreateDate": "2016-12-01T22:20:01Z",
                  "AccessKeyId": "AKIA222222222EXAMPLE"
                }
              ]
            }
          }
```

### `ListAccountAliases`

- Lists the account alias associated with the Amazon Web Services account (Note: you can have only one). For information about using an Amazon Web Services account alias, see [Creating, deleting, and listing an Amazon Web Services account alias](https://docs.aws.amazon.com/IAM/latest/UserGuide/console_account-alias.html#CreateAccountAlias) in the IAM User Guide.
- HTTP: `POST /` with `Action=ListAccountAliases`
- CLI: `aws iam list-account-aliases`
- boto3: `list_account_aliases` (client `iam`)
- IAM actions: `iam:ListAccountAliases`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `AccountAliases`, pageSize `MaxItems`

Request (`ListAccountAliasesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListAccountAliasesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountAliases` | list<string> |  | A list of aliases associated with the account. Amazon Web Services supports only one alias per account. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `ListAccountAliases`, lines 11744-11752 of the model file, verbatim): To list account aliases

```json
          {
            "title": "To list account aliases",
            "documentation": "The following command lists the aliases for the current account.",
            "output": {
              "AccountAliases": [
                "exmaple-corporation"
              ]
            }
          }
```

### `ListAttachedGroupPolicies`

- Lists all managed policies that are attached to the specified IAM group.<br>An IAM group can also have inline policies embedded with it. To list the inline policies for a group, use [ListGroupPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListGroupPolicies.html). For information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.<br>You can paginate the results using the `MaxItems` and `Marker` parameters. You can use the `PathPrefix` parameter to limit the list of policies to only those matching the specified path prefix. If there are no policies attached to the specified group (or none that match the specified path prefix), the operation returns an empty list.
- HTTP: `POST /` with `Action=ListAttachedGroupPolicies`
- CLI: `aws iam list-attached-group-policies`
- boto3: `list_attached_group_policies` (client `iam`)
- IAM actions: `iam:ListAttachedGroupPolicies`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `AttachedPolicies`, pageSize `MaxItems`

Request (`ListAttachedGroupPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) of the group to list attached policies for.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PathPrefix` | string | no | length 1..512; pattern `^((/[A-Za-z0-9\.,\+@=_-]+)*)/$` | The path prefix for filtering the results. This parameter is optional. If it is not included, it defaults to a slash (/), listing all policies.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListAttachedGroupPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AttachedPolicies` | list<[AttachedPolicy](shapes-1.md#attachedpolicy)> |  | A list of the attached policies. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListAttachedRolePolicies`

- Lists all managed policies that are attached to the specified IAM role.<br>An IAM role can also have inline policies embedded with it. To list the inline policies for a role, use [ListRolePolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListRolePolicies.html). For information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.<br>You can paginate the results using the `MaxItems` and `Marker` parameters. You can use the `PathPrefix` parameter to limit the list of policies to only those matching the specified path prefix. If there are no policies attached to the specified role (or none that match the specified path prefix), the operation returns an empty list.
- HTTP: `POST /` with `Action=ListAttachedRolePolicies`
- CLI: `aws iam list-attached-role-policies`
- boto3: `list_attached_role_policies` (client `iam`)
- IAM actions: `iam:ListAttachedRolePolicies`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `AttachedPolicies`, pageSize `MaxItems`

Request (`ListAttachedRolePoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) of the role to list attached policies for.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PathPrefix` | string | no | length 1..512; pattern `^((/[A-Za-z0-9\.,\+@=_-]+)*)/$` | The path prefix for filtering the results. This parameter is optional. If it is not included, it defaults to a slash (/), listing all policies.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListAttachedRolePoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AttachedPolicies` | list<[AttachedPolicy](shapes-1.md#attachedpolicy)> |  | A list of the attached policies. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListAttachedUserPolicies`

- Lists all managed policies that are attached to the specified IAM user.<br>An IAM user can also have inline policies embedded with it. To list the inline policies for a user, use [ListUserPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListUserPolicies.html). For information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.<br>You can paginate the results using the `MaxItems` and `Marker` parameters. You can use the `PathPrefix` parameter to limit the list of policies to only those matching the specified path prefix. If there are no policies attached to the specified group (or none that match the specified path prefix), the operation returns an empty list.
- HTTP: `POST /` with `Action=ListAttachedUserPolicies`
- CLI: `aws iam list-attached-user-policies`
- boto3: `list_attached_user_policies` (client `iam`)
- IAM actions: `iam:ListAttachedUserPolicies`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `AttachedPolicies`, pageSize `MaxItems`

Request (`ListAttachedUserPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) of the user to list attached policies for.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PathPrefix` | string | no | length 1..512; pattern `^((/[A-Za-z0-9\.,\+@=_-]+)*)/$` | The path prefix for filtering the results. This parameter is optional. If it is not included, it defaults to a slash (/), listing all policies.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListAttachedUserPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AttachedPolicies` | list<[AttachedPolicy](shapes-1.md#attachedpolicy)> |  | A list of the attached policies. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListDelegationRequests`

- Lists delegation requests based on the specified criteria.<br>If a delegation request has no owner, even if it is assigned to a specific account, it will not be part of the `ListDelegationRequests` output for that account.<br>For more details, see [Managing Permissions for Delegation Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-temporary-delegation.html#temporary-delegation-managing-permissions).
- HTTP: `POST /` with `Action=ListDelegationRequests`
- CLI: `aws iam list-delegation-requests`
- boto3: `list_delegation_requests` (client `iam`)
- IAM actions: `iam:ListDelegationRequests`

Request (`ListDelegationRequestsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no | length 20..2048; pattern `^[a-zA-Z0-9:/+=,.@_-]+$` | The owner ID to filter delegation requests by. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM may return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListDelegationRequestsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DelegationRequests` | list<[DelegationRequest](shapes-1.md#delegationrequest)> |  | A list of delegation requests that match the specified criteria. |
| `Marker` | string | length 1..320; pattern `^[\u0020-\u00FF]+$` | When `isTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |
| `isTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListEntitiesForPolicy`

- Lists all IAM users, groups, and roles that the specified managed policy is attached to.<br>You can use the optional `EntityFilter` parameter to limit the results to a particular type of entity (users, groups, or roles). For example, to list only the roles that are attached to the specified policy, set `EntityFilter` to `Role`.<br>You can paginate the results using the `MaxItems` and `Marker` parameters.
- HTTP: `POST /` with `Action=ListEntitiesForPolicy`
- CLI: `aws iam list-entities-for-policy`
- boto3: `list_entities_for_policy` (client `iam`)
- IAM actions: `iam:ListEntitiesForPolicy`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxItems`

Request (`ListEntitiesForPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM policy for which you want the versions.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `EntityFilter` | [EntityType](shapes-1.md#entitytype) | no |  | The entity type to use for filtering the results.<br>For example, when `EntityFilter` is `Role`, only the roles that are attached to the specified policy are returned. This parameter is optional. If it is not included, all attached entities (users, groups, and roles) are returned. The argument for this parameter must be one of the valid values listed below. |
| `PathPrefix` | string | no | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path prefix for filtering the results. This parameter is optional. If it is not included, it defaults to a slash (/), listing all entities.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `PolicyUsageFilter` | [PolicyUsageType](shapes-1.md#policyusagetype) | no |  | The policy usage method to use for filtering the results.<br>To list only permissions policies, set `PolicyUsageFilter` to `PermissionsPolicy`. To list only the policies used to set permissions boundaries, set the value to `PermissionsBoundary`.<br>This parameter is optional. If it is not included, all policies are returned. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListEntitiesForPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyGroups` | list<[PolicyGroup](shapes-1.md#policygroup)> |  | A list of IAM groups that the policy is attached to. |
| `PolicyUsers` | list<[PolicyUser](shapes-1.md#policyuser)> |  | A list of IAM users that the policy is attached to. |
| `PolicyRoles` | list<[PolicyRole](shapes-1.md#policyrole)> |  | A list of IAM roles that the policy is attached to. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListGroupPolicies`

- Lists the names of the inline policies that are embedded in the specified IAM group.<br>An IAM group can also have managed policies attached to it. To list the managed policies that are attached to a group, use [ListAttachedGroupPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListAttachedGroupPolicies.html). For more information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.<br>You can paginate the results using the `MaxItems` and `Marker` parameters. If there are no inline policies embedded with the specified group, the operation returns an empty list.
- HTTP: `POST /` with `Action=ListGroupPolicies`
- CLI: `aws iam list-group-policies`
- boto3: `list_group_policies` (client `iam`)
- IAM actions: `iam:ListGroupPolicies`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `PolicyNames`, pageSize `MaxItems`

Request (`ListGroupPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the group to list policies for.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListGroupPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyNames` | list<string> |  | A list of policy names.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `ListGroupPolicies`, lines 12289-12301 of the model file, verbatim): To list the in-line policies for an IAM group

```json
          {
            "title": "To list the in-line policies for an IAM group",
            "documentation": "The following command lists the names of in-line policies that are embedded in the IAM group named Admins.",
            "input": {
              "GroupName": "Admins"
            },
            "output": {
              "PolicyNames": [
                "AdminRoot",
                "KeyPolicy"
              ]
            }
          }
```

### `ListGroups`

- Lists the IAM groups that have the specified path prefix.<br>You can paginate the results using the `MaxItems` and `Marker` parameters.
- HTTP: `POST /` with `Action=ListGroups`
- CLI: `aws iam list-groups`
- boto3: `list_groups` (client `iam`)
- IAM actions: `iam:ListGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Groups`, pageSize `MaxItems`

Request (`ListGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PathPrefix` | string | no | length 1..512; pattern `^\u002F[\u0021-\u007F]*$` | The path prefix for filtering the results. For example, the prefix `/division_abc/subdivision_xyz/` gets all groups whose path starts with `/division_abc/subdivision_xyz/`.<br>This parameter is optional. If it is not included, it defaults to a slash (/), listing all groups. This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Groups` | list<[Group](shapes-1.md#group)> |  | A list of groups. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `ListGroups`, lines 13807-13835 of the model file, verbatim): To list the IAM groups for the current account

```json
          {
            "title": "To list the IAM groups for the current account",
            "documentation": "The following command lists the IAM groups in the current account:",
            "output": {
              "Groups": [
                {
                  "Path": "/division_abc/subdivision_xyz/",
                  "GroupName": "Admins",
                  "CreateDate": "2016-12-15T21:40:08.121Z",
                  "GroupId": "AGPA1111111111EXAMPLE",
                  "Arn": "arn:aws:iam::123456789012:group/Admins"
                },
                {
                  "Path": "/division_abc/subdivision_xyz/product_1234/engineering/",
                  "GroupName": "Test",
                  "CreateDate": "2016-11-30T14:10:01.156Z",
                  "GroupId": "AGP22222222222EXAMPLE",
                  "Arn": "arn:aws:iam::123456789012:group/division_abc/subdivision_xyz/product_1234/engineering/Test"
                },
                {
                  "Path": "/division_abc/subdivision_xyz/product_1234/",
                  "GroupName": "Managers",
                  "CreateDate": "2016-06-12T20:14:52.032Z",
                  "GroupId": "AGPI3333333333EXAMPLE",
                  "Arn": "arn:aws:iam::123456789012:group/division_abc/subdivision_xyz/product_1234/Managers"
                }
              ]
            }
          }
```

### `ListGroupsForUser`

- Lists the IAM groups that the specified IAM user belongs to.<br>You can paginate the results using the `MaxItems` and `Marker` parameters.
- HTTP: `POST /` with `Action=ListGroupsForUser`
- CLI: `aws iam list-groups-for-user`
- boto3: `list_groups_for_user` (client `iam`)
- IAM actions: `iam:ListGroupsForUser`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Groups`, pageSize `MaxItems`

Request (`ListGroupsForUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user to list groups for.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListGroupsForUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Groups` | list<[Group](shapes-1.md#group)> |  | A list of groups. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `ListGroupsForUser`, lines 12440-12464 of the model file, verbatim): To list the groups that an IAM user belongs to

```json
          {
            "title": "To list the groups that an IAM user belongs to",
            "documentation": "The following command displays the groups that the IAM user named Bob belongs to.",
            "input": {
              "UserName": "Bob"
            },
            "output": {
              "Groups": [
                {
                  "Path": "/division_abc/subdivision_xyz/product_1234/engineering/",
                  "GroupName": "Test",
                  "CreateDate": "2016-11-30T14:10:01.156Z",
                  "GroupId": "AGP2111111111EXAMPLE",
                  "Arn": "arn:aws:iam::123456789012:group/division_abc/subdivision_xyz/product_1234/engineering/Test"
                },
                {
                  "Path": "/division_abc/subdivision_xyz/product_1234/",
                  "GroupName": "Managers",
                  "CreateDate": "2016-06-12T20:14:52.032Z",
                  "GroupId": "AGPI222222222SEXAMPLE",
                  "Arn": "arn:aws:iam::123456789012:group/division_abc/subdivision_xyz/product_1234/Managers"
                }
              ]
            }
          }
```

### `ListInstanceProfileTags`

- Lists the tags that are attached to the specified IAM instance profile. The returned list of tags is sorted by tag key. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=ListInstanceProfileTags`
- CLI: `aws iam list-instance-profile-tags`
- boto3: `list_instance_profile_tags` (client `iam`)
- IAM actions: `iam:ListInstanceProfileTags`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Tags`, pageSize `MaxItems`

Request (`ListInstanceProfileTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceProfileName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM instance profile whose tags you want to see.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListInstanceProfileTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The list of tags that are currently attached to the IAM instance profile. Each tag consists of a key name and an associated value. If no tags are attached to the specified resource, the response contains an empty list. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListInstanceProfiles`

- Lists the instance profiles that have the specified path prefix. If there are none, the operation returns an empty list. For more information about instance profiles, see [Using instance profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html) in the IAM User Guide.<br>Note:<br>IAM resource-listing operations return a subset of the available attributes for the resource. For example, this operation does not return tags, even though they are an attribute of the returned object. To view all of the information for an instance profile, see [GetInstanceProfile](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetInstanceProfile.html).<br>You can paginate the results using the `MaxItems` and `Marker` parameters.
- HTTP: `POST /` with `Action=ListInstanceProfiles`
- CLI: `aws iam list-instance-profiles`
- boto3: `list_instance_profiles` (client `iam`)
- IAM actions: `iam:ListInstanceProfiles`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `InstanceProfiles`, pageSize `MaxItems`

Request (`ListInstanceProfilesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PathPrefix` | string | no | length 1..512; pattern `^\u002F[\u0021-\u007F]*$` | The path prefix for filtering the results. For example, the prefix `/application_abc/component_xyz/` gets all instance profiles whose path starts with `/application_abc/component_xyz/`.<br>This parameter is optional. If it is not included, it defaults to a slash (/), listing all instance profiles. This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListInstanceProfilesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceProfiles` | list<[InstanceProfile](shapes-1.md#instanceprofile)> |  | A list of instance profiles. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListInstanceProfilesForRole`

- Lists the instance profiles that have the specified associated IAM role. If there are none, the operation returns an empty list. For more information about instance profiles, go to [Using instance profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html) in the IAM User Guide.<br>You can paginate the results using the `MaxItems` and `Marker` parameters.
- HTTP: `POST /` with `Action=ListInstanceProfilesForRole`
- CLI: `aws iam list-instance-profiles-for-role`
- boto3: `list_instance_profiles_for_role` (client `iam`)
- IAM actions: `iam:ListInstanceProfilesForRole`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `InstanceProfiles`, pageSize `MaxItems`

Request (`ListInstanceProfilesForRoleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the role to list instance profiles for.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListInstanceProfilesForRoleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceProfiles` | list<[InstanceProfile](shapes-1.md#instanceprofile)> |  | A list of instance profiles. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListMFADeviceTags`

- Lists the tags that are attached to the specified IAM virtual multi-factor authentication (MFA) device. The returned list of tags is sorted by tag key. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=ListMFADeviceTags`
- CLI: `aws iam list-mfa-device-tags`
- boto3: `list_mfa_device_tags` (client `iam`)
- IAM actions: `iam:ListMFADeviceTags`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Tags`, pageSize `MaxItems`

Request (`ListMFADeviceTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SerialNumber` | string | yes | length 9..256; pattern `^[\w+=/:,.@-]+$` | The unique identifier for the IAM virtual MFA device whose tags you want to see. For virtual MFA devices, the serial number is the same as the ARN.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListMFADeviceTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The list of tags that are currently attached to the virtual MFA device. Each tag consists of a key name and an associated value. If no tags are attached to the specified resource, the response contains an empty list. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListMFADevices`

- Lists the MFA devices for an IAM user. If the request includes a IAM user name, then this operation lists all the MFA devices associated with the specified user. If you do not specify a user name, IAM determines the user name implicitly based on the Amazon Web Services access key ID signing the request for this operation.<br>You can paginate the results using the `MaxItems` and `Marker` parameters.
- HTTP: `POST /` with `Action=ListMFADevices`
- CLI: `aws iam list-mfa-devices`
- boto3: `list_mfa_devices` (client `iam`)
- IAM actions: `iam:ListMFADevices`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `MFADevices`, pageSize `MaxItems`

Request (`ListMFADevicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user whose MFA devices you want to list.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListMFADevicesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MFADevices` | list<[MFADevice](shapes-1.md#mfadevice)> |  | A list of MFA devices. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListOpenIDConnectProviderTags`

- Lists the tags that are attached to the specified OpenID Connect (OIDC)-compatible identity provider. The returned list of tags is sorted by tag key. For more information, see [About web identity federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_oidc.html).<br>For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=ListOpenIDConnectProviderTags`
- CLI: `aws iam list-open-id-connect-provider-tags`
- boto3: `list_open_id_connect_provider_tags` (client `iam`)
- IAM actions: `iam:ListOpenIDConnectProviderTags`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Tags`, pageSize `MaxItems`

Request (`ListOpenIDConnectProviderTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpenIDConnectProviderArn` | string | yes | length 20..2048 | The ARN of the OpenID Connect (OIDC) identity provider whose tags you want to see.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListOpenIDConnectProviderTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The list of tags that are currently attached to the OpenID Connect (OIDC) identity provider. Each tag consists of a key name and an associated value. If no tags are attached to the specified resource, the response contains an empty list. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListOpenIDConnectProviders`

- Lists information about the IAM OpenID Connect (OIDC) provider resource objects defined in the Amazon Web Services account.<br>Note:<br>IAM resource-listing operations return a subset of the available attributes for the resource. For example, this operation does not return tags, even though they are an attribute of the returned object. To view all of the information for an OIDC provider, see [GetOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetOpenIDConnectProvider.html).
- HTTP: `POST /` with `Action=ListOpenIDConnectProviders`
- CLI: `aws iam list-open-id-connect-providers`
- boto3: `list_open_id_connect_providers` (client `iam`)
- IAM actions: `iam:ListOpenIDConnectProviders`

Request (`ListOpenIDConnectProvidersRequest`):

(no members)

Response (`ListOpenIDConnectProvidersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OpenIDConnectProviderList` | list<[OpenIDConnectProviderListEntry](shapes-1.md#openidconnectproviderlistentry)> |  | The list of IAM OIDC provider resource objects defined in the Amazon Web Services account. |

Errors: [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `ListOpenIDConnectProviders`, lines 14515-14530 of the model file, verbatim): To list the OIDC providers in an account

```json
          {
            "title": "To list the OIDC providers in an account",
            "documentation": "The following example lists the OIDC providers in the current account and shows whether trusted identity propagation is enabled for each provider.",
            "output": {
              "OpenIDConnectProviderList": [
                {
                  "Arn": "arn:aws:iam::123456789012:oidc-provider/server.example.com",
                  "IsTrustedIdentityPropagationEnabled": true
                },
                {
                  "Arn": "arn:aws:iam::123456789012:oidc-provider/server.example.org",
                  "IsTrustedIdentityPropagationEnabled": false
                }
              ]
            }
          }
```

### `ListOrganizationsFeatures`

- Lists the centralized root access features enabled for your organization. For more information, see [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management).
- HTTP: `POST /` with `Action=ListOrganizationsFeatures`
- CLI: `aws iam list-organizations-features`
- boto3: `list_organizations_features` (client `iam`)
- IAM actions: `iam:ListOrganizationsFeatures`

Request (`ListOrganizationsFeaturesRequest`):

(no members)

Response (`ListOrganizationsFeaturesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationId` | string | length 0..34; pattern `^o-[a-z0-9]{10,32}$` | The unique identifier (ID) of an organization. |
| `EnabledFeatures` | list<[FeatureType](shapes-1.md#featuretype)> |  | Specifies the features that are currently available in your organization. |

Errors: [`AccountNotManagementOrDelegatedAdministratorException`](shapes-1.md#accountnotmanagementordelegatedadministratorexception), [`OrganizationNotFoundException`](shapes-1.md#organizationnotfoundexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`ServiceAccessNotEnabledException`](shapes-1.md#serviceaccessnotenabledexception)

Example from the model (`smithy.api#examples` of `ListOrganizationsFeatures`, lines 14581-14590 of the model file, verbatim): To list the centralized root access features enabled for your organization

```json
          {
            "title": "To list the centralized root access features enabled for your organization",
            "documentation": "he following command lists the centralized root access features enabled for your organization.",
            "output": {
              "OrganizationId": "o-aa111bb222",
              "EnabledFeatures": [
                "RootCredentialsManagement"
              ]
            }
          }
```

### `ListPolicies`

- Lists all the managed policies that are available in your Amazon Web Services account, including your own customer-defined managed policies and all Amazon Web Services managed policies.<br>You can filter the list of policies that is returned using the optional `OnlyAttached`, `Scope`, and `PathPrefix` parameters. For example, to list only the customer managed policies in your Amazon Web Services account, set `Scope` to `Local`. To list only Amazon Web Services managed policies, set `Scope` to `AWS`.<br>You can paginate the results using the `MaxItems` and `Marker` parameters.<br>For more information about managed policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.<br>Note:<br>IAM resource-listing operations return a subset of the available attributes for the resource. For example, this operation does not return tags, even though they are an attribute of the returned object. To view all of the information for a customer manged policy, see [GetPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicy.html).
- HTTP: `POST /` with `Action=ListPolicies`
- CLI: `aws iam list-policies`
- boto3: `list_policies` (client `iam`)
- IAM actions: `iam:ListPolicies`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Policies`, pageSize `MaxItems`

Request (`ListPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [policyScopeType](shapes-2.md#policyscopetype) | no |  | The scope to use for filtering the results.<br>To list only Amazon Web Services managed policies, set `Scope` to `AWS`. To list only the customer managed policies in your Amazon Web Services account, set `Scope` to `Local`.<br>This parameter is optional. If it is not included, or if it is set to `All`, all policies are returned. |
| `OnlyAttached` | boolean | no | model default `false` | A flag to filter the results to only the attached policies.<br>When `OnlyAttached` is `true`, the returned list contains only the policies that are attached to an IAM user, group, or role. When `OnlyAttached` is `false`, or when the parameter is not included, all policies are returned. |
| `PathPrefix` | string | no | length 1..512; pattern `^((/[A-Za-z0-9\.,\+@=_-]+)*)/$` | The path prefix for filtering the results. This parameter is optional. If it is not included, it defaults to a slash (/), listing all policies. This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `PolicyUsageFilter` | [PolicyUsageType](shapes-1.md#policyusagetype) | no |  | The policy usage method to use for filtering the results.<br>To list only permissions policies, set `PolicyUsageFilter` to `PermissionsPolicy`. To list only the policies used to set permissions boundaries, set the value to `PermissionsBoundary`.<br>This parameter is optional. If it is not included, all policies are returned. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policies` | list<[Policy](shapes-1.md#policy)> |  | A list of policies. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListPoliciesGrantingServiceAccess`

- Retrieves a list of policies that the IAM identity (user, group, or role) can use to access each specified service.<br>Note:<br>This operation does not use other policy types when determining whether a resource could access a service. These other policy types include resource-based policies, access control lists, Organizations policies, IAM permissions boundaries, and STS assume role policies. It only applies permissions policy logic. For more about the evaluation of policy types, see [Evaluating policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html#policy-eval-basics) in the IAM User Guide.<br>The list of policies returned by the operation depends on the ARN of the identity that you provide.<br>- User – The list of policies includes the managed and inline policies that are attached to the user directly. The list also includes any additional managed and inline policies that are attached to the group to which the user belongs.<br>- Group – The list of policies includes only the managed and inline policies that are attached to the group directly. Policies that are attached to the group’s user are not included.<br>- Role – The list of policies includes only the managed and inline policies that are attached to the role.<br>For each managed policy, this operation returns the ARN and policy name. For each inline policy, it returns the policy name and the entity to which it is attached. Inline policies do not have an ARN. For more information about these policy types, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html) in the IAM User Guide.<br>Policies that are attached to users and roles as permissions boundaries are not returned. To view which managed policy is currently used to set the permissions boundary for a user or role, use the [GetUser](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetUser.html) or [GetRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetRole.html) operations.
- HTTP: `POST /` with `Action=ListPoliciesGrantingServiceAccess`
- CLI: `aws iam list-policies-granting-service-access`
- boto3: `list_policies_granting_service_access` (client `iam`)
- IAM actions: `iam:ListPoliciesGrantingServiceAccess`

Request (`ListPoliciesGrantingServiceAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `Arn` | string | yes | length 20..2048 | The ARN of the IAM identity (user, group, or role) whose policies you want to list. |
| `ServiceNamespaces` | list<string> | yes | length 1..200 | The service namespace for the Amazon Web Services services whose policies you want to list.<br>To learn the service namespace for a service, see [Actions, resources, and condition keys for Amazon Web Services services](https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html) in the IAM User Guide. Choose the name of the service to view details for that service. In the first paragraph, find the service prefix. For example, `(service prefix: a4b)`. For more information about service namespaces, see [Amazon Web Services service namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#genref-aws-service-namespaces) in the Amazon Web Services General Reference. |

Response (`ListPoliciesGrantingServiceAccessResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PoliciesGrantingServiceAccess` | list<[ListPoliciesGrantingServiceAccessEntry](shapes-1.md#listpoliciesgrantingserviceaccessentry)> |  | A `ListPoliciesGrantingServiceAccess` object that contains details about the permissions policies attached to the specified identity (user, group, or role). |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception)

Example from the model (`smithy.api#examples` of `ListPoliciesGrantingServiceAccess`, lines 13239-13280 of the model file, verbatim): To list policies that allow access to a service

```json
          {
            "title": "To list policies that allow access to a service",
            "documentation": "The following operation lists policies that allow ExampleUser01 to access IAM or EC2.",
            "input": {
              "Arn": "arn:aws:iam::123456789012:user/ExampleUser01",
              "ServiceNamespaces": [
                "iam",
                "ec2"
              ]
            },
            "output": {
              "IsTruncated": false,
              "PoliciesGrantingServiceAccess": [
                {
                  "Policies": [
                    {
                      "PolicyArn": "arn:aws:iam::123456789012:policy/ExampleIamPolicy",
                      "PolicyType": "MANAGED",
                      "PolicyName": "ExampleIamPolicy"
                    },
                    {
                      "EntityName": "AWSExampleGroup1",
                      "EntityType": "GROUP",
                      "PolicyType": "INLINE",
                      "PolicyName": "ExampleGroup1Policy"
                    }
                  ],
                  "ServiceNamespace": "iam"
                },
                {
                  "Policies": [
                    {
                      "PolicyArn": "arn:aws:iam::123456789012:policy/ExampleEc2Policy",
                      "PolicyType": "MANAGED",
                      "PolicyName": "ExampleEc2Policy"
                    }
                  ],
                  "ServiceNamespace": "ec2"
                }
              ]
            }
          }
```

### `ListPolicyTags`

- Lists the tags that are attached to the specified IAM customer managed policy. The returned list of tags is sorted by tag key. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=ListPolicyTags`
- CLI: `aws iam list-policy-tags`
- boto3: `list_policy_tags` (client `iam`)
- IAM actions: `iam:ListPolicyTags`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Tags`, pageSize `MaxItems`

Request (`ListPolicyTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | yes | length 20..2048 | The ARN of the IAM customer managed policy whose tags you want to see.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListPolicyTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The list of tags that are currently attached to the IAM customer managed policy. Each tag consists of a key name and an associated value. If no tags are attached to the specified resource, the response contains an empty list. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListPolicyVersions`

- Lists information about the versions of the specified managed policy, including the version that is currently set as the policy's default version.<br>For more information about managed policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=ListPolicyVersions`
- CLI: `aws iam list-policy-versions`
- boto3: `list_policy_versions` (client `iam`)
- IAM actions: `iam:ListPolicyVersions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Versions`, pageSize `MaxItems`

Request (`ListPolicyVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM policy for which you want the versions.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListPolicyVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Versions` | list<[PolicyVersion](shapes-1.md#policyversion)> |  | A list of policy versions.<br>For more information about managed policy versions, see [Versioning for managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-versions.html) in the IAM User Guide. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListRolePolicies`

- Lists the names of the inline policies that are embedded in the specified IAM role.<br>An IAM role can also have managed policies attached to it. To list the managed policies that are attached to a role, use [ListAttachedRolePolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListAttachedRolePolicies.html). For more information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.<br>You can paginate the results using the `MaxItems` and `Marker` parameters. If there are no inline policies embedded with the specified role, the operation returns an empty list.
- HTTP: `POST /` with `Action=ListRolePolicies`
- CLI: `aws iam list-role-policies`
- boto3: `list_role_policies` (client `iam`)
- IAM actions: `iam:ListRolePolicies`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `PolicyNames`, pageSize `MaxItems`

Request (`ListRolePoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the role to list policies for.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListRolePoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyNames` | list<string> |  | A list of policy names. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListRoleTags`

- Lists the tags that are attached to the specified role. The returned list of tags is sorted by tag key. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=ListRoleTags`
- CLI: `aws iam list-role-tags`
- boto3: `list_role_tags` (client `iam`)
- IAM actions: `iam:ListRoleTags`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Tags`, pageSize `MaxItems`

Request (`ListRoleTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM role for which you want to see the list of tags.<br>This parameter accepts (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters that consist of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListRoleTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The list of tags that are currently attached to the role. Each tag consists of a key name and an associated value. If no tags are attached to the specified resource, the response contains an empty list. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `ListRoleTags`, lines 13702-13721 of the model file, verbatim): To list the tags attached to an IAM role

```json
          {
            "title": "To list the tags attached to an IAM role",
            "documentation": "The following example shows how to list the tags attached to a role.",
            "input": {
              "RoleName": "taggedrole1"
            },
            "output": {
              "Tags": [
                {
                  "Key": "Dept",
                  "Value": "12345"
                },
                {
                  "Key": "Team",
                  "Value": "Accounting"
                }
              ],
              "IsTruncated": false
            }
          }
```

### `ListRoles`

- Lists the IAM roles that have the specified path prefix. If there are none, the operation returns an empty list. For more information about roles, see [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) in the IAM User Guide.<br>Note:<br>IAM resource-listing operations return a subset of the available attributes for the resource. This operation does not return the following attributes, even though they are an attribute of the returned object:<br>- PermissionsBoundary<br>- RoleLastUsed<br>- Tags<br>To view all of the information for a role, see [GetRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetRole.html).<br>You can paginate the results using the `MaxItems` and `Marker` parameters.
- HTTP: `POST /` with `Action=ListRoles`
- CLI: `aws iam list-roles`
- boto3: `list_roles` (client `iam`)
- IAM actions: `iam:ListRoles`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Roles`, pageSize `MaxItems`

Request (`ListRolesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PathPrefix` | string | no | length 1..512; pattern `^\u002F[\u0021-\u007F]*$` | The path prefix for filtering the results. For example, the prefix `/application_abc/component_xyz/` gets all roles whose path starts with `/application_abc/component_xyz/`.<br>This parameter is optional. If it is not included, it defaults to a slash (/), listing all roles. This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListRolesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Roles` | list<[Role](shapes-1.md#role)> |  | A list of roles. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListSAMLProviderTags`

- Lists the tags that are attached to the specified Security Assertion Markup Language (SAML) identity provider. The returned list of tags is sorted by tag key. For more information, see [About SAML 2.0-based federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_saml.html).<br>For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=ListSAMLProviderTags`
- CLI: `aws iam list-saml-provider-tags`
- boto3: `list_saml_provider_tags` (client `iam`)
- IAM actions: `iam:ListSAMLProviderTags`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Tags`, pageSize `MaxItems`

Request (`ListSAMLProviderTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SAMLProviderArn` | string | yes | length 20..2048 | The ARN of the Security Assertion Markup Language (SAML) identity provider whose tags you want to see.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListSAMLProviderTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The list of tags that are currently attached to the Security Assertion Markup Language (SAML) identity provider. Each tag consists of a key name and an associated value. If no tags are attached to the specified resource, the response contains an empty list. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListSAMLProviders`

- Lists the SAML provider resource objects defined in IAM in the account. IAM resource-listing operations return a subset of the available attributes for the resource. For example, this operation does not return tags, even though they are an attribute of the returned object. To view all of the information for a SAML provider, see [GetSAMLProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetSAMLProvider.html).<br>Important:<br>This operation requires [Signature Version 4](https://docs.aws.amazon.com/general/latest/gr/signature-version-4.html).
- HTTP: `POST /` with `Action=ListSAMLProviders`
- CLI: `aws iam list-saml-providers`
- boto3: `list_saml_providers` (client `iam`)
- IAM actions: `iam:ListSAMLProviders`

Request (`ListSAMLProvidersRequest`):

(no members)

Response (`ListSAMLProvidersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SAMLProviderList` | list<[SAMLProviderListEntry](shapes-1.md#samlproviderlistentry)> |  | The list of SAML provider resource objects defined in IAM for this Amazon Web Services account. |

Errors: [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `ListSAMLProviders`, lines 13964-13983 of the model file, verbatim): To list the SAML providers in an account

```json
          {
            "title": "To list the SAML providers in an account",
            "documentation": "The following example lists the SAML providers in the current account and shows whether trusted identity propagation is enabled for each provider.",
            "output": {
              "SAMLProviderList": [
                {
                  "Arn": "arn:aws:iam::123456789012:saml-provider/MyUniversity",
                  "ValidUntil": "2036-11-01T17:22:18Z",
                  "CreateDate": "2026-11-01T17:22:18Z",
                  "IsTrustedIdentityPropagationEnabled": true
                },
                {
                  "Arn": "arn:aws:iam::123456789012:saml-provider/MyCompany",
                  "ValidUntil": "2030-03-11T13:11:02Z",
                  "CreateDate": "2020-03-11T13:11:02Z",
                  "IsTrustedIdentityPropagationEnabled": false
                }
              ]
            }
          }
```

### `ListSSHPublicKeys`

- Returns information about the SSH public keys associated with the specified IAM user. If none exists, the operation returns an empty list.<br>The SSH public keys returned by this operation are used only for authenticating the IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an CodeCommit repository, see [Set up CodeCommit for SSH connections](https://docs.aws.amazon.com/codecommit/latest/userguide/setting-up-credentials-ssh.html) in the CodeCommit User Guide.<br>Although each user is limited to a small number of keys, you can still paginate the results using the `MaxItems` and `Marker` parameters.
- HTTP: `POST /` with `Action=ListSSHPublicKeys`
- CLI: `aws iam list-ssh-public-keys`
- boto3: `list_ssh_public_keys` (client `iam`)
- IAM actions: `iam:ListSSHPublicKeys`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `SSHPublicKeys`, pageSize `MaxItems`

Request (`ListSSHPublicKeysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user to list SSH public keys for. If none is specified, the `UserName` field is determined implicitly based on the Amazon Web Services access key used to sign the request.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListSSHPublicKeysResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SSHPublicKeys` | list<[SSHPublicKeyMetadata](shapes-1.md#sshpublickeymetadata)> |  | A list of the SSH public keys assigned to IAM user. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception)

### `ListServerCertificateTags`

- Lists the tags that are attached to the specified IAM server certificate. The returned list of tags is sorted by tag key. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>Note:<br>For certificates in a Region supported by Certificate Manager (ACM), we recommend that you don't use IAM server certificates. Instead, use ACM to provision, manage, and deploy your server certificates. For more information about IAM server certificates, [Working with server certificates](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=ListServerCertificateTags`
- CLI: `aws iam list-server-certificate-tags`
- boto3: `list_server_certificate_tags` (client `iam`)
- IAM actions: `iam:ListServerCertificateTags`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Tags`, pageSize `MaxItems`

Request (`ListServerCertificateTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerCertificateName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM server certificate whose tags you want to see.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListServerCertificateTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The list of tags that are currently attached to the IAM server certificate. Each tag consists of a key name and an associated value. If no tags are attached to the specified resource, the response contains an empty list. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListServerCertificates`

- Lists the server certificates stored in IAM that have the specified path prefix. If none exist, the operation returns an empty list.<br>You can paginate the results using the `MaxItems` and `Marker` parameters.<br>For more information about working with server certificates, see [Working with server certificates](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html) in the IAM User Guide. This topic also includes a list of Amazon Web Services services that can use the server certificates that you manage with IAM.<br>Note:<br>IAM resource-listing operations return a subset of the available attributes for the resource. For example, this operation does not return tags, even though they are an attribute of the returned object. To view all of the information for a servercertificate, see [GetServerCertificate](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetServerCertificate.html).
- HTTP: `POST /` with `Action=ListServerCertificates`
- CLI: `aws iam list-server-certificates`
- boto3: `list_server_certificates` (client `iam`)
- IAM actions: `iam:ListServerCertificates`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ServerCertificateMetadataList`, pageSize `MaxItems`

Request (`ListServerCertificatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PathPrefix` | string | no | length 1..512; pattern `^\u002F[\u0021-\u007F]*$` | The path prefix for filtering the results. For example: `/company/servercerts` would get all server certificates for which the path starts with `/company/servercerts`.<br>This parameter is optional. If it is not included, it defaults to a slash (/), listing all server certificates. This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListServerCertificatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerCertificateMetadataList` | list<[ServerCertificateMetadata](shapes-1.md#servercertificatemetadata)> |  | A list of server certificates. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListServiceSpecificCredentials`

- Returns information about the service-specific credentials associated with the specified IAM user. If none exists, the operation returns an empty list. The service-specific credentials returned by this operation are used only for authenticating the IAM user to a specific service. For more information about using service-specific credentials to authenticate to an Amazon Web Services service, refer to the following docs:<br>- For service-specific credentials with CodeCommit, refer to [IAM credentials for CodeCommit: Git credentials, SSH keys, and Amazon Web Services access keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_ssh-keys.html) in the IAM User Guide.<br>- For service-specific credentials with Amazon Keyspaces (for Apache Cassandra), refer to [Use IAM with Amazon Keyspaces (for Apache Cassandra)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_keyspaces.html) in the IAM User Guide.<br>- For services that support long-term API keys, refer to [API keys for Amazon Web Services services](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_api_keys_for_aws_services.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=ListServiceSpecificCredentials`
- CLI: `aws iam list-service-specific-credentials`
- boto3: `list_service_specific_credentials` (client `iam`)
- IAM actions: `iam:ListServiceSpecificCredentials`

Request (`ListServiceSpecificCredentialsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the user whose service-specific credentials you want information about. If this value is not specified, then the operation assumes the user whose credentials are used to call the operation.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `ServiceName` | string | no |  | Filters the returned results to only those for the specified Amazon Web Services service. If not specified, then Amazon Web Services returns service-specific credentials for all services. |
| `AllUsers` | boolean | no |  | A flag indicating whether to list service specific credentials for all users. This parameter cannot be specified together with UserName. When true, returns all credentials associated with the specified service. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the Marker from the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the IsTruncated response element is true. |

Response (`ListServiceSpecificCredentialsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceSpecificCredentials` | list<[ServiceSpecificCredentialMetadata](shapes-1.md#servicespecificcredentialmetadata)> |  | A list of structures that each contain details about a service-specific credential. |
| `Marker` | string |  | When IsTruncated is true, this element is present and contains the value to use for the Marker parameter in a subsequent pagination request. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the Marker request parameter to retrieve more items. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceNotSupportedException`](shapes-1.md#servicenotsupportedexception)

### `ListSigningCertificates`

- Returns information about the signing certificates associated with the specified IAM user. If none exists, the operation returns an empty list.<br>Although each user is limited to a small number of signing certificates, you can still paginate the results using the `MaxItems` and `Marker` parameters.<br>If the `UserName` field is not specified, the user name is determined implicitly based on the Amazon Web Services access key ID used to sign the request for this operation. This operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no associated users.
- HTTP: `POST /` with `Action=ListSigningCertificates`
- CLI: `aws iam list-signing-certificates`
- boto3: `list_signing_certificates` (client `iam`)
- IAM actions: `iam:ListSigningCertificates`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Certificates`, pageSize `MaxItems`

Request (`ListSigningCertificatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM user whose signing certificates you want to examine.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListSigningCertificatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificates` | list<[SigningCertificate](shapes-1.md#signingcertificate)> |  | A list of the user's signing certificate information. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `ListSigningCertificates`, lines 15773-15790 of the model file, verbatim): To list the signing certificates for an IAM user

```json
          {
            "title": "To list the signing certificates for an IAM user",
            "documentation": "The following command lists the signing certificates for the IAM user named Bob.",
            "input": {
              "UserName": "Bob"
            },
            "output": {
              "Certificates": [
                {
                  "UserName": "Bob",
                  "Status": "Active",
                  "CertificateBody": "-----BEGIN CERTIFICATE-----<certificate-body>-----END CERTIFICATE-----",
                  "CertificateId": "TA7SMP42TDN5Z26OBPJE7EXAMPLE",
                  "UploadDate": "2013-06-06T21:40:08Z"
                }
              ]
            }
          }
```

### `ListUserPolicies`

- Lists the names of the inline policies embedded in the specified IAM user.<br>An IAM user can also have managed policies attached to it. To list the managed policies that are attached to a user, use [ListAttachedUserPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListAttachedUserPolicies.html). For more information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.<br>You can paginate the results using the `MaxItems` and `Marker` parameters. If there are no inline policies embedded with the specified user, the operation returns an empty list.
- HTTP: `POST /` with `Action=ListUserPolicies`
- CLI: `aws iam list-user-policies`
- boto3: `list_user_policies` (client `iam`)
- IAM actions: `iam:ListUserPolicies`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `PolicyNames`, pageSize `MaxItems`

Request (`ListUserPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user to list policies for.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListUserPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyNames` | list<string> |  | A list of policy names. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListUserTags`

- Lists the tags that are attached to the specified IAM user. The returned list of tags is sorted by tag key. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=ListUserTags`
- CLI: `aws iam list-user-tags`
- boto3: `list_user_tags` (client `iam`)
- IAM actions: `iam:ListUserTags`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Tags`, pageSize `MaxItems`

Request (`ListUserTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM user whose tags you want to see.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListUserTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The list of tags that are currently attached to the user. Each tag consists of a key name and an associated value. If no tags are attached to the specified resource, the response contains an empty list. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `ListUserTags`, lines 14532-14551 of the model file, verbatim): To list the tags attached to an IAM user

```json
          {
            "title": "To list the tags attached to an IAM user",
            "documentation": "The following example shows how to list the tags attached to a user.",
            "input": {
              "UserName": "anika"
            },
            "output": {
              "Tags": [
                {
                  "Key": "Dept",
                  "Value": "12345"
                },
                {
                  "Key": "Team",
                  "Value": "Accounting"
                }
              ],
              "IsTruncated": false
            }
          }
```

### `ListUsers`

- Lists the IAM users that have the specified path prefix. If no path prefix is specified, the operation returns all users in the Amazon Web Services account. If there are none, the operation returns an empty list.<br>Note:<br>IAM resource-listing operations return a subset of the available attributes for the resource. This operation does not return the following attributes, even though they are an attribute of the returned object:<br>- PermissionsBoundary<br>- Tags<br>To view all of the information for a user, see [GetUser](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetUser.html).<br>You can paginate the results using the `MaxItems` and `Marker` parameters.
- HTTP: `POST /` with `Action=ListUsers`
- CLI: `aws iam list-users`
- boto3: `list_users` (client `iam`)
- IAM actions: `iam:ListUsers`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Users`, pageSize `MaxItems`

Request (`ListUsersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PathPrefix` | string | no | length 1..512; pattern `^\u002F[\u0021-\u007F]*$` | The path prefix for filtering the results. For example: `/division_abc/subdivision_xyz/`, which would get all user names whose path starts with `/division_abc/subdivision_xyz/`.<br>This parameter is optional. If it is not included, it defaults to a slash (/), listing all user names. This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListUsersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Users` | list<[User](shapes-1.md#user)> |  | A list of users. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Errors: [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `ListUsers`, lines 16056-16079 of the model file, verbatim): To list IAM users

```json
          {
            "title": "To list IAM users",
            "documentation": "The following command lists the IAM users in the current account.",
            "output": {
              "Users": [
                {
                  "UserId": "AID2MAB8DPLSRHEXAMPLE",
                  "Path": "/division_abc/subdivision_xyz/engineering/",
                  "UserName": "Juan",
                  "Arn": "arn:aws:iam::123456789012:user/division_abc/subdivision_xyz/engineering/Juan",
                  "CreateDate": "2012-09-05T19:38:48Z",
                  "PasswordLastUsed": "2016-09-08T21:47:36Z"
                },
                {
                  "UserId": "AIDIODR4TAW7CSEXAMPLE",
                  "Path": "/division_abc/subdivision_xyz/engineering/",
                  "UserName": "Anika",
                  "Arn": "arn:aws:iam::123456789012:user/division_abc/subdivision_xyz/engineering/Anika",
                  "CreateDate": "2014-04-09T15:43:45Z",
                  "PasswordLastUsed": "2016-09-24T16:18:07Z"
                }
              ]
            }
          }
```

### `ListVirtualMFADevices`

- Lists the virtual MFA devices defined in the Amazon Web Services account by assignment status. If you do not specify an assignment status, the operation returns a list of all virtual MFA devices. Assignment status can be `Assigned`, `Unassigned`, or `Any`.<br>Note:<br>IAM resource-listing operations return a subset of the available attributes for the resource. For example, this operation does not return tags, even though they are an attribute of the returned object. To view tag information for a virtual MFA device, see [ListMFADeviceTags](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListMFADeviceTags.html).<br>You can paginate the results using the `MaxItems` and `Marker` parameters.
- HTTP: `POST /` with `Action=ListVirtualMFADevices`
- CLI: `aws iam list-virtual-mfa-devices`
- boto3: `list_virtual_mfa_devices` (client `iam`)
- IAM actions: `iam:ListVirtualMFADevices`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `VirtualMFADevices`, pageSize `MaxItems`

Request (`ListVirtualMFADevicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssignmentStatus` | [assignmentStatusType](shapes-1.md#assignmentstatustype) | no |  | The status (`Unassigned` or `Assigned`) of the devices to list. If you do not specify an `AssignmentStatus`, the operation defaults to `Any`, which lists both assigned and unassigned virtual MFA devices., |
| `Marker` | string | no | length 1..320; pattern `^[\u0020-\u00FF]+$` | Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start. |
| `MaxItems` | integer | no | range 1..1000 | Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.<br>If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from. |

Response (`ListVirtualMFADevicesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualMFADevices` | list<[VirtualMFADevice](shapes-1.md#virtualmfadevice)> |  | The list of virtual MFA devices in the current account that match the `AssignmentStatus` value that was passed in the request. |
| `IsTruncated` | boolean | model default `false` | A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results. |
| `Marker` | string |  | When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request. |

Example from the model (`smithy.api#examples` of `ListVirtualMFADevices`, lines 14744-14757 of the model file, verbatim): To list virtual MFA devices

```json
          {
            "title": "To list virtual MFA devices",
            "documentation": "The following command lists the virtual MFA devices that have been configured for the current account.",
            "output": {
              "VirtualMFADevices": [
                {
                  "SerialNumber": "arn:aws:iam::123456789012:mfa/ExampleMFADevice"
                },
                {
                  "SerialNumber": "arn:aws:iam::123456789012:mfa/Juan"
                }
              ]
            }
          }
```

### `PutAccountProperties`

- Sets account-level properties for the caller's Amazon Web Services account. Account properties are configuration settings that control account-wide IAM features such as Role Manager.<br>Specify properties as key-value pairs in `Namespace/PropertyName` format. All properties in a single request must belong to the same namespace. Use [GetAccountProperties](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountProperties.html) to view the current properties.
- HTTP: `POST /` with `Action=PutAccountProperties`
- CLI: `aws iam put-account-properties`
- boto3: `put_account_properties` (client `iam`)
- IAM actions: `iam:CreateServiceLinkedRole`, `iam:PutAccountProperties`

Request (`PutAccountPropertiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Properties` | map<string, string> | yes |  | A map of property key-value pairs to set. All keys must belong to the same namespace.<br>Each key uses the format `Namespace/PropertyName`. The key must contain exactly one `/` separating the namespace from the property name, and cannot start or end with `/`.<br>The service validates each value based on the property key's expected type. For example, boolean properties expect `true` or `false`. |

Response (`PutAccountPropertiesResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `PutGroupPolicy`

- Adds or updates an inline policy document that is embedded in the specified IAM group.<br>A user can also have managed policies attached to it. To attach a managed policy to a group, use [`AttachGroupPolicy`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AttachGroupPolicy.html). To create a new managed policy, use [`CreatePolicy`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreatePolicy.html). For information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.<br>For information about the maximum number of inline policies that you can embed in a group, see [IAM and STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html) in the IAM User Guide.<br>Note:<br>Because policy documents can be large, you should use POST rather than GET when calling `PutGroupPolicy`. For general information about using the Query API with IAM, see [Making query requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/IAM_UsingQueryAPI.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=PutGroupPolicy`
- CLI: `aws iam put-group-policy`
- boto3: `put_group_policy` (client `iam`)
- IAM actions: `iam:PutGroupPolicy`

Request (`PutGroupPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the group to associate the policy with.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@-. |
| `PolicyName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the policy document.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyDocument` | string | yes | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The policy document.<br>You must provide policies in JSON format in IAM. However, for CloudFormation templates formatted in YAML, you can provide the policy in JSON or YAML format. CloudFormation always converts a YAML policy to JSON format before submitting it to IAM.<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |

Response: none

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `PutGroupPolicy`, lines 15927-15935 of the model file, verbatim): To add a policy to a group

```json
          {
            "title": "To add a policy to a group",
            "documentation": "The following command adds a policy named IAMReadAccess to the IAM group named PowerUsers.",
            "input": {
              "GroupName": "PowerUsers",
              "PolicyName": "IAMReadAccess",
              "PolicyDocument": "{\"Version\":\"2012-10-17\",\"Statement\":{\"Effect\":\"Allow\",\"Action\":[\"iam:Get*\",\"iam:List*\",\"iam:Generate*\"],\"Resource\":\"*\"}}"
            }
          }
```

### `PutRolePermissionsBoundary`

- Adds or updates the policy that is specified as the IAM role's permissions boundary. You can use an Amazon Web Services managed policy or a customer managed policy to set the boundary for a role. Use the boundary to control the maximum permissions that the role can have. Setting a permissions boundary is an advanced feature that can affect the permissions for the role.<br>You cannot set the boundary for a service-linked role.<br>Important:<br>Policies used as permissions boundaries do not provide permissions. You must also attach a permissions policy to the role. To learn how the effective permissions for a role are evaluated, see [IAM JSON policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=PutRolePermissionsBoundary`
- CLI: `aws iam put-role-permissions-boundary`
- boto3: `put_role_permissions_boundary` (client `iam`)
- IAM actions: `iam:PutRolePermissionsBoundary`

Request (`PutRolePermissionsBoundaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) of the IAM role for which you want to set the permissions boundary. |
| `PermissionsBoundary` | string | yes | length 20..2048 | The ARN of the managed policy that is used to set the permissions boundary for the role.<br>A permissions boundary policy defines the maximum permissions that identity-based policies can grant to an entity, but does not grant permissions. Permissions boundaries do not define the maximum permissions that a resource-based policy can grant to an entity. To learn more, see [Permissions boundaries for IAM entities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) in the IAM User Guide.<br>For more information about policy types, see [Policy types](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#access_policy-types) in the IAM User Guide. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`PolicyNotAttachableException`](shapes-1.md#policynotattachableexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`UnmodifiableEntityException`](shapes-1.md#unmodifiableentityexception)

### `PutRolePolicy`

- Adds or updates an inline policy document that is embedded in the specified IAM role.<br>When you embed an inline policy in a role, the inline policy is used as part of the role's access (permissions) policy. The role's trust policy is created at the same time as the role, using [`CreateRole`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateRole.html). You can update a role's trust policy using [`UpdateAssumeRolePolicy`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateAssumeRolePolicy.html). For more information about roles, see [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/roles-toplevel.html) in the IAM User Guide.<br>A role can also have a managed policy attached to it. To attach a managed policy to a role, use [`AttachRolePolicy`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AttachRolePolicy.html). To create a new managed policy, use [`CreatePolicy`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreatePolicy.html). For information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.<br>For information about the maximum number of inline policies that you can embed with a role, see [IAM and STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html) in the IAM User Guide.<br>Note:<br>Because policy documents can be large, you should use POST rather than GET when calling `PutRolePolicy`. For general information about using the Query API with IAM, see [Making query requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/IAM_UsingQueryAPI.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=PutRolePolicy`
- CLI: `aws iam put-role-policy`
- boto3: `put_role_policy` (client `iam`)
- IAM actions: `iam:PutRolePolicy`

Request (`PutRolePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the role to associate the policy with.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the policy document.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyDocument` | string | yes | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The policy document.<br>You must provide policies in JSON format in IAM. However, for CloudFormation templates formatted in YAML, you can provide the policy in JSON or YAML format. CloudFormation always converts a YAML policy to JSON format before submitting it to IAM.<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |

Response: none

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`UnmodifiableEntityException`](shapes-1.md#unmodifiableentityexception)

Example from the model (`smithy.api#examples` of `PutRolePolicy`, lines 16047-16055 of the model file, verbatim): To attach a permissions policy to an IAM role

```json
          {
            "title": "To attach a permissions policy to an IAM role",
            "documentation": "The following command adds a permissions policy to the role named Test-Role.",
            "input": {
              "RoleName": "S3Access",
              "PolicyName": "S3AccessPolicy",
              "PolicyDocument": "{\"Version\":\"2012-10-17\",\"Statement\":{\"Effect\":\"Allow\",\"Action\":\"s3:*\",\"Resource\":\"*\"}}"
            }
          }
```

### `PutUserPermissionsBoundary`

- Adds or updates the policy that is specified as the IAM user's permissions boundary. You can use an Amazon Web Services managed policy or a customer managed policy to set the boundary for a user. Use the boundary to control the maximum permissions that the user can have. Setting a permissions boundary is an advanced feature that can affect the permissions for the user.<br>Important:<br>Policies that are used as permissions boundaries do not provide permissions. You must also attach a permissions policy to the user. To learn how the effective permissions for a user are evaluated, see [IAM JSON policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=PutUserPermissionsBoundary`
- CLI: `aws iam put-user-permissions-boundary`
- boto3: `put_user_permissions_boundary` (client `iam`)
- IAM actions: `iam:PutUserPermissionsBoundary`

Request (`PutUserPermissionsBoundaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) of the IAM user for which you want to set the permissions boundary. |
| `PermissionsBoundary` | string | yes | length 20..2048 | The ARN of the managed policy that is used to set the permissions boundary for the user.<br>A permissions boundary policy defines the maximum permissions that identity-based policies can grant to an entity, but does not grant permissions. Permissions boundaries do not define the maximum permissions that a resource-based policy can grant to an entity. To learn more, see [Permissions boundaries for IAM entities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) in the IAM User Guide.<br>For more information about policy types, see [Policy types](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#access_policy-types) in the IAM User Guide. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`PolicyNotAttachableException`](shapes-1.md#policynotattachableexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam/service/2010-05-08/iam-2010-05-08.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `ListOrganizationsFeatures`: `iam:ListOrganizationsFeatures` (linked to https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListOrganizationsFeatures.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/iam/2010-05-08/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/iam/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.
- Interim update: the sections `ListGroups`, `ListOpenIDConnectProviders`, `ListOrganizationsFeatures`, `ListSigningCertificates`, `ListUsers` on this page are generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7; the rest of this page is as described by the Source lines above.

## Related

- [README](README.md)
