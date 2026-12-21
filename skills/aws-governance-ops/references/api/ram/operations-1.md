---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ram/service/2018-01-04/ram-2018-01-04.json
---

# AWS Resource Access Manager operations (ram)

## Signature / Usage

Operations of `ram` (sdkId `RAM`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AcceptResourceShareInvitation`

- Accepts an invitation to a resource share from another Amazon Web Services account. After you accept the invitation, the resources included in the resource share are available to interact with in the relevant Amazon Web Services Management Consoles and tools.
- HTTP: `POST /acceptresourceshareinvitation` (success 200)
- CLI: `aws ram accept-resource-share-invitation`
- boto3: `accept_resource_share_invitation` (client `ram`)
- IAM actions: `ram:AcceptResourceShareInvitation`

Request (`AcceptResourceShareInvitationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareInvitationArn` | string | body | yes |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the invitation that you want to accept. |
| `clientToken` | string | body | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |

Response (`AcceptResourceShareInvitationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceShareInvitation` | [ResourceShareInvitation](shapes-1.md#resourceshareinvitation) | body |  | An object that contains information about the specified invitation. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ResourceShareInvitationAlreadyAcceptedException`](shapes-1.md#resourceshareinvitationalreadyacceptedexception), [`ResourceShareInvitationAlreadyRejectedException`](shapes-1.md#resourceshareinvitationalreadyrejectedexception), [`ResourceShareInvitationArnNotFoundException`](shapes-1.md#resourceshareinvitationarnnotfoundexception), [`ResourceShareInvitationExpiredException`](shapes-1.md#resourceshareinvitationexpiredexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `AssociateResourceShare`

- Adds the specified list of principals, resources, and source constraints to a resource share. Principals that already have access to this resource share immediately receive access to the added resources. Newly added principals immediately receive access to the resources shared in this resource share.
- HTTP: `POST /associateresourceshare` (success 200)
- CLI: `aws ram associate-resource-share`
- boto3: `associate_resource_share` (client `ram`)
- IAM actions: `ram:AssociateResourceShare`

Request (`AssociateResourceShareRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareArn` | string | body | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share that you want to add principals or resources to. |
| `resourceArns` | list<string> | body | no |  | Specifies a list of [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resources that you want to share. This can be `null` if you want to add only principals. |
| `principals` | list<string> | body | no |  | Specifies a list of principals to whom you want to the resource share. This can be `null` if you want to add only resources.<br>What the principals can do with the resources in the share is determined by the RAM permissions that you associate with the resource share. See AssociateResourceSharePermission.<br>You can include the following values:<br>- An Amazon Web Services account ID, for example: `123456789012`<br>- An [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of an organization in Organizations, for example: `organizations::123456789012:organization/o-exampleorgid`<br>- An ARN of an organizational unit (OU) in Organizations, for example: `organizations::123456789012:ou/o-exampleorgid/ou-examplerootid-exampleouid123`<br>- An ARN of an IAM role, for example: `iam::123456789012:role/rolename`<br>- An ARN of an IAM user, for example: `iam::123456789012user/username`<br>- A service principal name, for example: `service-id.amazonaws.com`<br>Note:<br>Not all resource types can be shared with IAM roles and users. For more information, see [Sharing with IAM roles and users](https://docs.aws.amazon.com/ram/latest/userguide/permissions.html#permissions-rbp-supported-resource-types) in the Resource Access Manager User Guide. |
| `clientToken` | string | body | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |
| `sources` | list<string> | body | no |  | Specifies source constraints (accounts, ARNs, organization IDs, or organization paths) that limit when service principals can access resources in this resource share. When a service principal attempts to access a shared resource, validation is performed to ensure the request originates from one of the specified sources. This helps prevent confused deputy attacks by applying constraints on where service principals can access resources from. |

Response (`AssociateResourceShareResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceShareAssociations` | list<[ResourceShareAssociation](shapes-1.md#resourceshareassociation)> | body |  | An array of objects that contain information about the associations. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidStateTransitionException`](shapes-1.md#invalidstatetransitionexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ResourceShareLimitExceededException`](shapes-1.md#resourcesharelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `AssociateResourceSharePermission`

- Adds or replaces the RAM permission for a resource type included in a resource share. You can have exactly one permission associated with each resource type in the resource share. You can add a new RAM permission only if there are currently no resources of that resource type currently in the resource share.
- HTTP: `POST /associateresourcesharepermission` (success 200)
- CLI: `aws ram associate-resource-share-permission`
- boto3: `associate_resource_share_permission` (client `ram`)
- IAM actions: `ram:AssociateResourceSharePermission`

Request (`AssociateResourceSharePermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareArn` | string | body | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share to which you want to add or replace permissions. |
| `permissionArn` | string | body | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the RAM permission to associate with the resource share. To find the ARN for a permission, use either the ListPermissions operation or go to the [Permissions library](https://console.aws.amazon.com/ram/home#Permissions:) page in the RAM console and then choose the name of the permission. The ARN is displayed on the detail page. |
| `permissionTemplateParameters` | list<[PermissionTemplateParameterInput](shapes-1.md#permissiontemplateparameterinput)> | body | no |  | Specifies the template parameter values for the permission being associated. You must provide values for all parameters declared in the permission template. This parameter is required only if the specified permission has template parameters. |
| `replace` | boolean | body | no |  | Specifies whether the specified permission should replace the existing permission associated with the resource share. Use `true` to replace the current permissions. Use `false` to add the permission to a resource share that currently doesn't have a permission. The default value is `false`.<br>Note:<br>A resource share can have only one permission per resource type. If a resource share already has a permission for the specified resource type and you don't set `replace` to `true` then the operation returns an error. This helps prevent accidental overwriting of a permission. |
| `clientToken` | string | body | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |
| `permissionVersion` | integer | body | no |  | Specifies the version of the RAM permission to associate with the resource share. You can specify only the version that is currently set as the default version for the permission. If you also set the `replace` pararameter to `true`, then this operation updates an outdated version of the permission to the current default version.<br>Note:<br>You don't need to specify this parameter because the default behavior is to use the version that is currently set as the default version for the permission. This parameter is supported for backwards compatibility. |

Response (`AssociateResourceSharePermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `returnValue` | boolean | body |  | A return value of `true` indicates that the request succeeded. A value of `false` indicates that the request failed. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |

Errors: [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `CreatePermission`

- Creates a customer managed permission for a specified resource type that you can attach to resource shares. It is created in the Amazon Web Services Region in which you call the operation.
- HTTP: `POST /createpermission` (success 200)
- CLI: `aws ram create-permission`
- boto3: `create_permission` (client `ram`)
- IAM actions: `ram:CreatePermission`, `ram:TagResource`

Request (`CreatePermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..36; pattern `^[\w.-]*$` | Specifies the name of the customer managed permission. The name must be unique within the Amazon Web Services Region. |
| `resourceType` | string | body | yes |  | Specifies the name of the resource type that this customer managed permission applies to.<br>The format is `<service-code>:<resource-type>` and is case sensitive. For example, to specify an Amazon EC2 Subnet, you can use the string `ec2:Subnet`. To see the list of valid values for this parameter, query the ListResourceTypes operation. This value must match the display name of the resource (available in `ListResourceTypes`). |
| `policyTemplate` | string | body | yes |  | A string in JSON format string that contains the following elements of a resource-based policy:<br>- Effect: must be set to `ALLOW`.<br>- Action: specifies the actions that are allowed by this customer managed permission. The list must contain only actions that are supported by the specified resource type. For a list of all actions supported by each resource type, see [Actions, resources, and condition keys for Amazon Web Services services](https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html) in the Identity and Access Management User Guide.<br>- Condition: (optional) specifies conditional parameters that must evaluate to true when a user attempts an action for that action to be allowed. For more information about the Condition element, see [IAM policies: Condition element](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition.html) in the Identity and Access Management User Guide.<br>This template can't include either the `Resource` or `Principal` elements. Those are both filled in by RAM when it instantiates the resource-based policy on each resource shared using this managed permission. The `Resource` comes from the ARN of the specific resource that you are sharing. The `Principal` comes from the list of identities added to the resource share. |
| `permissionTemplateParameters` | list<[PermissionTemplateParameterDeclaration](shapes-1.md#permissiontemplateparameterdeclaration)> | body | no | length 0..100 | Specifies a list of template parameter declarations for this permission. Each declaration defines a named placeholder that can be used in the policy template using the syntax `@{parameterName}`. Template parameters can only appear in Condition Key and Condition Value fields of the policy. When you associate this permission with a resource share, you must provide values for all declared parameters. |
| `clientToken` | string | body | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | Specifies a list of one or more tag key and value pairs to attach to the permission. |

Response (`CreatePermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `permission` | [ResourceSharePermissionSummary](shapes-1.md#resourcesharepermissionsummary) | body |  | A structure with information about this customer managed permission. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidPolicyException`](shapes-1.md#invalidpolicyexception), [`MalformedPolicyTemplateException`](shapes-1.md#malformedpolicytemplateexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`PermissionAlreadyExistsException`](shapes-1.md#permissionalreadyexistsexception), [`PermissionLimitExceededException`](shapes-1.md#permissionlimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreatePermissionVersion`

- Creates a new version of the specified customer managed permission. The new version is automatically set as the default version of the customer managed permission. New resource shares automatically use the default permission. Existing resource shares continue to use their original permission versions, but you can use ReplacePermissionAssociations to update them.<br>If the specified customer managed permission already has the maximum of 5 versions, then you must delete one of the existing versions before you can create a new one.
- HTTP: `POST /createpermissionversion` (success 200)
- CLI: `aws ram create-permission-version`
- boto3: `create_permission_version` (client `ram`)
- IAM actions: `ram:CreatePermissionVersion`

Request (`CreatePermissionVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `permissionArn` | string | body | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the customer managed permission you're creating a new version for. |
| `policyTemplate` | string | body | yes |  | A string in JSON format string that contains the following elements of a resource-based policy:<br>- Effect: must be set to `ALLOW`.<br>- Action: specifies the actions that are allowed by this customer managed permission. The list must contain only actions that are supported by the specified resource type. For a list of all actions supported by each resource type, see [Actions, resources, and condition keys for Amazon Web Services services](https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html) in the Identity and Access Management User Guide.<br>- Condition: (optional) specifies conditional parameters that must evaluate to true when a user attempts an action for that action to be allowed. For more information about the Condition element, see [IAM policies: Condition element](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition.html) in the Identity and Access Management User Guide.<br>This template can't include either the `Resource` or `Principal` elements. Those are both filled in by RAM when it instantiates the resource-based policy on each resource shared using this managed permission. The `Resource` comes from the ARN of the specific resource that you are sharing. The `Principal` comes from the list of identities added to the resource share. |
| `permissionTemplateParameters` | list<[PermissionTemplateParameterDeclaration](shapes-1.md#permissiontemplateparameterdeclaration)> | body | no | length 0..100 | Specifies a list of template parameter declarations for this version of the permission. Each declaration defines a named placeholder that can be used in the policy template. Because each version is independent, you can define the same or a different set of template parameters for each version. |
| `clientToken` | string | body | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |

Response (`CreatePermissionVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `permission` | [ResourceSharePermissionDetail](shapes-1.md#resourcesharepermissiondetail) | body |  | The details of the new permission version, including its [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html), version number, status, and policy document. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidPolicyException`](shapes-1.md#invalidpolicyexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`MalformedPolicyTemplateException`](shapes-1.md#malformedpolicytemplateexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`PermissionVersionsLimitExceededException`](shapes-1.md#permissionversionslimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `CreateResourceShare`

- Creates a resource share. You can provide a list of the [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) for the resources that you want to share, a list of principals you want to share the resources with, the permissions to grant those principals, and optionally source constraints to enhance security for service principal sharing.<br>Note:<br>Sharing a resource makes it available for use by principals outside of the Amazon Web Services account that created the resource. Sharing doesn't change any permissions or quotas that apply to the resource in the account that created it.
- HTTP: `POST /createresourceshare` (success 200)
- CLI: `aws ram create-resource-share`
- boto3: `create_resource_share` (client `ram`)
- IAM actions: `ram:CreateResourceShare`, `ram:TagResource`

Request (`CreateResourceShareRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes |  | Specifies the name of the resource share. |
| `resourceArns` | list<string> | body | no |  | Specifies a list of one or more ARNs of the resources to associate with the resource share. |
| `principals` | list<string> | body | no |  | Specifies a list of one or more principals to associate with the resource share.<br>You can include the following values:<br>- An Amazon Web Services account ID, for example: `123456789012`<br>- An [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of an organization in Organizations, for example: `organizations::123456789012:organization/o-exampleorgid`<br>- An ARN of an organizational unit (OU) in Organizations, for example: `organizations::123456789012:ou/o-exampleorgid/ou-examplerootid-exampleouid123`<br>- An ARN of an IAM role, for example: `iam::123456789012:role/rolename`<br>- An ARN of an IAM user, for example: `iam::123456789012user/username`<br>- A service principal name, for example: `service-id.amazonaws.com`<br>Note:<br>Not all resource types can be shared with IAM roles and users. For more information, see [Sharing with IAM roles and users](https://docs.aws.amazon.com/ram/latest/userguide/permissions.html#permissions-rbp-supported-resource-types) in the Resource Access Manager User Guide. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | Specifies one or more tags to attach to the resource share itself. It doesn't attach the tags to the resources associated with the resource share. |
| `allowExternalPrincipals` | boolean | body | no |  | Specifies whether principals outside your organization in Organizations can be associated with a resource share. A value of `true` lets you share with individual Amazon Web Services accounts that are not in your organization. A value of `false` only has meaning if your account is a member of an Amazon Web Services Organization. The default value is `true`. |
| `clientToken` | string | body | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |
| `permissionArns` | list<string> | body | no |  | Specifies the [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the RAM permission to associate with the resource share. If you do not specify an ARN for the permission, RAM automatically attaches the default version of the permission for each resource type. You can associate only one permission with each resource type included in the resource share. |
| `sources` | list<string> | body | no |  | Specifies source constraints (accounts, ARNs, organization IDs, or organization paths) that limit when service principals can access resources in this resource share. When a service principal attempts to access a shared resource, validation is performed to ensure the request originates from one of the specified sources. This helps prevent confused deputy attacks by applying constraints on where service principals can access resources from. |
| `permissionTemplateParameters` | list<[PermissionArnAndTemplateParameters](shapes-1.md#permissionarnandtemplateparameters)> | body | no |  | Specifies the template parameter values for each permission being associated that has template parameters. Each entry maps a permission ARN to the parameter values to use when rendering the permission template for this resource share. You must provide values for all parameters declared in each permission template. |
| `resourceShareConfiguration` | [ResourceShareConfiguration](shapes-1.md#resourceshareconfiguration) | body | no |  | Specifies the configuration of this resource share. |

Response (`CreateResourceShareResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceShare` | [ResourceShare](shapes-1.md#resourceshare) | body |  | An object with information about the new resource share. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidStateTransitionException`](shapes-1.md#invalidstatetransitionexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ResourceShareLimitExceededException`](shapes-1.md#resourcesharelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TagLimitExceededException`](shapes-1.md#taglimitexceededexception), [`TagPolicyViolationException`](shapes-1.md#tagpolicyviolationexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `DeletePermission`

- Deletes the specified customer managed permission in the Amazon Web Services Region in which you call this operation. You can delete a customer managed permission only if it isn't attached to any resource share. The operation deletes all versions associated with the customer managed permission.
- HTTP: `DELETE /deletepermission` (success 200)
- CLI: `aws ram delete-permission`
- boto3: `delete_permission` (client `ram`)
- IAM actions: `ram:DeletePermission`

Request (`DeletePermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `permissionArn` | string | query `permissionArn` | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the customer managed permission that you want to delete. |
| `clientToken` | string | query `clientToken` | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |

Response (`DeletePermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `returnValue` | boolean | body |  | A boolean that indicates whether the delete operations succeeded. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |
| `permissionStatus` | [PermissionStatus](shapes-1.md#permissionstatus) | body |  | This operation is performed asynchronously, and this response parameter indicates the current status. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `DeletePermissionVersion`

- Deletes one version of a customer managed permission. The version you specify must not be attached to any resource share and must not be the default version for the permission.<br>If a customer managed permission has the maximum of 5 versions, then you must delete at least one version before you can create another.
- HTTP: `DELETE /deletepermissionversion` (success 200)
- CLI: `aws ram delete-permission-version`
- boto3: `delete_permission_version` (client `ram`)
- IAM actions: `ram:DeletePermissionVersion`

Request (`DeletePermissionVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `permissionArn` | string | query `permissionArn` | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the permission with the version you want to delete. |
| `permissionVersion` | integer | query `permissionVersion` | yes |  | Specifies the version number to delete.<br>You can't delete the default version for a customer managed permission.<br>You can't delete a version if it's the only version of the permission. You must either first create another version, or delete the permission completely.<br>You can't delete a version if it is attached to any resource shares. If the version is the default, you must first use SetDefaultPermissionVersion to set a different version as the default for the customer managed permission, and then use AssociateResourceSharePermission to update your resource shares to use the new default version. |
| `clientToken` | string | query `clientToken` | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |

Response (`DeletePermissionVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `returnValue` | boolean | body |  | A boolean value that indicates whether the operation is successful. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |
| `permissionStatus` | [PermissionStatus](shapes-1.md#permissionstatus) | body |  | This operation is performed asynchronously, and this response parameter indicates the current status. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `DeleteResourceShare`

- Deletes the specified resource share.<br>Important:<br>This doesn't delete any of the resources that were associated with the resource share; it only stops the sharing of those resources through this resource share.
- HTTP: `DELETE /deleteresourceshare` (success 200)
- CLI: `aws ram delete-resource-share`
- boto3: `delete_resource_share` (client `ram`)
- IAM actions: `ram:DeleteResourceShare`

Request (`DeleteResourceShareRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareArn` | string | query `resourceShareArn` | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share to delete. |
| `clientToken` | string | query `clientToken` | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |

Response (`DeleteResourceShareResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `returnValue` | boolean | body |  | A return value of `true` indicates that the request succeeded. A value of `false` indicates that the request failed. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidStateTransitionException`](shapes-1.md#invalidstatetransitionexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `DisassociateResourceShare`

- Removes the specified principals, resources, or source constraints from participating in the specified resource share.
- HTTP: `POST /disassociateresourceshare` (success 200)
- CLI: `aws ram disassociate-resource-share`
- boto3: `disassociate_resource_share` (client `ram`)
- IAM actions: `ram:DisassociateResourceShare`

Request (`DisassociateResourceShareRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareArn` | string | body | yes |  | Specifies [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share that you want to remove resources or principals from. |
| `resourceArns` | list<string> | body | no |  | Specifies a list of [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) for one or more resources that you want to remove from the resource share. After the operation runs, these resources are no longer shared with principals associated with the resource share. |
| `principals` | list<string> | body | no |  | Specifies a list of one or more principals that no longer are to have access to the resources in this resource share.<br>You can include the following values:<br>- An Amazon Web Services account ID, for example: `123456789012`<br>- An [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of an organization in Organizations, for example: `organizations::123456789012:organization/o-exampleorgid`<br>- An ARN of an organizational unit (OU) in Organizations, for example: `organizations::123456789012:ou/o-exampleorgid/ou-examplerootid-exampleouid123`<br>- An ARN of an IAM role, for example: `iam::123456789012:role/rolename`<br>- An ARN of an IAM user, for example: `iam::123456789012user/username`<br>- A service principal name, for example: `service-id.amazonaws.com`<br>Note:<br>Not all resource types can be shared with IAM roles and users. For more information, see [Sharing with IAM roles and users](https://docs.aws.amazon.com/ram/latest/userguide/permissions.html#permissions-rbp-supported-resource-types) in the Resource Access Manager User Guide. |
| `clientToken` | string | body | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |
| `sources` | list<string> | body | no |  | Specifies source constraints (accounts, ARNs, organization IDs, or organization paths) to remove from the resource share. This enables granular management of source constraints while maintaining service principal associations. At least one source must remain when service principals are present. |

Response (`DisassociateResourceShareResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceShareAssociations` | list<[ResourceShareAssociation](shapes-1.md#resourceshareassociation)> | body |  | An array of objects with information about the updated associations for this resource share. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidStateTransitionException`](shapes-1.md#invalidstatetransitionexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ResourceShareLimitExceededException`](shapes-1.md#resourcesharelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `DisassociateResourceSharePermission`

- Removes a managed permission from a resource share. Permission changes take effect immediately. You can remove a managed permission from a resource share only if there are currently no resources of the relevant resource type currently attached to the resource share.
- HTTP: `POST /disassociateresourcesharepermission` (success 200)
- CLI: `aws ram disassociate-resource-share-permission`
- boto3: `disassociate_resource_share_permission` (client `ram`)
- IAM actions: `ram:DisassociateResourceSharePermission`

Request (`DisassociateResourceSharePermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareArn` | string | body | yes |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share that you want to remove the managed permission from. |
| `permissionArn` | string | body | yes |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the managed permission to disassociate from the resource share. Changes to permissions take effect immediately. |
| `clientToken` | string | body | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |

Response (`DisassociateResourceSharePermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `returnValue` | boolean | body |  | A return value of `true` indicates that the request succeeded. A value of `false` indicates that the request failed. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |

Errors: [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidStateTransitionException`](shapes-1.md#invalidstatetransitionexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `EnableSharingWithAwsOrganization`

- Enables resource sharing within your organization in Organizations. This operation creates a service-linked role called `AWSServiceRoleForResourceAccessManager` that has the IAM managed policy named AWSResourceAccessManagerServiceRolePolicy attached. This role permits RAM to retrieve information about the organization and its structure. This lets you share resources with all of the accounts in the calling account's organization by specifying the organization ID, or all of the accounts in an organizational unit (OU) by specifying the OU ID. Until you enable sharing within the organization, you can specify only individual Amazon Web Services accounts, or for supported resource types, IAM roles and users.<br>You must call this operation from an IAM role or user in the organization's management account.
- HTTP: `POST /enablesharingwithawsorganization` (success 200)
- CLI: `aws ram enable-sharing-with-aws-organization`
- boto3: `enable_sharing_with_aws_organization` (client `ram`)
- IAM actions: `ram:EnableSharingWithAwsOrganization`

Request (`EnableSharingWithAwsOrganizationRequest`):

(no members)

Response (`EnableSharingWithAwsOrganizationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `returnValue` | boolean | body |  | A return value of `true` indicates that the request succeeded. A value of `false` indicates that the request failed. |

Errors: [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetPermission`

- Retrieves the contents of a managed permission in JSON format.<br>If the permission has template parameters, you can include the `permissionTemplateParameters` parameter in your request. The operation then renders the returned policy with the specified values in place of the template parameter placeholders. If you omit `permissionTemplateParameters`, the operation returns the raw policy template with `@{parameterName}` placeholders unchanged.
- HTTP: `POST /getpermission` (success 200)
- CLI: `aws ram get-permission`
- boto3: `get_permission` (client `ram`)
- IAM actions: `ram:GetPermission`

Request (`GetPermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `permissionArn` | string | body | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the permission whose contents you want to retrieve. To find the ARN for a permission, use either the ListPermissions operation or go to the [Permissions library](https://console.aws.amazon.com/ram/home#Permissions:) page in the RAM console and then choose the name of the permission. The ARN is displayed on the detail page. |
| `permissionVersion` | integer | body | no |  | Specifies the version number of the RAM permission to retrieve. If you don't specify this parameter, the operation retrieves the default version.<br>To see the list of available versions, use ListPermissionVersions. |
| `permissionTemplateParameters` | list<[PermissionTemplateParameterInput](shapes-1.md#permissiontemplateparameterinput)> | body | no |  | Specifies the template parameter values to use when rendering the permission's policy template. Each entry supplies a parameter name and its values. When you provide this parameter, the response contains the rendered policy with the specified values in place of the template parameter placeholders.<br>For `STRING` type parameters, provide a single value. For `STRING_LIST` type parameters, provide one or more values.<br>You can specify this parameter only for permissions that declare template parameters. You must provide values for all parameters declared in the permission template. |

Response (`GetPermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `permission` | [ResourceSharePermissionDetail](shapes-1.md#resourcesharepermissiondetail) | body |  | An object with details about the permission. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `GetResourcePolicies`

- Retrieves the resource policies for the specified resources that you own and have shared.<br>Note:<br>Always check the `NextToken` response parameter for a `null` value when calling a paginated operation. These operations can occasionally return an empty set of results even when there are more results available. The `NextToken` response parameter value is `null` only when there are no more results to display.
- HTTP: `POST /getresourcepolicies` (success 200)
- CLI: `aws ram get-resource-policies`
- boto3: `get_resource_policies` (client `ram`)
- IAM actions: `ram:GetResourcePolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetResourcePoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArns` | list<string> | body | yes |  | Specifies the [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resources whose policies you want to retrieve. |
| `principal` | string | body | no |  | Specifies the principal. |
| `nextToken` | string | body | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | body | no | range 1..500 | Specifies the total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |

Response (`GetResourcePoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policies` | list<string> | body |  | An array of resource policy documents in JSON format. |
| `nextToken` | string | body |  | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`ResourceArnNotFoundException`](shapes-1.md#resourcearnnotfoundexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetResourceShareAssociations`

- Retrieves the lists of resources and principals that associated for resource shares that you own.<br>Note:<br>Always check the `NextToken` response parameter for a `null` value when calling a paginated operation. These operations can occasionally return an empty set of results even when there are more results available. The `NextToken` response parameter value is `null` only when there are no more results to display.
- HTTP: `POST /getresourceshareassociations` (success 200)
- CLI: `aws ram get-resource-share-associations`
- boto3: `get_resource_share_associations` (client `ram`)
- IAM actions: `ram:GetResourceShareAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetResourceShareAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `associationType` | [ResourceShareAssociationType](shapes-1.md#resourceshareassociationtype) | body | yes |  | Specifies whether you want to retrieve the associations that involve a specified resource or principal.<br>- `PRINCIPAL` – list the principals whose associations you want to see.<br>- `RESOURCE` – list the resources whose associations you want to see. |
| `resourceShareArns` | list<string> | body | no |  | Specifies a list of [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share whose associations you want to retrieve. |
| `resourceArn` | string | body | no |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of a resource whose resource shares you want to retrieve.<br>You cannot specify this parameter if the association type is `PRINCIPAL`. |
| `principal` | string | body | no |  | Specifies the ID of the principal whose resource shares you want to retrieve. This can be an Amazon Web Services account ID, an organization ID, an organizational unit ID, or the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of an individual IAM role or user.<br>You cannot specify this parameter if the association type is `RESOURCE`. |
| `associationStatus` | [ResourceShareAssociationStatus](shapes-1.md#resourceshareassociationstatus) | body | no |  | Specifies that you want to retrieve only associations that have this status. |
| `nextToken` | string | body | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | body | no | range 1..500 | Specifies the total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |

Response (`GetResourceShareAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceShareAssociations` | list<[ResourceShareAssociation](shapes-1.md#resourceshareassociation)> | body |  | An array of objects that contain the details about the associations. |
| `nextToken` | string | body |  | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `GetResourceShareInvitations`

- Retrieves details about invitations that you have received for resource shares.<br>Note:<br>Always check the `NextToken` response parameter for a `null` value when calling a paginated operation. These operations can occasionally return an empty set of results even when there are more results available. The `NextToken` response parameter value is `null` only when there are no more results to display.
- HTTP: `POST /getresourceshareinvitations` (success 200)
- CLI: `aws ram get-resource-share-invitations`
- boto3: `get_resource_share_invitations` (client `ram`)
- IAM actions: `ram:GetResourceShareInvitations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetResourceShareInvitationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareInvitationArns` | list<string> | body | no |  | Specifies the [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share invitations you want information about. |
| `resourceShareArns` | list<string> | body | no |  | Specifies that you want details about invitations only for the resource shares described by this list of [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) |
| `nextToken` | string | body | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | body | no | range 1..500 | Specifies the total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |

Response (`GetResourceShareInvitationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceShareInvitations` | list<[ResourceShareInvitation](shapes-1.md#resourceshareinvitation)> | body |  | An array of objects that contain the details about the invitations. |
| `nextToken` | string | body |  | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`ResourceShareInvitationArnNotFoundException`](shapes-1.md#resourceshareinvitationarnnotfoundexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `GetResourceShares`

- Retrieves details about the resource shares that you own or that are shared with you.<br>Note:<br>Always check the `NextToken` response parameter for a `null` value when calling a paginated operation. These operations can occasionally return an empty set of results even when there are more results available. The `NextToken` response parameter value is `null` only when there are no more results to display.
- HTTP: `POST /getresourceshares` (success 200)
- CLI: `aws ram get-resource-shares`
- boto3: `get_resource_shares` (client `ram`)
- IAM actions: `ram:GetResourceShares`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetResourceSharesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareArns` | list<string> | body | no |  | Specifies the [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of individual resource shares that you want information about. |
| `resourceShareStatus` | [ResourceShareStatus](shapes-1.md#resourcesharestatus) | body | no |  | Specifies that you want to retrieve details of only those resource shares that have this status. |
| `resourceOwner` | [ResourceOwner](shapes-1.md#resourceowner) | body | yes |  | Specifies that you want to retrieve details of only those resource shares that match the following:<br>- `SELF` – resource shares that your account shares with other accounts<br>- `OTHER-ACCOUNTS` – resource shares that other accounts share with your account |
| `name` | string | body | no |  | Specifies the name of an individual resource share that you want to retrieve details about. |
| `tagFilters` | list<[TagFilter](shapes-1.md#tagfilter)> | body | no |  | Specifies that you want to retrieve details of only those resource shares that match the specified tag keys and values. |
| `nextToken` | string | body | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | body | no | range 1..500 | Specifies the total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `permissionArn` | string | body | no |  | Specifies that you want to retrieve details of only those resource shares that use the managed permission with this [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `permissionVersion` | integer | body | no |  | Specifies that you want to retrieve details for only those resource shares that use the specified version of the managed permission. |

Response (`GetResourceSharesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceShares` | list<[ResourceShare](shapes-1.md#resourceshare)> | body |  | An array of objects that contain the information about the resource shares. |
| `nextToken` | string | body |  | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `ListPendingInvitationResources`

- Lists the resources in a resource share that is shared with you but for which the invitation is still `PENDING`. That means that you haven't accepted or rejected the invitation and the invitation hasn't expired.<br>Note:<br>Always check the `NextToken` response parameter for a `null` value when calling a paginated operation. These operations can occasionally return an empty set of results even when there are more results available. The `NextToken` response parameter value is `null` only when there are no more results to display.
- HTTP: `POST /listpendinginvitationresources` (success 200)
- CLI: `aws ram list-pending-invitation-resources`
- boto3: `list_pending_invitation_resources` (client `ram`)
- IAM actions: `ram:ListPendingInvitationResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListPendingInvitationResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareInvitationArn` | string | body | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the invitation. You can use GetResourceShareInvitations to find the ARN of the invitation. |
| `nextToken` | string | body | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | body | no | range 1..500 | Specifies the total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `resourceRegionScope` | [ResourceRegionScopeFilter](shapes-1.md#resourceregionscopefilter) | body | no |  | Specifies that you want the results to include only resources that have the specified scope.<br>- `ALL` – the results include both global and regional resources or resource types.<br>- `GLOBAL` – the results include only global resources or resource types.<br>- `REGIONAL` – the results include only regional resources or resource types.<br>The default value is `ALL`. |

Response (`ListPendingInvitationResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resources` | list<[Resource](shapes-1.md#resource)> | body |  | An array of objects that contain the information about the resources included the specified resource share. |
| `nextToken` | string | body |  | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`ResourceShareInvitationAlreadyRejectedException`](shapes-1.md#resourceshareinvitationalreadyrejectedexception), [`ResourceShareInvitationArnNotFoundException`](shapes-1.md#resourceshareinvitationarnnotfoundexception), [`ResourceShareInvitationExpiredException`](shapes-1.md#resourceshareinvitationexpiredexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListPermissionAssociations`

- Lists information about the managed permission and its associations to any resource shares that use this managed permission. This lets you see which resource shares use which versions of the specified managed permission.<br>Note:<br>Always check the `NextToken` response parameter for a `null` value when calling a paginated operation. These operations can occasionally return an empty set of results even when there are more results available. The `NextToken` response parameter value is `null` only when there are no more results to display.
- HTTP: `POST /listpermissionassociations` (success 200)
- CLI: `aws ram list-permission-associations`
- boto3: `list_permission_associations` (client `ram`)
- IAM actions: `ram:ListPermissionAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListPermissionAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `permissionArn` | string | body | no |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the managed permission. |
| `permissionVersion` | integer | body | no |  | Specifies that you want to list only those associations with resource shares that use this version of the managed permission. If you don't provide a value for this parameter, then the operation returns information about associations with resource shares that use any version of the managed permission. |
| `associationStatus` | [ResourceShareAssociationStatus](shapes-1.md#resourceshareassociationstatus) | body | no |  | Specifies that you want to list only those associations with resource shares that match this status. |
| `resourceType` | string | body | no |  | Specifies that you want to list only those associations with resource shares that include at least one resource of this resource type. |
| `featureSet` | [PermissionFeatureSet](shapes-1.md#permissionfeatureset) | body | no |  | Specifies that you want to list only those associations with resource shares that have a `featureSet` with this value. |
| `defaultVersion` | boolean | body | no |  | When `true`, specifies that you want to list only those associations with resource shares that use the default version of the specified managed permission.<br>When `false` (the default value), lists associations with resource shares that use any version of the specified managed permission. |
| `resourceOwner` | [ResourceOwner](shapes-1.md#resourceowner) | body | no |  | Specifies that you want to list only those associations with resource shares owned by a specific entity:<br>- `SELF` – returns only associations with resource shares owned by the calling account.<br>- `OTHER-ACCOUNTS` – returns only associations with resource shares owned by other Amazon Web Services accounts.<br>If you don't specify this parameter, the default is `SELF`. |
| `resourceShareArn` | string | body | no |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share for which you want to retrieve permission associations. |
| `nextToken` | string | body | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | body | no | range 1..500 | Specifies the total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |

Response (`ListPermissionAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `permissions` | list<[AssociatedPermission](shapes-1.md#associatedpermission)> | body |  | A structure with information about this customer managed permission. |
| `nextToken` | string | body |  | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListPermissionVersions`

- Lists the available versions of the specified RAM permission.<br>Note:<br>Always check the `NextToken` response parameter for a `null` value when calling a paginated operation. These operations can occasionally return an empty set of results even when there are more results available. The `NextToken` response parameter value is `null` only when there are no more results to display.
- HTTP: `POST /listpermissionversions` (success 200)
- CLI: `aws ram list-permission-versions`
- boto3: `list_permission_versions` (client `ram`)
- IAM actions: `ram:ListPermissionVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListPermissionVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `permissionArn` | string | body | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the RAM permission whose versions you want to list. You can use the `permissionVersion` parameter on the AssociateResourceSharePermission operation to specify a non-default version to attach. |
| `nextToken` | string | body | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | body | no | range 1..500 | Specifies the total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |

Response (`ListPermissionVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `permissions` | list<[ResourceSharePermissionSummary](shapes-1.md#resourcesharepermissionsummary)> | body |  | An array of objects that contain details for each of the available versions. |
| `nextToken` | string | body |  | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `ListPermissions`

- Retrieves a list of available RAM permissions that you can use for the supported resource types.<br>Note:<br>Always check the `NextToken` response parameter for a `null` value when calling a paginated operation. These operations can occasionally return an empty set of results even when there are more results available. The `NextToken` response parameter value is `null` only when there are no more results to display.
- HTTP: `POST /listpermissions` (success 200)
- CLI: `aws ram list-permissions`
- boto3: `list_permissions` (client `ram`)
- IAM actions: `ram:ListPermissions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceType` | string | body | no |  | Specifies that you want to list only those permissions that apply to the specified resource type. This parameter is not case sensitive.<br>For example, to list only permissions that apply to Amazon EC2 subnets, specify `ec2:subnet`. You can use the ListResourceTypes operation to get the specific string required. |
| `resourceOwner` | [ResourceOwner](shapes-1.md#resourceowner) | body | no |  | Specifies that you want to list only permissions owned by a specific entity:<br>- `SELF` – returns only permissions owned by the calling account.<br>- `OTHER-ACCOUNTS` – returns only permissions shared with the calling account by other accounts. |
| `nextToken` | string | body | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | body | no | range 1..500 | Specifies the total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `permissionType` | [PermissionTypeFilter](shapes-1.md#permissiontypefilter) | body | no |  | Specifies that you want to list only permissions of this type:<br>- `AWS` – returns only Amazon Web Services managed permissions.<br>- `LOCAL` – returns only customer managed permissions<br>- `ALL` – returns both Amazon Web Services managed permissions and customer managed permissions.<br>If you don't specify this parameter, the default is `All`. |
| `permissionStatus` | [PermissionStatus](shapes-1.md#permissionstatus) | body | no |  | Specifies that you want to filter the results to include only permissions with the specified status. For example, use `ATTACHABLE` to list only permissions that can be associated with resource shares, or `DEPRECATED` to list only deprecated permissions. |

Response (`ListPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `permissions` | list<[ResourceSharePermissionSummary](shapes-1.md#resourcesharepermissionsummary)> | body |  | An array of objects with information about the permissions. |
| `nextToken` | string | body |  | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListPrincipals`

- Lists the principals that you are sharing resources with or that are sharing resources with you.<br>Note:<br>Always check the `NextToken` response parameter for a `null` value when calling a paginated operation. These operations can occasionally return an empty set of results even when there are more results available. The `NextToken` response parameter value is `null` only when there are no more results to display.
- HTTP: `POST /listprincipals` (success 200)
- CLI: `aws ram list-principals`
- boto3: `list_principals` (client `ram`)
- IAM actions: `ram:ListPrincipals`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListPrincipalsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceOwner` | [ResourceOwner](shapes-1.md#resourceowner) | body | yes |  | Specifies that you want to list information for only resource shares that match the following:<br>- `SELF` – principals that your account is sharing resources with<br>- `OTHER-ACCOUNTS` – principals that are sharing resources with your account |
| `resourceArn` | string | body | no |  | Specifies that you want to list principal information for the resource share with the specified [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `principals` | list<string> | body | no |  | Specifies that you want to list information for only the listed principals.<br>You can include the following values:<br>- An Amazon Web Services account ID, for example: `123456789012`<br>- An [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of an organization in Organizations, for example: `organizations::123456789012:organization/o-exampleorgid`<br>- An ARN of an organizational unit (OU) in Organizations, for example: `organizations::123456789012:ou/o-exampleorgid/ou-examplerootid-exampleouid123`<br>- An ARN of an IAM role, for example: `iam::123456789012:role/rolename`<br>- An ARN of an IAM user, for example: `iam::123456789012user/username`<br>- A service principal name, for example: `service-id.amazonaws.com`<br>Note:<br>Not all resource types can be shared with IAM roles and users. For more information, see [Sharing with IAM roles and users](https://docs.aws.amazon.com/ram/latest/userguide/permissions.html#permissions-rbp-supported-resource-types) in the Resource Access Manager User Guide. |
| `resourceType` | string | body | no |  | Specifies that you want to list information for only principals associated with resource shares that include the specified resource type.<br>For a list of valid values, query the ListResourceTypes operation. |
| `resourceShareArns` | list<string> | body | no |  | Specifies that you want to list information for only principals associated with the resource shares specified by a list the [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `nextToken` | string | body | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | body | no | range 1..500 | Specifies the total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |

Response (`ListPrincipalsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `principals` | list<[Principal](shapes-1.md#principal)> | body |  | An array of objects that contain the details about the principals. |
| `nextToken` | string | body |  | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `ListReplacePermissionAssociationsWork`

- Retrieves the current status of the asynchronous tasks performed by RAM when you perform the ReplacePermissionAssociationsWork operation.<br>Note:<br>Always check the `NextToken` response parameter for a `null` value when calling a paginated operation. These operations can occasionally return an empty set of results even when there are more results available. The `NextToken` response parameter value is `null` only when there are no more results to display.
- HTTP: `POST /listreplacepermissionassociationswork` (success 200)
- CLI: `aws ram list-replace-permission-associations-work`
- boto3: `list_replace_permission_associations_work` (client `ram`)
- IAM actions: `ram:ListReplacePermissionAssociationsWork`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListReplacePermissionAssociationsWorkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workIds` | list<string> | body | no |  | A list of IDs. These values come from the `id`field of the `replacePermissionAssociationsWork`structure returned by the ReplacePermissionAssociations operation. |
| `status` | [ReplacePermissionAssociationsWorkStatus](shapes-1.md#replacepermissionassociationsworkstatus) | body | no |  | Specifies that you want to see only the details about requests with a status that matches this value. |
| `nextToken` | string | body | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | body | no | range 1..500 | Specifies the total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |

Response (`ListReplacePermissionAssociationsWorkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `replacePermissionAssociationsWorks` | list<[ReplacePermissionAssociationsWork](shapes-1.md#replacepermissionassociationswork)> | body |  | An array of data structures that provide details of the matching work IDs. |
| `nextToken` | string | body |  | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListResourceSharePermissions`

- Lists the RAM permissions that are associated with a resource share.<br>Note:<br>Always check the `NextToken` response parameter for a `null` value when calling a paginated operation. These operations can occasionally return an empty set of results even when there are more results available. The `NextToken` response parameter value is `null` only when there are no more results to display.
- HTTP: `POST /listresourcesharepermissions` (success 200)
- CLI: `aws ram list-resource-share-permissions`
- boto3: `list_resource_share_permissions` (client `ram`)
- IAM actions: `ram:ListResourceSharePermissions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListResourceSharePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareArn` | string | body | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share for which you want to retrieve the associated permissions. |
| `nextToken` | string | body | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | body | no | range 1..500 | Specifies the total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |

Response (`ListResourceSharePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `permissions` | list<[ResourceSharePermissionSummary](shapes-1.md#resourcesharepermissionsummary)> | body |  | An array of objects that describe the permissions associated with the resource share. |
| `nextToken` | string | body |  | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `ListResourceTypes`

- Lists the resource types that can be shared by RAM.
- HTTP: `POST /listresourcetypes` (success 200)
- CLI: `aws ram list-resource-types`
- boto3: `list_resource_types` (client `ram`)
- IAM actions: `ram:ListResourceTypes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListResourceTypesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | body | no | range 1..500 | Specifies the total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `resourceRegionScope` | [ResourceRegionScopeFilter](shapes-1.md#resourceregionscopefilter) | body | no |  | Specifies that you want the results to include only resources that have the specified scope.<br>- `ALL` – the results include both global and regional resources or resource types.<br>- `GLOBAL` – the results include only global resources or resource types.<br>- `REGIONAL` – the results include only regional resources or resource types.<br>The default value is `ALL`. |

Response (`ListResourceTypesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceTypes` | list<[ServiceNameAndResourceType](shapes-1.md#servicenameandresourcetype)> | body |  | An array of objects that contain information about the resource types that can be shared using RAM. |
| `nextToken` | string | body |  | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListResources`

- Lists the resources that you added to a resource share or the resources that are shared with you.<br>Note:<br>Always check the `NextToken` response parameter for a `null` value when calling a paginated operation. These operations can occasionally return an empty set of results even when there are more results available. The `NextToken` response parameter value is `null` only when there are no more results to display.
- HTTP: `POST /listresources` (success 200)
- CLI: `aws ram list-resources`
- boto3: `list_resources` (client `ram`)
- IAM actions: `ram:ListResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceOwner` | [ResourceOwner](shapes-1.md#resourceowner) | body | yes |  | Specifies that you want to list only the resource shares that match the following:<br>- `SELF` – resources that your account shares with other accounts<br>- `OTHER-ACCOUNTS` – resources that other accounts share with your account |
| `principal` | string | body | no |  | Specifies that you want to list only the resource shares that are associated with the specified principal. |
| `resourceType` | string | body | no |  | Specifies that you want to list only the resource shares that include resources of the specified resource type.<br>For valid values, query the ListResourceTypes operation. |
| `resourceArns` | list<string> | body | no |  | Specifies that you want to list only the resource shares that include resources with the specified [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `resourceShareArns` | list<string> | body | no |  | Specifies that you want to list only resources in the resource shares identified by the specified [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `nextToken` | string | body | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | body | no | range 1..500 | Specifies the total number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value that is specific to the operation. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next part of the results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `resourceRegionScope` | [ResourceRegionScopeFilter](shapes-1.md#resourceregionscopefilter) | body | no |  | Specifies that you want the results to include only resources that have the specified scope.<br>- `ALL` – the results include both global and regional resources or resource types.<br>- `GLOBAL` – the results include only global resources or resource types.<br>- `REGIONAL` – the results include only regional resources or resource types.<br>The default value is `ALL`. |

Response (`ListResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resources` | list<[Resource](shapes-1.md#resource)> | body |  | An array of objects that contain information about the resources. |
| `nextToken` | string | body |  | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidResourceTypeException`](shapes-1.md#invalidresourcetypeexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `ListSourceAssociations`

- Lists source associations for resource shares. Source associations control which sources can be used with service principals in resource shares. This operation provides visibility into source associations for resource share owners.<br>You can filter the results by resource share Amazon Resource Name (ARN), source ID, source type, or association status. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /listsourceassociations` (success 200)
- CLI: `aws ram list-source-associations`
- boto3: `list_source_associations` (client `ram`)
- IAM actions: `ram:ListSourceAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `sourceAssociations`, pageSize `maxResults`

Request (`ListSourceAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareArns` | list<string> | body | no |  | The Amazon Resource Names (ARNs) of the resource shares for which you want to retrieve source associations. |
| `sourceId` | string | body | no |  | The identifier of the source for which you want to retrieve associations. This can be an account ID, Amazon Resource Name (ARN), organization ID, or organization path. |
| `sourceType` | string | body | no |  | The type of source for which you want to retrieve associations. |
| `associationStatus` | [ResourceShareAssociationStatus](shapes-1.md#resourceshareassociationstatus) | body | no |  | The status of the source associations that you want to retrieve. |
| `nextToken` | string | body | no |  | The pagination token that indicates the next set of results to retrieve. |
| `maxResults` | integer | body | no | range 1..500 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |

Response (`ListSourceAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sourceAssociations` | list<[AssociatedSource](shapes-1.md#associatedsource)> | body |  | Information about the source associations. |
| `nextToken` | string | body |  | The pagination token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `PromotePermissionCreatedFromPolicy`

- When you attach a resource-based policy to a resource, RAM automatically creates a resource share of `featureSet`=`CREATED_FROM_POLICY` with a managed permission that has the same IAM permissions as the original resource-based policy. However, this type of managed permission is visible to only the resource share owner, and the associated resource share can't be modified by using RAM.<br>This operation creates a separate, fully manageable customer managed permission that has the same IAM permissions as the original resource-based policy. You can associate this customer managed permission to any resource shares.<br>Before you use PromoteResourceShareCreatedFromPolicy, you should first run this operation to ensure that you have an appropriate customer managed permission that can be associated with the promoted resource share.<br>Note:<br>- The original `CREATED_FROM_POLICY` policy isn't deleted, and resource shares using that original policy aren't automatically updated.<br>- You can't modify a `CREATED_FROM_POLICY` resource share so you can't associate the new customer managed permission by using `ReplacePermsissionAssociations`. However, if you use PromoteResourceShareCreatedFromPolicy, that operation automatically associates the fully manageable customer managed permission to the newly promoted `STANDARD` resource share.<br>- After you promote a resource share, if the original `CREATED_FROM_POLICY` managed permission has no other associations to A resource share, then RAM automatically deletes it.
- HTTP: `POST /promotepermissioncreatedfrompolicy` (success 200)
- CLI: `aws ram promote-permission-created-from-policy`
- boto3: `promote_permission_created_from_policy` (client `ram`)
- IAM actions: `ram:PromotePermissionCreatedFromPolicy`

Request (`PromotePermissionCreatedFromPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `permissionArn` | string | body | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the `CREATED_FROM_POLICY` permission that you want to promote. You can get this [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) by calling the ListResourceSharePermissions operation. |
| `name` | string | body | yes |  | Specifies a name for the promoted customer managed permission. |
| `clientToken` | string | body | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |

Response (`PromotePermissionCreatedFromPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `permission` | [ResourceSharePermissionSummary](shapes-1.md#resourcesharepermissionsummary) | body |  | The details of the promoted customer managed permission, including its [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html), version, and status. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidPolicyException`](shapes-1.md#invalidpolicyexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `PromoteResourceShareCreatedFromPolicy`

- When you attach a resource-based policy to a resource, RAM automatically creates a resource share of `featureSet`=`CREATED_FROM_POLICY` with a managed permission that has the same IAM permissions as the original resource-based policy. However, this type of managed permission is visible to only the resource share owner, and the associated resource share can't be modified by using RAM.<br>This operation promotes the resource share to a `STANDARD` resource share that is fully manageable in RAM. When you promote a resource share, you can then manage the resource share in RAM and it becomes visible to all of the principals you shared it with.<br>Important:<br>Before you perform this operation, you should first run PromotePermissionCreatedFromPolicyto ensure that you have an appropriate customer managed permission that can be associated with this resource share after its is promoted. If this operation can't find a managed permission that exactly matches the existing `CREATED_FROM_POLICY` permission, then this operation fails.
- HTTP: `POST /promoteresourcesharecreatedfrompolicy` (success 200)
- CLI: `aws ram promote-resource-share-created-from-policy`
- boto3: `promote_resource_share_created_from_policy` (client `ram`)
- IAM actions: `ram:PromoteResourceShareCreatedFromPolicy`

Request (`PromoteResourceShareCreatedFromPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareArn` | string | query `resourceShareArn` | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share to promote. |

Response (`PromoteResourceShareCreatedFromPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `returnValue` | boolean | body |  | A return value of `true` indicates that the request succeeded. A value of `false` indicates that the request failed. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidStateTransitionException`](shapes-1.md#invalidstatetransitionexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ResourceShareLimitExceededException`](shapes-1.md#resourcesharelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception), [`UnmatchedPolicyPermissionException`](shapes-1.md#unmatchedpolicypermissionexception)

### `RejectResourceShareInvitation`

- Rejects an invitation to a resource share from another Amazon Web Services account.
- HTTP: `POST /rejectresourceshareinvitation` (success 200)
- CLI: `aws ram reject-resource-share-invitation`
- boto3: `reject_resource_share_invitation` (client `ram`)
- IAM actions: `ram:RejectResourceShareInvitation`

Request (`RejectResourceShareInvitationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareInvitationArn` | string | body | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the invitation that you want to reject. |
| `clientToken` | string | body | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |

Response (`RejectResourceShareInvitationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceShareInvitation` | [ResourceShareInvitation](shapes-1.md#resourceshareinvitation) | body |  | An object that contains the details about the rejected invitation. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ResourceShareInvitationAlreadyAcceptedException`](shapes-1.md#resourceshareinvitationalreadyacceptedexception), [`ResourceShareInvitationAlreadyRejectedException`](shapes-1.md#resourceshareinvitationalreadyrejectedexception), [`ResourceShareInvitationArnNotFoundException`](shapes-1.md#resourceshareinvitationarnnotfoundexception), [`ResourceShareInvitationExpiredException`](shapes-1.md#resourceshareinvitationexpiredexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ReplacePermissionAssociations`

- Updates all resource shares that use a managed permission to a different managed permission. This operation always applies the default version of the target managed permission. You can optionally specify that the update applies to only resource shares that currently use a specified version. This enables you to update to the latest version, without changing the which managed permission is used.<br>You can use this operation to update all of your resource shares to use the current default version of the permission by specifying the same value for the `fromPermissionArn` and `toPermissionArn` parameters.<br>You can use the optional `fromPermissionVersion` parameter to update only those resources that use a specified version of the managed permission to the new managed permission.<br>Important:<br>To successfully perform this operation, you must have permission to update the resource-based policy on all affected resource types.
- HTTP: `POST /replacepermissionassociations` (success 200)
- CLI: `aws ram replace-permission-associations`
- boto3: `replace_permission_associations` (client `ram`)
- IAM actions: `ram:ReplacePermissionAssociations`

Request (`ReplacePermissionAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `fromPermissionArn` | string | body | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the managed permission that you want to replace. |
| `fromPermissionVersion` | integer | body | no |  | Specifies that you want to updated the permissions for only those resource shares that use the specified version of the managed permission. |
| `toPermissionArn` | string | body | yes |  | Specifies the ARN of the managed permission that you want to associate with resource shares in place of the one specified by `fromPerssionArn` and `fromPermissionVersion`.<br>The operation always associates the version that is currently the default for the specified managed permission. |
| `permissionTemplateParameters` | list<[PermissionTemplateParameterInput](shapes-1.md#permissiontemplateparameterinput)> | body | no |  | Specifies the template parameter values to apply when replacing the permission. You must provide values for all parameters declared in the target permission template. This parameter is required only if the target permission (`toPermissionArn`) has template parameters. |
| `clientToken` | string | body | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |

Response (`ReplacePermissionAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `replacePermissionAssociationsWork` | [ReplacePermissionAssociationsWork](shapes-1.md#replacepermissionassociationswork) | body |  | Specifies a data structure that you can use to track the asynchronous tasks that RAM performs to complete this operation. You can use the ListReplacePermissionAssociationsWork operation and pass the `id` value returned in this structure. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `SetDefaultPermissionVersion`

- Designates the specified version number as the default version for the specified customer managed permission. New resource shares automatically use this new default permission. Existing resource shares continue to use their original permission version, but you can use ReplacePermissionAssociations to update them.
- HTTP: `POST /setdefaultpermissionversion` (success 200)
- CLI: `aws ram set-default-permission-version`
- boto3: `set_default_permission_version` (client `ram`)
- IAM actions: `ram:SetDefaultPermissionVersion`

Request (`SetDefaultPermissionVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `permissionArn` | string | body | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the customer managed permission whose default version you want to change. |
| `permissionVersion` | integer | body | yes |  | Specifies the version number that you want to designate as the default for customer managed permission. To see a list of all available version numbers, use ListPermissionVersions. |
| `clientToken` | string | body | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |

Response (`SetDefaultPermissionVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `returnValue` | boolean | body |  | A boolean value that indicates whether the operation was successful. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `TagResource`

- Adds the specified tag keys and values to a resource share or managed permission. If you choose a resource share, the tags are attached to only the resource share, not to the resources that are in the resource share.<br>The tags on a managed permission are the same for all versions of the managed permission.
- HTTP: `POST /tagresource` (success 200)
- CLI: `aws ram tag-resource`
- boto3: `tag_resource` (client `ram`)
- IAM actions: `ram:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareArn` | string | body | no |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share that you want to add tags to. You must specify either `resourceShareArn`, or `resourceArn`, but not both. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | yes |  | A list of one or more tag key and value pairs. The tag key must be present and not be an empty string. The tag value must be present but can be an empty string. |
| `resourceArn` | string | body | no |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the managed permission that you want to add tags to. You must specify either `resourceArn`, or `resourceShareArn`, but not both. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`ResourceArnNotFoundException`](shapes-1.md#resourcearnnotfoundexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TagLimitExceededException`](shapes-1.md#taglimitexceededexception), [`TagPolicyViolationException`](shapes-1.md#tagpolicyviolationexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `UntagResource`

- Removes the specified tag key and value pairs from the specified resource share or managed permission.
- HTTP: `POST /untagresource` (success 200)
- CLI: `aws ram untag-resource`
- boto3: `untag_resource` (client `ram`)
- IAM actions: `ram:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareArn` | string | body | no |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share that you want to remove tags from. The tags are removed from the resource share, not the resources in the resource share. You must specify either `resourceShareArn`, or `resourceArn`, but not both. |
| `tagKeys` | list<string> | body | yes |  | Specifies a list of one or more tag keys that you want to remove. |
| `resourceArn` | string | body | no |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the managed permission that you want to remove tags from. You must specify either `resourceArn`, or `resourceShareArn`, but not both. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `UpdatePermission`

- Updates the status of the specified customer managed permission.<br>Setting the status to `DEPRECATED` prevents new resource share associations. Setting it to `ATTACHABLE` restores a previously deprecated permission. Existing resource shares that use the permission continue to function.
- HTTP: `POST /updatepermission` (success 200)
- CLI: `aws ram update-permission`
- boto3: `update_permission` (client `ram`)
- IAM actions: `ram:UpdatePermission`

Request (`UpdatePermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `permissionArn` | string | body | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the customer managed permission that you want to update. |
| `status` | [UpdatePermissionStatus](shapes-1.md#updatepermissionstatus) | body | yes |  | Specifies the new status for the permission. This can be one of the following values:<br>- `ATTACHABLE` – Restores a previously deprecated permission so it can be associated with resource shares again.<br>- `DEPRECATED` – Deprecates the permission so it can no longer be associated with new resource shares. |
| `clientToken` | string | body | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |

Response (`UpdatePermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |
| `permissionStatus` | [UpdatePermissionStatus](shapes-1.md#updatepermissionstatus) | body |  | The updated status of the permission. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`PermissionLimitExceededException`](shapes-1.md#permissionlimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

Example from the model (`smithy.api#examples` of `UpdatePermission`, lines 6819-6829 of the model file, verbatim): Deprecate a managed permission

```json
          {
            "title": "Deprecate a managed permission",
            "documentation": "Deprecates a customer managed permission so it can no longer be associated with new resource shares.",
            "input": {
              "permissionArn": "arn:aws:ram:us-east-1:123456789012:permission/AnyCompanyImageBuilderPermission",
              "status": "DEPRECATED"
            },
            "output": {
              "permissionStatus": "DEPRECATED"
            }
          }
```

### `UpdateResourceShare`

- Modifies some of the properties of the specified resource share.
- HTTP: `POST /updateresourceshare` (success 200)
- CLI: `aws ram update-resource-share`
- boto3: `update_resource_share` (client `ram`)
- IAM actions: `ram:UpdateResourceShare`

Request (`UpdateResourceShareRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceShareArn` | string | body | yes |  | Specifies the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share that you want to modify. |
| `name` | string | body | no |  | If specified, the new name that you want to attach to the resource share. |
| `allowExternalPrincipals` | boolean | body | no |  | Specifies whether principals outside your organization in Organizations can be associated with a resource share. |
| `clientToken` | string | body | no |  | Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `IdempotentParameterMismatch` error. |

Response (`UpdateResourceShareResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceShare` | [ResourceShare](shapes-1.md#resourceshare) | body |  | Information about the resource share. |
| `clientToken` | string | body |  | The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the `clientToken` request parameter of that later call. All other parameters must also have the same values that you used in the first call. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidClientTokenException`](shapes-1.md#invalidclienttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MalformedArnException`](shapes-1.md#malformedarnexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ram/service/2018-01-04/ram-2018-01-04.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `ListPermissions`: the model description of `permissionStatus` says "Specifies that you want to filter the results to include only permissions with the specified status. For example, use ATTACHABLE to list only permissions that can be associated with resource shares, or DEPRECATED to list only deprecated permissions." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the operation `UpdatePermission` says "Setting the status to DEPRECATED prevents new resource share associations. Setting it to ATTACHABLE restores a previously deprecated permission. Existing resource shares that use the permission continue to function." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: input members of the operation `UpdatePermission`: the model description of `status` says "ATTACHABLE – Restores a previously deprecated permission so it can be associated with resource shares again." and "DEPRECATED – Deprecates the permission so it can no longer be associated with new resource shares." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ram.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ram/2018-01-04/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ram/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
