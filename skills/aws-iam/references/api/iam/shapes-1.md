---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam/service/2010-05-08/iam-2010-05-08.json
---

# AWS Identity and Access Management data types (iam) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `iam`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam/service/2010-05-08/iam-2010-05-08.json#L15314-L15324 (shape `PermissionsBoundaryAttachmentType`, lines 15314-15324 of the model file, verbatim):

```json
    "com.amazonaws.iam#PermissionsBoundaryAttachmentType": {
      "type": "enum",
      "members": {
        "Policy": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "PermissionsBoundaryPolicy"
          }
        }
      }
    },
```

## Options / Props

### AccessAdvisorUsageGranularityType

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_LEVEL` |  |
| `ACTION_LEVEL` |  |

### AccessDetail

- Kind: structure
- An object that contains details about when a principal in the reported Organizations entity last attempted to access an Amazon Web Services service. A principal can be an IAM user, an IAM role, or the Amazon Web Services account root user within the reported Organizations entity.<br>This data type is a response element in the [GetOrganizationsAccessReport](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetOrganizationsAccessReport.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceName` | string | yes |  | The name of the service in which access was attempted. |
| `ServiceNamespace` | string | yes | length 1..64; pattern `^[\w-]*$` | The namespace of the service in which access was attempted.<br>To learn the service namespace of a service, see [Actions, resources, and condition keys for Amazon Web Services services](https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html) in the Service Authorization Reference. Choose the name of the service to view details for that service. In the first paragraph, find the service prefix. For example, `(service prefix: a4b)`. For more information about service namespaces, see [Amazon Web Services service namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#genref-aws-service-namespaces) in the Amazon Web Services General Reference. |
| `Region` | string | no |  | The Region where the last service access attempt occurred.<br>This field is null if no principals in the reported Organizations entity attempted to access the service within the [tracking period](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#service-last-accessed-reporting-period). |
| `EntityPath` | string | no | length 19..427; pattern `^o-[0-9a-z]{10,32}\/r-[0-9a-z]{4,32}[0-9a-z-\/]*$` | The path of the Organizations entity (root, organizational unit, or account) from which an authenticated principal last attempted to access the service. Amazon Web Services does not report unauthenticated requests.<br>This field is null if no principals (IAM users, IAM roles, or root user) in the reported Organizations entity attempted to access the service within the [tracking period](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#service-last-accessed-reporting-period). |
| `LastAuthenticatedTime` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when an authenticated principal most recently attempted to access the service. Amazon Web Services does not report unauthenticated requests.<br>This field is null if no principals in the reported Organizations entity attempted to access the service within the [tracking period](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#service-last-accessed-reporting-period). |
| `TotalAuthenticatedEntities` | integer | no |  | The number of accounts with authenticated principals (root user, IAM users, and IAM roles) that attempted to access the service in the tracking period. |

### AccessKey

- Kind: structure
- Contains information about an Amazon Web Services access key.<br>This data type is used as a response element in the [CreateAccessKey](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateAccessKey.html) and [ListAccessKeys](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListAccessKeys.html) operations.<br>Note:<br>The `SecretAccessKey` value is returned only in response to [CreateAccessKey](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateAccessKey.html). You can get a secret access key only when you first create an access key; you cannot recover the secret access key later. If you lose a secret access key, you must create a new access key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user that the access key is associated with. |
| `AccessKeyId` | string | yes | length 16..128; pattern `^[\w]+$` | The ID for this access key. |
| `Status` | [statusType](shapes-2.md#statustype) | yes |  | The status of the access key. `Active` means that the key is valid for API calls, while `Inactive` means it is not. |
| `SecretAccessKey` | string | yes | sensitive | The secret key used to sign requests. |
| `CreateDate` | timestamp | no |  | The date when the access key was created. |

### AccessKeyLastUsed

- Kind: structure
- Contains information about the last time an Amazon Web Services access key was used since IAM began tracking this information on April 22, 2015.<br>This data type is used as a response element in the [GetAccessKeyLastUsed](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccessKeyLastUsed.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastUsedDate` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the access key was most recently used. This field is null in the following situations:<br>- The user does not have an access key.<br>- An access key exists but has not been used since IAM began tracking this information.<br>- There is no sign-in data associated with the user. |
| `ServiceName` | string | yes |  | The name of the Amazon Web Services service with which this access key was most recently used. The value of this field is "N/A" in the following situations:<br>- The user does not have an access key.<br>- An access key exists but has not been used since IAM started tracking this information.<br>- There is no sign-in data associated with the user. |
| `Region` | string | yes |  | The Amazon Web Services Region where this access key was most recently used. The value for this field is "N/A" in the following situations:<br>- The user does not have an access key.<br>- An access key exists but has not been used since IAM began tracking this information.<br>- There is no sign-in data associated with the user.<br>For more information about Amazon Web Services Regions, see [Regions and endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html) in the Amazon Web Services General Reference. |

### AccessKeyMetadata

- Kind: structure
- Contains information about an Amazon Web Services access key, without its secret key.<br>This data type is used as a response element in the [ListAccessKeys](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListAccessKeys.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user that the key is associated with. |
| `AccessKeyId` | string | no | length 16..128; pattern `^[\w]+$` | The ID for this access key. |
| `Status` | [statusType](shapes-2.md#statustype) | no |  | The status of the access key. `Active` means that the key is valid for API calls; `Inactive` means it is not. |
| `CreateDate` | timestamp | no |  | The date when the access key was created. |

### AccountNotManagementOrDelegatedAdministratorException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the account making the request is not the management account or delegated administrator account for [centralized root access](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AttachedPermissionsBoundary

- Kind: structure
- Contains information about an attached permissions boundary.<br>An attached permissions boundary is a managed policy that has been attached to a user or role to set the permissions boundary.<br>For more information about permissions boundaries, see [Permissions boundaries for IAM identities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) in the IAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PermissionsBoundaryType` | [PermissionsBoundaryAttachmentType](shapes-1.md#permissionsboundaryattachmenttype) | no |  | The permissions boundary usage type that indicates what type of IAM resource is used as the permissions boundary for an entity. This data type can only have a value of `Policy`. |
| `PermissionsBoundaryArn` | string | no | length 20..2048 | The ARN of the policy used to set the permissions boundary for the user or role. |

### AttachedPolicy

- Kind: structure
- Contains information about an attached policy.<br>An attached policy is a managed policy that has been attached to a user, group, or role. This data type is used as a response element in the [ListAttachedGroupPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListAttachedGroupPolicies.html), [ListAttachedRolePolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListAttachedRolePolicies.html), [ListAttachedUserPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListAttachedUserPolicies.html), and [GetAccountAuthorizationDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountAuthorizationDetails.html) operations.<br>For more information about managed policies, refer to [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The friendly name of the attached policy. |
| `PolicyArn` | string | no | length 20..2048 |  |

### AttachmentType

- Kind: enum

| Value | Description |
|---|---|
| `user` |  |
| `group` |  |
| `role` |  |

### CallerIsNotManagementAccountException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the account making the request is not the management account for the organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because multiple requests to change this object were submitted simultaneously. Wait a few minutes and submit your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ContextEntry

- Kind: structure
- Contains information about a condition context key. It includes the name of the key and specifies the value (or values, if the context key supports multiple values) to use in the simulation. This information is used when evaluating the `Condition` elements of the input policies.<br>This data type is used as an input parameter to [SimulateCustomPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_SimulateCustomPolicy.html) and [SimulatePrincipalPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_SimulatePrincipalPolicy.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContextKeyName` | string | no | length 5..256 | The full name of a condition context key, including the service prefix. For example, `aws:SourceIp` or `s3:VersionId`. |
| `ContextKeyValues` | list<string> | no |  | The value (or values, if the condition context key supports multiple values) to provide to the simulation when the key is referenced by a `Condition` element in an input policy. |
| `ContextKeyType` | [ContextKeyTypeEnum](shapes-1.md#contextkeytypeenum) | no |  | The data type of the value (or values) specified in the `ContextKeyValues` parameter. |

### ContextKeyTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `string` |  |
| `stringList` |  |
| `numeric` |  |
| `numericList` |  |
| `boolean` |  |
| `booleanList` |  |
| `ip` |  |
| `ipList` |  |
| `binary` |  |
| `binaryList` |  |
| `date` |  |
| `dateList` |  |

### ContextProvider

- Kind: structure
- Contains the trusted identity propagation context provider configuration for a SAML or OpenID Connect (OIDC) identity provider. The context provider defines how the subject is derived and how keys from the external identity provider's assertion or token are mapped into trusted context keys.<br>This data type is used as a request parameter in the [CreateOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateOpenIDConnectProvider.html), [UpdateOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateOpenIDConnectProvider.html), [CreateSAMLProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateSAMLProvider.html), and [UpdateSAMLProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateSAMLProvider.html) operations, and as a response element in the [GetOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetOpenIDConnectProvider.html) and [GetSAMLProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetSAMLProvider.html) operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyDefinitionList` | list<[ContextProviderKeyDefinition](shapes-1.md#contextproviderkeydefinition)> | no | length 0..10 | A list of source-to-target key mappings that define how keys from the external identity provider's assertion or token are mapped into trusted context keys. You can specify from 0 to 10 mappings. |
| `SubjectSourceKey` | string | yes | length 1..128 | The source key that is used to derive the subject for the injected trusted context. This value identifies the claim or attribute in the external identity provider's assertion or token that supplies the subject.<br>The key can contain only ASCII letters (A-Z, a-z), numbers (0-9), single spaces, and the following characters: `_ . : / = + - @ #`. It can't start or end with a space or contain two spaces in a row. |
| `SubjectTypeValue` | string | no | length 0..128 | A static value for the subject type, such as `user` or `workload`.<br>This parameter is optional and is mutually exclusive with `SubjectTypeSourceKey`. Specify either `SubjectTypeValue` or `SubjectTypeSourceKey`, but not both. |
| `SubjectTypeSourceKey` | string | no | length 1..128 | The source key that supplies the subject type from the external identity provider's assertion or token.<br>The key can contain only ASCII letters (A-Z, a-z), numbers (0-9), single spaces, and the following characters: `_ . : / = + - @ #`. It can't start or end with a space or contain two spaces in a row.<br>This parameter is mutually exclusive with `SubjectTypeValue`. Specify either `SubjectTypeSourceKey` or `SubjectTypeValue`, but not both. |

### ContextProviderKeyDefinition

- Kind: structure
- Defines a single mapping from a source key in the external identity provider's assertion or token to a target trusted context key.<br>This data type is used as a member of the [ContextProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ContextProvider.html) data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceKey` | string | yes | length 1..128 | The key in the external identity provider's assertion or token to read the value from.<br>The key can contain only ASCII letters (A-Z, a-z), numbers (0-9), single spaces, and the following characters: `_ . : / = + - @ #`. It can't start or end with a space or contain two spaces in a row. |
| `TargetKey` | string | no | length 1..128 | The trusted context key to map the source value into.<br>The key can contain only ASCII letters (A-Z, a-z), numbers (0-9), single spaces, and the following characters: `_ . : / = + - @ #`. It can't start or end with a space or contain two spaces in a row. |

### CredentialReportExpiredException

- Kind: structure (error, client, HTTP 410)
- The request was rejected because the most recent credential report has expired. To generate a new credential report, use [GenerateCredentialReport](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GenerateCredentialReport.html). For more information about credential report expiration, see [Getting credential reports](https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-reports.html) in the IAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CredentialReportNotPresentException

- Kind: structure (error, client, HTTP 410)
- The request was rejected because the credential report does not exist. To generate a credential report, use [GenerateCredentialReport](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GenerateCredentialReport.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CredentialReportNotReadyException

- Kind: structure (error, client, HTTP 404)
- The request was rejected because the credential report is still being generated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DelegationPermission

- Kind: structure
- Contains information about the permissions being delegated in a delegation request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyTemplateArn` | string | no | length 20..2048 | This ARN maps to a pre-registered policy content for this partner. See the partner onboarding documentation to understand how to create a delegation template. |
| `Parameters` | list<[PolicyParameter](shapes-1.md#policyparameter)> | no | length 0..50 | A list of policy parameters that define the scope and constraints of the delegated permissions. |

### DelegationRequest

- Kind: structure
- Contains information about a delegation request, including its status, permissions, and associated metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DelegationRequestId` | string | no | length 16..128; pattern `^[\w-]+$` | The unique identifier for the delegation request. |
| `OwnerAccountId` | string | no | pattern `^\d{12}$` | Amazon Web Services account ID of the owner of the delegation request. |
| `Description` | string | no | length 0..1000; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | Description of the delegation request. This is a message that is provided by the Amazon Web Services partner that filed the delegation request. |
| `RequestMessage` | string | no | length 0..200; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | A custom message that is added to the delegation request by the partner.<br>This element is different from the `Description` element such that this is a request specific message injected by the partner. The `Description` is typically a generic explanation of what the delegation request is targeted to do. |
| `Permissions` | [DelegationPermission](shapes-1.md#delegationpermission) | no |  |  |
| `PermissionPolicy` | string | no |  | JSON content of the associated permission policy of this delegation request. |
| `RolePermissionRestrictionArns` | list<string> | no |  | If the `PermissionPolicy` includes role creation permissions, this element will include the list of permissions boundary policies associated with the role creation. See [Permissions boundaries for IAM entities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) for more details about IAM permission boundaries. |
| `OwnerId` | string | no | length 20..2048; pattern `^[a-zA-Z0-9:/+=,.@_-]+$` | ARN of the owner of this delegation request. |
| `ApproverId` | string | no | length 20..2048 |  |
| `State` | [stateType](shapes-2.md#statetype) | no |  | The state of this delegation request.<br>See the [Understanding the Request Lifecycle](https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-building-integration.html#temporary-delegation-request-lifecycle) for an explanation of how these states are transitioned. |
| `ExpirationTime` | timestamp | no |  | The expiry time of this delegation request<br>See the [Understanding the Request Lifecycle](https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-building-integration.html#temporary-delegation-request-lifecycle) for details on the life time of a delegation request at each state. |
| `RequestorId` | string | no | pattern `^\d{12}$` | Identity of the requestor of this delegation request. This will be an Amazon Web Services account ID. |
| `RequestorName` | string | no | length 0..30; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | A friendly name of the requestor. |
| `CreateDate` | timestamp | no |  | Creation date (timestamp) of this delegation request. |
| `SessionDuration` | integer | no | range 300..43200 | The life-time of the requested session credential. |
| `RedirectUrl` | string | no | length 1..255; pattern `^http(s?)://[a-zA-Z0-9._/-]*(\?[a-zA-Z0-9._=&-]*)?(#[a-zA-Z0-9._/-]*)?$` | A URL to be redirected to once the delegation request is approved. Partners provide this URL when creating the delegation request. |
| `Notes` | string | no | length 0..500; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | Notes added to this delegation request, if this request was updated via the [UpdateDelegationRequest](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateDelegationRequest.html) API. |
| `RejectionReason` | string | no | length 0..500; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | Reasons for rejecting this delegation request, if this request was rejected. See also [RejectDelegationRequest](https://docs.aws.amazon.com/IAM/latest/APIReference/API_RejectDelegationRequest.html) API documentation. |
| `OnlySendByOwner` | boolean | no | model default `false` | A flag indicating whether the [SendDelegationToken](https://docs.aws.amazon.com/IAM/latest/APIReference/API_SendDelegationToken.html) must be called by the owner of this delegation request. This is set by the requesting partner. |
| `UpdatedTime` | timestamp | no |  | Last updated timestamp of the request. |

### DeleteConflictException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because it attempted to delete a resource that has attached subordinate entities. The error message describes these entities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DeletionTaskFailureReasonType

- Kind: structure
- The reason that the service-linked role deletion failed.<br>This data type is used as a response element in the [GetServiceLinkedRoleDeletionStatus](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetServiceLinkedRoleDeletionStatus.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Reason` | string | no | length 0..1000 | A short description of the reason that the service-linked role deletion failed. |
| `RoleUsageList` | list<[RoleUsageType](shapes-1.md#roleusagetype)> | no |  | A list of objects that contains details about the service-linked role deletion failure, if that information is returned by the service. If the service-linked role has active sessions or if any resources that were used by the role have not been deleted from the linked service, the role can't be deleted. This parameter includes a list of the resources that are associated with the role and the Region in which the resources are being used. |

### DeletionTaskStatusType

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `NOT_STARTED` |  |

### DuplicateCertificateException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because the same certificate is associated with an IAM user in the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DuplicateSSHPublicKeyException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the SSH public key is already associated with the specified IAM user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EntityAlreadyExistsException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because it attempted to create a resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EntityDetails

- Kind: structure
- An object that contains details about when the IAM entities (users or roles) were last used in an attempt to access the specified Amazon Web Services service.<br>This data type is a response element in the [GetServiceLastAccessedDetailsWithEntities](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetServiceLastAccessedDetailsWithEntities.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityInfo` | [EntityInfo](shapes-1.md#entityinfo) | yes |  | The `EntityInfo` object that contains details about the entity (user or role). |
| `LastAuthenticated` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the authenticated entity last attempted to access Amazon Web Services. Amazon Web Services does not report unauthenticated requests.<br>This field is null if no IAM entities attempted to access the service within the [tracking period](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#service-last-accessed-reporting-period). |

### EntityInfo

- Kind: structure
- Contains details about the specified entity (user or role).<br>This data type is an element of the [EntityDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_EntityDetails.html) object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..2048 |  |
| `Name` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the entity (user or role). |
| `Type` | [policyOwnerEntityType](shapes-2.md#policyownerentitytype) | yes |  | The type of entity (user or role). |
| `Id` | string | yes | length 16..128; pattern `^[\w]+$` | The identifier of the entity (user or role). |
| `Path` | string | no | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path to the entity (user or role). For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |

### EntityTemporarilyUnmodifiableException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because it referenced an entity that is temporarily unmodifiable, such as a user name that was deleted and then recreated. The error indicates that the request is likely to succeed if you try again after waiting several minutes. The error message describes the entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EntityType

- Kind: enum

| Value | Description |
|---|---|
| `User` |  |
| `Role` |  |
| `Group` |  |
| `LocalManagedPolicy` |  |
| `AWSManagedPolicy` |  |

### ErrorDetails

- Kind: structure
- Contains information about the reason that the operation failed.<br>This data type is used as a response element in the [GetOrganizationsAccessReport](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetOrganizationsAccessReport.html), [GetServiceLastAccessedDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetServiceLastAccessedDetails.html), and [GetServiceLastAccessedDetailsWithEntities](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetServiceLastAccessedDetailsWithEntities.html) operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | Detailed information about the reason that the operation failed. |
| `Code` | string | yes |  | The error code associated with the operation failure. |

### EvaluationResult

- Kind: structure
- Contains the results of a simulation.<br>This data type is used by the return parameter of `[SimulateCustomPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_SimulateCustomPolicy.html)` and `[SimulatePrincipalPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_SimulatePrincipalPolicy.html)`.<br>Important:<br>The simulator now returns a single `EvaluationResult` per action, regardless of how many resource ARNs are provided. Previously, simulating one action against N resources returned N evaluation results, each containing the same aggregate decision. The top-level fields (`EvalDecision`, `MatchedStatements`, `MissingContextValues`, `EvalDecisionDetails`) now represent the aggregate decision across all requested resources. The top-level `EvalDecision` reflects the most restrictive decision across all resources (for example, if any resource produces `explicitDeny`, the top-level decision is `explicitDeny`).<br>To see the decision for each individual resource, use `ResourceSpecificResults`. If your application parses evaluation results per resource ARN, update your code to read per-resource decisions from `ResourceSpecificResults` rather than from the top-level result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvalActionName` | string | yes | length 3..128 | The name of the API operation tested on the indicated resource. |
| `EvalResourceName` | string | no | length 1..2048 | The ARN template for the simulated resource type (for example, `arn:${Partition}:s3:::${BucketName}/${KeyName}`), or `*` if no ARN format is defined for the action. This is not a specific customer-provided resource ARN. To find the decision for a specific resource, use `ResourceSpecificResults`.<br>Note:<br>If you previously relied on `EvalResourceName` to identify which specific resource a result applies to, you must now use the `EvalResourceName` field within individual entries in `ResourceSpecificResults` instead. |
| `EvalDecision` | [PolicyEvaluationDecisionType](shapes-1.md#policyevaluationdecisiontype) | yes |  | The result of the simulation. |
| `MatchedStatements` | list<[Statement](shapes-1.md#statement)> | no |  | A list of the statements in the input policies that determine the result for this scenario. Remember that even if multiple statements allow the operation on the resource, if only one statement denies that operation, then the explicit deny overrides any allow. In addition, the deny statement is the only entry included in the result.<br>In the top-level result, this field contains the union of matched statements across all requested resources. Only statements that contributed to the reported decision are included. For per-resource matched statements, see `ResourceSpecificResults`. This field doesn't include statements from service control policies (SCPs). Only statements from identity-based and resource-based policies appear here. |
| `MissingContextValues` | list<string> | no |  | A list of context keys that are required by the included input policies but that were not provided by one of the input parameters. This list is used when the resource in a simulation is "\*", either explicitly, or when the `ResourceArns` parameter blank. If you include a list of resources, then any missing context values are instead included under the `ResourceSpecificResults` section. To discover the context keys used by a set of policies, you can call [GetContextKeysForCustomPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetContextKeysForCustomPolicy.html) or [GetContextKeysForPrincipalPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetContextKeysForPrincipalPolicy.html).<br>In the top-level result, this field contains the deduplicated set of missing context values across all requested resources. This field doesn't include context keys referenced by service control policies (SCPs). Only context keys referenced by identity-based and resource-based policies appear here. |
| `OrganizationsDecisionDetail` | [OrganizationsDecisionDetail](shapes-1.md#organizationsdecisiondetail) | no |  | A structure that details how Organizations and its service control policies affect the results of the simulation. Only applies if the simulated user's account is part of an organization.<br>For resources that don't support organization-level evaluation, this field is omitted from the top-level result. For per-resource details, see `ResourceSpecificResults`. |
| `PermissionsBoundaryDecisionDetail` | [PermissionsBoundaryDecisionDetail](shapes-1.md#permissionsboundarydecisiondetail) | no |  | Contains information about the effect that a permissions boundary has on a policy simulation when the boundary is applied to an IAM entity. |
| `EvalDecisionDetails` | map<string, [PolicyEvaluationDecisionType](shapes-1.md#policyevaluationdecisiontype)> | no |  | Additional details about the results of the cross-account evaluation decision. This parameter is populated for only cross-account simulations. It contains a brief summary of how each policy type contributes to the final evaluation decision.<br>In the top-level result, this map reports the most restrictive decision per policy type across all requested resources.<br>If the simulation evaluates policies within the same account and includes a resource ARN, then the parameter is present but the response is empty. If the simulation evaluates policies within the same account and specifies all resources (`*`), then the parameter is not returned.<br>When you make a cross-account request, Amazon Web Services evaluates the request in the trusting account and the trusted account. The request is allowed only if both evaluations return `true`. For more information about how policies are evaluated, see [Evaluating policies within a single account](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html#policy-eval-basics).<br>If an Organizations SCP included in the evaluation denies access, the simulation ends. In this case, policy evaluation does not proceed any further and this parameter is not returned. |
| `ResourceSpecificResults` | list<[ResourceSpecificResult](shapes-1.md#resourcespecificresult)> | no |  | The individual results of the simulation of the API operation specified in EvalActionName on each resource. |

### FeatureDisabledException

- Kind: structure (error, client, HTTP 404)
- The request failed because outbound identity federation is already disabled for your Amazon Web Services account. You cannot disable the feature multiple times

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### FeatureEnabledException

- Kind: structure (error, client, HTTP 409)
- The request failed because outbound identity federation is already enabled for your Amazon Web Services account. You cannot enable the feature multiple times. To fetch the current configuration (including the unique issuer URL), use the `GetOutboundWebIdentityFederationInfo` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### FeatureType

- Kind: enum

| Value | Description |
|---|---|
| `RootCredentialsManagement` |  |
| `RootSessions` |  |
| `OrganizationIamResources` |  |

### Group

- Kind: structure
- Contains information about an IAM group entity.<br>This data type is used as a response element in the following operations:<br>- [CreateGroup](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateGroup.html)<br>- [GetGroup](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetGroup.html)<br>- [ListGroups](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListGroups.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | yes | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path to the group. For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `GroupName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The friendly name that identifies the group. |
| `GroupId` | string | yes | length 16..128; pattern `^[\w]+$` | The stable and unique string identifying the group. For more information about IDs, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `Arn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) specifying the group. For more information about ARNs and how to use them in policies, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `CreateDate` | timestamp | yes |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the group was created. |

### GroupDetail

- Kind: structure
- Contains information about an IAM group, including all of the group's policies.<br>This data type is used as a response element in the [GetAccountAuthorizationDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountAuthorizationDetails.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path to the group. For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `GroupName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The friendly name that identifies the group. |
| `GroupId` | string | no | length 16..128; pattern `^[\w]+$` | The stable and unique string identifying the group. For more information about IDs, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `Arn` | string | no | length 20..2048 |  |
| `CreateDate` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the group was created. |
| `GroupPolicyList` | list<[PolicyDetail](shapes-1.md#policydetail)> | no |  | A list of the inline policies embedded in the group. |
| `AttachedManagedPolicies` | list<[AttachedPolicy](shapes-1.md#attachedpolicy)> | no |  | A list of the managed policies attached to the group. |

### InlinePolicy

- Kind: structure
- Contains an inline policy template that the service embeds in roles that you create from a role template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the inline policy. |
| `PolicyDocument` | string | yes | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The inline policy document. |

### InlinePolicyIdentifierType

- Kind: structure
- Identifies one or more inline policies that are embedded in IAM users, groups, or roles, by the name of the policy together with the type and name of the entity that it is attached to. Wildcard characters in the entity name can match multiple entities, so a single identifier can select more than one attached inline policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the inline policy. |
| `AttachmentType` | [AttachmentType](shapes-1.md#attachmenttype) | yes |  | The type of IAM entity that the inline policy is attached to. |
| `AttachmentName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM user, group, or role that the inline policy is attached to. Wildcard characters are supported to match multiple entities: use at most one `*` (matches any sequence of characters, including none), and any number of `?` (each matches exactly one character). |

### InstanceProfile

- Kind: structure
- Contains information about an instance profile.<br>This data type is used as a response element in the following operations:<br>- [CreateInstanceProfile](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateInstanceProfile.html)<br>- [GetInstanceProfile](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetInstanceProfile.html)<br>- [ListInstanceProfiles](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListInstanceProfiles.html)<br>- [ListInstanceProfilesForRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListInstanceProfilesForRole.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | yes | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path to the instance profile. For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `InstanceProfileName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name identifying the instance profile. |
| `InstanceProfileId` | string | yes | length 16..128; pattern `^[\w]+$` | The stable and unique string identifying the instance profile. For more information about IDs, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `Arn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) specifying the instance profile. For more information about ARNs and how to use them in policies, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `CreateDate` | timestamp | yes |  | The date when the instance profile was created. |
| `Roles` | list<[Role](shapes-1.md#role)> | yes |  | The role associated with the instance profile. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that are attached to the instance profile. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |

### InvalidAuthenticationCodeException

- Kind: structure (error, client, HTTP 403)
- The request was rejected because the authentication code was not recognized. The error message describes the specific error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidCertificateException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the certificate is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidInputException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because an invalid or out-of-range value was supplied for an input parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidPublicKeyException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the public key is malformed or otherwise invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidUserTypeException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the type of user for the transaction was incorrect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KeyPairMismatchException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the public key certificate and the private key do not match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because it attempted to create resources beyond the current Amazon Web Services account limits. The error message describes the limit exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ListPoliciesGrantingServiceAccessEntry

- Kind: structure
- Contains details about the permissions policies that are attached to the specified identity (user, group, or role).<br>This data type is used as a response element in the [ListPoliciesGrantingServiceAccess](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListPoliciesGrantingServiceAccess.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceNamespace` | string | no | length 1..64; pattern `^[\w-]*$` | The namespace of the service that was accessed.<br>To learn the service namespace of a service, see [Actions, resources, and condition keys for Amazon Web Services services](https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html) in the Service Authorization Reference. Choose the name of the service to view details for that service. In the first paragraph, find the service prefix. For example, `(service prefix: a4b)`. For more information about service namespaces, see [Amazon Web Services service namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#genref-aws-service-namespaces) in the Amazon Web Services General Reference. |
| `Policies` | list<[PolicyGrantingServiceAccess](shapes-1.md#policygrantingserviceaccess)> | no |  | The `PoliciesGrantingServiceAccess` object that contains details about the policy. |

### LoginProfile

- Kind: structure
- Contains the user name and password create date for a user.<br>This data type is used as a response element in the [CreateLoginProfile](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateLoginProfile.html) and [GetLoginProfile](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetLoginProfile.html) operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the user, which can be used for signing in to the Amazon Web Services Management Console. |
| `CreateDate` | timestamp | yes |  | The date when the password for the user was created. |
| `PasswordResetRequired` | boolean | no | model default `false` | Specifies whether the user is required to set a new password on next sign-in. |
| `MaxSigninSessionDuration` | integer | no | range 3600..7776000 | The maximum duration (in seconds) of an Amazon Web Services Sign-In session for the user.<br>This member is omitted when the setting is unset. In that case, no default value is returned and the existing sign-in session behavior applies. |

### MFADevice

- Kind: structure
- Contains information about an MFA device.<br>This data type is used as a response element in the [ListMFADevices](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListMFADevices.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The user with whom the MFA device is associated. |
| `SerialNumber` | string | yes | length 9..256; pattern `^[\w+=/:,.@-]+$` | The serial number that uniquely identifies the MFA device. For virtual MFA devices, the serial number is the device ARN. |
| `EnableDate` | timestamp | yes |  | The date when the MFA device was enabled for the user. |

### MalformedCertificateException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the certificate was malformed or expired. The error message describes the specific error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MalformedPolicyDocumentException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the policy document was malformed. The error message describes the specific error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ManagedPolicyDetail

- Kind: structure
- Contains information about a managed policy, including the policy's ARN, versions, and the number of principal entities (users, groups, and roles) that the policy is attached to.<br>This data type is used as a response element in the [GetAccountAuthorizationDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountAuthorizationDetails.html) operation.<br>For more information about managed policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The friendly name (not ARN) identifying the policy. |
| `PolicyId` | string | no | length 16..128; pattern `^[\w]+$` | The stable and unique string identifying the policy.<br>For more information about IDs, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `Arn` | string | no | length 20..2048 |  |
| `Path` | string | no | length 1..512; pattern `^((/[A-Za-z0-9\.,\+@=_-]+)*)/$` | The path to the policy.<br>For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `DefaultVersionId` | string | no | pattern `^v[1-9][0-9]*(\.[A-Za-z0-9-]*)?$` | The identifier for the version of the policy that is set as the default (operative) version.<br>For more information about policy versions, see [Versioning for managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-versions.html) in the IAM User Guide. |
| `AttachmentCount` | integer | no |  | The number of principal entities (users, groups, and roles) that the policy is attached to. |
| `PermissionsBoundaryUsageCount` | integer | no |  | The number of entities (users and roles) for which the policy is used as the permissions boundary.<br>For more information about permissions boundaries, see [Permissions boundaries for IAM identities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) in the IAM User Guide. |
| `IsAttachable` | boolean | no | model default `false` | Specifies whether the policy can be attached to an IAM user, group, or role. |
| `Description` | string | no | length 0..1000 | A friendly description of the policy. |
| `CreateDate` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the policy was created. |
| `UpdateDate` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the policy was last updated.<br>When a policy has only one version, this field contains the date and time when the policy was created. When a policy has more than one version, this field contains the date and time when the most recent policy version was created. |
| `PolicyVersionList` | list<[PolicyVersion](shapes-1.md#policyversion)> | no |  | A list containing information about the versions of the policy. |

### NameConflictException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because the resulting role name conflicts with an existing role in the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NoSuchEntityException

- Kind: structure (error, client, HTTP 404)
- The request was rejected because it referenced a resource entity that does not exist. The error message describes the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OpenIDConnectProviderListEntry

- Kind: structure
- Contains the Amazon Resource Name (ARN) for an IAM OpenID Connect provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 20..2048 |  |
| `IsTrustedIdentityPropagationEnabled` | boolean | no | model default `false` | Specifies whether trusted identity propagation is enabled for the OpenID Connect (OIDC) provider. This is `true` when an IAM Identity Center instance is associated with the provider. |

### OpenIdIdpCommunicationErrorException

- Kind: structure (error, client, HTTP 400)
- The request failed because IAM cannot connect to the OpenID Connect identity provider URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OrderedOrganizationPolicyType

- Kind: structure
- Represents one level of an Organizations hierarchy—the organization root, an organizational unit (OU), or an account—together with the service control policies (SCPs) that apply at that level. Each element in the list represents one level of the hierarchy, ordered from the organization root down to the account.<br>For more information about SCPs, see [Service control policies (SCPs)](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html) in the Organizations User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceControlPolicyInputList` | list<string> | no |  | A list of SCP documents that apply at this level of the Organizations hierarchy. Each document is specified as a string containing the complete, valid JSON text of an SCP. |

### OrganizationNotFoundException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because no organization is associated with your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OrganizationNotInAllFeaturesModeException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because your organization does not have All features enabled. For more information, see [Available feature sets](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#feature-set) in the Organizations User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OrganizationsDecisionDetail

- Kind: structure
- Contains information about the effect that Organizations has on a policy simulation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowedByOrganizations` | boolean | no | model default `false` | Specifies whether the simulated operation is allowed by the Organizations service control policies that impact the simulated user's account. |

### ParameterDefinition

- Kind: structure
- Defines a parameter that a role template accepts. You supply values for these parameters when you create a role with [AcquireRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AcquireRole.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128 | The name of the parameter. |
| `Type` | [parameterTypeType](shapes-1.md#parametertypetype) | yes |  | The data type of the parameter. Valid values are `String`, `StringList`, `Number`, `NumberList`, `Arn`, and `ArnList`. |
| `SubType` | string | no | length 0..256 | An optional subtype that further constrains the values that are allowed for the parameter. |
| `Description` | string | no | length 0..1000 | A description of the parameter. |
| `IsRequired` | boolean | no | model default `false` | Specifies whether you must supply a value for the parameter when you create a role from the template. |
| `DefaultValue` | string | no | length 0..1024 | The value that the service uses for the parameter when you do not supply one. |
| `Immutable` | boolean | no | model default `false` | Specifies whether you can change the parameter value after you create the role. |

### PasswordPolicy

- Kind: structure
- Contains information about the account password policy.<br>This data type is used as a response element in the [GetAccountPasswordPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountPasswordPolicy.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumPasswordLength` | integer | no | range 6..128 | Minimum length to require for IAM user passwords. |
| `RequireSymbols` | boolean | no | model default `false` | Specifies whether IAM user passwords must contain at least one of the following symbols:<br>! @ # $ % ^ & \* ( ) \_ + - = [ ] { } \| ' |
| `RequireNumbers` | boolean | no | model default `false` | Specifies whether IAM user passwords must contain at least one numeric character (0 to 9). |
| `RequireUppercaseCharacters` | boolean | no | model default `false` | Specifies whether IAM user passwords must contain at least one uppercase character (A to Z). |
| `RequireLowercaseCharacters` | boolean | no | model default `false` | Specifies whether IAM user passwords must contain at least one lowercase character (a to z). |
| `AllowUsersToChangePassword` | boolean | no | model default `false` | Specifies whether IAM users are allowed to change their own password. Gives IAM users permissions to `iam:ChangePassword` for only their user and to the `iam:GetAccountPasswordPolicy` action. This option does not attach a permissions policy to each user, rather the permissions are applied at the account-level for all users by IAM. |
| `ExpirePasswords` | boolean | no | model default `false` | Indicates whether passwords in the account expire. Returns true if `MaxPasswordAge` contains a value greater than 0. Returns false if MaxPasswordAge is 0 or not present. |
| `MaxPasswordAge` | integer | no | range 1..1095 | The number of days that an IAM user password is valid. |
| `PasswordReusePrevention` | integer | no | range 1..24 | Specifies the number of previous passwords that IAM users are prevented from reusing. |
| `HardExpiry` | boolean | no |  | Specifies whether IAM users are prevented from setting a new password via the Amazon Web Services Management Console after their password has expired. The IAM user cannot access the console until an administrator resets the password. IAM users with `iam:ChangePassword` permission and active access keys can reset their own expired console password using the CLI or API. |

### PasswordPolicyViolationException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the provided password did not meet the requirements imposed by the account password policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PermissionsBoundaryAttachmentType

- Kind: enum

| Value | Description |
|---|---|
| `PermissionsBoundaryPolicy` |  |

### PermissionsBoundaryDecisionDetail

- Kind: structure
- Contains information about the effect that a permissions boundary has on a policy simulation when the boundary is applied to an IAM entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowedByPermissionsBoundary` | boolean | no | model default `false` | Specifies whether an action is allowed by a permissions boundary that is applied to an IAM entity (user or role). A value of `true` means that the permissions boundary does not deny the action. This means that the policy includes an `Allow` statement that matches the request. In this case, if an identity-based policy also allows the action, the request is allowed. A value of `false` means that either the requested action is not allowed (implicitly denied) or that the action is explicitly denied by the permissions boundary. In both of these cases, the action is not allowed, regardless of the identity-based policy. |

### Policy

- Kind: structure
- Contains information about a managed policy.<br>This data type is used as a response element in the [CreatePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreatePolicy.html), [GetPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicy.html), and [ListPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListPolicies.html) operations.<br>For more information about managed policies, refer to [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The friendly name (not ARN) identifying the policy. |
| `PolicyId` | string | no | length 16..128; pattern `^[\w]+$` | The stable and unique string identifying the policy.<br>For more information about IDs, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `Arn` | string | no | length 20..2048 |  |
| `Path` | string | no | length 1..512; pattern `^((/[A-Za-z0-9\.,\+@=_-]+)*)/$` | The path to the policy.<br>For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `DefaultVersionId` | string | no | pattern `^v[1-9][0-9]*(\.[A-Za-z0-9-]*)?$` | The identifier for the version of the policy that is set as the default version. |
| `AttachmentCount` | integer | no |  | The number of entities (users, groups, and roles) that the policy is attached to. |
| `PermissionsBoundaryUsageCount` | integer | no |  | The number of entities (users and roles) for which the policy is used to set the permissions boundary.<br>For more information about permissions boundaries, see [Permissions boundaries for IAM identities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) in the IAM User Guide. |
| `IsAttachable` | boolean | no | model default `false` | Specifies whether the policy can be attached to an IAM user, group, or role. |
| `Description` | string | no | length 0..1000 | A friendly description of the policy.<br>This element is included in the response to the [GetPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicy.html) operation. It is not included in the response to the [ListPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListPolicies.html) operation. |
| `CreateDate` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the policy was created. |
| `UpdateDate` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the policy was last updated.<br>When a policy has only one version, this field contains the date and time when the policy was created. When a policy has more than one version, this field contains the date and time when the most recent policy version was created. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that are attached to the instance profile. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |

### PolicyDetail

- Kind: structure
- Contains information about an IAM policy, including the policy document.<br>This data type is used as a response element in the [GetAccountAuthorizationDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountAuthorizationDetails.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the policy. |
| `PolicyDocument` | string | no | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The policy document. |

### PolicyEvaluationDecisionType

- Kind: enum

| Value | Description |
|---|---|
| `allowed` |  |
| `explicitDeny` |  |
| `implicitDeny` |  |

### PolicyEvaluationException

- Kind: structure (error, server, HTTP 500)
- The request failed because a provided policy could not be successfully evaluated. An additional detailed message indicates the source of the failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PolicyGrantingServiceAccess

- Kind: structure
- Contains details about the permissions policies that are attached to the specified identity (user, group, or role).<br>This data type is an element of the [ListPoliciesGrantingServiceAccessEntry](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListPoliciesGrantingServiceAccessEntry.html) object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The policy name. |
| `PolicyType` | [policyType](shapes-2.md#policytype) | yes |  | The policy type. For more information about these policy types, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html) in the IAM User Guide. |
| `PolicyArn` | string | no | length 20..2048 |  |
| `EntityType` | [policyOwnerEntityType](shapes-2.md#policyownerentitytype) | no |  | The type of entity (user or role) that used the policy to access the service to which the inline policy is attached.<br>This field is null for managed policies. For more information about these policy types, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html) in the IAM User Guide. |
| `EntityName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the entity (user or role) to which the inline policy is attached.<br>This field is null for managed policies. For more information about these policy types, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html) in the IAM User Guide. |

### PolicyGroup

- Kind: structure
- Contains information about a group that a managed policy is attached to.<br>This data type is used as a response element in the [ListEntitiesForPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListEntitiesForPolicy.html) operation.<br>For more information about managed policies, refer to [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) identifying the group. |
| `GroupId` | string | no | length 16..128; pattern `^[\w]+$` | The stable and unique string identifying the group. For more information about IDs, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html) in the IAM User Guide. |

### PolicyIdentifier

- Kind: union
- Identifies one or more policies as a union type. Specify exactly one of `PolicyType`, `PolicyArn`, or `InlinePolicyIdentifier` to identify policies by their type, by Amazon Resource Name (ARN), or by the name of an inline policy and the entity it is attached to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyType` | [PolicyIdentifierPolicyType](shapes-1.md#policyidentifierpolicytype) | no |  | The policy type to identify. All policies of the specified type are matched. |
| `PolicyArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of an Amazon Web Services managed policy or a customer managed policy that is attached to an IAM user, group, or role. Wildcard characters are supported in the resource name portion of the ARN to match multiple managed policies: use at most one `*` (matches any sequence of characters, including none), and any number of `?` (each matches exactly one character).<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `InlinePolicyIdentifier` | [InlinePolicyIdentifierType](shapes-1.md#inlinepolicyidentifiertype) | no |  | An inline policy identifier consisting of a policy name and the entity it is attached to. Wildcard characters (`*` and `?`) in the entity name can match multiple entities. |

### PolicyIdentifierPolicyType

- Kind: enum

| Value | Description |
|---|---|
| `inline` |  |
| `aws-managed` |  |
| `user-managed` |  |
| `permission-boundary` |  |
| `scp` |  |
| `rcp` |  |

### PolicyNotAttachableException

- Kind: structure (error, client, HTTP 400)
- The request failed because Amazon Web Services service role policies can only be attached to the service-linked role for that service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PolicyParameter

- Kind: structure
- Contains information about a policy parameter used to customize delegated permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 5..256; pattern `^[ -~]+$` | The name of the policy parameter. |
| `Values` | list<string> | no |  | The allowed values for the policy parameter. |
| `Type` | [PolicyParameterTypeEnum](shapes-1.md#policyparametertypeenum) | no |  | The data type of the policy parameter value. |

### PolicyParameterTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `string` |  |
| `stringList` |  |

### PolicyRole

- Kind: structure
- Contains information about a role that a managed policy is attached to.<br>This data type is used as a response element in the [ListEntitiesForPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListEntitiesForPolicy.html) operation.<br>For more information about managed policies, refer to [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) identifying the role. |
| `RoleId` | string | no | length 16..128; pattern `^[\w]+$` | The stable and unique string identifying the role. For more information about IDs, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html) in the IAM User Guide. |

### PolicySourceType

- Kind: enum

| Value | Description |
|---|---|
| `user` |  |
| `group` |  |
| `role` |  |
| `aws-managed` |  |
| `user-managed` |  |
| `resource` |  |
| `none` |  |

### PolicyUsageType

- Kind: enum
- The policy usage type that indicates whether the policy is used as a permissions policy or as the permissions boundary for an entity.<br>For more information about permissions boundaries, see [Permissions boundaries for IAM identities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) in the IAM User Guide.

| Value | Description |
|---|---|
| `PermissionsPolicy` |  |
| `PermissionsBoundary` |  |

### PolicyUser

- Kind: structure
- Contains information about a user that a managed policy is attached to.<br>This data type is used as a response element in the [ListEntitiesForPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListEntitiesForPolicy.html) operation.<br>For more information about managed policies, refer to [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) identifying the user. |
| `UserId` | string | no | length 16..128; pattern `^[\w]+$` | The stable and unique string identifying the user. For more information about IDs, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html) in the IAM User Guide. |

### PolicyVersion

- Kind: structure
- Contains information about a version of a managed policy.<br>This data type is used as a response element in the [CreatePolicyVersion](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreatePolicyVersion.html), [GetPolicyVersion](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicyVersion.html), [ListPolicyVersions](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListPolicyVersions.html), and [GetAccountAuthorizationDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountAuthorizationDetails.html) operations.<br>For more information about managed policies, refer to [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Document` | string | no | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The policy document.<br>The policy document is returned in the response to the [GetPolicyVersion](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicyVersion.html) and [GetAccountAuthorizationDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountAuthorizationDetails.html) operations. It is not returned in the response to the [CreatePolicyVersion](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreatePolicyVersion.html) or [ListPolicyVersions](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListPolicyVersions.html) operations.<br>The policy document returned in this structure is URL-encoded compliant with [RFC 3986](https://tools.ietf.org/html/rfc3986). You can use a URL decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the `decode` method of the `java.net.URLDecoder` utility class in the Java SDK. Other languages and SDKs provide similar functionality. |
| `VersionId` | string | no | pattern `^v[1-9][0-9]*(\.[A-Za-z0-9-]*)?$` | The identifier for the policy version.<br>Policy version identifiers always begin with `v` (always lowercase). When a policy is created, the first policy version is `v1`. |
| `IsDefaultVersion` | boolean | no | model default `false` | Specifies whether the policy version is set as the policy's default version. |
| `CreateDate` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the policy version was created. |

### Position

- Kind: structure
- Contains the row and column of a location of a `Statement` element in a policy document.<br>This data type is used as a member of the `[Statement](https://docs.aws.amazon.com/IAM/latest/APIReference/API_Statement.html)` type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Line` | integer | no | model default `0` | The line containing the specified position in the document. |
| `Column` | integer | no | model default `0` | The column in the line containing the specified position in the document. |

### ReplacementValueEntry

- Kind: structure
- Contains the list of replacement values for a single template parameter used when creating a role from a role template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<string> | yes | length 1..20 | The list of replacement values for the template parameter. |

### ReportFormatType

- Kind: enum

| Value | Description |
|---|---|
| `text/csv` |  |

### ReportGenerationLimitExceededException

- Kind: structure (error, client, HTTP 409)
- The request failed because the maximum number of concurrent requests for this account are already running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReportStateType

- Kind: enum

| Value | Description |
|---|---|
| `STARTED` |  |
| `INPROGRESS` |  |
| `COMPLETE` |  |

### ResourceSpecificResult

- Kind: structure
- Contains the result of the simulation of a single API operation call on a single resource.<br>This data type is used by a member of the [EvaluationResult](https://docs.aws.amazon.com/IAM/latest/APIReference/API_EvaluationResult.html) data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvalResourceName` | string | yes | length 1..2048 | The name of the simulated resource, in Amazon Resource Name (ARN) format. |
| `EvalResourceDecision` | [PolicyEvaluationDecisionType](shapes-1.md#policyevaluationdecisiontype) | yes |  | The result of the simulation of the simulated API operation on the resource specified in `EvalResourceName`. |
| `MatchedStatements` | list<[Statement](shapes-1.md#statement)> | no |  | A list of the statements in the input policies that determine the result for this part of the simulation. Remember that even if multiple statements allow the operation on the resource, if any statement denies that operation, then the explicit deny overrides any allow. In addition, the deny statement is the only entry included in the result. |
| `MissingContextValues` | list<string> | no |  | A list of context keys that are required by the included input policies but that were not provided by one of the input parameters. This list is used when a list of ARNs is included in the `ResourceArns` parameter instead of "\*". If you do not specify individual resources, by setting `ResourceArns` to "\*" or by not including the `ResourceArns` parameter, then any missing context values are instead included under the `EvaluationResults` section. To discover the context keys used by a set of policies, you can call [GetContextKeysForCustomPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetContextKeysForCustomPolicy.html) or [GetContextKeysForPrincipalPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetContextKeysForPrincipalPolicy.html). |
| `EvalDecisionDetails` | map<string, [PolicyEvaluationDecisionType](shapes-1.md#policyevaluationdecisiontype)> | no |  | Additional details about the results of the evaluation decision on a single resource. This parameter is returned only for cross-account simulations. This parameter explains how each policy type contributes to the resource-specific evaluation decision. |
| `PermissionsBoundaryDecisionDetail` | [PermissionsBoundaryDecisionDetail](shapes-1.md#permissionsboundarydecisiondetail) | no |  | Contains information about the effect that a permissions boundary has on a policy simulation when that boundary is applied to an IAM entity. |

### Role

- Kind: structure
- Contains information about an IAM role. This structure is returned as a response element in several API operations that interact with roles.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | yes | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path to the role. For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The friendly name that identifies the role. |
| `RoleId` | string | yes | length 16..128; pattern `^[\w]+$` | The stable and unique string identifying the role. For more information about IDs, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `Arn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) specifying the role. For more information about ARNs and how to use them in policies, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide guide. |
| `CreateDate` | timestamp | yes |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the role was created. |
| `AssumeRolePolicyDocument` | string | no | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The policy that grants an entity permission to assume the role. |
| `Description` | string | no | length 0..1000; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | A description of the role that you provide. |
| `MaxSessionDuration` | integer | no | range 3600..43200 | The maximum session duration (in seconds) for the specified role. Anyone who uses the CLI, or API to assume the role can specify the duration using the optional `DurationSeconds` API parameter or `duration-seconds` CLI parameter. |
| `MaxSigninSessionDuration` | integer | no | range 3600..7776000 | The maximum duration (in seconds) of an Amazon Web Services Sign-In session for users who sign in with this role. This value is independent of `MaxSessionDuration`.<br>This member is omitted when the setting is unset. In that case, no default value is returned and the existing sign-in session behavior applies. |
| `PermissionsBoundary` | [AttachedPermissionsBoundary](shapes-1.md#attachedpermissionsboundary) | no |  | The ARN of the policy used to set the permissions boundary for the role.<br>For more information about permissions boundaries, see [Permissions boundaries for IAM identities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) in the IAM User Guide. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that are attached to the role. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |
| `RoleLastUsed` | [RoleLastUsed](shapes-1.md#rolelastused) | no |  | Contains information about the last time that an IAM role was used. This includes the date and time and the Region in which the role was last used. Activity is only reported for the trailing 400 days. This period can be shorter if your Region began supporting these features within the last year. The role might have been used more than 400 days ago. For more information, see [Regions where data is tracked](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#access-advisor_tracking-period) in the IAM user Guide. |
| `SourceRoleTemplate` | [SourceRoleTemplate](shapes-1.md#sourceroletemplate) | no |  | Contains information about the role template that this role was created from. This member is present only for roles created with [AcquireRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AcquireRole.html). |

### RoleDetail

- Kind: structure
- Contains information about an IAM role, including all of the role's policies.<br>This data type is used as a response element in the [GetAccountAuthorizationDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountAuthorizationDetails.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path to the role. For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `RoleName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The friendly name that identifies the role. |
| `RoleId` | string | no | length 16..128; pattern `^[\w]+$` | The stable and unique string identifying the role. For more information about IDs, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `Arn` | string | no | length 20..2048 |  |
| `CreateDate` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the role was created. |
| `AssumeRolePolicyDocument` | string | no | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The trust policy that grants permission to assume the role. |
| `InstanceProfileList` | list<[InstanceProfile](shapes-1.md#instanceprofile)> | no |  | A list of instance profiles that contain this role. |
| `RolePolicyList` | list<[PolicyDetail](shapes-1.md#policydetail)> | no |  | A list of inline policies embedded in the role. These policies are the role's access (permissions) policies. |
| `AttachedManagedPolicies` | list<[AttachedPolicy](shapes-1.md#attachedpolicy)> | no |  | A list of managed policies attached to the role. These policies are the role's access (permissions) policies. |
| `PermissionsBoundary` | [AttachedPermissionsBoundary](shapes-1.md#attachedpermissionsboundary) | no |  | The ARN of the policy used to set the permissions boundary for the role.<br>For more information about permissions boundaries, see [Permissions boundaries for IAM identities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) in the IAM User Guide. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that are attached to the role. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |
| `RoleLastUsed` | [RoleLastUsed](shapes-1.md#rolelastused) | no |  | Contains information about the last time that an IAM role was used. This includes the date and time and the Region in which the role was last used. Activity is only reported for the trailing 400 days. This period can be shorter if your Region began supporting these features within the last year. The role might have been used more than 400 days ago. For more information, see [Regions where data is tracked](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#access-advisor_tracking-period) in the IAM User Guide. |

### RoleLastUsed

- Kind: structure
- Contains information about the last time that an IAM role was used. This includes the date and time and the Region in which the role was last used. Activity is only reported for the trailing 400 days. This period can be shorter if your Region began supporting these features within the last year. The role might have been used more than 400 days ago. For more information, see [Regions where data is tracked](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#access-advisor_tracking-period) in the IAM user Guide.<br>This data type is returned as a response element in the [GetRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetRole.html) and [GetAccountAuthorizationDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountAuthorizationDetails.html) operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastUsedDate` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601) that the role was last used.<br>This field is null if the role has not been used within the IAM tracking period. For more information about the tracking period, see [Regions where data is tracked](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#access-advisor_tracking-period) in the IAM User Guide. |
| `Region` | string | no |  | The name of the Amazon Web Services Region in which the role was last used. |

### RoleModifiedException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because someone modified the role template while the service was creating the role. Wait a few minutes and try the request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RoleTemplateDisabledException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the specified role template is disabled. A disabled role template cannot be used to create new roles. Contact your administrator to enable the role template, or use a different role template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RoleTemplateVersion

- Kind: structure
- Contains information about a version of an IAM role template, including the configuration that is used to create roles with [AcquireRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AcquireRole.html). This structure is returned as a response element by the [GetRoleTemplateVersion](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetRoleTemplateVersion.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) that identifies the role template.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `TemplateName` | string | no | length 1..128; pattern `^[\w+=,.\-]+$` | The friendly name that identifies the role template. |
| `TemplateVersionId` | string | no | length 16..128; pattern `^[\w]+$` | The identifier of the role template version. |
| `Description` | string | no | length 0..512; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | The description of the role template. |
| `MajorVersion` | integer | no |  | The major version number of the role template. |
| `DefaultMinorVersion` | integer | no |  | The minor version that the service uses by default when you create a role from this template without specifying a minor version. |
| `ManagedByType` | [managedByTypeType](shapes-1.md#managedbytypetype) | no |  | Indicates that the role template is managed by an Amazon Web Services service. |
| `ManagedByValue` | string | no | length 1..128 | The identifier of the Amazon Web Services service that manages the role template. |
| `Enabled` | boolean | no | model default `false` | Specifies whether the role template is enabled. When a template is disabled, you cannot create roles from it. |
| `MinorVersion` | integer | no |  | The minor version number of this role template version. |
| `RoleNamePattern` | string | no | length 1..256 | The pattern that is used to generate the name of a role that is created from this template. The pattern can include `@{parameter}` placeholders that are replaced with the values you supply in the `ReplacementValues` parameter of [AcquireRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AcquireRole.html). |
| `RolePathPattern` | string | no | length 1..256; pattern `^/[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*/$` | The pattern that is used to generate the path of a role that is created from this template. |
| `RoleDescriptionPattern` | string | no | length 1..512 | The pattern that is used to generate the description of a role that is created from this template. |
| `AssumeRolePolicyDocumentTemplate` | string | no | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The trust policy template that grants an entity permission to assume roles that you create from this template. |
| `InlinePolicyTemplates` | list<[InlinePolicy](shapes-1.md#inlinepolicy)> | no |  | A list of inline policy templates that the service embeds in roles that you create from this template. |
| `ManagedPolicyArns` | list<string> | no |  | A list of the ARNs of the managed policies that the service attaches to roles that you create from this template. |
| `PermissionBoundaryArn` | string | no | length 20..2048 | The ARN of the policy that sets the permissions boundary for roles that you create from this template.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `ParametersDefinition` | list<[ParameterDefinition](shapes-1.md#parameterdefinition)> | no |  | A list of the parameters that are defined for this role template version. You supply values for these parameters when you create a role with [AcquireRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AcquireRole.html). |
| `RoleTagsTemplate` | list<[TagTemplate](shapes-1.md#tagtemplate)> | no | length 0..50 | A list of tag templates that are applied to roles that are created from this template. |
| `MaxSessionDuration` | integer | no | range 3600..43200 | The maximum session duration (in seconds) for roles that are created from this template. |
| `VersionEnabled` | boolean | no | model default `false` | Specifies whether this specific minor version of the role template is enabled. |
| `CreateTimestamp` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the role template version was created. |
| `UpdateTimestamp` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the role template version was last updated. |

### RoleUsageType

- Kind: structure
- An object that contains details about how a service-linked role is used, if that information is returned by the service.<br>This data type is used as a response element in the [GetServiceLinkedRoleDeletionStatus](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetServiceLinkedRoleDeletionStatus.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no | length 1..100 | The name of the Region where the service-linked role is being used. |
| `Resources` | list<string> | no |  | The name of the resource that is using the service-linked role. |

### SAMLKeyHashEntry

- Kind: structure
- Contains the key hashes that are associated with a SAML identity provider issuer.<br>This data type is used as a response element in the [GetSAMLProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetSAMLProvider.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IssuerURL` | string | no | length 1..1024 | The issuer URL of the SAML identity provider that the key hashes are associated with. |
| `KeyHashes` | list<string> | no |  | The list of key hashes for the SAML identity provider issuer. |

### SAMLPrivateKey

- Kind: structure
- Contains the private keys for the SAML provider.<br>This data type is used as a response element in the [GetSAMLProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetSAMLProvider.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | no | length 22..64; pattern `^[A-Z0-9]+$` | The unique identifier for the SAML private key. |
| `Timestamp` | timestamp | no |  | The date and time, in [ISO 8601 date-time](http://www.iso.org/iso/iso8601) format, when the private key was uploaded. |

### SAMLProviderListEntry

- Kind: structure
- Contains the list of SAML providers for this account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the SAML provider. |
| `ValidUntil` | timestamp | no |  | The expiration date and time for the SAML provider. |
| `CreateDate` | timestamp | no |  | The date and time when the SAML provider was created. |
| `IsTrustedIdentityPropagationEnabled` | boolean | no | model default `false` | Specifies whether trusted identity propagation is enabled for the SAML provider. This is `true` when an IAM Identity Center instance is associated with the provider. |

### SSHPublicKey

- Kind: structure
- Contains information about an SSH public key.<br>This data type is used as a response element in the [GetSSHPublicKey](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetSSHPublicKey.html) and [UploadSSHPublicKey](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UploadSSHPublicKey.html) operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user associated with the SSH public key. |
| `SSHPublicKeyId` | string | yes | length 20..128; pattern `^[\w]+$` | The unique identifier for the SSH public key. |
| `Fingerprint` | string | yes | length 48..48; pattern `^[:\w]+$` | The MD5 message digest of the SSH public key. |
| `SSHPublicKeyBody` | string | yes | length 1..16384; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The SSH public key. |
| `Status` | [statusType](shapes-2.md#statustype) | yes |  | The status of the SSH public key. `Active` means that the key can be used for authentication with an CodeCommit repository. `Inactive` means that the key cannot be used. |
| `UploadDate` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the SSH public key was uploaded. |

### SSHPublicKeyMetadata

- Kind: structure
- Contains information about an SSH public key, without the key's body or fingerprint.<br>This data type is used as a response element in the [ListSSHPublicKeys](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListSSHPublicKeys.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user associated with the SSH public key. |
| `SSHPublicKeyId` | string | yes | length 20..128; pattern `^[\w]+$` | The unique identifier for the SSH public key. |
| `Status` | [statusType](shapes-2.md#statustype) | yes |  | The status of the SSH public key. `Active` means that the key can be used for authentication with an CodeCommit repository. `Inactive` means that the key cannot be used. |
| `UploadDate` | timestamp | yes |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the SSH public key was uploaded. |

### ServerCertificate

- Kind: structure
- Contains information about a server certificate.<br>This data type is used as a response element in the [GetServerCertificate](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetServerCertificate.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerCertificateMetadata` | [ServerCertificateMetadata](shapes-1.md#servercertificatemetadata) | yes |  | The meta information of the server certificate, such as its name, path, ID, and ARN. |
| `CertificateBody` | string | yes | length 1..16384; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The contents of the public key certificate. |
| `CertificateChain` | string | no | length 1..2097152; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The contents of the public key certificate chain. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that are attached to the server certificate. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |

### ServerCertificateMetadata

- Kind: structure
- Contains information about a server certificate without its certificate body, certificate chain, and private key.<br>This data type is used as a response element in the [UploadServerCertificate](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UploadServerCertificate.html) and [ListServerCertificates](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListServerCertificates.html) operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | yes | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path to the server certificate. For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `ServerCertificateName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name that identifies the server certificate. |
| `ServerCertificateId` | string | yes | length 16..128; pattern `^[\w]+$` | The stable and unique string identifying the server certificate. For more information about IDs, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `Arn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) specifying the server certificate. For more information about ARNs and how to use them in policies, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `UploadDate` | timestamp | no |  | The date when the server certificate was uploaded. |
| `Expiration` | timestamp | no |  | The date on which the certificate is set to expire. |

### ServiceAccessNotEnabledException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because trusted access is not enabled for IAM in Organizations. For details, see IAM and Organizations in the Organizations User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ServiceFailureException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceLastAccessed

- Kind: structure
- Contains details about the most recent attempt to access the service.<br>This data type is used as a response element in the [GetServiceLastAccessedDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetServiceLastAccessedDetails.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceName` | string | yes |  | The name of the service in which access was attempted. |
| `LastAuthenticated` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when an authenticated entity most recently attempted to access the service. Amazon Web Services does not report unauthenticated requests.<br>This field is null if no IAM entities attempted to access the service within the [tracking period](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#service-last-accessed-reporting-period). |
| `ServiceNamespace` | string | yes | length 1..64; pattern `^[\w-]*$` | The namespace of the service in which access was attempted.<br>To learn the service namespace of a service, see [Actions, resources, and condition keys for Amazon Web Services services](https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html) in the Service Authorization Reference. Choose the name of the service to view details for that service. In the first paragraph, find the service prefix. For example, `(service prefix: a4b)`. For more information about service namespaces, see [Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#genref-aws-service-namespaces) in the Amazon Web Services General Reference. |
| `LastAuthenticatedEntity` | string | no | length 20..2048 | The ARN of the authenticated entity (user or role) that last attempted to access the service. Amazon Web Services does not report unauthenticated requests.<br>This field is null if no IAM entities attempted to access the service within the [tracking period](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#service-last-accessed-reporting-period). |
| `LastAuthenticatedRegion` | string | no |  | The Region from which the authenticated entity (user or role) last attempted to access the service. Amazon Web Services does not report unauthenticated requests.<br>This field is null if no IAM entities attempted to access the service within the [tracking period](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#service-last-accessed-reporting-period). |
| `TotalAuthenticatedEntities` | integer | no |  | The total number of authenticated principals (root user, IAM users, or IAM roles) that have attempted to access the service.<br>This field is null if no principals attempted to access the service within the [tracking period](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#service-last-accessed-reporting-period). |
| `TrackedActionsLastAccessed` | list<[TrackedActionLastAccessed](shapes-1.md#trackedactionlastaccessed)> | no |  | An object that contains details about the most recent attempt to access a tracked action within the service.<br>This field is null if there no tracked actions or if the principal did not use the tracked actions within the [tracking period](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#service-last-accessed-reporting-period). This field is also null if the report was generated at the service level and not the action level. For more information, see the `Granularity` field in [GenerateServiceLastAccessedDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GenerateServiceLastAccessedDetails.html). |

### ServiceNotSupportedException

- Kind: structure (error, client, HTTP 404)
- The specified service does not support service-specific credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceSpecificCredential

- Kind: structure
- Contains the details of a service-specific credential.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreateDate` | timestamp | yes |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the service-specific credential were created. |
| `ExpirationDate` | timestamp | no |  | The date and time when the service specific credential expires. This field is only present for Bedrock API keys and CloudWatch Logs API keys that were created with an expiration period. |
| `ServiceName` | string | yes |  | The name of the service associated with the service-specific credential. |
| `ServiceUserName` | string | no | length 0..200; pattern `^[\w+=,.@-]*$`; model default `""` | The generated user name for the service-specific credential. This value is generated by combining the IAM user's name combined with the ID number of the Amazon Web Services account, as in `jane-at-123456789012`, for example. This value cannot be configured by the user. |
| `ServicePassword` | string | no | model default `""`; sensitive | The generated password for the service-specific credential. |
| `ServiceCredentialAlias` | string | no | length 0..200; pattern `^[\w+=,.@-]+$` | For Bedrock API keys and CloudWatch Logs API keys, this is the public portion of the credential that includes the IAM user name and a suffix containing version and creation information. |
| `ServiceCredentialSecret` | string | no | sensitive | For Bedrock API keys and CloudWatch Logs API keys, this is the secret portion of the credential that should be used to authenticate API calls. This value is returned only when the credential is created. |
| `ServiceSpecificCredentialId` | string | yes | length 20..128; pattern `^[\w]+$` | The unique identifier for the service-specific credential. |
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user associated with the service-specific credential. |
| `Status` | [statusType](shapes-2.md#statustype) | yes |  | The status of the service-specific credential. `Active` means that the key is valid for API calls, while `Inactive` means it is not. |

### ServiceSpecificCredentialMetadata

- Kind: structure
- Contains additional details about a service-specific credential.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user associated with the service-specific credential. |
| `Status` | [statusType](shapes-2.md#statustype) | yes |  | The status of the service-specific credential. `Active` means that the key is valid for API calls, while `Inactive` means it is not. |
| `ServiceUserName` | string | no | length 0..200; pattern `^[\w+=,.@-]*$`; model default `""` | The generated user name for the service-specific credential. |
| `ServiceCredentialAlias` | string | no | length 0..200; pattern `^[\w+=,.@-]+$` | For Bedrock API keys and CloudWatch Logs API keys, this is the public portion of the credential that includes the IAM user name and a suffix containing version and creation information. |
| `CreateDate` | timestamp | yes |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the service-specific credential were created. |
| `ExpirationDate` | timestamp | no |  | The date and time when the service specific credential expires. This field is only present for Bedrock API keys and CloudWatch Logs API keys that were created with an expiration period. |
| `ServiceSpecificCredentialId` | string | yes | length 20..128; pattern `^[\w]+$` | The unique identifier for the service-specific credential. |
| `ServiceName` | string | yes |  | The name of the service associated with the service-specific credential. |

### SigningCertificate

- Kind: structure
- Contains information about an X.509 signing certificate.<br>This data type is used as a response element in the [UploadSigningCertificate](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UploadSigningCertificate.html) and [ListSigningCertificates](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListSigningCertificates.html) operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the user the signing certificate is associated with. |
| `CertificateId` | string | yes | length 24..128; pattern `^[\w]+$` | The ID for the signing certificate. |
| `CertificateBody` | string | yes | length 1..16384; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The contents of the signing certificate. |
| `Status` | [statusType](shapes-2.md#statustype) | yes |  | The status of the signing certificate. `Active` means that the key is valid for API calls, while `Inactive` means it is not. |
| `UploadDate` | timestamp | no |  | The date when the signing certificate was uploaded. |

### SourceRoleTemplate

- Kind: structure
- Contains information about the role template that a role was created from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the role template that the role was created from. |
| `TemplateMinorVersion` | integer | yes |  | The minor version of the role template that was used to create the role. |

### Statement

- Kind: structure
- Contains a reference to a `Statement` element in a policy document that determines the result of the simulation.<br>This data type is used by the `MatchedStatements` member of the `[EvaluationResult](https://docs.aws.amazon.com/IAM/latest/APIReference/API_EvaluationResult.html)` type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourcePolicyId` | string | no |  | The identifier of the policy that was provided as an input. |
| `SourcePolicyType` | [PolicySourceType](shapes-1.md#policysourcetype) | no |  | The type of the policy. |
| `StartPosition` | [Position](shapes-1.md#position) | no |  | The row and column of the beginning of the `Statement` in an IAM policy. |
| `EndPosition` | [Position](shapes-1.md#position) | no |  | The row and column of the end of a `Statement` in an IAM policy. |

### Tag

- Kind: structure
- A structure that represents user-provided metadata that can be associated with an IAM resource. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@]+$` | The key name that can be used to look up or retrieve the associated value. For example, `Department` or `Cost Center` are common choices. |
| `Value` | string | yes | length 0..256; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@]*$` | The value associated with this tag. For example, tags with a key name of `Department` could have values such as `Human Resources`, `Accounting`, and `Support`. Tags with a key name of `Cost Center` might have values that consist of the number associated with the different cost centers in your company. Typically, many resources have tags with the same key name but with different values. |

### TagTemplate

- Kind: structure
- Represents a tag that is applied to roles that are created from a role template. The key and value can include `@{parameter}` placeholders that are replaced with template parameter values when the role is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@{}]+$` | The key name of the tag. |
| `Value` | string | yes | length 0..256; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@{}]*$` | The value associated with the tag key. |

### TrackedActionLastAccessed

- Kind: structure
- Contains details about the most recent attempt to access an action within the service.<br>This data type is used as a response element in the [GetServiceLastAccessedDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetServiceLastAccessedDetails.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionName` | string | no |  | The name of the tracked action to which access was attempted. Tracked actions are actions that report activity to IAM. |
| `LastAccessedEntity` | string | no | length 20..2048 |  |
| `LastAccessedTime` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when an authenticated entity most recently attempted to access the tracked service. Amazon Web Services does not report unauthenticated requests.<br>This field is null if no IAM entities attempted to access the service within the [tracking period](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#service-last-accessed-reporting-period). |
| `LastAccessedRegion` | string | no |  | The Region from which the authenticated entity (user or role) last attempted to access the tracked action. Amazon Web Services does not report unauthenticated requests.<br>This field is null if no IAM entities attempted to access the service within the [tracking period](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html#service-last-accessed-reporting-period). |

### UnmodifiableEntityException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because service-linked roles are protected Amazon Web Services resources. Only the service that depends on the service-linked role can modify or delete the role on your behalf. The error message includes the name of the service that depends on this service-linked role. You must request the change through that service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnrecognizedPublicKeyEncodingException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the public key encoding format is unsupported or unrecognized.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### User

- Kind: structure
- Contains information about an IAM user entity.<br>This data type is used as a response element in the following operations:<br>- [CreateUser](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateUser.html)<br>- [GetUser](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetUser.html)<br>- [ListUsers](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListUsers.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | yes | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path to the user. For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide.<br>The ARN of the policy used to set the permissions boundary for the user. |
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The friendly name identifying the user. |
| `UserId` | string | yes | length 16..128; pattern `^[\w]+$` | The stable and unique string identifying the user. For more information about IDs, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `Arn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) that identifies the user. For more information about ARNs and how to use ARNs in policies, see [IAM Identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `CreateDate` | timestamp | yes |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the user was created. |
| `PasswordLastUsed` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the user's password was last used to sign in to an Amazon Web Services website. For a list of Amazon Web Services websites that capture a user's last sign-in time, see the [Credential reports](https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-reports.html) topic in the IAM User Guide. If a password is used more than once in a five-minute span, only the first use is returned in this field. If the field is null (no value), then it indicates that they never signed in with a password. This can be because:<br>- The user never had a password.<br>- A password exists but has not been used since IAM started tracking this information on October 20, 2014.<br>A null value does not mean that the user never had a password. Also, if the user does not currently have a password but had one in the past, then this field contains the date and time the most recent password was used.<br>This value is returned only in the [GetUser](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetUser.html) and [ListUsers](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListUsers.html) operations. |
| `PermissionsBoundary` | [AttachedPermissionsBoundary](shapes-1.md#attachedpermissionsboundary) | no |  | For more information about permissions boundaries, see [Permissions boundaries for IAM identities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) in the IAM User Guide. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that are associated with the user. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |

### UserDetail

- Kind: structure
- Contains information about an IAM user, including all the user's policies and all the IAM groups the user is in.<br>This data type is used as a response element in the [GetAccountAuthorizationDetails](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountAuthorizationDetails.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path to the user. For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `UserName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The friendly name identifying the user. |
| `UserId` | string | no | length 16..128; pattern `^[\w]+$` | The stable and unique string identifying the user. For more information about IDs, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide. |
| `Arn` | string | no | length 20..2048 |  |
| `CreateDate` | timestamp | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the user was created. |
| `UserPolicyList` | list<[PolicyDetail](shapes-1.md#policydetail)> | no |  | A list of the inline policies embedded in the user. |
| `GroupList` | list<string> | no |  | A list of IAM groups that the user is in. |
| `AttachedManagedPolicies` | list<[AttachedPolicy](shapes-1.md#attachedpolicy)> | no |  | A list of the managed policies attached to the user. |
| `PermissionsBoundary` | [AttachedPermissionsBoundary](shapes-1.md#attachedpermissionsboundary) | no |  | The ARN of the policy used to set the permissions boundary for the user.<br>For more information about permissions boundaries, see [Permissions boundaries for IAM identities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) in the IAM User Guide. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that are associated with the user. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |

### VirtualMFADevice

- Kind: structure
- Contains information about a virtual MFA device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SerialNumber` | string | yes | length 9..256; pattern `^[\w+=/:,.@-]+$` | The serial number associated with `VirtualMFADevice`. |
| `Base32StringSeed` | blob | no | sensitive | The base32 seed defined as specified in [RFC3548](https://tools.ietf.org/html/rfc3548.txt). The `Base32StringSeed` is base32-encoded. |
| `QRCodePNG` | blob | no | sensitive | A QR code PNG image that encodes `otpauth://totp/$virtualMFADeviceName@$AccountName?secret=$Base32String` where `$virtualMFADeviceName` is one of the create call arguments. `AccountName` is the user name if set (otherwise, the account ID otherwise), and `Base32String` is the seed in base32 format. The `Base32String` value is base64-encoded. |
| `User` | [User](shapes-1.md#user) | no |  | The IAM user associated with this virtual MFA device. |
| `EnableDate` | timestamp | no |  | The date and time on which the virtual MFA device was enabled. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that are attached to the virtual MFA device. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |

### assertionEncryptionModeType

- Kind: enum

| Value | Description |
|---|---|
| `Required` |  |
| `Allowed` |  |

### assignmentStatusType

- Kind: enum

| Value | Description |
|---|---|
| `Assigned` |  |
| `Unassigned` |  |
| `Any` |  |

### encodingType

- Kind: enum

| Value | Description |
|---|---|
| `SSH` |  |
| `PEM` |  |

### globalEndpointTokenVersion

- Kind: enum

| Value | Description |
|---|---|
| `v1Token` |  |
| `v2Token` |  |

### jobStatusType

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### managedByTypeType

- Kind: enum

| Value | Description |
|---|---|
| `Service` |  |

### parameterTypeType

- Kind: enum

| Value | Description |
|---|---|
| `String` |  |
| `StringList` |  |
| `Number` |  |
| `NumberList` |  |
| `Arn` |  |
| `ArnList` |  |

### permissionCheckResultType

- Kind: enum

| Value | Description |
|---|---|
| `ALLOWED` |  |
| `DENIED` |  |
| `UNSURE` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam/service/2010-05-08/iam-2010-05-08.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Interim update: the sections `FeatureType`, `permissionCheckResultType` on this page are generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7; the rest of this page is as described by the Source lines above.

## Related

- [README](README.md)
