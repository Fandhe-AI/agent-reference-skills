---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/coda/service/2026-10-07/coda-2026-10-07.json
---

# AWS IAM CODA operations (coda)

## Signature / Usage

Operations of `coda` (sdkId `CODA`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptDelegation`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: CODA_20261007.AcceptDelegation
```

## Options / Props

### `AcceptDelegation`

- Accepts a delegation that was offered to your account or organization. Only the customer that the delegation targets can call this operation, and only while the delegation is `REQUESTED`. If the delegation is already `ACCEPTED`, the operation returns it unchanged. For any other status, the operation fails with `ConflictException`.<br>You must have permission to create and view CloudFormation stacks and stack sets and to create the IAM CODA service-linked role in the target account. For an organization or OU target, you must call from the organization's management account and have permission to view the organization, list the accounts in each OU, and activate trusted access for CloudFormation StackSets, which this operation activates if it is not active. If provisioning cannot start, the operation fails with `ValidationException` or `ConflictException`. If acceptance would exceed the service provider's quota for active delegations, the operation fails with `ServiceQuotaExceededException`. In all cases, the delegation remains `REQUESTED`.<br>After acceptance, IAM CODA creates a capability grant for each capability in the delegated package in each account that the delegation covers, and associates the grants with the delegation's default access group.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.AcceptDelegation`
- CLI: `aws coda accept-delegation`
- boto3: `accept_delegation` (client `coda`)
- IAM actions: `coda:AcceptDelegation`
- Idempotent

Request (`AcceptDelegationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `DelegationArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}$` | The ARN of the delegation to accept. |
| `Acknowledgments` | list<[DelegationAcknowledgment](shapes-1.md#delegationacknowledgment)> | yes | length 1..10 | The acknowledgments that you make when accepting the delegation. The list must contain `POLICY_AND_SCOPE_REVIEWED`; otherwise, the request fails. By providing this value, you confirm that you have reviewed the delegation and the underlying policies, and that you understand the scope of access being granted. You understand that you are responsible for all actions taken by the delegated party using credentials issued under this delegation. |
| `CapabilityParameters` | list<[DelegationCapabilityParameter](shapes-1.md#delegationcapabilityparameter)> | no | length ..50 | Per-capability inputs, keyed by capability ARN. You can set only `RoleName`, which replaces the role name set on CreateDelegation. `RoleName` is required for a capability that provisions an IAM role and has no role name set, and is not allowed for a capability that provisions no IAM role. If an entry sets `Parameters` or sets neither member, the request fails. |

Response (`AcceptDelegationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Delegation` | [DelegationTransition](shapes-1.md#delegationtransition) |  | The updated delegation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `AcceptDelegationRenewal`

- Accepts a pending renewal and changes the delegation's expiration to its `ProposedExpiresAt` value. Only the customer that the delegation targets can call this operation, and only while the delegation is `ACCEPTED`, has not expired, and has a pending renewal. Otherwise, the operation fails with `ConflictException`.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.AcceptDelegationRenewal`
- CLI: `aws coda accept-delegation-renewal`
- boto3: `accept_delegation_renewal` (client `coda`)
- IAM actions: `coda:AcceptDelegationRenewal`
- Idempotent

Request (`AcceptDelegationRenewalInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `DelegationArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}$` | The ARN of the delegation whose pending renewal to accept. |

Response (`AcceptDelegationRenewalOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Delegation` | [DelegationTransition](shapes-1.md#delegationtransition) |  | The updated delegation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `AssociateCapabilityGrant`

- Associates a capability grant with an access group. The capability grant must be `ACTIVE`.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.AssociateCapabilityGrant`
- CLI: `aws coda associate-capability-grant`
- boto3: `associate_capability_grant` (client `coda`)
- IAM actions: `coda:AssociateCapabilityGrant`
- Idempotent

Request (`AssociateCapabilityGrantInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `AccessGroupArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}$` | The ARN of the access group to associate the capability grant with. |
| `CapabilityGrantArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:capability-grant/[a-z0-9]{1,64}$` | The ARN of the capability grant to associate. |

Response (`AssociateCapabilityGrantOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelDelegation`

- Cancels a delegation that you offered. Only the service provider that created the delegation can call this operation, and only while the delegation is `REQUESTED`. If the delegation is already `CANCELLED`, the operation returns it unchanged. For any other status, the operation fails with `ConflictException`.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.CancelDelegation`
- CLI: `aws coda cancel-delegation`
- boto3: `cancel_delegation` (client `coda`)
- IAM actions: `coda:CancelDelegation`
- Idempotent

Request (`CancelDelegationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `DelegationArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}$` | The ARN of the delegation to cancel. |

Response (`CancelDelegationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Delegation` | [DelegationDetail](shapes-1.md#delegationdetail) |  | The updated delegation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAccessGroup`

- Creates an access group. The default resource policy of the access group allows principals in your account to call the IssueGrantContext operation of IAM CODA Access if their identity-based policies also allow it.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.CreateAccessGroup`
- CLI: `aws coda create-access-group`
- boto3: `create_access_group` (client `coda`)
- IAM actions: `coda:CreateAccessGroup`, `coda:TagResource`

Request (`CreateAccessGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `Name` | string | yes | length 1..256; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The name of the access group. Names do not have to be unique. |
| `Description` | string | no | length ..1024; pattern `^[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*$` | A description of the access group. |
| `Tags` | map<string, string> | no | length ..50 | The tags to attach to the access group. |

Response (`CreateAccessGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccessGroup` | [AccessGroupDetail](shapes-1.md#accessgroupdetail) |  | The created access group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateCapability`

- Creates a capability: a permission template that you can bundle in a package and delegate. If the request would exceed your quota for capabilities, the operation fails with `ServiceQuotaExceededException`.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.CreateCapability`
- CLI: `aws coda create-capability`
- boto3: `create_capability` (client `coda`)
- IAM actions: `coda:CreateCapability`, `coda:TagResource`

Request (`CreateCapabilityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `Name` | string | yes | length 1..128; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The name of the capability. Names do not have to be unique. |
| `Type` | [CapabilityType](shapes-1.md#capabilitytype) | yes |  | The type of the capability. A `DELEGATION_AND_ACCESS` capability must specify `ManagedPolicyArns`, `PolicyDocument`, or both. A `DELEGATION_ONLY` capability cannot specify `DefaultRoleName`, `ManagedPolicyArns`, or `PolicyDocument`. |
| `Description` | string | no | length ..1024; pattern `^[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*$` | A description of the capability. In a delegation that includes the capability, it is returned only to the service provider that created the delegation. |
| `DefaultRoleName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The default name for the IAM role provisioned in linked accounts. |
| `ManagedPolicyArns` | list<string> | no | length ..20 | The ARNs of the Amazon Web Services managed policies to attach to the role. Each ARN must identify an existing Amazon Web Services managed policy. |
| `PolicyDocument` | string | no | length ..20480; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]*$` | The inline IAM policy template of the capability. String values can use `{{AccountId}}`, which resolves to the account that each role is created in, and `{{params.<name>}}`, where `<name>` is a parameter declared in `ParameterDefinitions`. If the template contains any other `{{...}}` text, the request fails. With its variables resolved, the document must be a valid IAM identity-based policy of at most 10,240 characters, not counting white space. |
| `ParameterDefinitions` | list<[CapabilityParameterDefinition](shapes-1.md#capabilityparameterdefinition)> | no | length ..5 | The parameters that the capability accepts. |
| `Tags` | map<string, string> | no | length ..50 | The tags to attach to the capability. |

Response (`CreateCapabilityOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Capability` | [CapabilityDetail](shapes-1.md#capabilitydetail) |  | The created capability. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDelegation`

- Offers a package of capabilities to a customer account, or to an organization or organizational units (OUs) in Organizations. Your account must have an eligible Amazon Web Services Support plan; otherwise, the operation fails with `AccessDeniedException`. The delegation starts in `REQUESTED` status. If the customer does not accept or reject it within 7 days, it moves to `REQUEST_EXPIRED`. If the request would exceed your quota for pending delegations, or for the rate of delegations offered to the same target account, the operation fails with `ServiceQuotaExceededException`.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.CreateDelegation`
- CLI: `aws coda create-delegation`
- boto3: `create_delegation` (client `coda`)
- IAM actions: `coda:CreateDelegation`, `coda:TagResource`

Request (`CreateDelegationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `PackageArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):package/[a-z0-9]{1,64}$` | The ARN of the package to delegate. You must own the package. |
| `DefaultAccessGroupArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}$` | The ARN of the access group that capability grants are associated with when the delegation is accepted. You must own the access group. |
| `Target` | [DelegationTarget](shapes-1.md#delegationtarget) | yes |  | The customer target: a single account, an entire organization, or specific organizational units (OUs). The target account, or the management account of the target organization, cannot be your account. |
| `TargetName` | string | no | length ..256; pattern `^[^\u0000-\u001F\u007F-\u009F]*$`; sensitive | A label that you assign to the delegation's target, such as the customer's name. It cannot be changed after creation. |
| `ExpiresAt` | timestamp | yes |  | The date and time when the delegation and its grants expire. The value must be at least 8 days after the request and no later than 23:59:59 UTC on the date 3 calendar years after the UTC date of the request (February 28 for a request on February 29). Both bounds are inclusive. |
| `Description` | string | no | length ..1024; pattern `^[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*$` | A description of the delegation. It is returned only to you, the service provider that created the delegation, and cannot be changed after creation. |
| `CapabilityParameters` | list<[DelegationCapabilityParameter](shapes-1.md#delegationcapabilityparameter)> | no | length ..50 | Per-capability inputs for the package's capabilities, one entry per capability, keyed by capability ARN. An entry can set parameter values and a `RoleName` to use for the capability in place of its `DefaultRoleName`. An entry that sets neither has no effect. |
| `RoleTags` | map<string, string> | no | length ..25 | The tags to apply to the IAM roles provisioned in linked accounts. Tag keys cannot begin with `aws:` or `coda:`. |
| `Tags` | map<string, string> | no | length ..50 | The tags to attach to the delegation. |

Response (`CreateDelegationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Delegation` | [DelegationDetail](shapes-1.md#delegationdetail) |  | The created delegation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDelegationRenewal`

- Proposes a new expiration date for a delegation. Only the service provider that created the delegation can call this operation, and only while the delegation is `ACCEPTED`, has not expired, and has no pending renewal. Otherwise, the operation fails with `ConflictException`. Your account must have an eligible Amazon Web Services Support plan; otherwise, the operation fails with `AccessDeniedException`.<br>The customer responds with AcceptDelegationRenewal or RejectDelegationRenewal. While the renewal is pending, the delegation's `RenewalStatus` is `PENDING_RENEWAL` and its `Status` does not change. You cannot replace a pending renewal; propose a new one after the customer accepts or rejects it.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.CreateDelegationRenewal`
- CLI: `aws coda create-delegation-renewal`
- boto3: `create_delegation_renewal` (client `coda`)
- IAM actions: `coda:CreateDelegationRenewal`
- Idempotent

Request (`CreateDelegationRenewalInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `DelegationArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}$` | The ARN of the delegation to renew. |
| `ProposedExpiresAt` | timestamp | yes |  | The proposed expiration date and time. The value must be in the future, after the delegation's current `ExpiresAt`, and no later than 23:59:59 UTC (inclusive) on the date 3 calendar years after the UTC date of the request (February 28 for a request on February 29). |

Response (`CreateDelegationRenewalOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Delegation` | [DelegationDetail](shapes-1.md#delegationdetail) |  | The updated delegation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreatePackage`

- Creates a package bundling one or more capabilities.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.CreatePackage`
- CLI: `aws coda create-package`
- boto3: `create_package` (client `coda`)
- IAM actions: `coda:CreatePackage`, `coda:TagResource`

Request (`CreatePackageInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `Name` | string | yes | length 1..256; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The name of the package. Names do not have to be unique. |
| `CapabilityArns` | list<string> | yes | length 1..50 | The ARNs of the capabilities to bundle. |
| `Description` | string | no | length ..1024; pattern `^[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*$` | A description of the package. |
| `Tags` | map<string, string> | no | length ..50 | The tags to attach to the package. |

Response (`CreatePackageOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Package` | [PackageDetail](shapes-1.md#packagedetail) |  | The created package. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAccessGroup`

- Deletes the specified access group. If capability grants are associated with the access group, or a delegation in `REQUESTED`, `ACCEPTED`, or `SUSPENDED` status references it, the operation fails with `ConflictException`.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.DeleteAccessGroup`
- CLI: `aws coda delete-access-group`
- boto3: `delete_access_group` (client `coda`)
- IAM actions: `coda:DeleteAccessGroup`
- Idempotent

Request (`DeleteAccessGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `AccessGroupArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}$` | The ARN of the access group to delete. |

Response (`DeleteAccessGroupOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCapability`

- Deletes the specified capability. If a package includes the capability, or a delegation in `REQUESTED`, `ACCEPTED`, or `SUSPENDED` status references it, the operation fails with `ConflictException`. You cannot delete an Amazon Web Services managed capability.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.DeleteCapability`
- CLI: `aws coda delete-capability`
- boto3: `delete_capability` (client `coda`)
- IAM actions: `coda:DeleteCapability`
- Idempotent

Request (`DeleteCapabilityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `CapabilityArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):capability/[a-z0-9]{1,64}$` | The ARN of the capability to delete. |

Response (`DeleteCapabilityOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePackage`

- Deletes the specified package. If a delegation in `REQUESTED`, `ACCEPTED`, or `SUSPENDED` status references it, the operation fails with `ConflictException`.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.DeletePackage`
- CLI: `aws coda delete-package`
- boto3: `delete_package` (client `coda`)
- IAM actions: `coda:DeletePackage`
- Idempotent

Request (`DeletePackageInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `PackageArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):package/[a-z0-9]{1,64}$` | The ARN of the package to delete. |

Response (`DeletePackageOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateCapabilityGrant`

- Disassociates a capability grant from an access group. If the capability grant is not associated with the access group, the operation fails with `ResourceNotFoundException`.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.DisassociateCapabilityGrant`
- CLI: `aws coda disassociate-capability-grant`
- boto3: `disassociate_capability_grant` (client `coda`)
- IAM actions: `coda:DisassociateCapabilityGrant`
- Idempotent

Request (`DisassociateCapabilityGrantInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `AccessGroupArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}$` | The ARN of the access group to disassociate the capability grant from. |
| `CapabilityGrantArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:capability-grant/[a-z0-9]{1,64}$` | The ARN of the capability grant to disassociate. |

Response (`DisassociateCapabilityGrantOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccessGroup`

- Returns the specified access group.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.GetAccessGroup`
- CLI: `aws coda get-access-group`
- boto3: `get_access_group` (client `coda`)
- IAM actions: `coda:GetAccessGroup`
- Read-only

Request (`GetAccessGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessGroupArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}$` | The ARN of the access group to return. |

Response (`GetAccessGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccessGroup` | [AccessGroupDetail](shapes-1.md#accessgroupdetail) |  | The access group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccessGroupPolicy`

- Returns the resource policy of the specified access group.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.GetAccessGroupPolicy`
- CLI: `aws coda get-access-group-policy`
- boto3: `get_access_group_policy` (client `coda`)
- IAM actions: `coda:GetAccessGroupPolicy`
- Read-only

Request (`GetAccessGroupPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessGroupArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}$` | The ARN of the access group whose resource policy to return. |

Response (`GetAccessGroupPolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyDocument` | string | length ..20480; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]*$` | The resource policy of the access group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCapability`

- Returns the specified capability.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.GetCapability`
- CLI: `aws coda get-capability`
- boto3: `get_capability` (client `coda`)
- IAM actions: `coda:GetCapability`
- Read-only

Request (`GetCapabilityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapabilityArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):capability/[a-z0-9]{1,64}$` | The ARN of the capability to return. |

Response (`GetCapabilityOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Capability` | [CapabilityDetail](shapes-1.md#capabilitydetail) |  | The capability. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCapabilityGrant`

- Returns the specified capability grant.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.GetCapabilityGrant`
- CLI: `aws coda get-capability-grant`
- boto3: `get_capability_grant` (client `coda`)
- IAM actions: `coda:GetCapabilityGrant`
- Read-only

Request (`GetCapabilityGrantInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapabilityGrantArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:capability-grant/[a-z0-9]{1,64}$` | The ARN of the capability grant to return. |

Response (`GetCapabilityGrantOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapabilityGrant` | [CapabilityGrantDetail](shapes-1.md#capabilitygrantdetail) |  | The capability grant. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDelegation`

- Returns the specified delegation, including the permissions that each capability provisions.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.GetDelegation`
- CLI: `aws coda get-delegation`
- boto3: `get_delegation` (client `coda`)
- IAM actions: `coda:GetDelegation`
- Read-only

Request (`GetDelegationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DelegationArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}$` | The ARN of the delegation to return. |

Response (`GetDelegationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Delegation` | [DelegationDetail](shapes-1.md#delegationdetail) |  | The delegation. |
| `Capabilities` | list<[DelegationCapability](shapes-1.md#delegationcapability)> | length ..50 | The permissions that each capability of the delegation provisions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetLinkedAccount`

- Returns the specified linked account.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.GetLinkedAccount`
- CLI: `aws coda get-linked-account`
- boto3: `get_linked_account` (client `coda`)
- IAM actions: `coda:GetLinkedAccount`
- Read-only

Request (`GetLinkedAccountInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LinkedAccountArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:linked-account/[0-9]{12}$` | The ARN of the linked account to return. |

Response (`GetLinkedAccountOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LinkedAccount` | [LinkedAccountDetail](shapes-1.md#linkedaccountdetail) |  | The linked account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPackage`

- Returns the specified package.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.GetPackage`
- CLI: `aws coda get-package`
- boto3: `get_package` (client `coda`)
- IAM actions: `coda:GetPackage`
- Read-only

Request (`GetPackageInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PackageArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):package/[a-z0-9]{1,64}$` | The ARN of the package to return. |

Response (`GetPackageOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Package` | [PackageDetail](shapes-1.md#packagedetail) |  | The package. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSettings`

- Returns the settings of your service provider account, including the session context mapping.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.GetSettings`
- CLI: `aws coda get-settings`
- boto3: `get_settings` (client `coda`)
- IAM actions: `coda:GetSettings`
- Read-only

Request (`GetSettingsInput`):

(no members)

Response (`GetSettingsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Settings` | [SettingsDetail](shapes-1.md#settingsdetail) |  | The settings of the account. This member is present only when the account has settings. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAccessGroups`

- Lists your access groups.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.ListAccessGroups`
- CLI: `aws coda list-access-groups`
- boto3: `list_access_groups` (client `coda`)
- IAM actions: `coda:ListAccessGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `AccessGroups`
- Read-only

Request (`ListAccessGroupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available. |
| `NextToken` | string | no | length 1..2048 | The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails. |
| `Name` | list<[StringFilter](shapes-1.md#stringfilter)> | no | length 1..1 | A filter that returns only access groups whose name contains the specified value (case-sensitive). The value can have up to 256 characters. This filter accepts the `CONTAINS` comparison. |
| `CapabilityGrantArn` | list<[StringFilter](shapes-1.md#stringfilter)> | no | length 1..1 | A filter that returns only access groups that the specified capability grant is associated with. This filter accepts the `EQUALS` comparison. To list the grants associated with an access group, call ListCapabilityGrants with `AccessGroupArn`. |
| `LinkedAccountArn` | list<[StringFilter](shapes-1.md#stringfilter)> | no | length 1..1 | A filter that returns only access groups that have associated grants for the specified linked account. This filter accepts the `EQUALS` comparison. To list the grants associated with an access group, call ListCapabilityGrants with `AccessGroupArn`. |

Response (`ListAccessGroupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..2048 | The pagination token to pass to the next request. This member is present only when more results are available. |
| `AccessGroups` | list<[AccessGroupSummary](shapes-1.md#accessgroupsummary)> | length ..100 | A list of access groups. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCapabilities`

- Lists your capabilities or Amazon Web Services managed capabilities.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.ListCapabilities`
- CLI: `aws coda list-capabilities`
- boto3: `list_capabilities` (client `coda`)
- IAM actions: `coda:ListCapabilities`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Capabilities`
- Read-only

Request (`ListCapabilitiesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available. |
| `NextToken` | string | no | length 1..2048 | The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails. |
| `OwnerType` | [OwnerType](shapes-1.md#ownertype) | yes |  | The ownership scope to list. `SERVICE_PROVIDER` lists your capabilities, and `AWS_MANAGED` lists Amazon Web Services managed capabilities. |
| `Name` | list<[StringFilter](shapes-1.md#stringfilter)> | no | length 1..1 | A filter that returns only capabilities whose name contains the specified value (case-sensitive). The value can have up to 128 characters. This filter accepts the `CONTAINS` comparison. |
| `Type` | list<[CapabilityTypeFilter](shapes-1.md#capabilitytypefilter)> | no | length 1..1 | A filter that returns only capabilities of the specified type. This filter accepts the `EQUALS` comparison. |

Response (`ListCapabilitiesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..2048 | The pagination token to pass to the next request. This member is present only when more results are available. |
| `Capabilities` | list<[CapabilitySummary](shapes-1.md#capabilitysummary)> | length ..100 | A list of capabilities. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCapabilityGrants`

- Lists your capability grants. The target account of a delegation can list that delegation's grants; see `CapabilityArn`.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.ListCapabilityGrants`
- CLI: `aws coda list-capability-grants`
- boto3: `list_capability_grants` (client `coda`)
- IAM actions: `coda:ListCapabilityGrants`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `CapabilityGrants`
- Read-only

Request (`ListCapabilityGrantsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available. |
| `NextToken` | string | no | length 1..2048 | The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails. |
| `AccessGroupArn` | list<[StringFilter](shapes-1.md#stringfilter)> | no | length 1..1 | A filter that returns only grants associated with the specified access group. This filter accepts the `EQUALS` comparison. |
| `CapabilityArn` | list<[StringFilter](shapes-1.md#stringfilter)> | no | length 1..1 | A filter on the capability of the grants. If you own the grants, only grants for the specified capability are returned. If you are the delegation's target account, you must specify this filter with `DelegationArn`, the capability must be in the delegation, and the grants of all of the delegation's capabilities are returned. This filter accepts the `EQUALS` comparison. |
| `DelegationArn` | list<[StringFilter](shapes-1.md#stringfilter)> | no | length 1..1 | A filter that returns only grants produced by the specified delegation. This filter accepts the `EQUALS` comparison. |
| `LinkedAccountArn` | list<[StringFilter](shapes-1.md#stringfilter)> | no | length 1..1 | A filter that returns only grants for the specified linked account. This filter accepts the `EQUALS` comparison. |
| `Status` | list<[GrantStatusFilter](shapes-1.md#grantstatusfilter)> | no | length 1..1 | A filter that returns only grants with the specified status. This filter accepts the `EQUALS` comparison. |
| `Type` | list<[GrantTypeFilter](shapes-1.md#granttypefilter)> | no | length 1..1 | A filter that returns only grants of the specified type. This filter accepts the `EQUALS` comparison. |

Response (`ListCapabilityGrantsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..2048 | The pagination token to pass to the next request. This member is present only when more results are available. |
| `CapabilityGrants` | list<[CapabilityGrantSummary](shapes-1.md#capabilitygrantsummary)> | length ..100 | A list of capability grants. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDelegations`

- Lists the delegations that you offered (`OUTGOING`) or that target your account (`INCOMING`).
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.ListDelegations`
- CLI: `aws coda list-delegations`
- boto3: `list_delegations` (client `coda`)
- IAM actions: `coda:ListDelegations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Delegations`
- Read-only

Request (`ListDelegationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available. |
| `NextToken` | string | no | length 1..2048 | The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails. |
| `Direction` | [DelegationDirection](shapes-1.md#delegationdirection) | no |  | The direction of the listing. `OUTGOING` lists delegations that you offered. `INCOMING` lists delegations whose `TargetAccountId` is your account; member accounts of a targeted organization do not see the delegation. If you do not specify this parameter, the default is `OUTGOING`. |
| `Status` | list<[DelegationStatusFilter](shapes-1.md#delegationstatusfilter)> | no | length 1..1 | A filter that returns only delegations with the specified status. This filter accepts the `EQUALS` comparison. |
| `RenewalStatus` | list<[RenewalStatusFilter](shapes-1.md#renewalstatusfilter)> | no | length 1..1 | A filter that returns only delegations with the specified renewal status. You can combine this filter with `Status`, which remains `ACCEPTED` throughout a renewal. This filter accepts the `EQUALS` comparison. |
| `TargetAccountId` | list<[StringFilter](shapes-1.md#stringfilter)> | no | length 1..1 | A filter that returns only delegations that target the specified Amazon Web Services account. For a delegation that targets an organization or organizational units (OUs), this is the organization's management account, not a member account. If `Direction` is `INCOMING`, the request fails. This filter accepts the `EQUALS` comparison. |

Response (`ListDelegationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..2048 | The pagination token to pass to the next request. This member is present only when more results are available. |
| `Delegations` | list<[DelegationSummary](shapes-1.md#delegationsummary)> | length ..100 | A list of delegations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLinkedAccounts`

- Lists your linked accounts, which are the accounts that you have capability grants for.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.ListLinkedAccounts`
- CLI: `aws coda list-linked-accounts`
- boto3: `list_linked_accounts` (client `coda`)
- IAM actions: `coda:ListLinkedAccounts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `LinkedAccounts`
- Read-only

Request (`ListLinkedAccountsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available. |
| `NextToken` | string | no | length 1..2048 | The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails. |
| `DisplayName` | list<[StringFilter](shapes-1.md#stringfilter)> | no | length 1..1 | A filter that returns only linked accounts whose display name contains the specified value (case-sensitive). The value can have up to 256 characters. This filter accepts the `CONTAINS` comparison. |

Response (`ListLinkedAccountsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..2048 | The pagination token to pass to the next request. This member is present only when more results are available. |
| `LinkedAccounts` | list<[LinkedAccountSummary](shapes-1.md#linkedaccountsummary)> | length ..100 | A list of linked accounts. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPackages`

- Lists your packages.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.ListPackages`
- CLI: `aws coda list-packages`
- boto3: `list_packages` (client `coda`)
- IAM actions: `coda:ListPackages`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Packages`
- Read-only

Request (`ListPackagesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available. |
| `NextToken` | string | no | length 1..2048 | The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails. |
| `Name` | list<[StringFilter](shapes-1.md#stringfilter)> | no | length 1..1 | A filter that returns only packages whose name contains the specified value (case-sensitive). The value can have up to 256 characters. This filter accepts the `CONTAINS` comparison. |

Response (`ListPackagesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..2048 | The pagination token to pass to the next request. This member is present only when more results are available. |
| `Packages` | list<[PackageSummary](shapes-1.md#packagesummary)> | length ..100 | A list of packages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags attached to the specified resource.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.ListTagsForResource`
- CLI: `aws coda list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `coda`)
- IAM actions: `coda:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):[a-z-]+/[a-z0-9]{1,64}$` | The ARN of the resource whose tags to return. |

Response (`ListTagsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | map<string, string> | length ..50 | The tags attached to the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutAccessGroupPolicy`

- Sets the resource policy of the specified access group. The change can take a short time to apply to calls to the IssueGrantContext operation of IAM CODA Access.<br>An empty policy document resets the access group to its default policy, which allows principals in the owning account to call that operation if their identity-based policies also allow it.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.PutAccessGroupPolicy`
- CLI: `aws coda put-access-group-policy`
- boto3: `put_access_group_policy` (client `coda`)
- IAM actions: `coda:PutAccessGroupPolicy`
- Idempotent

Request (`PutAccessGroupPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `AccessGroupArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}$` | The ARN of the access group whose resource policy to set. |
| `PolicyDocument` | string | yes | length ..20480; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]*$` | The resource policy to set, in JSON format. Every principal that the policy names must exist. Specify an empty string to reset the access group to its default policy. |

Response (`PutAccessGroupPolicyOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RejectDelegation`

- Rejects a delegation that was offered to your account or organization. Only the customer that the delegation targets can call this operation, and only while the delegation is `REQUESTED`. If the delegation is already `REJECTED`, the operation returns it unchanged. For any other status, the operation fails with `ConflictException`.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.RejectDelegation`
- CLI: `aws coda reject-delegation`
- boto3: `reject_delegation` (client `coda`)
- IAM actions: `coda:RejectDelegation`
- Idempotent

Request (`RejectDelegationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `DelegationArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}$` | The ARN of the delegation to reject. |

Response (`RejectDelegationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Delegation` | [DelegationTransition](shapes-1.md#delegationtransition) |  | The updated delegation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RejectDelegationRenewal`

- Rejects a pending renewal. The delegation keeps its current `ExpiresAt` value. Only the customer that the delegation targets can call this operation, and only while the delegation is `ACCEPTED` and has a pending renewal. Otherwise, the operation fails with `ConflictException`.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.RejectDelegationRenewal`
- CLI: `aws coda reject-delegation-renewal`
- boto3: `reject_delegation_renewal` (client `coda`)
- IAM actions: `coda:RejectDelegationRenewal`
- Idempotent

Request (`RejectDelegationRenewalInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `DelegationArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}$` | The ARN of the delegation whose pending renewal to reject. |

Response (`RejectDelegationRenewalOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Delegation` | [DelegationTransition](shapes-1.md#delegationtransition) |  | The updated delegation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RevokeDelegation`

- Revokes a delegation. Only the service provider that created the delegation or the customer that it targets can call this operation, and only while the delegation is `ACCEPTED`. If the delegation is already `REVOKED`, the operation returns it unchanged. For any other status, the operation fails with `ConflictException`.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.RevokeDelegation`
- CLI: `aws coda revoke-delegation`
- boto3: `revoke_delegation` (client `coda`)
- IAM actions: `coda:RevokeDelegation`
- Idempotent

Request (`RevokeDelegationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `DelegationArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}$` | The ARN of the delegation to revoke. |

Response (`RevokeDelegationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Delegation` | [DelegationTransition](shapes-1.md#delegationtransition) |  | The updated delegation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds or overwrites tags on the specified resource.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.TagResource`
- CLI: `aws coda tag-resource`
- boto3: `tag_resource` (client `coda`)
- IAM actions: `coda:TagResource`
- Idempotent

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):[a-z-]+/[a-z0-9]{1,64}$` | The ARN of the resource to tag. |
| `Tags` | map<string, string> | yes | length ..50 | The tags to add. A resource can have up to 50 tags. |

Response (`TagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes the specified tags from the specified resource.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.UntagResource`
- CLI: `aws coda untag-resource`
- boto3: `untag_resource` (client `coda`)
- IAM actions: `coda:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):[a-z-]+/[a-z0-9]{1,64}$` | The ARN of the resource to untag. |
| `TagKeys` | list<string> | yes | length ..50 | The keys of the tags to remove from the resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAccessGroup`

- Updates the name or description of the specified access group.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.UpdateAccessGroup`
- CLI: `aws coda update-access-group`
- boto3: `update_access_group` (client `coda`)
- IAM actions: `coda:UpdateAccessGroup`
- Idempotent

Request (`UpdateAccessGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `AccessGroupArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}$` | The ARN of the access group to update. |
| `Name` | string | no | length 1..256; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The new name of the access group. If you do not specify this parameter, the name does not change. |
| `Description` | string | no | length ..1024; pattern `^[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*$` | The new description of the access group. If you do not specify this parameter, the description does not change. Specify an empty string to remove the description. |

Response (`UpdateAccessGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccessGroup` | [AccessGroupDetail](shapes-1.md#accessgroupdetail) |  | The updated access group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateLinkedAccount`

- Updates the display name of the specified linked account.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.UpdateLinkedAccount`
- CLI: `aws coda update-linked-account`
- boto3: `update_linked_account` (client `coda`)
- IAM actions: `coda:UpdateLinkedAccount`
- Idempotent

Request (`UpdateLinkedAccountInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `LinkedAccountArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:linked-account/[0-9]{12}$` | The ARN of the linked account to update. |
| `DisplayName` | string | no | length ..256; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The new display name of the linked account. If you do not specify this parameter, the display name does not change. Specify an empty string to remove the display name. |

Response (`UpdateLinkedAccountOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LinkedAccount` | [LinkedAccountDetail](shapes-1.md#linkedaccountdetail) |  | The updated linked account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateSettings`

- Replaces the session context mapping of your service provider account. The operation replaces the entire mapping.
- HTTP: `POST /` with `X-Amz-Target: CODA_20261007.UpdateSettings`
- CLI: `aws coda update-settings`
- boto3: `update_settings` (client `coda`)
- IAM actions: `coda:UpdateSettings`
- Idempotent

Request (`UpdateSettingsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `SessionContextMapping` | [SessionContextMapping](shapes-1.md#sessioncontextmapping) | yes |  | The new session context mapping. |

Response (`UpdateSettingsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Settings` | [SettingsDetail](shapes-1.md#settingsdetail) |  | The updated settings. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/coda/service/2026-10-07/coda-2026-10-07.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_coda.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/coda/2026-10-07/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/coda/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
