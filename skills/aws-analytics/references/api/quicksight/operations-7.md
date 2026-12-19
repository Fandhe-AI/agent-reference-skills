---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight operations (quicksight) (part 7/7)

## Signature / Usage

Operations of `quicksight` (sdkId `QuickSight`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateSelfUpgrade`, built from the `smithy.api#http` trait; no values or body.

```http
POST /accounts/{AwsAccountId}/namespaces/{Namespace}/update-self-upgrade-request HTTP/1.1
```

## Options / Props

### `UpdateSelfUpgrade`

- Updates a self-upgrade request for a Quick user by approving, denying, or verifying the request.
- HTTP: `POST /accounts/{AwsAccountId}/namespaces/{Namespace}/update-self-upgrade-request` (success 200)
- CLI: `aws quicksight update-self-upgrade`
- boto3: `update_self_upgrade` (client `quicksight`)
- IAM actions: `quicksight:UpdateSelfUpgrade`

Request (`UpdateSelfUpgradeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the self-upgrade request. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The Quick namespace for the self-upgrade request. |
| `UpgradeRequestId` | string | body | yes |  | The ID of the self-upgrade request to update. |
| `Action` | [SelfUpgradeAdminAction](shapes-7.md#selfupgradeadminaction) | body | yes |  | The action to perform on the self-upgrade request. Valid values are `APPROVE`, `DENY`, or `VERIFY`. |

Response (`UpdateSelfUpgradeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SelfUpgradeRequestDetail` | [SelfUpgradeRequestDetail](shapes-10.md#selfupgraderequestdetail) | body |  | Details of the updated self-upgrade request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateSelfUpgradeConfiguration`

- Updates the self-upgrade configuration for a Quick account.
- HTTP: `PUT /accounts/{AwsAccountId}/namespaces/{Namespace}/self-upgrade-configuration` (success 200)
- CLI: `aws quicksight update-self-upgrade-configuration`
- boto3: `update_self_upgrade_configuration` (client `quicksight`)
- IAM actions: `quicksight:UpdateSelfUpgradeConfiguration`

Request (`UpdateSelfUpgradeConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick self-upgrade configuration that you want to update. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The Quick namespace that you want to update the Quick self-upgrade configuration for. |
| `SelfUpgradeStatus` | [SelfUpgradeStatus](shapes-7.md#selfupgradestatus) | body | yes |  | The self-upgrade status that you want to set for the Quick account. |

Response (`UpdateSelfUpgradeConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterException`](shapes-5.md#invalidparameterexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateSpace`

- Updates the metadata of an Amazon QuickSight space.
- HTTP: `PUT /v1/accounts/{AwsAccountId}/spaces/{SpaceId}` (success 200)
- CLI: `aws quicksight update-space`
- boto3: `update_space` (client `quicksight`)
- IAM actions: `quicksight:UpdateSpace`
- Idempotent

Request (`UpdateSpaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the space. |
| `SpaceId` | string | uri | yes | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space that you want to update. |
| `Name` | string | body | no | length 1..1000; pattern `^[\P{C}\n\r\t\f\v\p{Cf}]*$` | A new display name for the space. |
| `Description` | string | body | no | length 0..1000; pattern `^[\P{C}\n\r\t\f\v\p{Cf}]*$`; sensitive | A new description for the space. |

Response (`UpdateSpaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space. |
| `spaceArn` | string | body | length 0..512; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the space. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateSpacePermissions`

- Updates the permissions for an Amazon QuickSight space.
- HTTP: `PUT /v1/accounts/{AwsAccountId}/spaces/{SpaceId}/permissions` (success 200)
- CLI: `aws quicksight update-space-permissions`
- boto3: `update_space_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateSpacePermissions`
- Idempotent

Request (`UpdateSpacePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the space. |
| `SpaceId` | string | uri | yes | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space that you want to update permissions for. |
| `GrantPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | The permissions that you want to grant on the space. |
| `RevokePermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | The permissions that you want to revoke from the space. |

Response (`UpdateSpacePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space. |
| `spaceArn` | string | body | length 0..512; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the space. |
| `permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | The updated permissions for the space. |
| `requestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateSpaceResources`

- Adds or removes resources from an Amazon QuickSight space.
- HTTP: `PUT /v1/accounts/{AwsAccountId}/spaces/{SpaceId}/resources` (success 200)
- CLI: `aws quicksight update-space-resources`
- boto3: `update_space_resources` (client `quicksight`)
- IAM actions: `quicksight:UpdateSpaceResources`

Request (`UpdateSpaceResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the space. |
| `SpaceId` | string | uri | yes | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space that you want to update resources for. |
| `AddResources` | list<[SpaceResourceOperation](shapes-8.md#spaceresourceoperation)> | body | no |  | A list of resources to add to the space. |
| `RemoveResources` | list<[SpaceResourceOperation](shapes-8.md#spaceresourceoperation)> | body | no |  | A list of resources to remove from the space. |

Response (`UpdateSpaceResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space. |
| `spaceArn` | string | body | length 0..512; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the space. |
| `FailedResourceOperations` | list<[FailedSpaceResourceOperation](shapes-8.md#failedspaceresourceoperation)> | body |  | A list of resource operations that failed. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateTemplate`

- Updates a template from an existing Amazon Quick Sight analysis or another template.
- HTTP: `PUT /accounts/{AwsAccountId}/templates/{TemplateId}` (success 200)
- CLI: `aws quicksight update-template`
- boto3: `update_template` (client `quicksight`)
- IAM actions: `quicksight:DescribeAnalysis`, `quicksight:DescribeTemplate`, `quicksight:UpdateTemplate`

Request (`UpdateTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the template that you're updating. |
| `TemplateId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the template. |
| `SourceEntity` | [TemplateSourceEntity](shapes-9.md#templatesourceentity) | body | no |  | The entity that you are using as a source when you update the template. In `SourceEntity`, you specify the type of object you're using as source: `SourceTemplate` for a template or `SourceAnalysis` for an analysis. Both of these require an Amazon Resource Name (ARN). For `SourceTemplate`, specify the ARN of the source template. For `SourceAnalysis`, specify the ARN of the source analysis. The `SourceTemplate` ARN can contain any Amazon Web Services account and any Quick Sight-supported Amazon Web Services Region;.<br>Use the `DataSetReferences` entity within `SourceTemplate` or `SourceAnalysis` to list the replacement datasets for the placeholders listed in the original. The schema in each dataset must match its placeholder. Use the `TopicReferences` entity to list the replacement topics for the topic placeholders listed in the original. The schema in each topic must match its placeholder. |
| `VersionDescription` | string | body | no | length 1..512 | A description of the current template version that is being updated. Every time you call `UpdateTemplate`, you create a new version of the template. Each version of the template maintains a description of the version in the `VersionDescription` field. |
| `Name` | string | body | no | length 1..2048 | The name for the template. |
| `Definition` | [TemplateVersionDefinition](shapes-13.md#templateversiondefinition) | body | no |  | The definition of a template.<br>A definition is the data model of all features in a Dashboard, Template, or Analysis. |
| `ValidationStrategy` | [ValidationStrategy](shapes-10.md#validationstrategy) | body | no |  | The option to relax the validation needed to update a template with definition objects. This skips the validation step for specific errors. |

Response (`UpdateTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID for the template. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the template. |
| `VersionArn` | string | body |  | The ARN for the template, including the version information of the first version. |
| `CreationStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | The creation status of the template. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateTemplateAlias`

- Updates the template alias of a template.
- HTTP: `PUT /accounts/{AwsAccountId}/templates/{TemplateId}/aliases/{AliasName}` (success 200)
- CLI: `aws quicksight update-template-alias`
- boto3: `update_template_alias` (client `quicksight`)
- IAM actions: `quicksight:UpdateTemplateAlias`

Request (`UpdateTemplateAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the template alias that you're updating. |
| `TemplateId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the template. |
| `AliasName` | string | uri | yes | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The alias of the template that you want to update. If you name a specific alias, you update the version that the alias points to. You can specify the latest version of the template by providing the keyword `$LATEST` in the `AliasName` parameter. The keyword `$PUBLISHED` doesn't apply to templates. |
| `TemplateVersionNumber` | long | body | yes | range 1.. | The version number of the template. |

Response (`UpdateTemplateAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateAlias` | [TemplateAlias](shapes-8.md#templatealias) | body |  | The template alias. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateTemplatePermissions`

- Updates the resource permissions for a template.
- HTTP: `PUT /accounts/{AwsAccountId}/templates/{TemplateId}/permissions` (success 200)
- CLI: `aws quicksight update-template-permissions`
- boto3: `update_template_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateTemplatePermissions`

Request (`UpdateTemplatePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the template. |
| `TemplateId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the template. |
| `GrantPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | A list of resource permissions to be granted on the template. |
| `RevokePermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | A list of resource permissions to be revoked from the template. |

Response (`UpdateTemplatePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID for the template. |
| `TemplateArn` | string | body |  | The Amazon Resource Name (ARN) of the template. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 0..100 | A list of resource permissions to be set on the template. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateTheme`

- Updates a theme.
- HTTP: `PUT /accounts/{AwsAccountId}/themes/{ThemeId}` (success 200)
- CLI: `aws quicksight update-theme`
- boto3: `update_theme` (client `quicksight`)
- IAM actions: `quicksight:UpdateTheme`

Request (`UpdateThemeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the theme that you're updating. |
| `ThemeId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the theme. |
| `Name` | string | body | no | length 1..2048 | The name for the theme. |
| `BaseThemeId` | string | body | yes | length 1..512; pattern `^[\w\-]+$` | The theme ID, defined by Amazon Quick Sight, that a custom theme inherits from. All themes initially inherit from a default Quick Sight theme. |
| `VersionDescription` | string | body | no | length 1..512 | A description of the theme version that you're updating Every time that you call `UpdateTheme`, you create a new version of the theme. Each version of the theme maintains a description of the version in `VersionDescription`. |
| `Configuration` | [ThemeConfiguration](shapes-12.md#themeconfiguration) | body | no |  | The theme configuration, which contains the theme display properties. |

Response (`UpdateThemeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ThemeId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID for the theme. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the theme. |
| `VersionArn` | string | body |  | The Amazon Resource Name (ARN) for the new version of the theme. |
| `CreationStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | The creation status of the theme. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateThemeAlias`

- Updates an alias of a theme.
- HTTP: `PUT /accounts/{AwsAccountId}/themes/{ThemeId}/aliases/{AliasName}` (success 200)
- CLI: `aws quicksight update-theme-alias`
- boto3: `update_theme_alias` (client `quicksight`)
- IAM actions: `quicksight:UpdateThemeAlias`

Request (`UpdateThemeAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the theme alias that you're updating. |
| `ThemeId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the theme. |
| `AliasName` | string | uri | yes | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The name of the theme alias that you want to update. |
| `ThemeVersionNumber` | long | body | yes | range 1.. | The version number of the theme that the alias should reference. |

Response (`UpdateThemeAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ThemeAlias` | [ThemeAlias](shapes-8.md#themealias) | body |  | Information about the theme alias. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateThemePermissions`

- Updates the resource permissions for a theme. Permissions apply to the action to grant or revoke permissions on, for example `"quicksight:DescribeTheme"`.<br>Theme permissions apply in groupings. Valid groupings include the following for the three levels of permissions, which are user, owner, or no permissions:<br>- User<br>- `"quicksight:DescribeTheme"`<br>- `"quicksight:DescribeThemeAlias"`<br>- `"quicksight:ListThemeAliases"`<br>- `"quicksight:ListThemeVersions"`<br>- Owner<br>- `"quicksight:DescribeTheme"`<br>- `"quicksight:DescribeThemeAlias"`<br>- `"quicksight:ListThemeAliases"`<br>- `"quicksight:ListThemeVersions"`<br>- `"quicksight:DeleteTheme"`<br>- `"quicksight:UpdateTheme"`<br>- `"quicksight:CreateThemeAlias"`<br>- `"quicksight:DeleteThemeAlias"`<br>- `"quicksight:UpdateThemeAlias"`<br>- `"quicksight:UpdateThemePermissions"`<br>- `"quicksight:DescribeThemePermissions"`<br>- To specify no permissions, omit the permissions list.
- HTTP: `PUT /accounts/{AwsAccountId}/themes/{ThemeId}/permissions` (success 200)
- CLI: `aws quicksight update-theme-permissions`
- boto3: `update_theme_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateThemePermissions`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `quicksight:DescribeTheme`, `quicksight:DescribeThemeAlias`, `quicksight:ListThemeAliases`, `quicksight:ListThemeVersions`, `quicksight:DeleteTheme`, `quicksight:UpdateTheme`, `quicksight:CreateThemeAlias`, `quicksight:DeleteThemeAlias`, `quicksight:UpdateThemeAlias`, `quicksight:DescribeThemePermissions`

Request (`UpdateThemePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the theme. |
| `ThemeId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the theme. |
| `GrantPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | A list of resource permissions to be granted for the theme. |
| `RevokePermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | A list of resource permissions to be revoked from the theme. |

Response (`UpdateThemePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ThemeId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID for the theme. |
| `ThemeArn` | string | body |  | The Amazon Resource Name (ARN) of the theme. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 0..100 | The resulting list of resource permissions for the theme. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateTopic`

- Updates a topic.
- HTTP: `PUT /accounts/{AwsAccountId}/topics/{TopicId}` (success 200)
- CLI: `aws quicksight update-topic`
- boto3: `update_topic` (client `quicksight`)
- IAM actions: `quicksight:PassDataSet`, `quicksight:UpdateTopic`

Request (`UpdateTopicRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topic that you want to update. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Topic` | [TopicDetails](shapes-9.md#topicdetails) | body | yes |  | The definition of the topic that you want to update. |
| `CustomInstructions` | [CustomInstructions](shapes-2.md#custominstructions) | body | no |  | Custom instructions for the topic. |

Response (`UpdateTopicResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `RefreshArn` | string | body |  | The Amazon Resource Name (ARN) of the topic refresh. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateTopicPermissions`

- Updates the permissions of a topic.
- HTTP: `PUT /accounts/{AwsAccountId}/topics/{TopicId}/permissions` (success 200)
- CLI: `aws quicksight update-topic-permissions`
- boto3: `update_topic_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateTopicPermissions`

Request (`UpdateTopicPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topic that you want to update the permissions for. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `GrantPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | The resource permissions that you want to grant to the topic. |
| `RevokePermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | The resource permissions that you want to revoke from the topic. |

Response (`UpdateTopicPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | A list of resource permissions on the topic. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateTopicPermissionsV2`

- Updates the permissions of a topic.
- HTTP: `PUT /accounts/{AwsAccountId}/topicsV2/{TopicId}/permissions` (success 200)
- CLI: `aws quicksight update-topic-permissions-v2`
- boto3: `update_topic_permissions_v2` (client `quicksight`)
- IAM actions: `quicksight:UpdateTopicPermissions`

Request (`UpdateTopicPermissionsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topic that you want to update the permissions for. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `GrantPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | The resource permissions that you want to grant to the topic. |
| `RevokePermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | The resource permissions that you want to revoke from the topic. |

Response (`UpdateTopicPermissionsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | A list of resource permissions on the topic. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateTopicRefreshSchedule`

- Updates a topic refresh schedule.
- HTTP: `PUT /accounts/{AwsAccountId}/topics/{TopicId}/schedules/{DatasetId}` (success 200)
- CLI: `aws quicksight update-topic-refresh-schedule`
- boto3: `update_topic_refresh_schedule` (client `quicksight`)
- IAM actions: `quicksight:UpdateTopicRefreshSchedule`

Request (`UpdateTopicRefreshScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topic whose refresh schedule you want to update. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `DatasetId` | string | uri | yes |  | The ID of the dataset. |
| `RefreshSchedule` | [TopicRefreshSchedule](shapes-9.md#topicrefreshschedule) | body | yes |  | The definition of a refresh schedule. |

Response (`UpdateTopicRefreshScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `DatasetArn` | string | body |  | The Amazon Resource Name (ARN) of the dataset. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateTopicV2`

- Updates the definition of a Q topic.
- HTTP: `PUT /accounts/{AwsAccountId}/topicsV2/{TopicId}` (success 200)
- CLI: `aws quicksight update-topic-v2`
- boto3: `update_topic_v2` (client `quicksight`)
- IAM actions: `quicksight:PassDataSet`, `quicksight:UpdateTopic`
- Idempotent

Request (`UpdateTopicV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topic that you want to update. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Topic` | [TopicV2Details](shapes-9.md#topicv2details) | body | yes |  | The definition of the topic that you want to update. |
| `CustomInstructions` | [CustomInstructions](shapes-2.md#custominstructions) | body | no |  |  |
| `PublishOption` | [TopicV2PublishOption](shapes-9.md#topicv2publishoption) | body | no |  | The publish option for the topic that you want to update. |

Response (`UpdateTopicV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateUser`

- Updates an Amazon Quick Sight user.
- HTTP: `PUT /accounts/{AwsAccountId}/namespaces/{Namespace}/users/{UserName}` (success 200)
- CLI: `aws quicksight update-user`
- boto3: `update_user` (client `quicksight`)
- IAM actions: `quicksight:UpdateUser`

Request (`UpdateUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `UserName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The Amazon Quick Sight user name that you want to update. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the user is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace. Currently, you should set this to `default`. |
| `Email` | string | body | yes |  | The email address of the user that you want to update. |
| `Role` | [UserRole](shapes-9.md#userrole) | body | yes |  | The Amazon Quick Sight role of the user. The role can be one of the following default security cohorts:<br>- `READER`: A user who has read-only access to dashboards.<br>- `AUTHOR`: A user who can create data sources, datasets, analyses, and dashboards.<br>- `ADMIN`: A user who is an author, who can also manage Amazon Quick Sight settings.<br>- `READER_PRO`: Reader Pro adds Generative BI capabilities to the Reader role. Reader Pros have access to Amazon Q in Quick Sight, can build stories with Amazon Q, and can generate executive summaries from dashboards.<br>- `AUTHOR_PRO`: Author Pro adds Generative BI capabilities to the Author role. Author Pros can author dashboards with natural language with Amazon Q, build stories with Amazon Q, create Topics for Q&A, and generate executive summaries from dashboards.<br>- `ADMIN_PRO`: Admin Pros are Author Pros who can also manage Amazon Quick Sight administrative settings. Admin Pro users are billed at Author Pro pricing.<br>The name of the Quick Sight role is invisible to the user except for the console screens dealing with permissions. |
| `CustomPermissionsName` | string | body | no | length 1..64; pattern `^[a-zA-Z0-9+=,.@_-]+$` | (Enterprise edition only) The name of the custom permissions profile that you want to assign to this user. Customized permissions allows you to control a user's access by restricting access the following operations:<br>- Create and update data sources<br>- Create and update datasets<br>- Create and update email reports<br>- Subscribe to email reports<br>A set of custom permissions includes any combination of these restrictions. Currently, you need to create the profile names for custom permission sets by using the Quick Sight console. Then, you use the `RegisterUser` API operation to assign the named set of permissions to a Quick Sight user.<br>Quick Sight custom permissions are applied through IAM policies. Therefore, they override the permissions typically granted by assigning Quick Sight users to one of the default security cohorts in Quick Sight (admin, author, reader).<br>This feature is available only to Quick Sight Enterprise edition subscriptions. |
| `UnapplyCustomPermissions` | boolean | body | no | model default `false` | A flag that you use to indicate that you want to remove all custom permissions from this user. Using this parameter resets the user to the state it was in before a custom permissions profile was applied. This parameter defaults to NULL and it doesn't accept any other value. |
| `ExternalLoginFederationProviderType` | string | body | no |  | The type of supported external login provider that provides identity to let a user federate into Quick Sight with an associated Identity and Access Management(IAM) role. The type of supported external login provider can be one of the following.<br>- `COGNITO`: Amazon Cognito. The provider URL is cognito-identity.amazonaws.com. When choosing the `COGNITO` provider type, don’t use the "CustomFederationProviderUrl" parameter which is only needed when the external provider is custom.<br>- `CUSTOM_OIDC`: Custom OpenID Connect (OIDC) provider. When choosing `CUSTOM_OIDC` type, use the `CustomFederationProviderUrl` parameter to provide the custom OIDC provider URL.<br>- `NONE`: This clears all the previously saved external login information for a user. Use the `[DescribeUser](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_DescribeUser.html)` API operation to check the external login information. |
| `CustomFederationProviderUrl` | string | body | no |  | The URL of the custom OpenID Connect (OIDC) provider that provides identity to let a user federate into Quick Sight with an associated Identity and Access Management(IAM) role. This parameter should only be used when `ExternalLoginFederationProviderType` parameter is set to `CUSTOM_OIDC`. |
| `ExternalLoginId` | string | body | no |  | The identity ID for a user in the external login provider. |

Response (`UpdateUserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `User` | [User](shapes-10.md#user) | body |  | The Amazon Quick Sight user. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateUserCustomPermission`

- Updates a custom permissions profile for a user.
- HTTP: `PUT /accounts/{AwsAccountId}/namespaces/{Namespace}/users/{UserName}/custom-permission` (success 200)
- CLI: `aws quicksight update-user-custom-permission`
- boto3: `update_user_custom_permission` (client `quicksight`)
- IAM actions: `quicksight:UpdateUser`, `quicksight:UpdateUserCustomPermission`

Request (`UpdateUserCustomPermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `UserName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The username of the user that you want to update custom permissions for. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the custom permission configuration that you want to update. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that the user belongs to. |
| `CustomPermissionsName` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9+=,.@_-]+$` | The name of the custom permissions that you want to update. |

Response (`UpdateUserCustomPermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateVPCConnection`

- Updates a VPC connection.
- HTTP: `PUT /accounts/{AwsAccountId}/vpc-connections/{VPCConnectionId}` (success 200)
- CLI: `aws quicksight update-vpc-connection`
- boto3: `update_vpc_connection` (client `quicksight`)
- IAM actions: `quicksight:UpdateVPCConnection`, `iam:PassRole`

Request (`UpdateVPCConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID of the account that contains the VPC connection that you want to update. |
| `VPCConnectionId` | string | uri | yes | length 1..1000 | The ID of the VPC connection that you're updating. This ID is a unique identifier for each Amazon Web Services Region in an Amazon Web Services account. |
| `Name` | string | body | yes | length 1..128 | The display name for the VPC connection. |
| `SubnetIds` | list<string> | body | yes | length 2..15 | A list of subnet IDs for the VPC connection. |
| `SecurityGroupIds` | list<string> | body | yes | length 1..16 | A list of security group IDs for the VPC connection. |
| `DnsResolvers` | list<string> | body | no | length 0..15 | A list of IP addresses of DNS resolver endpoints for the VPC connection. |
| `RoleArn` | string | body | yes | length 20..2048 | An IAM role associated with the VPC connection. |

Response (`UpdateVPCConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the VPC connection. |
| `VPCConnectionId` | string | body | length 1..1000 | The ID of the VPC connection that you are updating. This ID is a unique identifier for each Amazon Web Services Region in anAmazon Web Services account. |
| `UpdateStatus` | [VPCConnectionResourceStatus](shapes-10.md#vpcconnectionresourcestatus) | body |  | The update status of the VPC connection's last update. |
| `AvailabilityStatus` | [VPCConnectionAvailabilityStatus](shapes-10.md#vpcconnectionavailabilitystatus) | body |  | The availability status of the VPC connection. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_quicksight.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/quicksight/2018-04-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/quicksight/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
