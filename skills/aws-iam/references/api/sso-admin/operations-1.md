---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sso-admin/service/2020-07-20/sso-admin-2020-07-20.json
---

# AWS Single Sign-On Admin operations (sso-admin) (part 1/2)

## Signature / Usage

Operations of `sso-admin` (sdkId `SSO Admin`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddRegion`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: SWBExternalService.AddRegion
```

## Options / Props

### `AddRegion`

- Adds a Region to an IAM Identity Center instance. This operation initiates an asynchronous workflow to replicate the IAM Identity Center instance to the target Region. The Region status is set to ADDING at first and changes to ACTIVE when the workflow completes.<br>To use this operation, your IAM Identity Center instance and the target Region must meet the requirements described in the [IAM Identity Center User Guide](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-iam-identity-center.html#multi-region-prerequisites).<br>The following actions are related to `AddRegion`:<br>- [RemoveRegion](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_RemoveRegion.html)<br>- [DescribeRegion](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_DescribeRegion.html)<br>- [ListRegions](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_ListRegions.html)
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.AddRegion`
- CLI: `aws sso-admin add-region`
- boto3: `add_region` (client `sso-admin`)
- IAM actions: `sso:AddRegion`

Request (`AddRegionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The Amazon Resource Name (ARN) of the IAM Identity Center instance to replicate to the target Region. |
| `RegionName` | string | yes | length 1..32; pattern `^([a-z]+-){2,3}\d$` | The name of the Amazon Web Services Region to add to the IAM Identity Center instance. The Region name must be 1-32 characters long and follow the pattern of Amazon Web Services Region names (for example, us-east-1). |

Response (`AddRegionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [RegionStatus](shapes-1.md#regionstatus) |  | The status of the Region after the Add operation. The status is ADDING when the asynchronous workflow is in progress and changes to ACTIVE when complete. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `AttachCustomerManagedPolicyReferenceToPermissionSet`

- Attaches the specified customer managed policy to the specified PermissionSet.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.AttachCustomerManagedPolicyReferenceToPermissionSet`
- CLI: `aws sso-admin attach-customer-managed-policy-reference-to-permission-set`
- boto3: `attach_customer_managed_policy_reference_to_permission_set` (client `sso-admin`)
- IAM actions: `sso:AttachCustomerManagedPolicyReferenceToPermissionSet`

Request (`AttachCustomerManagedPolicyReferenceToPermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the `PermissionSet`. |
| `CustomerManagedPolicyReference` | [CustomerManagedPolicyReference](shapes-1.md#customermanagedpolicyreference) | yes |  | Specifies the name and path of a customer managed policy. You must have an IAM policy that matches the name and path in each Amazon Web Services account where you want to deploy your permission set. |

Response (`AttachCustomerManagedPolicyReferenceToPermissionSetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `AttachManagedPolicyToPermissionSet`

- Attaches an Amazon Web Services managed policy ARN to a permission set.<br>Note:<br>If the permission set is already referenced by one or more account assignments, you will need to call `ProvisionPermissionSet` after this operation. Calling `ProvisionPermissionSet` applies the corresponding IAM policy updates to all assigned accounts.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.AttachManagedPolicyToPermissionSet`
- CLI: `aws sso-admin attach-managed-policy-to-permission-set`
- boto3: `attach_managed_policy_to_permission_set` (client `sso-admin`)
- IAM actions: `sso:AttachManagedPolicyToPermissionSet`, `sso:PutPermissionsPolicy`

Request (`AttachManagedPolicyToPermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the PermissionSet that the managed policy should be attached to. |
| `ManagedPolicyArn` | string | yes | length 20..2048; pattern `^arn:aws(-[a-z]{1,5}){0,3}:iam::aws:policy((/[A-Za-z0-9\.,\+@=_-]+)*)/([A-Za-z0-9\.,\+=@_-]+)$` | The Amazon Web Services managed policy ARN to be attached to a permission set. |

Response (`AttachManagedPolicyToPermissionSetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAccountAssignment`

- Assigns access to a principal for a specified Amazon Web Services account using a specified permission set.<br>Note:<br>The term principal here refers to a user or group that is defined in IAM Identity Center.<br>Note:<br>As part of a successful `CreateAccountAssignment` call, the specified permission set will automatically be provisioned to the account in the form of an IAM policy. That policy is attached to the IAM role created in IAM Identity Center. If the permission set is subsequently updated, the corresponding IAM policies attached to roles in your accounts will not be updated automatically. In this case, you must call `ProvisionPermissionSet` to make these updates.<br>Note:<br>After a successful response, call `DescribeAccountAssignmentCreationStatus` to describe the status of an assignment creation request.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.CreateAccountAssignment`
- CLI: `aws sso-admin create-account-assignment`
- boto3: `create_account_assignment` (client `sso-admin`)
- IAM actions: `sso:AssociateProfile`, `sso:CreateAccountAssignment`, `sso:CreateApplicationInstance`, `sso:CreateProfile`, `sso:CreateTrust`, `sso:GetApplicationInstance`, `sso:GetProfile`, `sso:GetTrust`, `sso:UpdateProfile`, `sso:UpdateTrust`

Request (`CreateAccountAssignmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `TargetId` | string | yes | length 12..12; pattern `^\d{12}$` | TargetID is an Amazon Web Services account identifier, (For example, 123456789012). |
| `TargetType` | [TargetType](shapes-1.md#targettype) | yes |  | The entity type for which the assignment will be created. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the permission set that the admin wants to grant the principal access to. |
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | yes |  | The entity type for which the assignment will be created. |
| `PrincipalId` | string | yes | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | An identifier for an object in IAM Identity Center, such as a user or group. PrincipalIds are GUIDs (For example, f81d4fae-7dec-11d0-a765-00a0c91e6bf6). For more information about PrincipalIds in IAM Identity Center, see the IAM Identity Center Identity Store API Reference. |

Response (`CreateAccountAssignmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountAssignmentCreationStatus` | [AccountAssignmentOperationStatus](shapes-1.md#accountassignmentoperationstatus) |  | The status object for the account assignment creation operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateApplication`

- Creates an OAuth 2.0 customer managed application in IAM Identity Center for the given application provider.<br>Note:<br>This API does not support creating SAML 2.0 customer managed applications or Amazon Web Services managed applications. To learn how to create an Amazon Web Services managed application, see the application user guide. You can create a SAML 2.0 customer managed application in the Amazon Web Services Management Console only. See [Setting up customer managed SAML 2.0 applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-setup.html). For more information on these application types, see [Amazon Web Services managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps.html).
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.CreateApplication`
- CLI: `aws sso-admin create-application`
- boto3: `create_application` (client `sso-admin`)
- IAM actions: `sso:CreateApplication`, `sso:CreateApplicationInstance`, `sso:CreateManagedApplicationInstance`, `sso:PutApplicationAssignmentConfiguration`, `sso:TagResource`

Request (`CreateApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the instance of IAM Identity Center under which the operation will run. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `ApplicationProviderArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::aws:applicationProvider/[a-zA-Z0-9-/]+$` | The ARN of the application provider under which the operation will run. |
| `Name` | string | yes | length 1..100; pattern `^[\S\s]*$` | The name of the . |
| `Description` | string | no | length 1..128 | The description of the . |
| `PortalOptions` | [PortalOptions](shapes-1.md#portaloptions) | no |  | A structure that describes the options for the portal associated with an application. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..75 | Specifies tags to be attached to the application. |
| `Status` | [ApplicationStatus](shapes-1.md#applicationstatus) | no |  | Specifies whether the application is enabled or disabled. |
| `ClientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Specifies a unique, case-sensitive ID that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |

Response (`CreateApplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationArn` | string | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application. |
| `InstanceArn` | string | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the instance of IAM Identity Center under which the operation will run. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `IdentityStoreArn` | string |  | The ARN of the identity store that is connected to the instance of IAM Identity Center. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateApplicationAssignment`

- Grant application access to a user or group.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.CreateApplicationAssignment`
- CLI: `aws sso-admin create-application-assignment`
- boto3: `create_application_assignment` (client `sso-admin`)
- IAM actions: `sso:AssociateProfile`, `sso:CreateApplicationAssignment`

Request (`CreateApplicationAssignmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The ARN of the application for which the assignment is created. |
| `PrincipalId` | string | yes | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | An identifier for an object in IAM Identity Center, such as a user or group. PrincipalIds are GUIDs (For example, f81d4fae-7dec-11d0-a765-00a0c91e6bf6). For more information about PrincipalIds in IAM Identity Center, see the [IAM Identity Center Identity Store API Reference](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/welcome.html). |
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | yes |  | The entity type for which the assignment will be created. |

Response (`CreateApplicationAssignmentResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateInstance`

- Creates an instance of IAM Identity Center for a standalone Amazon Web Services account that is not managed by Organizations or a member Amazon Web Services account in an organization. You can create only one instance per account and across all Amazon Web Services Regions.<br>The CreateInstance request is rejected if the following apply:<br>- The instance is created within the organization management account.<br>- An instance already exists in the same account.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.CreateInstance`
- CLI: `aws sso-admin create-instance`
- boto3: `create_instance` (client `sso-admin`)
- IAM actions: `sso:CreateInstance`, `sso:TagResource`

Request (`CreateInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..255; pattern `^[\w+=,.@-]+$` | The name of the instance of IAM Identity Center. |
| `ClientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Specifies a unique, case-sensitive ID that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..75 | Specifies tags to be attached to the instance of IAM Identity Center. |

Response (`CreateInstanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceArn` | string | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the instance of IAM Identity Center under which the operation will run.<br>For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateInstanceAccessControlAttributeConfiguration`

- Enables the attributes-based access control (ABAC) feature for the specified IAM Identity Center instance. You can also specify new attributes to add to your ABAC configuration during the enabling process. For more information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide.<br>Note:<br>After a successful response, call `DescribeInstanceAccessControlAttributeConfiguration` to validate that `InstanceAccessControlAttributeConfiguration` was created.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.CreateInstanceAccessControlAttributeConfiguration`
- CLI: `aws sso-admin create-instance-access-control-attribute-configuration`
- boto3: `create_instance_access_control_attribute_configuration` (client `sso-admin`)
- IAM actions: `sso:CreateInstanceAccessControlAttributeConfiguration`

Request (`CreateInstanceAccessControlAttributeConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. |
| `InstanceAccessControlAttributeConfiguration` | [InstanceAccessControlAttributeConfiguration](shapes-1.md#instanceaccesscontrolattributeconfiguration) | yes |  | Specifies the IAM Identity Center identity store attributes to add to your ABAC configuration. When using an external identity provider as an identity source, you can pass attributes through the SAML assertion. Doing so provides an alternative to configuring attributes from the IAM Identity Center identity store. If a SAML assertion passes any of these attributes, IAM Identity Center will replace the attribute value with the value from the IAM Identity Center identity store. |

Response (`CreateInstanceAccessControlAttributeConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreatePermissionSet`

- Creates a permission set within a specified IAM Identity Center instance.<br>Note:<br>To grant users and groups access to Amazon Web Services account resources, use `CreateAccountAssignment`.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.CreatePermissionSet`
- CLI: `aws sso-admin create-permission-set`
- boto3: `create_permission_set` (client `sso-admin`)
- IAM actions: `sso:CreatePermissionSet`, `sso:TagResource`

Request (`CreatePermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..32; pattern `^[\w+=,.@-]+$` | The name of the PermissionSet. |
| `Description` | string | no | length 1..700; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | The description of the PermissionSet. |
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `SessionDuration` | string | no | length 1..100; pattern `^(-?)P(?=\d\|T\d)(?:(\d+)Y)?(?:(\d+)M)?(?:(\d+)([DW]))?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+(?:\.\d+)?)S)?)?$` | The length of time that the application user sessions are valid in the ISO-8601 standard. |
| `RelayState` | string | no | length 1..240; pattern `^[a-zA-Z0-9&$@#\\\/%?=~\-_'"\|!:,.;*+\[\]\ \(\)\{\}]+$` | Used to redirect users within the application during the federation authentication process. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..75 | The tags to attach to the new PermissionSet. |

Response (`CreatePermissionSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PermissionSet` | [PermissionSet](shapes-1.md#permissionset) |  | Defines the level of access on an Amazon Web Services account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTrustedTokenIssuer`

- Creates a connection to a trusted token issuer in an instance of IAM Identity Center. A trusted token issuer enables trusted identity propagation to be used with applications that authenticate outside of Amazon Web Services.<br>This trusted token issuer describes an external identity provider (IdP) that can generate claims or assertions in the form of access tokens for a user. Applications enabled for IAM Identity Center can use these tokens for authentication.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.CreateTrustedTokenIssuer`
- CLI: `aws sso-admin create-trusted-token-issuer`
- boto3: `create_trusted_token_issuer` (client `sso-admin`)
- IAM actions: `sso:CreateTrustedTokenIssuer`, `sso:TagResource`

Request (`CreateTrustedTokenIssuerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | Specifies the ARN of the instance of IAM Identity Center to contain the new trusted token issuer configuration. |
| `Name` | string | yes | length 1..255; pattern `^[\w+=,.@-]+$` | Specifies the name of the new trusted token issuer configuration. |
| `TrustedTokenIssuerType` | [TrustedTokenIssuerType](shapes-1.md#trustedtokenissuertype) | yes |  | Specifies the type of the new trusted token issuer. |
| `TrustedTokenIssuerConfiguration` | [TrustedTokenIssuerConfiguration](shapes-1.md#trustedtokenissuerconfiguration) | yes |  | Specifies settings that apply to the new trusted token issuer configuration. The settings that are available depend on what `TrustedTokenIssuerType` you specify. |
| `ClientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Specifies a unique, case-sensitive ID that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..75 | Specifies tags to be attached to the new trusted token issuer configuration. |

Response (`CreateTrustedTokenIssuerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrustedTokenIssuerArn` | string | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:trustedTokenIssuer/(sso)?ins-[a-zA-Z0-9-.]{16}/tti-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ARN of the new trusted token issuer configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAccountAssignment`

- Deletes a principal's access from a specified Amazon Web Services account using a specified permission set.<br>Note:<br>After a successful response, call `DescribeAccountAssignmentDeletionStatus` to describe the status of an assignment deletion request.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DeleteAccountAssignment`
- CLI: `aws sso-admin delete-account-assignment`
- boto3: `delete_account_assignment` (client `sso-admin`)
- IAM actions: `sso:DeleteAccountAssignment`, `sso:DeleteProfile`

Request (`DeleteAccountAssignmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `TargetId` | string | yes | length 12..12; pattern `^\d{12}$` | TargetID is an Amazon Web Services account identifier, (For example, 123456789012). |
| `TargetType` | [TargetType](shapes-1.md#targettype) | yes |  | The entity type for which the assignment will be deleted. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the permission set that will be used to remove access. |
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | yes |  | The entity type for which the assignment will be deleted. |
| `PrincipalId` | string | yes | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | An identifier for an object in IAM Identity Center, such as a user or group. PrincipalIds are GUIDs (For example, f81d4fae-7dec-11d0-a765-00a0c91e6bf6). For more information about PrincipalIds in IAM Identity Center, see the IAM Identity Center Identity Store API Reference. |

Response (`DeleteAccountAssignmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountAssignmentDeletionStatus` | [AccountAssignmentOperationStatus](shapes-1.md#accountassignmentoperationstatus) |  | The status object for the account assignment deletion operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteApplication`

- Deletes the association with the application. The connected service resource still exists.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DeleteApplication`
- CLI: `aws sso-admin delete-application`
- boto3: `delete_application` (client `sso-admin`)
- IAM actions: `sso:DeleteApplication`, `sso:DeleteApplicationInstance`, `sso:DeleteManagedApplicationInstance`

Request (`DeleteApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |

Response (`DeleteApplicationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteApplicationAccessScope`

- Deletes an IAM Identity Center access scope from an application.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DeleteApplicationAccessScope`
- CLI: `aws sso-admin delete-application-access-scope`
- boto3: `delete_application_access_scope` (client `sso-admin`)
- IAM actions: `sso:DeleteApplicationAccessScope`
- Idempotent

Request (`DeleteApplicationAccessScopeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application with the access scope to delete. |
| `Scope` | string | yes | pattern `^([A-Za-z0-9_]{1,50})(:[A-Za-z0-9_]{1,50}){0,1}(:[A-Za-z0-9_]{1,50}){0,1}$` | Specifies the name of the access scope to remove from the application. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteApplicationAssignment`

- Revoke application access to an application by deleting application assignments for a user or group.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DeleteApplicationAssignment`
- CLI: `aws sso-admin delete-application-assignment`
- boto3: `delete_application_assignment` (client `sso-admin`)
- IAM actions: `sso:DeleteApplicationAssignment`, `sso:DisassociateProfile`
- Idempotent

Request (`DeleteApplicationAssignmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application. |
| `PrincipalId` | string | yes | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | An identifier for an object in IAM Identity Center, such as a user or group. PrincipalIds are GUIDs (For example, f81d4fae-7dec-11d0-a765-00a0c91e6bf6). For more information about PrincipalIds in IAM Identity Center, see the [IAM Identity Center Identity Store API Reference](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/welcome.html). |
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | yes |  | The entity type for which the assignment will be deleted. |

Response (`DeleteApplicationAssignmentResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteApplicationAuthenticationMethod`

- Deletes an authentication method from an application.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DeleteApplicationAuthenticationMethod`
- CLI: `aws sso-admin delete-application-authentication-method`
- boto3: `delete_application_authentication_method` (client `sso-admin`)
- IAM actions: `sso:DeleteApplicationAuthenticationMethod`
- Idempotent

Request (`DeleteApplicationAuthenticationMethodRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application with the authentication method to delete. |
| `AuthenticationMethodType` | [AuthenticationMethodType](shapes-1.md#authenticationmethodtype) | yes |  | Specifies the authentication method type to delete from the application. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteApplicationGrant`

- Deletes a grant from an application.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DeleteApplicationGrant`
- CLI: `aws sso-admin delete-application-grant`
- boto3: `delete_application_grant` (client `sso-admin`)
- IAM actions: `sso:DeleteApplicationGrant`
- Idempotent

Request (`DeleteApplicationGrantRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application with the grant to delete. |
| `GrantType` | [GrantType](shapes-1.md#granttype) | yes |  | Specifies the type of grant to delete from the application. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteInlinePolicyFromPermissionSet`

- Deletes the inline policy from a specified permission set.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DeleteInlinePolicyFromPermissionSet`
- CLI: `aws sso-admin delete-inline-policy-from-permission-set`
- boto3: `delete_inline_policy_from_permission_set` (client `sso-admin`)
- IAM actions: `sso:DeleteInlinePolicyFromPermissionSet`

Request (`DeleteInlinePolicyFromPermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the permission set that will be used to remove access. |

Response (`DeleteInlinePolicyFromPermissionSetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteInstance`

- Deletes the instance of IAM Identity Center. Only the account that owns the instance can call this API. Neither the delegated administrator nor member account can delete the organization instance, but those roles can delete their own instance.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DeleteInstance`
- CLI: `aws sso-admin delete-instance`
- boto3: `delete_instance` (client `sso-admin`)
- IAM actions: `sso:DeleteInstance`, `sso:StartSSO`

Request (`DeleteInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the instance of IAM Identity Center under which the operation will run. |

Response (`DeleteInstanceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteInstanceAccessControlAttributeConfiguration`

- Disables the attributes-based access control (ABAC) feature for the specified IAM Identity Center instance and deletes all of the attribute mappings that have been configured. Once deleted, any attributes that are received from an identity source and any custom attributes you have previously configured will not be passed. For more information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DeleteInstanceAccessControlAttributeConfiguration`
- CLI: `aws sso-admin delete-instance-access-control-attribute-configuration`
- boto3: `delete_instance_access_control_attribute_configuration` (client `sso-admin`)
- IAM actions: `sso:DeleteInstanceAccessControlAttributeConfiguration`

Request (`DeleteInstanceAccessControlAttributeConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. |

Response (`DeleteInstanceAccessControlAttributeConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePermissionSet`

- Deletes the specified permission set.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DeletePermissionSet`
- CLI: `aws sso-admin delete-permission-set`
- boto3: `delete_permission_set` (client `sso-admin`)
- IAM actions: `sso:DeletePermissionSet`

Request (`DeletePermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the permission set that should be deleted. |

Response (`DeletePermissionSetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePermissionsBoundaryFromPermissionSet`

- Deletes the permissions boundary from a specified PermissionSet.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DeletePermissionsBoundaryFromPermissionSet`
- CLI: `aws sso-admin delete-permissions-boundary-from-permission-set`
- boto3: `delete_permissions_boundary_from_permission_set` (client `sso-admin`)
- IAM actions: `sso:DeletePermissionsBoundaryFromPermissionSet`

Request (`DeletePermissionsBoundaryFromPermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the `PermissionSet`. |

Response (`DeletePermissionsBoundaryFromPermissionSetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTrustedTokenIssuer`

- Deletes a trusted token issuer configuration from an instance of IAM Identity Center.<br>Note:<br>Deleting this trusted token issuer configuration will cause users to lose access to any applications that are configured to use the trusted token issuer.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DeleteTrustedTokenIssuer`
- CLI: `aws sso-admin delete-trusted-token-issuer`
- boto3: `delete_trusted_token_issuer` (client `sso-admin`)
- IAM actions: `sso:DeleteTrustedTokenIssuer`

Request (`DeleteTrustedTokenIssuerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustedTokenIssuerArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:trustedTokenIssuer/(sso)?ins-[a-zA-Z0-9-.]{16}/tti-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | Specifies the ARN of the trusted token issuer configuration to delete. |

Response (`DeleteTrustedTokenIssuerResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeAccountAssignmentCreationStatus`

- Describes the status of the assignment creation request.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DescribeAccountAssignmentCreationStatus`
- CLI: `aws sso-admin describe-account-assignment-creation-status`
- boto3: `describe_account_assignment_creation_status` (client `sso-admin`)
- IAM actions: `sso:DescribeAccountAssignmentCreationStatus`

Request (`DescribeAccountAssignmentCreationStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `AccountAssignmentCreationRequestId` | string | yes | length 36..36; pattern `^\b[0-9a-f]{8}\b-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-\b[0-9a-f]{12}\b$` | The identifier that is used to track the request operation progress. |

Response (`DescribeAccountAssignmentCreationStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountAssignmentCreationStatus` | [AccountAssignmentOperationStatus](shapes-1.md#accountassignmentoperationstatus) |  | The status object for the account assignment creation operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeAccountAssignmentDeletionStatus`

- Describes the status of the assignment deletion request.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DescribeAccountAssignmentDeletionStatus`
- CLI: `aws sso-admin describe-account-assignment-deletion-status`
- boto3: `describe_account_assignment_deletion_status` (client `sso-admin`)
- IAM actions: `sso:DescribeAccountAssignmentDeletionStatus`

Request (`DescribeAccountAssignmentDeletionStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `AccountAssignmentDeletionRequestId` | string | yes | length 36..36; pattern `^\b[0-9a-f]{8}\b-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-\b[0-9a-f]{12}\b$` | The identifier that is used to track the request operation progress. |

Response (`DescribeAccountAssignmentDeletionStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountAssignmentDeletionStatus` | [AccountAssignmentOperationStatus](shapes-1.md#accountassignmentoperationstatus) |  | The status object for the account assignment deletion operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeApplication`

- Retrieves the details of an application associated with an instance of IAM Identity Center.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DescribeApplication`
- CLI: `aws sso-admin describe-application`
- boto3: `describe_application` (client `sso-admin`)
- IAM actions: `sso:DescribeApplication`, `sso:GetApplicationInstance`, `sso:GetManagedApplicationInstance`

Request (`DescribeApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |

Response (`DescribeApplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationArn` | string | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application. |
| `ApplicationProviderArn` | string | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::aws:applicationProvider/[a-zA-Z0-9-/]+$` | The ARN of the application provider under which the operation will run. |
| `Name` | string | length 1..100; pattern `^[\S\s]*$` | The application name. |
| `ApplicationAccount` | string | length 12..12; pattern `^\d{12}$` | The account ID. |
| `InstanceArn` | string | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center application under which the operation will run. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `IdentityStoreArn` | string |  | The ARN of the identity store that is connected to the instance of IAM Identity Center. |
| `Status` | [ApplicationStatus](shapes-1.md#applicationstatus) |  | Specifies whether the application is enabled or disabled. |
| `PortalOptions` | [PortalOptions](shapes-1.md#portaloptions) |  | A structure that describes the options for the portal associated with an application. |
| `Description` | string | length 1..128 | The description of the . |
| `CreatedDate` | timestamp |  | The date the application was created. |
| `CreatedFrom` | string | length 1..32; pattern `^([a-z]+-){2,3}\d$` | The Amazon Web Services Region where the application was created in IAM Identity Center. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeApplicationAssignment`

- Retrieves a direct assignment of a user or group to an application. If the user doesn’t have a direct assignment to the application, the user may still have access to the application through a group. Therefore, don’t use this API to test access to an application for a user. Instead use ListApplicationAssignmentsForPrincipal.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DescribeApplicationAssignment`
- CLI: `aws sso-admin describe-application-assignment`
- boto3: `describe_application_assignment` (client `sso-admin`)
- IAM actions: `sso:DescribeApplicationAssignment`

Request (`DescribeApplicationAssignmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `PrincipalId` | string | yes | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | An identifier for an object in IAM Identity Center, such as a user or group. PrincipalIds are GUIDs (For example, f81d4fae-7dec-11d0-a765-00a0c91e6bf6). For more information about PrincipalIds in IAM Identity Center, see the [IAM Identity Center Identity Store API Reference](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/welcome.html). |
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | yes |  | The entity type for which the assignment will be created. |

Response (`DescribeApplicationAssignmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) |  | The entity type for which the assignment will be created. |
| `PrincipalId` | string | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | An identifier for an object in IAM Identity Center, such as a user or group. PrincipalIds are GUIDs (For example, f81d4fae-7dec-11d0-a765-00a0c91e6bf6). For more information about PrincipalIds in IAM Identity Center, see the [IAM Identity Center Identity Store API Reference](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/welcome.html). |
| `ApplicationArn` | string | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeApplicationProvider`

- Retrieves details about a provider that can be used to connect an Amazon Web Services managed application or customer managed application to IAM Identity Center.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DescribeApplicationProvider`
- CLI: `aws sso-admin describe-application-provider`
- boto3: `describe_application_provider` (client `sso-admin`)
- IAM actions: `sso:DescribeApplicationProvider`, `sso:GetApplicationTemplate`

Request (`DescribeApplicationProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationProviderArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::aws:applicationProvider/[a-zA-Z0-9-/]+$` | Specifies the ARN of the application provider for which you want details. |

Response (`DescribeApplicationProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationProviderArn` | string | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::aws:applicationProvider/[a-zA-Z0-9-/]+$` | The ARN of the application provider. |
| `FederationProtocol` | [FederationProtocol](shapes-1.md#federationprotocol) |  | The protocol used to federate to the application provider. |
| `DisplayData` | [DisplayData](shapes-1.md#displaydata) |  | A structure with details about the display data for the application provider. |
| `ResourceServerConfig` | [ResourceServerConfig](shapes-1.md#resourceserverconfig) |  | A structure with details about the receiving application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeInstance`

- Returns the details of an instance of IAM Identity Center. The status can be one of the following:<br>- `CREATE_IN_PROGRESS` - The instance is in the process of being created. When the instance is ready for use, DescribeInstance returns the status of `ACTIVE`. While the instance is in the `CREATE_IN_PROGRESS` state, you can call only DescribeInstance and DeleteInstance operations.<br>- `DELETE_IN_PROGRESS` - The instance is being deleted. Returns `AccessDeniedException` after the delete operation completes.<br>- `ACTIVE` - The instance is active.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DescribeInstance`
- CLI: `aws sso-admin describe-instance`
- boto3: `describe_instance` (client `sso-admin`)
- IAM actions: `sso:DescribeInstance`, `sso:GetSharedSsoConfiguration`, `sso:ListDirectoryAssociations`

Request (`DescribeInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the instance of IAM Identity Center under which the operation will run. |

Response (`DescribeInstanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceArn` | string | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the instance of IAM Identity Center under which the operation will run. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `IdentityStoreId` | string | length 1..64; pattern `^[a-zA-Z0-9-]*$` | The identifier of the identity store that is connected to the instance of IAM Identity Center. |
| `IdentityStoreArn` | string | length 62..93; pattern `^arn:aws(-[a-z]{1,5}){0,3}:identitystore::\d{12}:identitystore/(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The ARN of the identity store that is connected to the instance of IAM Identity Center. |
| `OwnerAccountId` | string | length 12..12; pattern `^\d{12}$` | The identifier of the Amazon Web Services account for which the instance was created. |
| `Name` | string | length 0..255; pattern `^[\w+=,.@-]+$` | Specifies the instance name. |
| `CreatedDate` | timestamp |  | The date the instance was created. |
| `Status` | [InstanceStatus](shapes-1.md#instancestatus) |  | The status of the instance. |
| `StatusReason` | string | pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | Provides additional context about the current status of the IAM Identity Center instance. This field is particularly useful when an instance is in a non-ACTIVE state, such as CREATE_FAILED. When an instance fails to create or update, this field contains information about the cause, which may include issues with KMS key configuration, permission problems with the specified KMS key, or service-related errors. |
| `PrimaryRegion` | string | length 1..32; pattern `^([a-z]+-){2,3}\d$` | The primary Region where the IAM Identity Center instance was originally enabled. The primary Region cannot be removed. |
| `Regions` | list<[RegionMetadata](shapes-1.md#regionmetadata)> |  | The list of Regions enabled in the IAM Identity Center instance, including Regions with ACTIVE, ADDING, or REMOVING status. |
| `EncryptionConfigurationDetails` | [EncryptionConfigurationDetails](shapes-1.md#encryptionconfigurationdetails) |  | Contains the encryption configuration for your IAM Identity Center instance, including the encryption status, KMS key type, and KMS key ARN. |
| `NetworkConfigurationDetails` | [NetworkConfigurationInfo](shapes-1.md#networkconfigurationinfo) |  | The network access controls configured for your Identity Center instance, including whether VPC endpoint access is required, and any VPC, IP address range, or application controls applied to instance traffic. Present only after a network configuration has been set on the instance. |
| `PermissionSetsEnabled` | boolean |  | Indicates whether permission sets are enabled for this Identity Center instance. |
| `DelegatedAdministrators` | list<string> | length 0..1 | The Amazon Web Services account ID of the member account that is registered as the delegated administrator for the IAM Identity Center instance. Identity Center supports one delegated administrator at a time. This field is returned only for an organization instance that has a registered delegated administrator, and only when the caller is the management account or the delegated administrator account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeInstanceAccessControlAttributeConfiguration`

- Returns the list of IAM Identity Center identity store attributes that have been configured to work with attributes-based access control (ABAC) for the specified IAM Identity Center instance. This will not return attributes configured and sent by an external identity provider. For more information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DescribeInstanceAccessControlAttributeConfiguration`
- CLI: `aws sso-admin describe-instance-access-control-attribute-configuration`
- boto3: `describe_instance_access_control_attribute_configuration` (client `sso-admin`)
- IAM actions: `sso:DescribeInstanceAccessControlAttributeConfiguration`

Request (`DescribeInstanceAccessControlAttributeConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. |

Response (`DescribeInstanceAccessControlAttributeConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [InstanceAccessControlAttributeConfigurationStatus](shapes-1.md#instanceaccesscontrolattributeconfigurationstatus) |  | The status of the attribute configuration process. |
| `StatusReason` | string |  | Provides more details about the current status of the specified attribute. |
| `InstanceAccessControlAttributeConfiguration` | [InstanceAccessControlAttributeConfiguration](shapes-1.md#instanceaccesscontrolattributeconfiguration) |  | Gets the list of IAM Identity Center identity store attributes that have been added to your ABAC configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribePermissionSet`

- Gets the details of the permission set.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DescribePermissionSet`
- CLI: `aws sso-admin describe-permission-set`
- boto3: `describe_permission_set` (client `sso-admin`)
- IAM actions: `sso:DescribePermissionSet`, `sso:GetPermissionSet`

Request (`DescribePermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the permission set. |

Response (`DescribePermissionSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PermissionSet` | [PermissionSet](shapes-1.md#permissionset) |  | Describes the level of access on an Amazon Web Services account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribePermissionSetProvisioningStatus`

- Describes the status for the given permission set provisioning request.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DescribePermissionSetProvisioningStatus`
- CLI: `aws sso-admin describe-permission-set-provisioning-status`
- boto3: `describe_permission_set_provisioning_status` (client `sso-admin`)
- IAM actions: `sso:DescribePermissionSetProvisioningStatus`

Request (`DescribePermissionSetProvisioningStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `ProvisionPermissionSetRequestId` | string | yes | length 36..36; pattern `^\b[0-9a-f]{8}\b-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-\b[0-9a-f]{12}\b$` | The identifier that is provided by the ProvisionPermissionSet call to retrieve the current status of the provisioning workflow. |

Response (`DescribePermissionSetProvisioningStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PermissionSetProvisioningStatus` | [PermissionSetProvisioningStatus](shapes-1.md#permissionsetprovisioningstatus) |  | The status object for the permission set provisioning operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeRegion`

- Retrieves details about a specific Region enabled in an IAM Identity Center instance. Details include the Region name, current status (ACTIVE, ADDING, or REMOVING), the date when the Region was added, and whether it is the primary Region. The request must be made from one of the enabled Regions of the IAM Identity Center instance.<br>The following actions are related to `DescribeRegion`:<br>- [AddRegion](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_AddRegion.html)<br>- [RemoveRegion](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_RemoveRegion.html)<br>- [ListRegions](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_ListRegions.html)
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DescribeRegion`
- CLI: `aws sso-admin describe-region`
- boto3: `describe_region` (client `sso-admin`)
- IAM actions: `sso:DescribeRegion`

Request (`DescribeRegionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The Amazon Resource Name (ARN) of the IAM Identity Center instance. |
| `RegionName` | string | yes | length 1..32; pattern `^([a-z]+-){2,3}\d$` | The name of the Amazon Web Services Region to retrieve information about. The Region name must be 1-32 characters long and follow the pattern of Amazon Web Services Region names (for example, us-east-1). |

Response (`DescribeRegionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegionName` | string | length 1..32; pattern `^([a-z]+-){2,3}\d$` | The Amazon Web Services Region name. |
| `Status` | [RegionStatus](shapes-1.md#regionstatus) |  | The current status of the Region. Valid values are ACTIVE (Region is operational), ADDING (Region replication workflow is in progress), or REMOVING (Region removal workflow is in progress). |
| `AddedDate` | timestamp |  | The timestamp when the Region was added to the IAM Identity Center instance. For the primary Region, this is the IAM Identity Center instance creation time. |
| `IsPrimaryRegion` | boolean | model default `false` | Indicates whether this is the primary Region where the IAM Identity Center instance was originally enabled. For more information on the difference between the primary Region and additional Regions, see [IAM Identity Center User Guide](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-iam-identity-center.html) |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeTrustedTokenIssuer`

- Retrieves details about a trusted token issuer configuration stored in an instance of IAM Identity Center. Details include the name of the trusted token issuer, the issuer URL, and the path of the source attribute and the destination attribute for a trusted token issuer configuration.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DescribeTrustedTokenIssuer`
- CLI: `aws sso-admin describe-trusted-token-issuer`
- boto3: `describe_trusted_token_issuer` (client `sso-admin`)
- IAM actions: `sso:DescribeTrustedTokenIssuer`

Request (`DescribeTrustedTokenIssuerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustedTokenIssuerArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:trustedTokenIssuer/(sso)?ins-[a-zA-Z0-9-.]{16}/tti-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | Specifies the ARN of the trusted token issuer configuration that you want details about. |

Response (`DescribeTrustedTokenIssuerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrustedTokenIssuerArn` | string | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:trustedTokenIssuer/(sso)?ins-[a-zA-Z0-9-.]{16}/tti-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ARN of the trusted token issuer configuration. |
| `Name` | string | length 1..255; pattern `^[\w+=,.@-]+$` | The name of the trusted token issuer configuration. |
| `TrustedTokenIssuerType` | [TrustedTokenIssuerType](shapes-1.md#trustedtokenissuertype) |  | The type of the trusted token issuer. |
| `TrustedTokenIssuerConfiguration` | [TrustedTokenIssuerConfiguration](shapes-1.md#trustedtokenissuerconfiguration) |  | A structure the describes the settings that apply of this trusted token issuer. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DetachCustomerManagedPolicyReferenceFromPermissionSet`

- Detaches the specified customer managed policy from the specified PermissionSet.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DetachCustomerManagedPolicyReferenceFromPermissionSet`
- CLI: `aws sso-admin detach-customer-managed-policy-reference-from-permission-set`
- boto3: `detach_customer_managed_policy_reference_from_permission_set` (client `sso-admin`)
- IAM actions: `sso:DetachCustomerManagedPolicyReferenceFromPermissionSet`

Request (`DetachCustomerManagedPolicyReferenceFromPermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the `PermissionSet`. |
| `CustomerManagedPolicyReference` | [CustomerManagedPolicyReference](shapes-1.md#customermanagedpolicyreference) | yes |  | Specifies the name and path of a customer managed policy. You must have an IAM policy that matches the name and path in each Amazon Web Services account where you want to deploy your permission set. |

Response (`DetachCustomerManagedPolicyReferenceFromPermissionSetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DetachManagedPolicyFromPermissionSet`

- Detaches the attached Amazon Web Services managed policy ARN from the specified permission set.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.DetachManagedPolicyFromPermissionSet`
- CLI: `aws sso-admin detach-managed-policy-from-permission-set`
- boto3: `detach_managed_policy_from_permission_set` (client `sso-admin`)
- IAM actions: `sso:DetachManagedPolicyFromPermissionSet`

Request (`DetachManagedPolicyFromPermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the PermissionSet from which the policy should be detached. |
| `ManagedPolicyArn` | string | yes | length 20..2048; pattern `^arn:aws(-[a-z]{1,5}){0,3}:iam::aws:policy((/[A-Za-z0-9\.,\+@=_-]+)*)/([A-Za-z0-9\.,\+=@_-]+)$` | The Amazon Web Services managed policy ARN to be detached from a permission set. |

Response (`DetachManagedPolicyFromPermissionSetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetApplicationAccessScope`

- Retrieves the authorized targets for an IAM Identity Center access scope for an application.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.GetApplicationAccessScope`
- CLI: `aws sso-admin get-application-access-scope`
- boto3: `get_application_access_scope` (client `sso-admin`)
- IAM actions: `sso:GetApplicationAccessScope`
- Read-only

Request (`GetApplicationAccessScopeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application with the access scope that you want to retrieve. |
| `Scope` | string | yes | pattern `^([A-Za-z0-9_]{1,50})(:[A-Za-z0-9_]{1,50}){0,1}(:[A-Za-z0-9_]{1,50}){0,1}$` | Specifies the name of the access scope for which you want the authorized targets. |

Response (`GetApplicationAccessScopeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Scope` | string | pattern `^([A-Za-z0-9_]{1,50})(:[A-Za-z0-9_]{1,50}){0,1}(:[A-Za-z0-9_]{1,50}){0,1}$` | The name of the access scope that can be used with the authorized targets. |
| `AuthorizedTargets` | list<string> | length 1..10 | An array of authorized targets associated with this access scope. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetApplicationAssignmentConfiguration`

- Retrieves the configuration of PutApplicationAssignmentConfiguration.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.GetApplicationAssignmentConfiguration`
- CLI: `aws sso-admin get-application-assignment-configuration`
- boto3: `get_application_assignment_configuration` (client `sso-admin`)
- IAM actions: `sso:GetApplicationAssignmentConfiguration`
- Read-only

Request (`GetApplicationAssignmentConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |

Response (`GetApplicationAssignmentConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssignmentRequired` | boolean | model default `true` | If `AssignmentsRequired` is `true` (default value), users don’t have access to the application unless an assignment is created using the [CreateApplicationAssignment API](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_CreateApplicationAssignment.html). If `false`, all users have access to the application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetApplicationAuthenticationMethod`

- Retrieves details about an authentication method used by an application.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.GetApplicationAuthenticationMethod`
- CLI: `aws sso-admin get-application-authentication-method`
- boto3: `get_application_authentication_method` (client `sso-admin`)
- IAM actions: `sso:GetApplicationAuthenticationMethod`
- Read-only

Request (`GetApplicationAuthenticationMethodRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application. |
| `AuthenticationMethodType` | [AuthenticationMethodType](shapes-1.md#authenticationmethodtype) | yes |  | Specifies the type of authentication method for which you want details. |

Response (`GetApplicationAuthenticationMethodResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthenticationMethod` | [AuthenticationMethod](shapes-1.md#authenticationmethod) |  | A structure that contains details about the requested authentication method. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetApplicationGrant`

- Retrieves details about an application grant.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.GetApplicationGrant`
- CLI: `aws sso-admin get-application-grant`
- boto3: `get_application_grant` (client `sso-admin`)
- IAM actions: `sso:GetApplicationGrant`
- Read-only

Request (`GetApplicationGrantRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application that contains the grant. |
| `GrantType` | [GrantType](shapes-1.md#granttype) | yes |  | Specifies the type of grant. |

Response (`GetApplicationGrantResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Grant` | [Grant](shapes-1.md#grant) |  | A structure that describes the requested grant. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetApplicationSessionConfiguration`

- Retrieves the session configuration for an application in IAM Identity Center.<br>The session configuration determines how users can access an application. This includes whether user background sessions are enabled. User background sessions allow users to start a job on a supported Amazon Web Services managed application without having to remain signed in to an active session while the job runs.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.GetApplicationSessionConfiguration`
- CLI: `aws sso-admin get-application-session-configuration`
- boto3: `get_application_session_configuration` (client `sso-admin`)
- IAM actions: `sso:GetApplicationSessionConfiguration`
- Read-only

Request (`GetApplicationSessionConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The Amazon Resource Name (ARN) of the application for which to retrieve the session configuration. |

Response (`GetApplicationSessionConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserBackgroundSessionApplicationStatus` | [UserBackgroundSessionApplicationStatus](shapes-1.md#userbackgroundsessionapplicationstatus) |  | The status of user background sessions for the application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetInlinePolicyForPermissionSet`

- Obtains the inline policy assigned to the permission set.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.GetInlinePolicyForPermissionSet`
- CLI: `aws sso-admin get-inline-policy-for-permission-set`
- boto3: `get_inline_policy_for_permission_set` (client `sso-admin`)
- IAM actions: `sso:GetInlinePolicyForPermissionSet`

Request (`GetInlinePolicyForPermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the permission set. |

Response (`GetInlinePolicyForPermissionSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InlinePolicy` | string | length 1..32768; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The inline policy that is attached to the permission set.<br>Note:<br>For `Length Constraints`, if a valid ARN is provided for a permission set, it is possible for an empty inline policy to be returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPermissionsBoundaryForPermissionSet`

- Obtains the permissions boundary for a specified PermissionSet.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.GetPermissionsBoundaryForPermissionSet`
- CLI: `aws sso-admin get-permissions-boundary-for-permission-set`
- boto3: `get_permissions_boundary_for_permission_set` (client `sso-admin`)
- IAM actions: `sso:GetPermissionsBoundaryForPermissionSet`

Request (`GetPermissionsBoundaryForPermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the `PermissionSet`. |

Response (`GetPermissionsBoundaryForPermissionSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PermissionsBoundary` | [PermissionsBoundary](shapes-1.md#permissionsboundary) |  | The permissions boundary attached to the specified permission set. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAccountAssignmentCreationStatus`

- Lists the status of the Amazon Web Services account assignment creation requests for a specified IAM Identity Center instance.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListAccountAssignmentCreationStatus`
- CLI: `aws sso-admin list-account-assignment-creation-status`
- boto3: `list_account_assignment_creation_status` (client `sso-admin`)
- IAM actions: `sso:ListAccountAssignmentCreationStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `AccountAssignmentsCreationStatus`

Request (`ListAccountAssignmentCreationStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to display for the assignment. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |
| `Filter` | [OperationStatusFilter](shapes-1.md#operationstatusfilter) | no |  | Filters results based on the passed attribute value. |

Response (`ListAccountAssignmentCreationStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountAssignmentsCreationStatus` | list<[AccountAssignmentOperationStatusMetadata](shapes-1.md#accountassignmentoperationstatusmetadata)> |  | The status object for the account assignment creation operation. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAccountAssignmentDeletionStatus`

- Lists the status of the Amazon Web Services account assignment deletion requests for a specified IAM Identity Center instance.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListAccountAssignmentDeletionStatus`
- CLI: `aws sso-admin list-account-assignment-deletion-status`
- boto3: `list_account_assignment_deletion_status` (client `sso-admin`)
- IAM actions: `sso:ListAccountAssignmentDeletionStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `AccountAssignmentsDeletionStatus`

Request (`ListAccountAssignmentDeletionStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to display for the assignment. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |
| `Filter` | [OperationStatusFilter](shapes-1.md#operationstatusfilter) | no |  | Filters results based on the passed attribute value. |

Response (`ListAccountAssignmentDeletionStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountAssignmentsDeletionStatus` | list<[AccountAssignmentOperationStatusMetadata](shapes-1.md#accountassignmentoperationstatusmetadata)> |  | The status object for the account assignment deletion operation. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAccountAssignments`

- Lists the assignee of the specified Amazon Web Services account with the specified permission set.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListAccountAssignments`
- CLI: `aws sso-admin list-account-assignments`
- boto3: `list_account_assignments` (client `sso-admin`)
- IAM actions: `sso:ListAccountAssignments`, `sso:ListProfileAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `AccountAssignments`

Request (`ListAccountAssignmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The identifier of the Amazon Web Services account from which to list the assignments. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the permission set from which to list assignments. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to display for the assignment. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Response (`ListAccountAssignmentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountAssignments` | list<[AccountAssignment](shapes-1.md#accountassignment)> |  | The list of assignments that match the input Amazon Web Services account and permission set. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAccountAssignmentsForPrincipal`

- Retrieves a list of the IAM Identity Center associated Amazon Web Services accounts that the principal has access to. This action must be called from the management account containing your organization instance of IAM Identity Center. This action is not valid for account instances of IAM Identity Center.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListAccountAssignmentsForPrincipal`
- CLI: `aws sso-admin list-account-assignments-for-principal`
- boto3: `list_account_assignments_for_principal` (client `sso-admin`)
- IAM actions: `sso:ListAccountAssignmentsForPrincipal`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `AccountAssignments`

Request (`ListAccountAssignmentsForPrincipalRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | Specifies the ARN of the instance of IAM Identity Center that contains the principal. |
| `PrincipalId` | string | yes | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | Specifies the principal for which you want to retrieve the list of account assignments. |
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | yes |  | Specifies the type of the principal. |
| `Filter` | [ListAccountAssignmentsFilter](shapes-1.md#listaccountassignmentsfilter) | no |  | Specifies an Amazon Web Services account ID number. Results are filtered to only those that match this ID number. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `MaxResults` | integer | no | range 1..100; model default `100` | Specifies the total number of results that you want included in each response. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next set of results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |

Response (`ListAccountAssignmentsForPrincipalResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountAssignments` | list<[AccountAssignmentForPrincipal](shapes-1.md#accountassignmentforprincipal)> |  | An array list of the account assignments for the principal. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAccountsForProvisionedPermissionSet`

- Lists all the Amazon Web Services accounts where the specified permission set is provisioned.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListAccountsForProvisionedPermissionSet`
- CLI: `aws sso-admin list-accounts-for-provisioned-permission-set`
- boto3: `list_accounts_for_provisioned_permission_set` (client `sso-admin`)
- IAM actions: `sso:GetApplicationInstance`, `sso:ListAccountsForProvisionedPermissionSet`, `sso:ListApplicationInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `AccountIds`

Request (`ListAccountsForProvisionedPermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the PermissionSet from which the associated Amazon Web Services accounts will be listed. |
| `ProvisioningStatus` | [ProvisioningStatus](shapes-1.md#provisioningstatus) | no |  | The permission set provisioning status for an Amazon Web Services account. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to display for the PermissionSet. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Response (`ListAccountsForProvisionedPermissionSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountIds` | list<string> |  | The list of Amazon Web Services `AccountIds`. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListApplicationAccessScopes`

- Lists the access scopes and authorized targets associated with an application.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListApplicationAccessScopes`
- CLI: `aws sso-admin list-application-access-scopes`
- boto3: `list_application_access_scopes` (client `sso-admin`)
- IAM actions: `sso:ListApplicationAccessScopes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Scopes`
- Read-only

Request (`ListApplicationAccessScopesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application. |
| `MaxResults` | integer | no | range 1..10; model default `10` | Specifies the total number of results that you want included in each response. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next set of results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |

Response (`ListApplicationAccessScopesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Scopes` | list<[ScopeDetails](shapes-1.md#scopedetails)> | length 0..10 | An array list of access scopes and their authorized targets that are associated with the application. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListApplicationAssignments`

- Lists Amazon Web Services account users that are assigned to an application.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListApplicationAssignments`
- CLI: `aws sso-admin list-application-assignments`
- boto3: `list_application_assignments` (client `sso-admin`)
- IAM actions: `sso:ListApplicationAssignments`, `sso:ListProfileAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ApplicationAssignments`
- Read-only

Request (`ListApplicationAssignmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application. |
| `MaxResults` | integer | no | range 1..100 | Specifies the total number of results that you want included in each response. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next set of results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |

Response (`ListApplicationAssignmentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationAssignments` | list<[ApplicationAssignment](shapes-1.md#applicationassignment)> |  | The list of users assigned to an application. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListApplicationAssignmentsForPrincipal`

- Lists the applications to which a specified principal is assigned. You must provide a filter when calling this action from a member account against your organization instance of IAM Identity Center. A filter is not required when called from the management account against an organization instance of IAM Identity Center, or from a member account against an account instance of IAM Identity Center in the same account.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListApplicationAssignmentsForPrincipal`
- CLI: `aws sso-admin list-application-assignments-for-principal`
- boto3: `list_application_assignments_for_principal` (client `sso-admin`)
- IAM actions: `sso:ListApplicationAssignmentsForPrincipal`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ApplicationAssignments`
- Read-only

Request (`ListApplicationAssignmentsForPrincipalRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | Specifies the instance of IAM Identity Center that contains principal and applications. |
| `PrincipalId` | string | yes | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | Specifies the unique identifier of the principal for which you want to retrieve its assignments. |
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | yes |  | Specifies the type of the principal for which you want to retrieve its assignments. |
| `Filter` | [ListApplicationAssignmentsFilter](shapes-1.md#listapplicationassignmentsfilter) | no |  | Filters the output to include only assignments associated with the application that has the specified ARN. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `MaxResults` | integer | no | range 1..100; model default `100` | Specifies the total number of results that you want included in each response. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next set of results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |

Response (`ListApplicationAssignmentsForPrincipalResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationAssignments` | list<[ApplicationAssignmentForPrincipal](shapes-1.md#applicationassignmentforprincipal)> |  | An array list of the application assignments for the specified principal. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListApplicationAuthenticationMethods`

- Lists all of the authentication methods supported by the specified application.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListApplicationAuthenticationMethods`
- CLI: `aws sso-admin list-application-authentication-methods`
- boto3: `list_application_authentication_methods` (client `sso-admin`)
- IAM actions: `sso:ListApplicationAuthenticationMethods`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AuthenticationMethods`
- Read-only

Request (`ListApplicationAuthenticationMethodsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application with the authentication methods you want to list. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |

Response (`ListApplicationAuthenticationMethodsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthenticationMethods` | list<[AuthenticationMethodItem](shapes-1.md#authenticationmethoditem)> |  | An array list of authentication methods for the specified application. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListApplicationGrants`

- List the grants associated with an application.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListApplicationGrants`
- CLI: `aws sso-admin list-application-grants`
- boto3: `list_application_grants` (client `sso-admin`)
- IAM actions: `sso:ListApplicationGrants`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Grants`
- Read-only

Request (`ListApplicationGrantsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | Specifies the ARN of the application whose grants you want to list. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |

Response (`ListApplicationGrantsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Grants` | list<[GrantItem](shapes-1.md#grantitem)> |  | An array list of structures that describe the requested grants. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListApplicationProviders`

- Lists the application providers configured in the IAM Identity Center identity store.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListApplicationProviders`
- CLI: `aws sso-admin list-application-providers`
- boto3: `list_application_providers` (client `sso-admin`)
- IAM actions: `sso:GetApplicationTemplate`, `sso:ListApplicationProviders`, `sso:ListApplicationTemplates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ApplicationProviders`

Request (`ListApplicationProvidersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | Specifies the total number of results that you want included in each response. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next set of results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |

Response (`ListApplicationProvidersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationProviders` | list<[ApplicationProvider](shapes-1.md#applicationprovider)> |  | An array list of structures that describe application providers. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListApplications`

- Lists all applications associated with the instance of IAM Identity Center. When listing applications for an organization instance in the management account, member accounts must use the `applicationAccount` parameter to filter the list to only applications created from that account. When listing applications for an account instance in the same member account, a filter is not required.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListApplications`
- CLI: `aws sso-admin list-applications`
- boto3: `list_applications` (client `sso-admin`)
- IAM actions: `sso:GetApplicationInstance`, `sso:ListApplicationInstances`, `sso:ListApplicationProviders`, `sso:ListApplications`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Applications`

Request (`ListApplicationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center application under which the operation will run. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `MaxResults` | integer | no | range 1..100 | Specifies the total number of results that you want included in each response. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next set of results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `Filter` | [ListApplicationsFilter](shapes-1.md#listapplicationsfilter) | no |  | Filters response results. |

Response (`ListApplicationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Applications` | list<[Application](shapes-1.md#application)> | length 0..50 | Retrieves all applications associated with the instance. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCustomerManagedPolicyReferencesInPermissionSet`

- Lists all customer managed policies attached to a specified PermissionSet.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListCustomerManagedPolicyReferencesInPermissionSet`
- CLI: `aws sso-admin list-customer-managed-policy-references-in-permission-set`
- boto3: `list_customer_managed_policy_references_in_permission_set` (client `sso-admin`)
- IAM actions: `sso:ListCustomerManagedPolicyReferencesInPermissionSet`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `CustomerManagedPolicyReferences`

Request (`ListCustomerManagedPolicyReferencesInPermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the `PermissionSet`. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to display for the list call. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Response (`ListCustomerManagedPolicyReferencesInPermissionSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CustomerManagedPolicyReferences` | list<[CustomerManagedPolicyReference](shapes-1.md#customermanagedpolicyreference)> |  | Specifies the names and paths of the customer managed policies that you have attached to your permission set. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListInstances`

- Lists the details of the organization and account instances of IAM Identity Center that were created in or visible to the account calling this API.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListInstances`
- CLI: `aws sso-admin list-instances`
- boto3: `list_instances` (client `sso-admin`)
- IAM actions: `sso:ListInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Instances`

Request (`ListInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to display for the instance. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |
| `RegionScope` | [RegionScope](shapes-1.md#regionscope) | no |  | Specifies which Amazon Web Services Regions to list IAM Identity Center instances from. Valid values:<br>- `CURRENT_REGION` - Lists only the instances in the Region that you call this API from.<br>- `ALL_REGIONS` - Lists the instances that the caller owns or that are shared with the caller across all Regions.<br>If you don't specify a value, the default is `CURRENT_REGION`. |

Response (`ListInstancesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Instances` | list<[InstanceMetadata](shapes-1.md#instancemetadata)> | length 0..10 | Lists the IAM Identity Center instances that the caller has access to. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListManagedPoliciesInPermissionSet`

- Lists the Amazon Web Services managed policy that is attached to a specified permission set.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListManagedPoliciesInPermissionSet`
- CLI: `aws sso-admin list-managed-policies-in-permission-set`
- boto3: `list_managed_policies_in_permission_set` (client `sso-admin`)
- IAM actions: `sso:ListManagedPoliciesInPermissionSet`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `AttachedManagedPolicies`

Request (`ListManagedPoliciesInPermissionSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `PermissionSetArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::permissionSet/(sso)?ins-[a-zA-Z0-9-.]{16}/ps-[a-zA-Z0-9-./]{16}$` | The ARN of the PermissionSet whose managed policies will be listed. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to display for the PermissionSet. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Response (`ListManagedPoliciesInPermissionSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AttachedManagedPolicies` | list<[AttachedManagedPolicy](shapes-1.md#attachedmanagedpolicy)> |  | An array of the AttachedManagedPolicy data type object. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPermissionSetProvisioningStatus`

- Lists the status of the permission set provisioning requests for a specified IAM Identity Center instance.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListPermissionSetProvisioningStatus`
- CLI: `aws sso-admin list-permission-set-provisioning-status`
- boto3: `list_permission_set_provisioning_status` (client `sso-admin`)
- IAM actions: `sso:ListPermissionSetProvisioningStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `PermissionSetsProvisioningStatus`

Request (`ListPermissionSetProvisioningStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to display for the assignment. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |
| `Filter` | [OperationStatusFilter](shapes-1.md#operationstatusfilter) | no |  | Filters results based on the passed attribute value. |

Response (`ListPermissionSetProvisioningStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PermissionSetsProvisioningStatus` | list<[PermissionSetProvisioningStatusMetadata](shapes-1.md#permissionsetprovisioningstatusmetadata)> |  | The status object for the permission set provisioning operation. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPermissionSets`

- Lists the PermissionSets in an IAM Identity Center instance.
- HTTP: `POST /` with `X-Amz-Target: SWBExternalService.ListPermissionSets`
- CLI: `aws sso-admin list-permission-sets`
- boto3: `list_permission_sets` (client `sso-admin`)
- IAM actions: `sso:ListPermissionSets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `PermissionSets`

Request (`ListPermissionSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 10..1224; pattern `^arn:aws(-[a-z]{1,5}){0,3}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `NextToken` | string | no | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to display for the assignment. |

Response (`ListPermissionSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PermissionSets` | list<string> |  | Defines the level of access on an Amazon Web Services account. |
| `NextToken` | string | length 0..2048; pattern `^[-a-zA-Z0-9+=/_]*$` | The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sso-admin/service/2020-07-20/sso-admin-2020-07-20.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam-identity-center.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/sso-admin/2020-07-20/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sso-admin/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
