---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ram/service/2018-01-04/ram-2018-01-04.json
---

# AWS Resource Access Manager data types (ram)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ram`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ram/service/2018-01-04/ram-2018-01-04.json#L5761-L5774 (shape `ResourceShareConfiguration`, lines 5761-5774 of the model file, verbatim):

```json
    "com.amazonaws.ram#ResourceShareConfiguration": {
      "type": "structure",
      "members": {
        "retainSharingOnAccountLeaveOrganization": {
          "target": "com.amazonaws.ram#Boolean",
          "traits": {
            "smithy.api#documentation": "<p>Specifies whether the consumer account retains access to the resource share after leaving the organization.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The configuration of the resource share</p>"
      }
    },
```

## Options / Props

### AssociatedPermission

- Kind: structure
- An object that describes a managed permission associated with a resource share.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the associated managed permission. |
| `permissionVersion` | string | no |  | The version of the permission currently associated with the resource share. |
| `defaultVersion` | boolean | no |  | Indicates whether the associated resource share is using the default version of the permission. |
| `resourceType` | string | no |  | The resource type to which this permission applies. |
| `status` | string | no |  | The current status of the association between the permission and the resource share. The following are the possible values:<br>- `ATTACHABLE` – This permission or version can be associated with resource shares.<br>- `UNATTACHABLE` – This permission or version can't currently be associated with resource shares.<br>- `DELETING` – This permission or version is in the process of being deleted.<br>- `DELETED` – This permission or version is deleted.<br>- `DEPRECATED` – The permission owner deprecated this permission. It can't be associated with new resource shares, but existing associations continue to function. |
| `featureSet` | [PermissionFeatureSet](shapes-1.md#permissionfeatureset) | no |  | Indicates what features are available for this resource share. This parameter can have one of the following values:<br>- STANDARD – A resource share that supports all functionality. These resource shares are visible to all principals you share the resource share with. You can modify these resource shares in RAM using the console or APIs. This resource share might have been created by RAM, or it might have been CREATED_FROM_POLICY and then promoted.<br>- CREATED_FROM_POLICY – The customer manually shared a resource by attaching a resource-based policy. That policy did not match any existing managed permissions, so RAM created this customer managed permission automatically on the customer's behalf based on the attached policy document. This type of resource share is visible only to the Amazon Web Services account that created it. You can't modify it in RAM unless you promote it. For more information, see PromoteResourceShareCreatedFromPolicy.<br>- PROMOTING_TO_STANDARD – This resource share was originally `CREATED_FROM_POLICY`, but the customer ran the PromoteResourceShareCreatedFromPolicy and that operation is still in progress. This value changes to `STANDARD` when complete. |
| `lastUpdatedTime` | timestamp | no |  | The date and time when the association between the permission and the resource share was last updated. |
| `resourceShareArn` | string | no |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of a resource share associated with this permission. |
| `permissionTemplateParameters` | list<[PermissionTemplateParameter](shapes-1.md#permissiontemplateparameter)> | no |  | The template parameter values provided when the permission was associated with this resource share. If the permission has no declared template parameters, this member doesn't appear in the response. |

### AssociatedSource

- Kind: structure
- Information about a source association in a resource share. Source associations control which sources can be used with service principals.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceShareArn` | string | no |  | The Amazon Resource Name (ARN) of the resource share that contains the source association. |
| `sourceId` | string | no |  | The identifier of the source. This can be an account ID, Amazon Resource Name (ARN), organization ID, or organization path. |
| `sourceType` | string | no |  | The type of source. |
| `status` | string | no |  | The current status of the source association. |
| `lastUpdatedTime` | timestamp | no |  | The date and time when the source association was last updated. |
| `creationTime` | timestamp | no |  | The date and time when the source association was created. |
| `statusMessage` | string | no |  | A message about the status of the source association. |

### IdempotentParameterMismatchException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the client token input parameter matched one that was used with a previous call to the operation, but at least one of the other input parameters is different from the previous call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InvalidClientTokenException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the specified client token isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InvalidMaxResultsException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the specified value for `MaxResults` isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the specified value for `NextToken` isn't valid. You must specify a value you received in the `NextToken` response of a previous call to this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- The operation failed because a parameter you specified isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InvalidPolicyException

- Kind: structure (error, client, HTTP 400)
- The operation failed because a policy you specified isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InvalidResourceTypeException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the specified resource type isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InvalidStateTransitionException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the requested operation isn't valid for the resource share in its current state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### MalformedArnException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the specified [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) has a format that isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### MalformedPolicyTemplateException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the policy template that you provided isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### MissingRequiredParameterException

- Kind: structure (error, client, HTTP 400)
- The operation failed because a required input parameter is missing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### OperationNotPermittedException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the requested operation isn't permitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### PermissionAlreadyExistsException

- Kind: structure (error, client, HTTP 409)
- The operation failed because a permission with the specified name already exists in the requested Amazon Web Services Region. Choose a different name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### PermissionArnAndTemplateParameters

- Kind: structure
- Contains a permission ARN and its associated template parameter values. The CreateResourceShare operation uses this structure when associating permissions that have template parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `permissionArn` | string | no |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the permission to associate with the resource share. |
| `permissionTemplateParameters` | list<[PermissionTemplateParameterInput](shapes-1.md#permissiontemplateparameterinput)> | no |  | The list of template parameter values to assign for this permission. You must provide values for all parameters declared in the permission template. |

### PermissionFeatureSet

- Kind: enum

| Value | Description |
|---|---|
| `CREATED_FROM_POLICY` |  |
| `PROMOTING_TO_STANDARD` |  |
| `STANDARD` |  |

### PermissionLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The operation failed because it would exceed the maximum number of permissions you can create in each Amazon Web Services Region. To view the limits for your Amazon Web Services account, see the [RAM page in the Service Quotas console](https://console.aws.amazon.com/servicequotas/home/services/ram/quotas).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### PermissionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ATTACHABLE` |  |
| `UNATTACHABLE` |  |
| `DELETING` |  |
| `DELETED` |  |
| `DEPRECATED` |  |

### PermissionTemplateParameter

- Kind: structure
- Contains the declaration of a template parameter for a customer managed permission. When returned in the context of a permission association, it also includes the values assigned to that parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the template parameter. |
| `type` | [PermissionTemplateParameterType](shapes-1.md#permissiontemplateparametertype) | no |  | The type of the template parameter. This can be one of the following values:<br>- `STRING` – A single string value.<br>- `STRING_LIST` – One or more string values. |
| `description` | string | no |  | A description of the template parameter. |
| `values` | list<string> | no |  | The values assigned to this template parameter in the context of a permission association. This field is present only when the parameter has been assigned values (for example, in the response from ListPermissionAssociations or ListResourceSharePermissions). |

### PermissionTemplateParameterDeclaration

- Kind: structure
- Describes a template parameter declaration for a customer managed permission. Each declaration defines a named placeholder that can be used in the permission's policy template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the template parameter. This name is used as the placeholder in the policy template using the syntax `@{parameterName}`. |
| `type` | [PermissionTemplateParameterType](shapes-1.md#permissiontemplateparametertype) | no |  | The type of the template parameter. This can be one of the following values:<br>- `STRING` – A single string value that is substituted directly into the template.<br>- `STRING_LIST` – One or more string values that expand to an array in the rendered policy. |
| `description` | string | no |  | A description of the template parameter that helps consumers understand what value to provide. |

### PermissionTemplateParameterInput

- Kind: structure
- Contains the name and values to assign to a template parameter when associating a permission template with a resource share.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the template parameter to assign a value to. This must match a parameter name declared in the permission template. |
| `values` | list<string> | no |  | The values to assign to the template parameter. For `STRING` type parameters, provide a single value. For `STRING_LIST` type parameters, provide one or more values. |

### PermissionTemplateParameterType

- Kind: enum

| Value | Description |
|---|---|
| `STRING` |  |
| `STRING_LIST` |  |

### PermissionType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOMER_MANAGED` |  |
| `AWS_MANAGED` |  |

### PermissionTypeFilter

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `AWS_MANAGED` |  |
| `CUSTOMER_MANAGED` |  |

### PermissionVersionsLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The operation failed because it would exceed the limit for the number of versions you can have for a permission. To view the limits for your Amazon Web Services account, see the [RAM page in the Service Quotas console](https://console.aws.amazon.com/servicequotas/home/services/ram/quotas).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Principal

- Kind: structure
- Describes a principal for use with Resource Access Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The ID of the principal that can be associated with a resource share. |
| `resourceShareArn` | string | no |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of a resource share the principal is associated with. |
| `creationTime` | timestamp | no |  | The date and time when the principal was associated with the resource share. |
| `lastUpdatedTime` | timestamp | no |  | The date and time when the association between the resource share and the principal was last updated. |
| `external` | boolean | no |  | Indicates the relationship between the Amazon Web Services account the principal belongs to and the account that owns the resource share:<br>- `True` – The two accounts belong to same organization.<br>- `False` – The two accounts do not belong to the same organization. |

### ReplacePermissionAssociationsWork

- Kind: structure
- A structure that represents the background work that RAM performs when you invoke the ReplacePermissionAssociations operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The unique identifier for the background task associated with one ReplacePermissionAssociations request. |
| `fromPermissionArn` | string | no |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the managed permission that this background task is replacing. |
| `fromPermissionVersion` | string | no |  | The version of the managed permission that this background task is replacing. |
| `toPermissionArn` | string | no |  | The ARN of the managed permission that this background task is associating with the resource shares in place of the managed permission and version specified in `fromPermissionArn` and `fromPermissionVersion`. |
| `toPermissionVersion` | string | no |  | The version of the managed permission that this background task is associating with the resource shares. This is always the version that is currently the default for this managed permission. |
| `permissionTemplateParameters` | list<[PermissionTemplateParameter](shapes-1.md#permissiontemplateparameter)> | no |  | The template parameter values to apply when replacing the permission. This field is present only if the target permission is a template with declared parameters. |
| `status` | [ReplacePermissionAssociationsWorkStatus](shapes-1.md#replacepermissionassociationsworkstatus) | no |  | Specifies the current status of the background tasks for the specified ID. The output is one of the following strings:<br>- `IN_PROGRESS`<br>- `COMPLETED`<br>- `FAILED` |
| `statusMessage` | string | no |  | Specifies the reason for a `FAILED` status. This field is present only when there `status` is `FAILED`. |
| `creationTime` | timestamp | no |  | The date and time when this asynchronous background task was created. |
| `lastUpdatedTime` | timestamp | no |  | The date and time when the status of this background task was last updated. |

### ReplacePermissionAssociationsWorkStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### Resource

- Kind: structure
- Describes a resource associated with a resource share in RAM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource. |
| `type` | string | no |  | The resource type. This takes the form of: `service-code`:`resource-code`, and is case-insensitive. For example, an Amazon EC2 Subnet would be represented by the string `ec2:subnet`. |
| `resourceShareArn` | string | no |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share this resource is associated with. |
| `resourceGroupArn` | string | no |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource group. This value is available only if the resource is part of a resource group. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the resource. |
| `statusMessage` | string | no |  | A message about the status of the resource. |
| `creationTime` | timestamp | no |  | The date and time when the resource was associated with the resource share. |
| `lastUpdatedTime` | timestamp | no |  | The date an time when the association between the resource and the resource share was last updated. |
| `resourceRegionScope` | [ResourceRegionScope](shapes-1.md#resourceregionscope) | no |  | Specifies the scope of visibility of this resource:<br>- REGIONAL – The resource can be accessed only by using requests that target the Amazon Web Services Region in which the resource exists.<br>- GLOBAL – The resource can be accessed from any Amazon Web Services Region. |

### ResourceArnNotFoundException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the specified [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResourceOwner

- Kind: enum

| Value | Description |
|---|---|
| `SELF` |  |
| `OTHER-ACCOUNTS` |  |

### ResourceRegionScope

- Kind: enum

| Value | Description |
|---|---|
| `REGIONAL` |  |
| `GLOBAL` |  |

### ResourceRegionScopeFilter

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `REGIONAL` |  |
| `GLOBAL` |  |

### ResourceShare

- Kind: structure
- Describes a resource share in RAM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceShareArn` | string | no |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share |
| `name` | string | no |  | The name of the resource share. |
| `owningAccountId` | string | no |  | The ID of the Amazon Web Services account that owns the resource share. |
| `allowExternalPrincipals` | boolean | no |  | Indicates whether principals outside your organization in Organizations can be associated with a resource share.<br>- `True` – the resource share can be shared with any Amazon Web Services account.<br>- `False` – the resource share can be shared with only accounts in the same organization as the account that owns the resource share. |
| `status` | [ResourceShareStatus](shapes-1.md#resourcesharestatus) | no |  | The current status of the resource share. |
| `statusMessage` | string | no |  | A message about the status of the resource share. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tag key and value pairs attached to the resource share. |
| `creationTime` | timestamp | no |  | The date and time when the resource share was created. |
| `lastUpdatedTime` | timestamp | no |  | The date and time when the resource share was last updated. |
| `featureSet` | [ResourceShareFeatureSet](shapes-1.md#resourcesharefeatureset) | no |  | Indicates what features are available for this resource share. This parameter can have one of the following values:<br>- STANDARD – A resource share that supports all functionality. These resource shares are visible to all principals you share the resource share with. You can modify these resource shares in RAM using the console or APIs. This resource share might have been created by RAM, or it might have been CREATED_FROM_POLICY and then promoted.<br>- CREATED_FROM_POLICY – The customer manually shared a resource by attaching a resource-based policy. That policy did not match any existing managed permissions, so RAM created this customer managed permission automatically on the customer's behalf based on the attached policy document. This type of resource share is visible only to the Amazon Web Services account that created it. You can't modify it in RAM unless you promote it. For more information, see PromoteResourceShareCreatedFromPolicy.<br>- PROMOTING_TO_STANDARD – This resource share was originally `CREATED_FROM_POLICY`, but the customer ran the PromoteResourceShareCreatedFromPolicy and that operation is still in progress. This value changes to `STANDARD` when complete. |
| `resourceShareConfiguration` | [ResourceShareConfiguration](shapes-1.md#resourceshareconfiguration) | no |  | The configuration of the resource share |

### ResourceShareAssociation

- Kind: structure
- Describes an association between a resource share and either a principal or a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceShareArn` | string | no |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share. |
| `resourceShareName` | string | no |  | The name of the resource share. |
| `associatedEntity` | string | no |  | The associated entity. This can be either of the following:<br>- For a resource association, this is the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource.<br>- For principal associations, this is one of the following:<br>- The ID of an Amazon Web Services account<br>- The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of an organization in Organizations<br>- The ARN of an organizational unit (OU) in Organizations<br>- The ARN of an IAM role<br>- The ARN of an IAM user |
| `associationType` | [ResourceShareAssociationType](shapes-1.md#resourceshareassociationtype) | no |  | The type of entity included in this association. |
| `status` | [ResourceShareAssociationStatus](shapes-1.md#resourceshareassociationstatus) | no |  | The current status of the association. |
| `statusMessage` | string | no |  | A message about the status of the association. |
| `creationTime` | timestamp | no |  | The date and time when the association was created. |
| `lastUpdatedTime` | timestamp | no |  | The date and time when the association was last updated. |
| `external` | boolean | no |  | Indicates whether the principal belongs to the same organization in Organizations as the Amazon Web Services account that owns the resource share. |

### ResourceShareAssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ASSOCIATING` |  |
| `ASSOCIATED` |  |
| `FAILED` |  |
| `DISASSOCIATING` |  |
| `DISASSOCIATED` |  |
| `SUSPENDED` |  |
| `SUSPENDING` |  |
| `RESTORING` |  |

### ResourceShareAssociationType

- Kind: enum

| Value | Description |
|---|---|
| `PRINCIPAL` |  |
| `RESOURCE` |  |
| `SOURCE` |  |

### ResourceShareConfiguration

- Kind: structure
- The configuration of the resource share

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retainSharingOnAccountLeaveOrganization` | boolean | no |  | Specifies whether the consumer account retains access to the resource share after leaving the organization. |

### ResourceShareFeatureSet

- Kind: enum

| Value | Description |
|---|---|
| `CREATED_FROM_POLICY` |  |
| `PROMOTING_TO_STANDARD` |  |
| `STANDARD` |  |

### ResourceShareInvitation

- Kind: structure
- Describes an invitation for an Amazon Web Services account to join a resource share.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceShareInvitationArn` | string | no |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the invitation. |
| `resourceShareName` | string | no |  | The name of the resource share. |
| `resourceShareArn` | string | no |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource share |
| `senderAccountId` | string | no |  | The ID of the Amazon Web Services account that sent the invitation. |
| `receiverAccountId` | string | no |  | The ID of the Amazon Web Services account that received the invitation. |
| `invitationTimestamp` | timestamp | no |  | The date and time when the invitation was sent. |
| `status` | [ResourceShareInvitationStatus](shapes-1.md#resourceshareinvitationstatus) | no |  | The current status of the invitation. |
| `resourceShareAssociations` | list<[ResourceShareAssociation](shapes-1.md#resourceshareassociation)> | no | deprecated: This member has been deprecated. Use ListPendingInvitationResources. | To view the resources associated with a pending resource share invitation, use ListPendingInvitationResources. |
| `receiverArn` | string | no |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the IAM user or role that received the invitation. |

### ResourceShareInvitationAlreadyAcceptedException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the specified invitation was already accepted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResourceShareInvitationAlreadyRejectedException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the specified invitation was already rejected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResourceShareInvitationArnNotFoundException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the specified [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) for an invitation was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResourceShareInvitationExpiredException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the specified invitation is past its expiration date and time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResourceShareInvitationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ACCEPTED` |  |
| `REJECTED` |  |
| `EXPIRED` |  |

### ResourceShareLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The operation failed because it would exceed the limit for resource shares for your account. You can associate up to 100 resources per call. To view the limits for your Amazon Web Services account, see the [RAM page in the Service Quotas console](https://console.aws.amazon.com/servicequotas/home/services/ram/quotas).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResourceSharePermissionDetail

- Kind: structure
- Information about a RAM managed permission.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of this RAM managed permission. |
| `version` | string | no |  | The version of the permission described in this response. |
| `defaultVersion` | boolean | no |  | Specifies whether the version of the permission represented in this response is the default version for this permission. |
| `name` | string | no |  | The name of this permission. |
| `resourceType` | string | no |  | The resource type to which this permission applies. |
| `permission` | string | no |  | The permission's effect and actions in JSON format. The `effect` indicates whether the specified actions are allowed or denied. The `actions` list the operations to which the principal is granted or denied access. |
| `permissionTemplateParameters` | list<[PermissionTemplateParameterDeclaration](shapes-1.md#permissiontemplateparameterdeclaration)> | no | length 0..100 | The list of template parameter declarations defined for this permission. Each declaration includes the parameter name, type, and description. This field is present only if the permission is a template with declared parameters. |
| `creationTime` | timestamp | no |  | The date and time when the permission was created. |
| `lastUpdatedTime` | timestamp | no |  | The date and time when the permission was last updated. |
| `isResourceTypeDefault` | boolean | no |  | Specifies whether the version of the permission represented in this response is the default version for all resources of this resource type. |
| `permissionType` | [PermissionType](shapes-1.md#permissiontype) | no |  | The type of managed permission. This can be one of the following values:<br>- `AWS_MANAGED` – Amazon Web Services created and manages this managed permission. You can associate it with your resource shares, but you can't modify it.<br>- `CUSTOMER_MANAGED` – You, or another principal in your account created this managed permission. You can associate it with your resource shares and create new versions that have different permissions. |
| `featureSet` | [PermissionFeatureSet](shapes-1.md#permissionfeatureset) | no |  | Indicates what features are available for this resource share. This parameter can have one of the following values:<br>- STANDARD – A resource share that supports all functionality. These resource shares are visible to all principals you share the resource share with. You can modify these resource shares in RAM using the console or APIs. This resource share might have been created by RAM, or it might have been CREATED_FROM_POLICY and then promoted.<br>- CREATED_FROM_POLICY – The customer manually shared a resource by attaching a resource-based policy. That policy did not match any existing managed permissions, so RAM created this customer managed permission automatically on the customer's behalf based on the attached policy document. This type of resource share is visible only to the Amazon Web Services account that created it. You can't modify it in RAM unless you promote it. For more information, see PromoteResourceShareCreatedFromPolicy.<br>- PROMOTING_TO_STANDARD – This resource share was originally `CREATED_FROM_POLICY`, but the customer ran the PromoteResourceShareCreatedFromPolicy and that operation is still in progress. This value changes to `STANDARD` when complete. |
| `status` | [PermissionStatus](shapes-1.md#permissionstatus) | no |  | The current status of the association between the permission and the resource share. The following are the possible values:<br>- `ATTACHABLE` – This permission or version can be associated with resource shares.<br>- `UNATTACHABLE` – This permission or version can't currently be associated with resource shares.<br>- `DELETING` – This permission or version is in the process of being deleted.<br>- `DELETED` – This permission or version is deleted.<br>- `DEPRECATED` – The permission owner deprecated this permission. It can't be associated with new resource shares, but existing associations continue to function. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tag key and value pairs attached to the resource share. |
| `resourceOwner` | [ResourceOwner](shapes-1.md#resourceowner) | no |  | The owner of the permission. This can be one of the following values:<br>- `SELF` – The permission is owned by the current account.<br>- `OTHER-ACCOUNTS` – The permission is owned by another account and shared with the current account. |

### ResourceSharePermissionSummary

- Kind: structure
- Information about an RAM permission.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the permission you want information about. |
| `version` | string | no |  | The version of the permission associated with this resource share. |
| `defaultVersion` | boolean | no |  | Specifies whether the version of the managed permission used by this resource share is the default version for this managed permission. |
| `name` | string | no |  | The name of this managed permission. |
| `resourceType` | string | no |  | The type of resource to which this permission applies. This takes the form of: `service-code`:`resource-code`, and is case-insensitive. For example, an Amazon EC2 Subnet would be represented by the string `ec2:subnet`. |
| `status` | string | no |  | The current status of the permission. |
| `creationTime` | timestamp | no |  | The date and time when the permission was created. |
| `lastUpdatedTime` | timestamp | no |  | The date and time when the permission was last updated. |
| `isResourceTypeDefault` | boolean | no |  | Specifies whether the managed permission associated with this resource share is the default managed permission for all resources of this resource type. |
| `permissionType` | [PermissionType](shapes-1.md#permissiontype) | no |  | The type of managed permission. This can be one of the following values:<br>- `AWS_MANAGED` – Amazon Web Services created and manages this managed permission. You can associate it with your resource shares, but you can't modify it.<br>- `CUSTOMER_MANAGED` – You, or another principal in your account created this managed permission. You can associate it with your resource shares and create new versions that have different permissions. |
| `featureSet` | [PermissionFeatureSet](shapes-1.md#permissionfeatureset) | no |  | Indicates what features are available for this resource share. This parameter can have one of the following values:<br>- STANDARD – A resource share that supports all functionality. These resource shares are visible to all principals you share the resource share with. You can modify these resource shares in RAM using the console or APIs. This resource share might have been created by RAM, or it might have been CREATED_FROM_POLICY and then promoted.<br>- CREATED_FROM_POLICY – The customer manually shared a resource by attaching a resource-based policy. That policy did not match any existing managed permissions, so RAM created this customer managed permission automatically on the customer's behalf based on the attached policy document. This type of resource share is visible only to the Amazon Web Services account that created it. You can't modify it in RAM unless you promote it. For more information, see PromoteResourceShareCreatedFromPolicy.<br>- PROMOTING_TO_STANDARD – This resource share was originally `CREATED_FROM_POLICY`, but the customer ran the PromoteResourceShareCreatedFromPolicy and that operation is still in progress. This value changes to `STANDARD` when complete. |
| `permissionTemplateParameters` | list<[PermissionTemplateParameter](shapes-1.md#permissiontemplateparameter)> | no |  | The list of template parameters defined for this permission, including their names, types, descriptions, and values. This field is present only if the permission is a template with declared parameters. When returned in the context of a permission association, the values are also included. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of the tag key value pairs currently attached to the permission. |
| `resourceOwner` | [ResourceOwner](shapes-1.md#resourceowner) | no |  | The owner of the permission. This can be one of the following values:<br>- `SELF` – The permission is owned by the current account.<br>- `OTHER-ACCOUNTS` – The permission is owned by another account and shared with the current account. |

### ResourceShareStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ACTIVE` |  |
| `FAILED` |  |
| `DELETING` |  |
| `DELETED` |  |

### ResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `ZONAL_RESOURCE_INACCESSIBLE` |  |
| `LIMIT_EXCEEDED` |  |
| `UNAVAILABLE` |  |
| `PENDING` |  |

### ServerInternalException

- Kind: structure (error, server, HTTP 500)
- The operation failed because the service could not respond to the request due to an internal problem. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ServiceNameAndResourceType

- Kind: structure
- Information about a shareable resource type and the Amazon Web Services service to which resources of that type belong.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | no |  | The type of the resource. This takes the form of: `service-code`:`resource-code`, and is case-insensitive. For example, an Amazon EC2 Subnet would be represented by the string `ec2:subnet`. |
| `serviceName` | string | no |  | The name of the Amazon Web Services service to which resources of this type belong. |
| `resourceRegionScope` | [ResourceRegionScope](shapes-1.md#resourceregionscope) | no |  | Specifies the scope of visibility of resources of this type:<br>- REGIONAL – The resource can be accessed only by using requests that target the Amazon Web Services Region in which the resource exists.<br>- GLOBAL – The resource can be accessed from any Amazon Web Services Region. |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The operation failed because the service isn't available. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Tag

- Kind: structure
- A structure containing a tag. A tag is metadata that you can attach to your resources to help organize and categorize them. You can also use them to help you secure your resources. For more information, see [Controlling access to Amazon Web Services resources using tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html).<br>For more information about tags, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | The key, or name, attached to the tag. Every tag must have a key. Key names are case sensitive. |
| `value` | string | no |  | The string value attached to the tag. The value can be an empty string. Key values are case sensitive. |

### TagFilter

- Kind: structure
- A tag key and optional list of possible values that you can use to filter results for tagged resources.<br>Note:<br>Multiple tag filters are evaluated as an OR condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tagKey` | string | no |  | The tag key. This must have a valid string value and can't be empty. |
| `tagValues` | list<string> | no |  | A list of zero or more tag values. If no values are provided, then the filter matches any tag with the specified key, regardless of its value. |

### TagLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The operation failed because it would exceed the limit for tags for your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### TagPolicyViolationException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the specified tag key is a reserved word and can't be used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The operation failed because it exceeded the rate at which you are allowed to perform this operation. Please try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### UnknownResourceException

- Kind: structure (error, client, HTTP 400)
- The operation failed because a specified resource couldn't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### UnmatchedPolicyPermissionException

- Kind: structure (error, client, HTTP 400)
- There isn't an existing managed permission defined in RAM that has the same IAM permissions as the resource-based policy attached to the resource. You should first run PromotePermissionCreatedFromPolicy to create that managed permission.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### UpdatePermissionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ATTACHABLE` |  |
| `DEPRECATED` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ram/service/2018-01-04/ram-2018-01-04.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `ResourceShareInvitation`: `resourceShareAssociations` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This member has been deprecated. Use ListPendingInvitationResources.").
- Source inconsistency: the model documentation of `Principal.external` says "The two accounts belong to same organization."; the AWS RAM User Guide (How AWS RAM works with IAM, `ram:AllowsExternalPrincipals`) (https://docs.aws.amazon.com/ram/latest/userguide/security-iam-policies.html, retrieved 2026-12-19) states "An external principal is an AWS account outside of your organization in AWS Organizations."; in the `list-principals` example of the RAM User Guide (https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-view-principals.html, retrieved 2026-12-19), the principals are "the calling account's organization and a separate AWS account", and the output shows `"external": false` for the organization and `"external": true` for the account. The table keeps the model text.
- Source inconsistency: the model documentation of `ResourceShareAssociation.external` says "Indicates whether the principal belongs to the same organization in Organizations"; the AWS RAM User Guide (How AWS RAM works with IAM, `ram:AllowsExternalPrincipals`) (https://docs.aws.amazon.com/ram/latest/userguide/security-iam-policies.html, retrieved 2026-12-19) states "An external principal is an AWS account outside of your organization in AWS Organizations."; in the `list-principals` example of the RAM User Guide (https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-view-principals.html, retrieved 2026-12-19), the principals are "the calling account's organization and a separate AWS account", and the output shows `"external": false` for the organization and `"external": true` for the account. The table keeps the model text.

## Related

- [README](README.md)
