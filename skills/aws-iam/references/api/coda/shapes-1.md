---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/coda/service/2026-10-07/coda-2026-10-07.json
---

# AWS IAM CODA data types (coda)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `coda`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/coda/service/2026-10-07/coda-2026-10-07.json#L2315-L2329 (shape `DelegationAcknowledgment`, lines 2315-2329 of the model file, verbatim):

```json
    "com.amazonaws.coda#DelegationAcknowledgment": {
      "type": "enum",
      "members": {
        "POLICY_AND_SCOPE_REVIEWED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#documentation": "The customer acknowledges that they have reviewed the delegation and its IAM roles,\nincluding the underlying policies, understand the access that the delegation's capability\ngrants provide in the linked accounts, and are responsible for all actions taken under the\ndelegation using that access.",
            "smithy.api#enumValue": "POLICY_AND_SCOPE_REVIEWED"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>An acknowledgment that the customer makes when accepting a delegation.</p>"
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

### AccessGroupDetail

- Kind: structure
- An access group. The resource policy of an access group controls which principals can call the IssueGrantContext operation of IAM CODA Access for the capability grants associated with it. To get the resource policy, call GetAccessGroupPolicy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessGroupArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}$` | The ARN of the access group. |
| `Name` | string | yes | length 1..256; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The name of the access group. |
| `CreatedAt` | timestamp | yes |  | The date and time when the access group was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time when the access group was last updated. |
| `Description` | string | no | length ..1024; pattern `^[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*$` | A description of the access group. |
| `Tags` | map<string, string> | no | length ..50 | The tags attached to the access group. |

### AccessGroupSummary

- Kind: structure
- An access group as returned by ListAccessGroups. For full detail, call GetAccessGroup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessGroupArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}$` | The ARN of the access group. |
| `Name` | string | yes | length 1..256; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The name of the access group. |
| `CreatedAt` | timestamp | yes |  | The date and time when the access group was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time when the access group was last updated. |

### CapabilityDetail

- Kind: structure
- A permission template that a service provider can delegate to a customer's accounts. A `DELEGATION_AND_ACCESS` capability provisions an IAM role; a `DELEGATION_ONLY` capability does not. A capability cannot be changed after creation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapabilityArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):capability/[a-z0-9]{1,64}$` | The ARN of the capability. |
| `OwnerType` | [OwnerType](shapes-1.md#ownertype) | yes |  | The type of owner of the capability. |
| `Name` | string | yes | length 1..128; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The name of the capability. |
| `Description` | string | no | length ..1024; pattern `^[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*$` | A description of the capability. |
| `Type` | [CapabilityType](shapes-1.md#capabilitytype) | yes |  | The type of the capability. |
| `DefaultRoleName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The default name for the IAM role provisioned in linked accounts. |
| `CreatedAt` | timestamp | yes |  | The date and time when the capability was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time when the capability was last updated. |
| `ManagedPolicyArns` | list<string> | no | length ..20 | The ARNs of the Amazon Web Services managed policies attached to the role. |
| `PolicyDocument` | string | no | length ..20480; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]*$` | The inline IAM policy template of a `DELEGATION_AND_ACCESS` capability. String values can use `{{AccountId}}`, which resolves to the account that each role is created in, and `{{params.<name>}}`, where `<name>` is a parameter declared in `ParameterDefinitions`. |
| `ParameterDefinitions` | list<[CapabilityParameterDefinition](shapes-1.md#capabilityparameterdefinition)> | no | length ..5 | The parameters that the capability accepts. |
| `Tags` | map<string, string> | no | length ..50 | The tags attached to the capability. |

### CapabilityGrantDetail

- Kind: structure
- A capability grant for one capability of an accepted delegation in one linked account. A `DELEGATION_AND_ACCESS` grant has an IAM role in the linked account; a `DELEGATION_ONLY` grant is an entitlement with no role.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapabilityGrantArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:capability-grant/[a-z0-9]{1,64}$` | The ARN of the grant. |
| `DelegationArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}$` | The ARN of the delegation that the grant belongs to. |
| `CapabilityArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):capability/[a-z0-9]{1,64}$` | The ARN of the capability that the grant was issued against. |
| `LinkedAccountArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:linked-account/[0-9]{12}$` | The ARN of the linked account that the grant is for. For a `DELEGATION_AND_ACCESS` grant, the grant's IAM role is in this account. |
| `Type` | [GrantType](shapes-1.md#granttype) | yes |  | The type of the grant. |
| `Status` | [GrantStatus](shapes-1.md#grantstatus) | yes |  | The status of the grant. |
| `CreatedAt` | timestamp | yes |  | The date and time when the grant was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time when the grant was last updated. |
| `RoleArn` | string | no | length 20..1011; pattern `^arn:aws[a-z0-9-]*:iam::[0-9]{12}:role/.+$` | The ARN of the IAM role provisioned for the grant. This member is present only for `DELEGATION_AND_ACCESS` grants. |
| `Parameters` | list<[ParameterValue](shapes-1.md#parametervalue)> | no | length ..5 | The parameter values of the grant, as supplied on its delegation. |
| `Tags` | map<string, string> | no | length ..50 | The tags attached to the grant. |

### CapabilityGrantSummary

- Kind: structure
- A capability grant as returned by ListCapabilityGrants. For full detail, call GetCapabilityGrant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapabilityGrantArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:capability-grant/[a-z0-9]{1,64}$` | The ARN of the grant. |
| `DelegationArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}$` | The ARN of the delegation that the grant belongs to. |
| `CapabilityArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):capability/[a-z0-9]{1,64}$` | The ARN of the capability that the grant was issued against. |
| `LinkedAccountArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:linked-account/[0-9]{12}$` | The ARN of the linked account that the grant is for. For a `DELEGATION_AND_ACCESS` grant, the grant's IAM role is in this account. |
| `Type` | [GrantType](shapes-1.md#granttype) | yes |  | The type of the grant. |
| `Status` | [GrantStatus](shapes-1.md#grantstatus) | yes |  | The status of the grant. |
| `CreatedAt` | timestamp | yes |  | The date and time when the grant was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time when the grant was last updated. |

### CapabilityParameterDefinition

- Kind: structure
- A parameter that a capability accepts when it is delegated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The name of the parameter. |
| `Type` | [ParameterType](shapes-1.md#parametertype) | yes |  | The data type of the parameter's value. |
| `Description` | string | yes | length ..1024; pattern `^[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*$` | A description of the parameter. |
| `IsRequired` | boolean | yes |  | Specifies whether a value for the parameter is required. |
| `Source` | [ParameterSource](shapes-1.md#parametersource) | yes |  | The source of the parameter's value. |

### CapabilitySummary

- Kind: structure
- A capability as returned by ListCapabilities. For full detail, call GetCapability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapabilityArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):capability/[a-z0-9]{1,64}$` | The ARN of the capability. |
| `OwnerType` | [OwnerType](shapes-1.md#ownertype) | yes |  | The type of owner of the capability. |
| `Name` | string | yes | length 1..128; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The name of the capability. |
| `Description` | string | no | length ..1024; pattern `^[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*$` | A description of the capability. |
| `Type` | [CapabilityType](shapes-1.md#capabilitytype) | yes |  | The type of the capability. |
| `DefaultRoleName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The default name for the IAM role provisioned in linked accounts. |
| `CreatedAt` | timestamp | yes |  | The date and time when the capability was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time when the capability was last updated. |

### CapabilityType

- Kind: enum
- The type of a capability: `DELEGATION_AND_ACCESS`, which provisions an IAM role, or `DELEGATION_ONLY`, which does not.

| Value | Description |
|---|---|
| `DELEGATION_AND_ACCESS` | The capability provisions an IAM role in each linked account. |
| `DELEGATION_ONLY` | The capability provisions no IAM role, and no grant context is issued for its grants. |

### CapabilityTypeFilter

- Kind: structure
- A list filter condition on the type of a capability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comparison` | [FilterComparison](shapes-1.md#filtercomparison) | yes |  | The comparison applied to `Value`. |
| `Value` | [CapabilityType](shapes-1.md#capabilitytype) | no |  | The type to compare with. If the condition has no value, the request fails. |

### ConflictException

- Kind: structure (error, client)
- The request was rejected because it conflicts with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The error description. |
| `ResourceId` | string | no |  | The ARN of the resource that is in conflict. This member is present only when the error identifies a resource. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of the resource that is in conflict. This member is present only when the error identifies a resource. |

### DelegationAcknowledgment

- Kind: enum
- An acknowledgment that the customer makes when accepting a delegation.

| Value | Description |
|---|---|
| `POLICY_AND_SCOPE_REVIEWED` | The customer acknowledges that they have reviewed the delegation and its IAM roles, including the underlying policies, understand the access that the delegation's capability grants provide in the linked accounts, and are responsible for all actions taken under the delegation using that access. |

### DelegationCapability

- Kind: structure
- The permissions that a delegation provisions for one capability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapabilityArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):capability/[a-z0-9]{1,64}$` | The ARN of the capability. |
| `CapabilityName` | string | no | length 1..128; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The name of the capability as it was when the delegation was created. |
| `Description` | string | no | length ..1024; pattern `^[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*$` | A description of the capability as it was when the delegation was created. It is returned only to the service provider that created the delegation. |
| `GrantType` | [GrantType](shapes-1.md#granttype) | no |  | The type of capability grant that the capability provisions. |
| `RoleName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM role provisioned in each linked account for the capability. This member is present only when the capability provisions an IAM role and a role name is set. |
| `Parameters` | list<[ParameterValue](shapes-1.md#parametervalue)> | no | length ..5 | The parameter values supplied for the capability on the delegation. |
| `ManagedPolicyArns` | list<string> | no | length ..20 | The ARNs of the Amazon Web Services managed policies attached to the role. |
| `PolicyDocument` | string | no | length ..20480; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]*$` | The inline IAM policy template of the capability as it was when the delegation was created. Variables are not substituted. |

### DelegationCapabilityParameter

- Kind: structure
- Per-capability inputs for one capability in a delegation: parameter values and an IAM role name. On AcceptDelegation, an entry must set a member other than `CapabilityArn`. On CreateDelegation, an entry that sets no other member has no effect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapabilityArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):capability/[a-z0-9]{1,64}$` | The ARN of the capability that the entry applies to. |
| `Parameters` | list<[ParameterValue](shapes-1.md#parametervalue)> | no | length ..5 | Values for the capability's parameters, each naming one of its parameter definitions. You can set this member only on CreateDelegation, and the values cannot be changed after creation. |
| `RoleName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM role to provision in linked accounts for the capability. On CreateDelegation, the name replaces the capability's `DefaultRoleName`. On AcceptDelegation, it replaces the name set on CreateDelegation. |

### DelegationDetail

- Kind: structure
- A service provider's offer to provision one or more capabilities in a customer account, or in an organization or organizational units (OUs) in Organizations.<br>A delegation in `REJECTED`, `CANCELLED`, `REQUEST_EXPIRED`, `EXPIRED`, or `REVOKED` status continues to appear in ListDelegations results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DelegationArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}$` | The ARN of the delegation. |
| `PackageArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):package/[a-z0-9]{1,64}$` | The ARN of the delegated package. |
| `TargetAccountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The account that the delegation is offered to and that accepts it: the target account, or the organization's management account for an organization or organizational unit (OU) target. An OU target does not cover this account. For the full scope, see the delegation's `Target`. |
| `Status` | [DelegationStatus](shapes-1.md#delegationstatus) | yes |  | The status of the delegation. |
| `ExpiresAt` | timestamp | yes |  | The date and time when the delegation and its grants expire. |
| `AcceptedAt` | timestamp | no |  | The date and time when the delegation was accepted. |
| `RevokedAt` | timestamp | no |  | The date and time when the delegation was revoked. |
| `CreatedAt` | timestamp | yes |  | The date and time when the delegation was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time when the delegation was last updated. |
| `RenewalStatus` | [RenewalStatus](shapes-1.md#renewalstatus) | no |  | The status of the delegation's most recent renewal. `Status` remains `ACCEPTED` throughout a renewal. |
| `ProposedExpiresAt` | timestamp | no |  | The expiration date and time that the service provider most recently proposed in a renewal. The proposal is pending only while `RenewalStatus` is `PENDING_RENEWAL`. After a rejection, this member keeps the rejected value. After an acceptance, this member is removed and `ExpiresAt` has the accepted value. |
| `DefaultAccessGroupArn` | string | no | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}$` | The ARN of the access group that capability grants are associated with when the delegation is accepted. This member is returned only to the service provider that created the delegation. |
| `Target` | [DelegationTarget](shapes-1.md#delegationtarget) | yes |  | The target as the delegation was created: a single account, an entire organization, or specific organizational units (OUs). |
| `Description` | string | no | length ..1024; pattern `^[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*$` | A description of the delegation, set by the service provider. It is returned only to the service provider that created the delegation and cannot be changed after creation. |
| `TargetName` | string | no | length ..256; pattern `^[^\u0000-\u001F\u007F-\u009F]*$`; sensitive | A label that the service provider assigns to the delegation's target, such as the customer's name. It is returned only to the service provider that created the delegation and cannot be changed after creation. |
| `Tags` | map<string, string> | no | length ..50 | The tags attached to the delegation. This member is returned only to the service provider that created the delegation. |
| `RoleTags` | map<string, string> | no | length ..25 | The tags applied to the IAM roles provisioned in linked accounts. |
| `AcceptanceAcknowledgments` | list<[DelegationAcknowledgment](shapes-1.md#delegationacknowledgment)> | no | length 1..10 | The acknowledgments that the customer made when accepting the delegation. |

### DelegationDirection

- Kind: enum
- The direction of a delegation listing: delegations that you offered, or delegations that target your account.

| Value | Description |
|---|---|
| `INCOMING` | The listing contains delegations that target your account. |
| `OUTGOING` | The listing contains delegations that you offered. |

### DelegationStatus

- Kind: enum
- The lifecycle status of a delegation.

| Value | Description |
|---|---|
| `REQUESTED` | The delegation is offered, and the customer has not accepted or rejected it. |
| `REJECTED` | The customer rejected the delegation. |
| `CANCELLED` | The service provider canceled the delegation before it was accepted. |
| `ACCEPTED` | The customer accepted the delegation, and IAM CODA creates its capability grants. The status remains `ACCEPTED` throughout a renewal. |
| `REQUEST_EXPIRED` | The customer did not accept or reject the delegation within 7 days. |
| `EXPIRED` | The accepted delegation reached its `ExpiresAt`. Its grants become `INACTIVE`. |
| `REVOKED` | The service provider or the customer revoked the delegation. Its grants become `REVOKED`. |
| `SUSPENDED` | The delegation's target account is suspended or closed. The delegation returns to `ACCEPTED` when the account is reinstated. |

### DelegationStatusFilter

- Kind: structure
- A list filter condition on the status of a delegation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comparison` | [FilterComparison](shapes-1.md#filtercomparison) | yes |  | The comparison applied to `Value`. |
| `Value` | [DelegationStatus](shapes-1.md#delegationstatus) | no |  | The status to compare with. If the condition has no value, the request fails. |

### DelegationSummary

- Kind: structure
- A delegation as returned by ListDelegations. For full detail, call GetDelegation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DelegationArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}$` | The ARN of the delegation. |
| `PackageArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):package/[a-z0-9]{1,64}$` | The ARN of the delegated package. |
| `TargetAccountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The account that the delegation is offered to and that accepts it: the target account, or the organization's management account for an organization or organizational unit (OU) target. An OU target does not cover this account. For the full scope, see the delegation's `Target`. |
| `Status` | [DelegationStatus](shapes-1.md#delegationstatus) | yes |  | The status of the delegation. |
| `ExpiresAt` | timestamp | yes |  | The date and time when the delegation and its grants expire. |
| `AcceptedAt` | timestamp | no |  | The date and time when the delegation was accepted. |
| `RevokedAt` | timestamp | no |  | The date and time when the delegation was revoked. |
| `CreatedAt` | timestamp | yes |  | The date and time when the delegation was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time when the delegation was last updated. |
| `RenewalStatus` | [RenewalStatus](shapes-1.md#renewalstatus) | no |  | The status of the delegation's most recent renewal. `Status` remains `ACCEPTED` throughout a renewal. |
| `Description` | string | no | length ..1024; pattern `^[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*$` | A description of the delegation, set by the service provider. It is returned only to the service provider that created the delegation and cannot be changed after creation. |
| `TargetName` | string | no | length ..256; pattern `^[^\u0000-\u001F\u007F-\u009F]*$`; sensitive | A label that the service provider assigns to the delegation's target, such as the customer's name. It is returned only to the service provider that created the delegation and cannot be changed after creation. |
| `Tags` | map<string, string> | no | length ..50 | The tags attached to the delegation. This member is returned only to the service provider that created the delegation. |

### DelegationTarget

- Kind: union
- The customer target of a delegation: a single account, an entire organization in Organizations, or specific organizational units (OUs) within an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Account` | string | no | length 12..12; pattern `^[0-9]{12}$` | A single customer account. |
| `Organization` | [OrganizationTarget](shapes-1.md#organizationtarget) | no |  | An entire customer organization. |
| `OrganizationalUnits` | [OrganizationalUnitsTarget](shapes-1.md#organizationalunitstarget) | no |  | Specific organizational units (OUs) within a customer organization. |

### DelegationTransition

- Kind: structure
- A delegation as returned by the operations that accept, reject, or revoke it, and by the operations that accept or reject its renewal. For full detail, call GetDelegation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DelegationArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}$` | The ARN of the delegation. |
| `PackageArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):package/[a-z0-9]{1,64}$` | The ARN of the delegated package. |
| `TargetAccountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The account that the delegation is offered to and that accepts it: the target account, or the organization's management account for an organization or organizational unit (OU) target. An OU target does not cover this account. For the full scope, see the delegation's `Target`. |
| `Status` | [DelegationStatus](shapes-1.md#delegationstatus) | yes |  | The status of the delegation. |
| `ExpiresAt` | timestamp | yes |  | The date and time when the delegation and its grants expire. |
| `AcceptedAt` | timestamp | no |  | The date and time when the delegation was accepted. |
| `RevokedAt` | timestamp | no |  | The date and time when the delegation was revoked. |
| `CreatedAt` | timestamp | yes |  | The date and time when the delegation was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time when the delegation was last updated. |
| `RenewalStatus` | [RenewalStatus](shapes-1.md#renewalstatus) | no |  | The status of the delegation's most recent renewal. `Status` remains `ACCEPTED` throughout a renewal. |
| `Target` | [DelegationTarget](shapes-1.md#delegationtarget) | yes |  | The target as the delegation was created: a single account, an entire organization, or specific organizational units (OUs). |
| `AcceptanceAcknowledgments` | list<[DelegationAcknowledgment](shapes-1.md#delegationacknowledgment)> | no | length 1..10 | The acknowledgments that the customer made when accepting the delegation. |

### FilterComparison

- Kind: enum
- The comparison that a list filter applies between its value and the attribute that it filters on. Each filter states the comparisons that it accepts. If a condition uses any other comparison, the request fails.

| Value | Description |
|---|---|
| `EQUALS` | The attribute equals the value. |
| `CONTAINS` | The attribute contains the value as a case-sensitive substring. |

### GrantStatus

- Kind: enum
- The lifecycle status of a capability grant. A capability grant is created in `ACTIVE` or `FAILED` status after provisioning for its linked account completes. Until then, the grant is not returned.

| Value | Description |
|---|---|
| `ACTIVE` | The grant can be used. A grant context is issued only for an `ACTIVE` grant. |
| `FAILED` | The grant could not be activated because the IAM roles of its delegation could not be created or are not usable in the linked account. |
| `INACTIVE` | The grant ended because its delegation expired or its account is no longer covered by the delegation. |
| `REVOKED` | The grant ended because its delegation was revoked. |
| `SUSPENDED` | The grant cannot be used because its linked account, or its delegation's target account, is suspended or closed. The grant leaves `SUSPENDED` when the account is reinstated. |

### GrantStatusFilter

- Kind: structure
- A list filter condition on the status of a capability grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comparison` | [FilterComparison](shapes-1.md#filtercomparison) | yes |  | The comparison applied to `Value`. |
| `Value` | [GrantStatus](shapes-1.md#grantstatus) | no |  | The status to compare with. If the condition has no value, the request fails. |

### GrantType

- Kind: enum
- The type of a capability grant.

| Value | Description |
|---|---|
| `DELEGATION_AND_ACCESS` | The grant has an IAM role in the linked account, which you access with a grant context. |
| `DELEGATION_ONLY` | The grant has no IAM role, and no grant context is issued for it. |

### GrantTypeFilter

- Kind: structure
- A list filter condition on the type of a capability grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comparison` | [FilterComparison](shapes-1.md#filtercomparison) | yes |  | The comparison applied to `Value`. |
| `Value` | [GrantType](shapes-1.md#granttype) | no |  | The type to compare with. If the condition has no value, the request fails. |

### InternalServerException

- Kind: structure (error, server)
- The request failed because of an unexpected server-side error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The error description. |

### LinkedAccountDetail

- Kind: structure
- A customer Amazon Web Services account for which the service provider has at least one capability grant. IAM CODA creates the linked account when it first creates a grant for the account and deletes it when the service provider's last grant for the account ends. The display name and tags are set by the service provider; a linked account that is created again later starts without them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LinkedAccountArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:linked-account/[0-9]{12}$` | The ARN of the linked account. |
| `DisplayName` | string | no | length ..256; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The display name that the service provider set for the linked account. |
| `CreatedAt` | timestamp | yes |  | The date and time when the linked account was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time when the linked account was last updated. |
| `Tags` | map<string, string> | no | length ..50 | The tags attached to the linked account. |

### LinkedAccountSummary

- Kind: structure
- A linked account as returned by ListLinkedAccounts. For full detail, call GetLinkedAccount.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LinkedAccountArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::[0-9]{12}:linked-account/[0-9]{12}$` | The ARN of the linked account. |
| `DisplayName` | string | no | length ..256; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The display name that the service provider set for the linked account. |
| `CreatedAt` | timestamp | yes |  | The date and time when the linked account was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time when the linked account was last updated. |

### OrganizationTarget

- Kind: structure
- An entire customer organization in Organizations, identified by its management account. The delegation covers every account in the organization, including the organization's management account. Accounts that join the organization later are covered, and accounts that leave it are no longer covered. IAM CODA does not create capability grants for accounts that are suspended or closed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManagementAccountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The account ID of the organization's management account. The delegation can be accepted only from this account. |

### OrganizationalUnitsTarget

- Kind: structure
- Specific organizational units (OUs) within a customer organization in Organizations. The delegation covers every account in the specified OUs and in any OUs nested beneath them. The organization's management account is not covered, even if it belongs to one of those OUs. Accounts that later move into or out of those OUs gain or lose coverage. IAM CODA does not create capability grants for accounts that are suspended or closed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManagementAccountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The account ID of the organization's management account. The delegation can be accepted only from this account. |
| `OrganizationalUnitIds` | list<string> | yes | length ..100 | The IDs of the organizational units (OUs) that the delegation targets. Specify at least one, each only once. Every OU must belong to the organization whose management account is `ManagementAccountId`; otherwise, the delegation cannot be accepted. |

### OwnerType

- Kind: enum
- The type of owner of a capability or package. A package is always owned by a service provider.

| Value | Description |
|---|---|
| `SERVICE_PROVIDER` | The resource is owned by a service provider. |
| `AWS_MANAGED` | The resource is owned by AWS. |

### PackageDetail

- Kind: structure
- A reusable bundle of capabilities that can be delegated together. A package cannot be changed after creation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PackageArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):package/[a-z0-9]{1,64}$` | The ARN of the package. |
| `OwnerType` | [OwnerType](shapes-1.md#ownertype) | yes |  | The type of owner of the package. |
| `Name` | string | yes | length 1..256; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The name of the package. |
| `Description` | string | no | length ..1024; pattern `^[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*$` | A description of the package. |
| `CapabilityArns` | list<string> | yes | length 1..50 | The ARNs of the capabilities bundled in the package. |
| `CreatedAt` | timestamp | yes |  | The date and time when the package was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time when the package was last updated. |
| `Tags` | map<string, string> | no | length ..50 | The tags attached to the package. |

### PackageSummary

- Kind: structure
- A package as returned by ListPackages. For full detail, call GetPackage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PackageArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z0-9-]*:coda::(aws\|[0-9]{12}):package/[a-z0-9]{1,64}$` | The ARN of the package. |
| `OwnerType` | [OwnerType](shapes-1.md#ownertype) | yes |  | The type of owner of the package. |
| `Name` | string | yes | length 1..256; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The name of the package. |
| `Description` | string | no | length ..1024; pattern `^[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*$` | A description of the package. |
| `CapabilityArns` | list<string> | yes | length 1..50 | The ARNs of the capabilities bundled in the package. |
| `CreatedAt` | timestamp | yes |  | The date and time when the package was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time when the package was last updated. |

### ParameterSource

- Kind: enum
- The source of a parameter's value.

| Value | Description |
|---|---|
| `SERVICE_PROVIDER` | The service provider supplies the value when it creates the delegation. |

### ParameterType

- Kind: enum
- The data type of a capability parameter value.

| Value | Description |
|---|---|
| `STRING` | The value is a string. |
| `NUMBER` | The value is a number. |
| `BOOLEAN` | The value is `true` or `false`. |

### ParameterValue

- Kind: structure
- A value supplied for a capability parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The name of the parameter, which must match one of the capability's parameter definitions. |
| `Value` | string | yes | length 1..1024; pattern `^[A-Za-z0-9 _.,@/=+-]+$`; sensitive | The value of the parameter, which must match the parameter's declared type. |

### RenewalStatus

- Kind: enum
- The renewal status of a delegation, which is independent of its lifecycle status.

| Value | Description |
|---|---|
| `PENDING_RENEWAL` | The service provider proposed a renewal, and the customer has not accepted or rejected it. `ProposedExpiresAt` has the proposed expiration. |
| `RENEWED` | The customer accepted the renewal. The delegation's `ExpiresAt` has the new expiration. |
| `RENEWAL_REJECTED` | The customer rejected the renewal. The delegation keeps its `ExpiresAt`. |
| `RENEWAL_REQUEST_EXPIRED` | The delegation expired or was revoked while the renewal was pending. |

### RenewalStatusFilter

- Kind: structure
- A list filter condition on the renewal status of a delegation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comparison` | [FilterComparison](shapes-1.md#filtercomparison) | yes |  | The comparison applied to `Value`. |
| `Value` | [RenewalStatus](shapes-1.md#renewalstatus) | no |  | The renewal status to compare with. If the condition has no value, the request fails. |

### ResourceNotFoundException

- Kind: structure (error, client)
- The request was rejected because it referenced a resource that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The error description. |
| `ResourceId` | string | no |  | The ARN of the resource that was not found. This member is present only when the error identifies a resource. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of the resource that was not found. |

### ResourceType

- Kind: enum
- The type of a resource that an error refers to.

| Value | Description |
|---|---|
| `ACCESS_GROUP` | The resource is an access group. |
| `CAPABILITY` | The resource is a capability. |
| `CAPABILITY_GRANT` | The resource is a capability grant. |
| `CAPABILITY_GRANT_ASSOCIATION` | The resource is the association of a capability grant with an access group. An association has no ARN, so the error has no `ResourceId`. |
| `DELEGATION` | The resource is a delegation. |
| `LINKED_ACCOUNT` | The resource is a linked account. |
| `PACKAGE` | The resource is a package. |

### ServiceQuotaExceededException

- Kind: structure (error, client)
- The request was rejected because it would exceed a service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The error description. |
| `QuotaCode` | string | no |  | The Service Quotas quota code of the quota that was exceeded. |
| `ServiceCode` | string | no |  | The service code of the quota. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of the resource that the quota limits. |

### SessionContextMapping

- Kind: structure
- Maps operator attributes to value expressions. IAM CODA uses the mapping to set the operator context keys of each grant context that the IssueGrantContext operation of IAM CODA Access returns: `aws:CodaOperator`, `aws:CodaOperatorEntity`, `aws:CodaOperatorDepartment`, and `aws:CodaOperatorTeam`. You can use these keys in IAM policy conditions. They are not session tags, and they are not present in sessions that a capability provider obtains through IAM CODA Capability. If `Operator` or `OperatorEntity` cannot be resolved, that operation fails with `ValidationException`. If a resolved value is longer than 256 characters or contains characters that are not allowed, it fails with `AccessDeniedException`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperatorEntity` | string | yes | length 1..256; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@${},']+$` | The value expression for the operator entity, which sets `aws:CodaOperatorEntity`. |
| `OperatorDepartment` | string | no | length 1..256; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@${},']+$` | The value expression for the operator department, which sets `aws:CodaOperatorDepartment`. |
| `OperatorTeam` | string | no | length 1..256; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@${},']+$` | The value expression for the operator team, which sets `aws:CodaOperatorTeam`. |
| `Operator` | string | yes | length 1..256; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@${},']+$` | The value expression for the operator, which sets `aws:CodaOperator`. |

### SettingsDetail

- Kind: structure
- The settings of a service provider account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionContextMapping` | [SessionContextMapping](shapes-1.md#sessioncontextmapping) | yes |  | The session context mapping of the account. |
| `CreatedAt` | timestamp | yes |  | The date and time when the settings were created. |
| `UpdatedAt` | timestamp | yes |  | The date and time when the settings were last updated. |

### StringFilter

- Kind: structure
- A list filter condition on a text attribute, such as a name, an ARN, or an account ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comparison` | [FilterComparison](shapes-1.md#filtercomparison) | yes |  | The comparison applied to `Value`. |
| `Value` | string | no | length 1..1011; pattern `^[^\u0000-\u001F\u007F-\u009F]*$` | The value to compare with the attribute. If the condition has no value, the request fails. |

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

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/coda/service/2026-10-07/coda-2026-10-07.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
