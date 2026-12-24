---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json
---

# Amazon DataZone operations (datazone) (part 2/5)

## Signature / Usage

Operations of `datazone` (sdkId `DataZone`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateUserProfile`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v2/domains/{domainIdentifier}/user-profiles HTTP/1.1
```

## Options / Props

### `CreateUserProfile`

- Creates a user profile in Amazon DataZone.
- HTTP: `POST /v2/domains/{domainIdentifier}/user-profiles` (success 201)
- CLI: `aws datazone create-user-profile`
- boto3: `create_user_profile` (client `datazone`)
- IAM actions: `datazone:CreateUserProfile`
- Idempotent

Request (`CreateUserProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a user profile is created. |
| `userIdentifier` | string | body | yes | pattern `(^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$\|^[a-zA-Z_0-9+=,.@-]+$\|^arn:aws:iam::\d{12}:.+$)` | The identifier of the user for which the user profile is created. |
| `userType` | [UserType](shapes-4.md#usertype) | body | no |  | The user type of the user for which the user profile is created. |
| `sessionName` | string | body | no | length 2..64 | The session name for IAM role sessions. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`CreateUserProfileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a user profile is created. |
| `id` | string | body | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of the user profile. |
| `type` | [UserProfileType](shapes-4.md#userprofiletype) | body |  | The type of the user profile. |
| `status` | [UserProfileStatus](shapes-4.md#userprofilestatus) | body |  | The status of the user profile. |
| `details` | [UserProfileDetails](shapes-4.md#userprofiledetails) | body |  | The user profile details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteAccountPool`

- Deletes an account pool.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/account-pools/{identifier}` (success 204)
- CLI: `aws datazone delete-account-pool`
- boto3: `delete_account_pool` (client `datazone`)
- IAM actions: `datazone:DeleteAccountPool`
- Idempotent

Request (`DeleteAccountPoolInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the account pool is deleted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the account pool to be deleted. |

Response (`DeleteAccountPoolOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteAsset`

- Deletes an asset in Amazon DataZone.<br>- --domain-identifier must refer to a valid and existing domain.<br>- --identifier must refer to an existing asset in the specified domain.<br>- Asset must not be referenced in any existing asset filters.<br>- Asset must not be linked to any draft or published data product.<br>- User must have delete permissions for the domain and project.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/assets/{identifier}` (success 204)
- CLI: `aws datazone delete-asset`
- boto3: `delete_asset` (client `datazone`)
- IAM actions: `datazone:DeleteAsset`
- Idempotent

Request (`DeleteAssetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the asset is deleted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the asset that is deleted. |

Response (`DeleteAssetOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteAssetFilter`

- Deletes an asset filter.<br>Prerequisites:<br>- The asset filter must exist.<br>- The domain and asset must not have been deleted.<br>- Ensure the --identifier refers to a valid filter ID.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters/{identifier}` (success 204)
- CLI: `aws datazone delete-asset-filter`
- boto3: `delete_asset_filter` (client `datazone`)
- IAM actions: `datazone:DeleteAssetFilter`
- Idempotent

Request (`DeleteAssetFilterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to delete an asset filter. |
| `assetIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data asset. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset filter that you want to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteAssetType`

- Deletes an asset type in Amazon DataZone.<br>Prerequisites:<br>- The asset type must exist in the domain.<br>- You must have DeleteAssetType permission.<br>- The asset type must not be in use (e.g., assigned to any asset). If used, deletion will fail.<br>- You should retrieve the asset type using get-asset-type to confirm its presence before deletion.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/asset-types/{identifier}` (success 204)
- CLI: `aws datazone delete-asset-type`
- boto3: `delete_asset_type` (client `datazone`)
- IAM actions: `datazone:DeleteAssetType`

Request (`DeleteAssetTypeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the asset type is deleted. |
| `identifier` | string | uri | yes | length 1..513; pattern `^(?!\.)[\w\.]*\w$` | The identifier of the asset type that is deleted. |

Response (`DeleteAssetTypeOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteConnection`

- Deletes and connection. In Amazon DataZone, a connection enables you to connect your resources (domains, projects, and environments) to external resources and services.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/connections/{identifier}` (success 202)
- CLI: `aws datazone delete-connection`
- boto3: `delete_connection` (client `datazone`)
- IAM actions: `datazone:DeleteConnection`
- Idempotent

Request (`DeleteConnectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the connection is deleted. |
| `identifier` | string | uri | yes | length ..128 | The ID of the connection that is deleted. |

Response (`DeleteConnectionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | string | body |  | The status of the action. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteDataExportConfiguration`

- Deletes data export configuration for a domain.<br>This operation does not delete the S3 table created by the PutDataExportConfiguration operation.<br>To temporarily disable export without deleting the configuration, use the PutDataExportConfiguration operation with the `--no-enable-export` flag instead. This allows you to re-enable export for the same domain using the `--enable-export` flag without deleting S3 table.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/data-export-configuration` (success 204)
- CLI: `aws datazone delete-data-export-configuration`
- boto3: `delete_data_export_configuration` (client `datazone`)
- IAM actions: `datazone:DeleteDataExportConfiguration`
- Idempotent

Request (`DeleteDataExportConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The domain ID for which you want to delete the data export configuration. |

Response (`DeleteDataExportConfigurationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteDataProduct`

- Deletes a data product in Amazon DataZone.<br>Prerequisites:<br>- The data product must exist and not be deleted or archived.<br>- The user must have delete permissions for the data product.<br>- Domain and project must be active.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/data-products/{identifier}` (success 204)
- CLI: `aws datazone delete-data-product`
- boto3: `delete_data_product` (client `datazone`)
- IAM actions: `datazone:DeleteDataProduct`
- Idempotent

Request (`DeleteDataProductInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the data product is deleted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the data product that is deleted. |

Response (`DeleteDataProductOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteDataSource`

- Deletes a data source in Amazon DataZone.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/data-sources/{identifier}` (success 200)
- CLI: `aws datazone delete-data-source`
- boto3: `delete_data_source` (client `datazone`)
- IAM actions: `datazone:DeleteDataSource`
- Idempotent

Request (`DeleteDataSourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the data source is deleted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the data source that is deleted. |
| `clientToken` | string | query `clientToken` | no | deprecated: This field is no longer required for idempotency. | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |
| `retainPermissionsOnRevokeFailure` | boolean | query `retainPermissionsOnRevokeFailure` | no |  | Specifies that the granted permissions are retained in case of a self-subscribe functionality failure for a data source. |

Response (`DeleteDataSourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data source that is deleted. |
| `status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | body |  | The status of this data source. |
| `type` | string | body | length 1..256 | The type of this data source. |
| `name` | string | body | length 1..256; sensitive | The name of the data source that is deleted. |
| `description` | string | body | length ..2048; sensitive | The description of the data source that is deleted. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the data source is deleted. |
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project in which this data source exists and from which it's deleted. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environemnt associated with this data source. |
| `connectionId` | string | body |  | The ID of the connection that is deleted. |
| `configuration` | [DataSourceConfigurationOutput](shapes-3.md#datasourceconfigurationoutput) | body |  | The configuration of the data source that is deleted. |
| `enableSetting` | [EnableSetting](shapes-1.md#enablesetting) | body |  | The enable setting of the data source that specifies whether the data source is enabled or disabled. |
| `publishOnImport` | boolean | body |  | Specifies whether the assets that this data source creates in the inventory are to be also automatically published to the catalog. |
| `assetFormsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | body | length 0..10 | The asset data forms associated with this data source. |
| `schedule` | [ScheduleConfiguration](shapes-4.md#scheduleconfiguration) | body | sensitive | The schedule of runs for this data source. |
| `lastRunStatus` | [DataSourceRunStatus](shapes-1.md#datasourcerunstatus) | body |  | The status of the last run of this data source. |
| `lastRunAt` | timestamp | body |  | The timestamp of when the data source was last run. |
| `lastRunErrorMessage` | [DataSourceErrorMessage](shapes-1.md#datasourceerrormessage) | body |  | Specifies the error message that is returned if the operation cannot be successfully completed. |
| `errorMessage` | [DataSourceErrorMessage](shapes-1.md#datasourceerrormessage) | body |  | Specifies the error message that is returned if the operation cannot be successfully completed. |
| `createdAt` | timestamp | body |  | The timestamp of when this data source was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when this data source was updated. |
| `selfGrantStatus` | [SelfGrantStatusOutput](shapes-3.md#selfgrantstatusoutput) | body |  | Specifies the status of the self-granting functionality. |
| `retainPermissionsOnRevokeFailure` | boolean | body |  | Specifies that the granted permissions are retained in case of a self-subscribe functionality failure for a data source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteDesignation`

- Deletes a user-created designation. Managed designations cannot be deleted. The call fails if the designation has `deletionProtection` enabled or if any project member still holds it. This operation is idempotent.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/designations/{identifier}` (success 204)
- CLI: `aws datazone delete-designation`
- boto3: `delete_designation` (client `datazone`)
- IAM actions: `datazone:DeleteDesignation`
- Idempotent

Request (`DeleteDesignationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain that contains the designation to delete. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique ID of the designation to delete. |

Response (`DeleteDesignationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteDomain`

- Deletes a Amazon DataZone domain.
- HTTP: `DELETE /v2/domains/{identifier}` (success 202)
- CLI: `aws datazone delete-domain`
- boto3: `delete_domain` (client `datazone`)
- IAM actions: `datazone:DeleteDomain`
- Idempotent

Request (`DeleteDomainInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon Web Services domain that is to be deleted. |
| `clientToken` | string | query `clientToken` | no |  | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |
| `skipDeletionCheck` | boolean | query `skipDeletionCheck` | no |  | Specifies whether to skip the check that prevents deletion of a domain that still contains resources. When you use this parameter, Amazon DataZone deletes the domain but might not remove its associated resources, which can leave orphaned resources behind. To delete a domain and fully clean up its associated resources, use `cascadeDelete` instead. You can't use this parameter together with `cascadeDelete`. |
| `cascadeDelete` | boolean | query `cascadeDelete` | no |  | Specifies whether to delete the domain along with all of its associated resources. When you use this parameter, Amazon DataZone deletes the domain and cleanly removes its associated resources without leaving orphaned resources behind. Amazon DataZone reports deletion progress in the `deleteProgress` field. Amazon DataZone reports any resources that it can't delete in the `failureReasons` field of the `GetDomain` response. You can't use this parameter together with `skipDeletionCheck`. If you don't specify a value, the default is `false`. |

Response (`DeleteDomainOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [DomainStatus](shapes-1.md#domainstatus) | body |  | The status of the domain. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteDomainUnit`

- Deletes a domain unit.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/domain-units/{identifier}` (success 204)
- CLI: `aws datazone delete-domain-unit`
- boto3: `delete_domain_unit` (client `datazone`)
- IAM actions: `datazone:DeleteDomainUnit`
- Idempotent

Request (`DeleteDomainUnitInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to delete a domain unit. |
| `identifier` | string | uri | yes | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit that you want to delete. |

Response (`DeleteDomainUnitOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteEnvironment`

- Deletes an environment in Amazon DataZone.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/environments/{identifier}` (success 204)
- CLI: `aws datazone delete-environment`
- boto3: `delete_environment` (client `datazone`)
- IAM actions: `datazone:DeleteEnvironment`
- Idempotent

Request (`DeleteEnvironmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the environment is deleted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the environment that is to be deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteEnvironmentAction`

- Deletes an action for the environment, for example, deletes a console link for an analytics tool that is available in this environment.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions/{identifier}` (success 204)
- CLI: `aws datazone delete-environment-action`
- boto3: `delete_environment_action` (client `datazone`)
- IAM actions: `datazone:DeleteEnvironmentAction`
- Idempotent

Request (`DeleteEnvironmentActionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which an environment action is deleted. |
| `environmentIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment where an environment action is deleted. |
| `identifier` | string | uri | yes |  | The ID of the environment action that is deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteEnvironmentBlueprint`

- Deletes a blueprint in Amazon DataZone.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/environment-blueprints/{identifier}` (success 204)
- CLI: `aws datazone delete-environment-blueprint`
- boto3: `delete_environment_blueprint` (client `datazone`)
- IAM actions: `datazone:DeleteEnvironmentBlueprint`
- Idempotent

Request (`DeleteEnvironmentBlueprintInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the blueprint is deleted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the blueprint that is deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteEnvironmentBlueprintConfiguration`

- Deletes the blueprint configuration in Amazon DataZone.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/environment-blueprint-configurations/{environmentBlueprintIdentifier}` (success 204)
- CLI: `aws datazone delete-environment-blueprint-configuration`
- boto3: `delete_environment_blueprint_configuration` (client `datazone`)
- IAM actions: `datazone:DeleteEnvironmentBlueprintConfiguration`
- Idempotent

Request (`DeleteEnvironmentBlueprintConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the blueprint configuration is deleted. |
| `environmentBlueprintIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the blueprint the configuration of which is deleted. |

Response (`DeleteEnvironmentBlueprintConfigurationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteEnvironmentProfile`

- Deletes an environment profile in Amazon DataZone.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/environment-profiles/{identifier}` (success 204)
- CLI: `aws datazone delete-environment-profile`
- boto3: `delete_environment_profile` (client `datazone`)
- IAM actions: `datazone:DeleteEnvironmentProfile`
- Idempotent

Request (`DeleteEnvironmentProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the environment profile is deleted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{0,36}$` | The ID of the environment profile that is deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteFormType`

- Deletes and metadata form type in Amazon DataZone.<br>Prerequisites:<br>- The form type must exist in the domain.<br>- The form type must not be in use by any asset types or assets.<br>- The domain must be valid and accessible.<br>- User must have delete permissions on the form type.<br>- Any dependencies (such as linked asset types) must be removed first.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/form-types/{formTypeIdentifier}` (success 204)
- CLI: `aws datazone delete-form-type`
- boto3: `delete_form_type` (client `datazone`)
- IAM actions: `datazone:DeleteFormType`

Request (`DeleteFormTypeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the metadata form type is deleted. |
| `formTypeIdentifier` | string | uri | yes | length 1..385; pattern `^(?!\.)[\w\.]*\w$` | The ID of the metadata form type that is deleted. |

Response (`DeleteFormTypeOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteGlossary`

- Deletes a business glossary in Amazon DataZone.<br>Prerequisites:<br>- The glossary must be in DISABLED state.<br>- The glossary must not have any glossary terms associated with it.<br>- The glossary must exist in the specified domain.<br>- The caller must have the `datazone:DeleteGlossary` permission in the domain and glossary.<br>- Glossary should not be linked to any active metadata forms.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/glossaries/{identifier}` (success 204)
- CLI: `aws datazone delete-glossary`
- boto3: `delete_glossary` (client `datazone`)
- IAM actions: `datazone:DeleteGlossary`
- Idempotent

Request (`DeleteGlossaryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the business glossary is deleted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the business glossary that is deleted. |

Response (`DeleteGlossaryOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteGlossaryTerm`

- Deletes a business glossary term in Amazon DataZone.<br>Prerequisites:<br>- Glossary term must exist and be active.<br>- The term must not be linked to other assets or child terms.<br>- Caller must have delete permissions in the domain/glossary.<br>- Ensure all associations (such as to assets or parent terms) are removed before deletion.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/glossary-terms/{identifier}` (success 204)
- CLI: `aws datazone delete-glossary-term`
- boto3: `delete_glossary_term` (client `datazone`)
- IAM actions: `datazone:DeleteGlossaryTerm`
- Idempotent

Request (`DeleteGlossaryTermInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the business glossary term is deleted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the business glossary term that is deleted. |

Response (`DeleteGlossaryTermOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteLineageEvent`

- Deletes the specified lineage event.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/lineage/events/{identifier}` (success 200)
- CLI: `aws datazone delete-lineage-event`
- boto3: `delete_lineage_event` (client `datazone`)
- IAM actions: `datazone:DeleteLineageEvent`
- Idempotent

Request (`DeleteLineageEventInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain. |
| `identifier` | string | uri | yes | pattern `^[a-z0-9]{14}$` | The ID of the lineage event. |

Response (`DeleteLineageEventOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-z0-9]{14}$` | The ID of the lineage event. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain. |
| `processingStatus` | [LineageEventProcessingStatus](shapes-2.md#lineageeventprocessingstatus) | body |  | The progressing status of the lineage event. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteListing`

- Deletes a listing (a record of an asset at a given time).
- HTTP: `DELETE /v2/domains/{domainIdentifier}/listings/{identifier}` (success 204)
- CLI: `aws datazone delete-listing`
- boto3: `delete_listing` (client `datazone`)
- IAM actions: `datazone:DeleteListing`
- Idempotent

Request (`DeleteListingInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the listing to be deleted. |

Response (`DeleteListingOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteNotebook`

- Deletes a [notebook](https://docs.aws.amazon.com/sagemaker-unified-studio/latest/userguide/notebooks.html) in Amazon SageMaker Unified Studio.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/notebooks/{identifier}` (success 200)
- CLI: `aws datazone delete-notebook`
- boto3: `delete_notebook` (client `datazone`)
- IAM actions: `datazone:DeleteNotebook`
- Idempotent

Request (`DeleteNotebookInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain in which the notebook exists. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook to delete. |

Response (`DeleteNotebookOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteProject`

- Deletes a project in Amazon DataZone.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/projects/{identifier}` (success 204)
- CLI: `aws datazone delete-project`
- boto3: `delete_project` (client `datazone`)
- IAM actions: `datazone:DeleteProject`
- Idempotent

Request (`DeleteProjectInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the project is deleted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that is to be deleted. |
| `skipDeletionCheck` | boolean | query `skipDeletionCheck` | no |  | Specifies the optional flag to delete all child entities within the project. |

Response (`DeleteProjectOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteProjectMembership`

- Deletes project membership in Amazon DataZone.
- HTTP: `POST /v2/domains/{domainIdentifier}/projects/{projectIdentifier}/deleteMembership` (success 204)
- CLI: `aws datazone delete-project-membership`
- boto3: `delete_project_membership` (client `datazone`)
- IAM actions: `datazone:DeleteProjectMembership`
- Idempotent

Request (`DeleteProjectMembershipInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain where project membership is deleted. |
| `projectIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone project the membership to which is deleted. |
| `member` | [Member](shapes-2.md#member) | body | yes |  | The project member whose project membership is deleted. |

Response (`DeleteProjectMembershipOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteProjectProfile`

- Deletes a project profile.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/project-profiles/{identifier}` (success 204)
- CLI: `aws datazone delete-project-profile`
- boto3: `delete_project_profile` (client `datazone`)
- IAM actions: `datazone:DeleteProjectProfile`
- Idempotent

Request (`DeleteProjectProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where a project profile is deleted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project profile that is deleted. |

Response (`DeleteProjectProfileOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteRule`

- Deletes a rule in Amazon DataZone. A rule is a formal agreement that enforces specific requirements across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance standards in data management processes. For instance, a metadata enforcement rule can specify the required information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment with organizational standards.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/rules/{identifier}` (success 204)
- CLI: `aws datazone delete-rule`
- boto3: `delete_rule` (client `datazone`)
- IAM actions: `datazone:DeleteRule`
- Idempotent

Request (`DeleteRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain that where the rule is to be deleted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the rule that is to be deleted. |

Response (`DeleteRuleOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteSubscriptionGrant`

- Deletes and subscription grant in Amazon DataZone.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/subscription-grants/{identifier}` (success 200)
- CLI: `aws datazone delete-subscription-grant`
- boto3: `delete_subscription_grant` (client `datazone`)
- IAM actions: `datazone:DeleteSubscriptionGrant`

Request (`DeleteSubscriptionGrantInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain where the subscription grant is deleted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription grant that is deleted. |

Response (`DeleteSubscriptionGrantOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription grant that is deleted. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the subscription grant that is deleted. |
| `updatedBy` | string | body |  | The Amazon DataZone user who updated the subscription grant that is deleted. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the subscription grant is deleted. |
| `createdAt` | timestamp | body |  | The timestamp of when the subscription grant that is deleted was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the subscription grant that is deleted was updated. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment in which the subscription grant is deleted. |
| `subscriptionTargetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription target associated with the subscription grant that is deleted. |
| `grantedEntity` | [GrantedEntity](shapes-2.md#grantedentity) | body |  | The entity to which the subscription is deleted. |
| `status` | [SubscriptionGrantOverallStatus](shapes-3.md#subscriptiongrantoverallstatus) | body |  | The status of the subscription grant that is deleted. |
| `assets` | list<[SubscribedAsset](shapes-3.md#subscribedasset)> | body |  | The assets for which the subsctiption grant that is deleted gave access. |
| `subscribedPrincipal` | [SubscribedPrincipal](shapes-4.md#subscribedprincipal) | body |  | The principal that has the subscription grant. |
| `subscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | body |  | The location in which the subscription grant is fulfilled. |
| `subscriptionId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$`; deprecated: Multiple subscriptions can exist for a single grant | The identifier of the subsctiption whose subscription grant is to be deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteSubscriptionRequest`

- Deletes a subscription request in Amazon DataZone.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/subscription-requests/{identifier}` (success 204)
- CLI: `aws datazone delete-subscription-request`
- boto3: `delete_subscription_request` (client `datazone`)
- IAM actions: `datazone:DeleteSubscriptionRequest`

Request (`DeleteSubscriptionRequestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the subscription request is deleted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription request that is deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteSubscriptionTarget`

- Deletes a subscription target in Amazon DataZone.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets/{identifier}` (success 204)
- CLI: `aws datazone delete-subscription-target`
- boto3: `delete_subscription_target` (client `datazone`)
- IAM actions: `datazone:DeleteSubscriptionTarget`

Request (`DeleteSubscriptionTargetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the subscription target is deleted. |
| `environmentIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone environment in which the subscription target is deleted. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription target that is deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteTimeSeriesDataPoints`

- Deletes the specified time series form for the specified asset.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points` (success 204)
- CLI: `aws datazone delete-time-series-data-points`
- boto3: `delete_time_series_data_points` (client `datazone`)
- IAM actions: `datazone:DeleteTimeSeriesDataPoints`
- Idempotent

Request (`DeleteTimeSeriesDataPointsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain that houses the asset for which you want to delete a time series form. |
| `entityIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset for which you want to delete a time series form. |
| `entityType` | [TimeSeriesEntityType](shapes-4.md#timeseriesentitytype) | uri | yes |  | The type of the asset for which you want to delete a time series form. |
| `formName` | string | query `formName` | yes | length 1..128 | The name of the time series form that you want to delete. |
| `clientToken` | string | query `clientToken` | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated if not provided. |

Response (`DeleteTimeSeriesDataPointsOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DisassociateEnvironmentRole`

- Disassociates the environment role in Amazon DataZone.
- HTTP: `DELETE /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/roles/{environmentRoleArn}` (success 200)
- CLI: `aws datazone disassociate-environment-role`
- boto3: `disassociate_environment_role` (client `datazone`)
- IAM actions: `datazone:DisassociateEnvironmentRole`

Request (`DisassociateEnvironmentRoleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which an environment role is disassociated. |
| `environmentIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment. |
| `environmentRoleArn` | string | uri | yes |  | The ARN of the environment role. |

Response (`DisassociateEnvironmentRoleOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DisassociateGovernedTerms`

- Disassociates restricted terms from an asset.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/disassociate-governed-terms` (success 200)
- CLI: `aws datazone disassociate-governed-terms`
- boto3: `disassociate_governed_terms` (client `datazone`)
- IAM actions: `datazone:DisassociateGovernedTerms`

Request (`DisassociateGovernedTermsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to disassociate restricted terms from an asset. |
| `entityIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of an asset from which you want to disassociate restricted terms. |
| `entityType` | [GovernedEntityType](shapes-2.md#governedentitytype) | uri | yes |  | The type of the asset from which you want to disassociate restricted terms. |
| `governedGlossaryTerms` | list<string> | body | yes | length 1..5 | The restricted glossary terms that you want to disassociate from an asset. |

Response (`DisassociateGovernedTermsOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetAccountPool`

- Gets the details of the account pool.
- HTTP: `GET /v2/domains/{domainIdentifier}/account-pools/{identifier}` (success 200)
- CLI: `aws datazone get-account-pool`
- boto3: `get_account_pool` (client `datazone`)
- IAM actions: `datazone:GetAccountPool`
- Read-only

Request (`GetAccountPoolInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain in which the account pool lives whose details are to be displayed. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the account pool whose details are to be displayed. |

Response (`GetAccountPoolOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain in which the account pool lives whose details are to be displayed. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the account pool. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the account pool. |
| `description` | string | body | length ..2048; sensitive | The description of the account pool. |
| `resolutionStrategy` | [ResolutionStrategy](shapes-3.md#resolutionstrategy) | body |  | The mechanism used to resolve the account selection from the account pool. |
| `accountSource` | [AccountSource](shapes-1.md#accountsource) | body |  | The source of accounts for the account pool. In the current release, it's either a static list of accounts provided by the customer or a custom Amazon Web Services Lambda handler. |
| `createdBy` | string | body |  | The user who created the account pool. |
| `createdAt` | timestamp | body |  | The timestamp at which the account pool was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp at which the account pool was last updated. |
| `updatedBy` | string | body |  | The user who last updated the account pool. |
| `domainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The domain unit ID of the account pool. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetAsset`

- Gets an Amazon DataZone asset.<br>An asset is the fundamental building block in Amazon DataZone, representing any data resource that needs to be cataloged and managed. It can take many forms, from Amazon S3 buckets and database tables to dashboards and machine learning models. Each asset contains comprehensive metadata about the resource, including its location, schema, ownership, and lineage information. Assets are essential for organizing and managing data resources across an organization, making them discoverable and usable while maintaining proper governance.<br>Before using the Amazon DataZone GetAsset command, ensure the following prerequisites are met:<br>- Domain identifier must exist and be valid<br>- Asset identifier must exist<br>- User must have the required permissions to perform the action
- HTTP: `GET /v2/domains/{domainIdentifier}/assets/{identifier}` (success 200)
- CLI: `aws datazone get-asset`
- boto3: `get_asset` (client `datazone`)
- IAM actions: `datazone:GetAsset`
- Read-only

Request (`GetAssetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain to which the asset belongs. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone asset.<br>This parameter supports either the value of `assetId` or `externalIdentifier` as input. If you are passing the value of `externalIdentifier`, you must prefix this value with `externalIdentifer%2F`. |
| `revision` | string | query `revision` | no | length 1..64 | The revision of the Amazon DataZone asset. |

Response (`GetAssetOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset. |
| `name` | string | body | length 1..256; sensitive | The name of the asset. |
| `typeIdentifier` | string | body | length 1..513; pattern `^(?!\.)[\w\.]*\w$` | The ID of the asset type. |
| `typeRevision` | string | body | length 1..64 | The revision of the asset type. |
| `externalIdentifier` | string | body | length 1..600 | The external ID of the asset. |
| `revision` | string | body | length 1..64 | The revision of the asset. |
| `description` | string | body | length ..2048; sensitive | The description of the Amazon DataZone asset. |
| `createdAt` | timestamp | body |  | The timestamp of when the asset was created. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the asset. |
| `firstRevisionCreatedAt` | timestamp | body |  | The timestamp of when the first revision of the asset was created. |
| `firstRevisionCreatedBy` | string | body |  | The Amazon DataZone user who created the first revision of the asset. |
| `glossaryTerms` | list<string> | body | length 1..20 | The business glossary terms attached to the asset. |
| `governedGlossaryTerms` | list<string> | body | length 0..20 | The restricted glossary terms attached to an asset. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project that owns the asset. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain to which the asset belongs. |
| `listing` | [AssetListingDetails](shapes-2.md#assetlistingdetails) | body |  | The listing of the asset. |
| `formsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | body | length 0..10 | The metadata forms attached to the asset. |
| `readOnlyFormsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | body | length 0..10 | The read-only metadata forms attached to the asset. |
| `latestTimeSeriesDataPointFormsOutput` | list<[TimeSeriesDataPointSummaryFormOutput](shapes-4.md#timeseriesdatapointsummaryformoutput)> | body |  | The latest data point that was imported into the time series form for the asset. |
| `ownershipTransfer` | [AssetOwnershipTransfer](shapes-1.md#assetownershiptransfer) | body |  | The most recent ownership transfer of the asset. The response omits this member if the asset has never had an ownership transfer. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetAssetFilter`

- Gets an asset filter.<br>Prerequisites:<br>- Domain (`--domain-identifier`), asset (`--asset-identifier`), and filter (`--identifier`) must all exist.<br>- The asset filter should not have been deleted.<br>- The asset must still exist (since the filter is linked to it).
- HTTP: `GET /v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters/{identifier}` (success 200)
- CLI: `aws datazone get-asset-filter`
- boto3: `get_asset_filter` (client `datazone`)
- IAM actions: `datazone:GetAssetFilter`
- Read-only

Request (`GetAssetFilterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to get an asset filter. |
| `assetIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data asset. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset filter. |

Response (`GetAssetFilterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset filter. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to get an asset filter. |
| `assetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data asset. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the asset filter. |
| `description` | string | body | length ..2048; sensitive | The description of the asset filter. |
| `status` | [FilterStatus](shapes-1.md#filterstatus) | body |  | The status of the asset filter. |
| `configuration` | [AssetFilterConfiguration](shapes-3.md#assetfilterconfiguration) | body |  | The configuration of the asset filter. |
| `createdAt` | timestamp | body |  | The timestamp at which the asset filter was created. |
| `errorMessage` | string | body |  | The error message that is displayed if the action does not complete successfully. |
| `effectiveColumnNames` | list<string> | body |  | The column names of the asset filter. |
| `effectiveRowFilter` | string | body |  | The row filter of the asset filter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetAssetType`

- Gets an Amazon DataZone asset type.<br>Asset types define the categories and characteristics of different kinds of data assets within Amazon DataZone.. They determine what metadata fields are required, what operations are possible, and how the asset integrates with other Amazon Web Services services. Asset types can range from built-in types like Amazon S3 buckets and Amazon Web Services Glue tables to custom types defined for specific organizational needs. Understanding asset types is crucial for properly organizing and managing different kinds of data resources.<br>Prerequisites:<br>- The asset type with identifier must exist in the domain. ResourceNotFoundException.<br>- You must have the GetAssetType permission.<br>- Ensure the domain-identifier value is correct and accessible.
- HTTP: `GET /v2/domains/{domainIdentifier}/asset-types/{identifier}` (success 200)
- CLI: `aws datazone get-asset-type`
- boto3: `get_asset_type` (client `datazone`)
- IAM actions: `datazone:GetAssetType`
- Read-only

Request (`GetAssetTypeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the asset type exists. |
| `identifier` | string | uri | yes | length 1..513; pattern `^(?!\.)[\w\.]*\w$` | The ID of the asset type. |
| `revision` | string | query `revision` | no | length 1..64 | The revision of the asset type. |

Response (`GetAssetTypeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the asset type exists. |
| `name` | string | body | length 1..256; pattern `^[^\.]*` | The name of the asset type. |
| `revision` | string | body | length 1..64 | The revision of the asset type. |
| `description` | string | body | length ..2048; sensitive | The description of the asset type. |
| `formsOutput` | map<string, [FormEntryOutput](shapes-1.md#formentryoutput)> | body | length 0..10 | The metadata forms attached to the asset type. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone project that owns the asset type. |
| `originDomainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the asset type was originally created. |
| `originProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone project in which the asset type was originally created. |
| `createdAt` | timestamp | body |  | The timestamp of when the asset type was created. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the asset type. |
| `updatedAt` | timestamp | body |  | The timestamp of when the asset type was updated. |
| `updatedBy` | string | body |  | The Amazon DataZone user that updated the asset type. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetConnection`

- Gets a connection. In Amazon DataZone, a connection enables you to connect your resources (domains, projects, and environments) to external resources and services.
- HTTP: `GET /v2/domains/{domainIdentifier}/connections/{identifier}` (success 200)
- CLI: `aws datazone get-connection`
- boto3: `get_connection` (client `datazone`)
- IAM actions: `datazone:GetConnection`
- Read-only

Request (`GetConnectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where we get the connection. |
| `identifier` | string | uri | yes | length ..128 | The connection ID. |
| `withSecret` | boolean | query `withSecret` | no |  | Specifies whether a connection has a secret. |

Response (`GetConnectionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectionCredentials` | [ConnectionCredentials](shapes-1.md#connectioncredentials) | body | sensitive | Connection credentials. |
| `configurations` | list<[Configuration](shapes-1.md#configuration)> | body |  | The configurations of the connection. |
| `connectionId` | string | body | length ..128 | The ID of the connection. |
| `description` | string | body | length ..2048; sensitive | Connection description. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The domain ID of the connection. |
| `domainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The domain unit ID of the connection. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment. |
| `environmentUserRole` | string | body |  | The environment user role. |
| `name` | string | body | length ..64 | The name of the connection. |
| `physicalEndpoints` | list<[PhysicalEndpoint](shapes-3.md#physicalendpoint)> | body |  | The physical endpoints of the connection. |
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project. |
| `props` | [ConnectionPropertiesOutput](shapes-4.md#connectionpropertiesoutput) | body |  | Connection props. |
| `type` | [ConnectionType](shapes-1.md#connectiontype) | body |  | The type of the connection. |
| `scope` | [ConnectionScope](shapes-1.md#connectionscope) | body |  | The scope of the connection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetDataExportConfiguration`

- Gets data export configuration details.
- HTTP: `GET /v2/domains/{domainIdentifier}/data-export-configuration`
- CLI: `aws datazone get-data-export-configuration`
- boto3: `get_data_export_configuration` (client `datazone`)
- IAM actions: `datazone:GetDataExportConfiguration`
- Read-only

Request (`GetDataExportConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to get the data export configuration details. |

Response (`GetDataExportConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `isExportEnabled` | boolean | body |  | Specifies whether the export is enabled. |
| `status` | [ConfigurationStatus](shapes-1.md#configurationstatus) | body |  | The status of the data export configuration. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body |  | The encryption configuration as part of the data export configuration details. |
| `s3TableBucketArn` | string | body |  | The Amazon S3 table bucket ARN as part of the data export configuration details. |
| `createdAt` | timestamp | body |  | The timestamp at which the data export configuration report was created. |
| `updatedAt` | timestamp | body |  | The timestamp at which the data export configuration report was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetDataProduct`

- Gets the data product.<br>Prerequisites:<br>- The data product ID must exist.<br>- The domain must be valid and accessible.<br>- User must have read or discovery permissions for the data product.
- HTTP: `GET /v2/domains/{domainIdentifier}/data-products/{identifier}` (success 200)
- CLI: `aws datazone get-data-product`
- boto3: `get_data_product` (client `datazone`)
- IAM actions: `datazone:GetDataProduct`
- Read-only

Request (`GetDataProductInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the data product lives. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data product. |
| `revision` | string | query `revision` | no | length 1..64 | The revision of the data product. |

Response (`GetDataProductOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the data product lives. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data product. |
| `revision` | string | body | length 1..64 | The revision of the data product. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the owning project of the data product. |
| `name` | string | body | length 1..64; sensitive | The name of the data product. |
| `status` | [DataProductStatus](shapes-1.md#dataproductstatus) | body | model default `"CREATED"` | The status of the data product. |
| `description` | string | body | length 1..4096; sensitive | The description of the data product. |
| `glossaryTerms` | list<string> | body | length 1..20 | The glossary terms of the data product. |
| `items` | list<[DataProductItem](shapes-1.md#dataproductitem)> | body | length 1.. | The data assets of the data product. |
| `formsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | body | length 0..10 | The metadata forms of the data product. |
| `createdAt` | timestamp | body |  | The timestamp at which the data product is created. |
| `createdBy` | string | body |  | The user who created the data product. |
| `firstRevisionCreatedAt` | timestamp | body |  | The timestamp at which the first revision of the data product is created. |
| `firstRevisionCreatedBy` | string | body |  | The user who created the first revision of the data product. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetDataSource`

- Gets an Amazon DataZone data source.
- HTTP: `GET /v2/domains/{domainIdentifier}/data-sources/{identifier}` (success 200)
- CLI: `aws datazone get-data-source`
- boto3: `get_data_source` (client `datazone`)
- IAM actions: `datazone:GetDataSource`
- Read-only

Request (`GetDataSourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the data source exists. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone data source. |

Response (`GetDataSourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data source. |
| `status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | body |  | The status of the data source. |
| `type` | string | body | length 1..256 | The type of the data source. |
| `name` | string | body | length 1..256; sensitive | The name of the data source. |
| `description` | string | body | length ..2048; sensitive | The description of the data source. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the data source exists. |
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project where the data source creates and publishes assets. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment where this data source creates and publishes assets, |
| `connectionId` | string | body |  | The ID of the connection. |
| `configuration` | [DataSourceConfigurationOutput](shapes-3.md#datasourceconfigurationoutput) | body |  | The configuration of the data source. |
| `recommendation` | [RecommendationConfiguration](shapes-3.md#recommendationconfiguration) | body |  | The recommendation configuration of the data source. |
| `enableSetting` | [EnableSetting](shapes-1.md#enablesetting) | body |  | Specifies whether this data source is enabled or not. |
| `publishOnImport` | boolean | body |  | Specifies whether the assets that this data source creates in the inventory are to be also automatically published to the catalog. |
| `assetFormsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | body | length 0..10 | The metadata forms attached to the assets created by this data source. |
| `schedule` | [ScheduleConfiguration](shapes-4.md#scheduleconfiguration) | body | sensitive | The schedule of the data source runs. |
| `lastRunStatus` | [DataSourceRunStatus](shapes-1.md#datasourcerunstatus) | body |  | The status of the last run of the data source. |
| `lastRunAt` | timestamp | body |  | The timestamp of the last run of the data source. |
| `lastRunErrorMessage` | [DataSourceErrorMessage](shapes-1.md#datasourceerrormessage) | body |  | Specifies the error message that is returned if the operation cannot be successfully completed. |
| `lastRunAssetCount` | integer | body |  | The number of assets created by the data source during its last run. |
| `errorMessage` | [DataSourceErrorMessage](shapes-1.md#datasourceerrormessage) | body |  | Specifies the error message that is returned if the operation cannot be successfully completed. |
| `createdAt` | timestamp | body |  | The timestamp of when the data source was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the data source was updated. |
| `selfGrantStatus` | [SelfGrantStatusOutput](shapes-3.md#selfgrantstatusoutput) | body |  | Specifies the status of the self-granting functionality. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetDataSourceRun`

- Gets an Amazon DataZone data source run.
- HTTP: `GET /v2/domains/{domainIdentifier}/data-source-runs/{identifier}` (success 200)
- CLI: `aws datazone get-data-source-run`
- boto3: `get_data_source_run` (client `datazone`)
- IAM actions: `datazone:GetDataSourceRun`
- Read-only

Request (`GetDataSourceRunInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain in which this data source run was performed. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data source run. |

Response (`GetDataSourceRunOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain in which this data source run was performed. |
| `dataSourceId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data source for this data source run. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data source run. |
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project in which this data source run occured. |
| `status` | [DataSourceRunStatus](shapes-1.md#datasourcerunstatus) | body |  | The status of this data source run. |
| `type` | [DataSourceRunType](shapes-1.md#datasourceruntype) | body |  | The type of this data source run. |
| `dataSourceConfigurationSnapshot` | string | body |  | The configuration snapshot of the data source run. |
| `runStatisticsForAssets` | [RunStatisticsForAssets](shapes-3.md#runstatisticsforassets) | body |  | The asset statistics from this data source run. |
| `lineageSummary` | [DataSourceRunLineageSummary](shapes-2.md#datasourcerunlineagesummary) | body |  | The summary of the data lineage. |
| `errorMessage` | [DataSourceErrorMessage](shapes-1.md#datasourceerrormessage) | body |  | Specifies the error message that is returned if the operation cannot be successfully completed. |
| `createdAt` | timestamp | body |  | The timestamp of when the data source run was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when this data source run was updated. |
| `startedAt` | timestamp | body |  | The timestamp of when this data source run started. |
| `stoppedAt` | timestamp | body |  | The timestamp of when this data source run stopped. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetDesignation`

- Gets the details of a designation, including its Cedar permit policy. Returns the full designation record for both system-managed and user-created designations.
- HTTP: `GET /v2/domains/{domainIdentifier}/designations/{identifier}` (success 200)
- CLI: `aws datazone get-designation`
- boto3: `get_designation` (client `datazone`)
- IAM actions: `datazone:GetDesignation`
- Read-only

Request (`GetDesignationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain that contains the designation. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique ID of the designation to retrieve. |

Response (`GetDesignationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain that contains the designation. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique ID of the designation. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$` | The name of the designation. The name is unique within the domain. |
| `description` | string | body | length ..2048; sensitive | A human-readable description of the designation and its intended use. |
| `designationType` | [DesignationType](shapes-1.md#designationtype) | body |  | The classification of this designation. Valid values:<br>- `MANAGED` — System-defined designations that cannot be modified or deleted.<br>- `USER_CREATED` — Designations created through `CreateDesignation`. |
| `policy` | string | body | length 1..10000 | The Cedar permit policy that governs the actions holders of this designation are allowed to perform. |
| `deletionProtection` | boolean | body |  | Specifies whether deletion protection is enabled for this designation. When `true`, `DeleteDesignation` is rejected until protection is disabled through `UpdateDesignation`. |
| `createdBy` | string | body |  | The identifier of the Amazon DataZone user who created the designation. |
| `createdAt` | timestamp | body |  | The date and time when the designation was created. |
| `lastUpdatedAt` | timestamp | body |  | The date and time when the designation was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetDomain`

- Gets an Amazon DataZone domain.
- HTTP: `GET /v2/domains/{identifier}` (success 200)
- CLI: `aws datazone get-domain`
- boto3: `get_domain` (client `datazone`)
- IAM actions: `datazone:GetDomain`
- Read-only

Request (`GetDomainInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the specified Amazon DataZone domain. |

Response (`GetDomainOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the specified Amazon DataZone domain. |
| `rootDomainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the root domain in Amazon Datazone. |
| `name` | string | body |  | The name of the Amazon DataZone domain. |
| `description` | string | body |  | The description of the Amazon DataZone domain. |
| `singleSignOn` | [SingleSignOn](shapes-4.md#singlesignon) | body |  | The single sing-on option of the specified Amazon DataZone domain. |
| `domainExecutionRole` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The domain execution role with which the Amazon DataZone domain is created. |
| `arn` | string | body |  | The ARN of the specified Amazon DataZone domain. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The identifier of the Amazon Web Services Key Management Service (KMS) key that is used to encrypt the Amazon DataZone domain, metadata, and reporting data. |
| `status` | [DomainStatus](shapes-1.md#domainstatus) | body |  | The status of the specified Amazon DataZone domain. |
| `portalUrl` | string | body |  | The URL of the data portal for this Amazon DataZone domain. |
| `createdAt` | timestamp | body |  | The timestamp of when the Amazon DataZone domain was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp of when the Amazon DataZone domain was last updated. |
| `tags` | map<string, string> | body |  | The tags specified for the Amazon DataZone domain. |
| `domainVersion` | [DomainVersion](shapes-1.md#domainversion) | body |  | The version of the domain. |
| `serviceRole` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The service role of the domain. |
| `failureReasons` | list<[FailureReason](shapes-1.md#failurereason)> | body |  | The list of failure reasons for resources that Amazon DataZone could not delete during a cascade deletion of the domain. |
| `deleteProgress` | [DeleteProgress](shapes-1.md#deleteprogress) | body |  | The progress of the current domain deletion, including the number of projects that Amazon DataZone successfully deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetDomainUnit`

- Gets the details of the specified domain unit.
- HTTP: `GET /v2/domains/{domainIdentifier}/domain-units/{identifier}` (success 200)
- CLI: `aws datazone get-domain-unit`
- boto3: `get_domain_unit` (client `datazone`)
- IAM actions: `datazone:GetDomainUnit`
- Read-only

Request (`GetDomainUnitInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to get a domain unit. |
| `identifier` | string | uri | yes | length 1..256; pattern `^[a-z0-9_\-]+$` | The identifier of the domain unit that you want to get. |

Response (`GetDomainUnitOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain in which the domain unit lives. |
| `name` | string | body | length 1..128; pattern `^[\w -]+$`; sensitive | The name of the domain unit. |
| `parentDomainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the parent domain unit. |
| `description` | string | body | length ..2048; sensitive | The description of the domain unit. |
| `owners` | list<[DomainUnitOwnerProperties](shapes-1.md#domainunitownerproperties)> | body | length ..20 | The owners of the domain unit. |
| `createdAt` | timestamp | body |  | The time stamp at which the domain unit was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp at which the domain unit was last updated. |
| `createdBy` | string | body |  | The user who created the domain unit. |
| `lastUpdatedBy` | string | body |  | The user who last updated the domain unit. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetEnvironment`

- Gets an Amazon DataZone environment.
- HTTP: `GET /v2/domains/{domainIdentifier}/environments/{identifier}` (success 200)
- CLI: `aws datazone get-environment`
- boto3: `get_environment` (client `datazone`)
- IAM actions: `datazone:GetEnvironment`
- Read-only

Request (`GetEnvironmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain where the environment exists. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone environment. |

Response (`GetEnvironmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone project in which this environment is created. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain where the environment exists. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the environment. |
| `createdAt` | timestamp | body |  | The timestamp of when the environment was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when this environment was updated. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the environment. |
| `description` | string | body | length ..2048; sensitive | The description of the environment. |
| `environmentProfileId` | string | body | pattern `^[a-zA-Z0-9_-]{0,36}$`; model default `""` | The ID of the environment profile with which the environment is created. |
| `awsAccountId` | string | body | pattern `^\d{12}$` | The ID of the Amazon Web Services account where the environment exists. |
| `awsAccountRegion` | string | body | pattern `^[a-z]{2}-[a-z]{4,10}-\d$` | The Amazon Web Services region where the environment exists. |
| `provider` | string | body |  | The provider of this Amazon DataZone environment. |
| `provisionedResources` | list<[Resource](shapes-3.md#resource)> | body |  | The provisioned resources of this Amazon DataZone environment. |
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | body |  | The status of this Amazon DataZone environment. |
| `environmentActions` | list<[ConfigurableEnvironmentAction](shapes-1.md#configurableenvironmentaction)> | body |  | The actions of the environment. |
| `glossaryTerms` | list<string> | body | length 1..20 | The business glossary terms that can be used in this environment. |
| `userParameters` | list<[CustomParameter](shapes-1.md#customparameter)> | body |  | The user parameters of this Amazon DataZone environment. |
| `lastDeployment` | [Deployment](shapes-1.md#deployment) | body |  | The details of the last deployment of the environment. |
| `provisioningProperties` | [ProvisioningProperties](shapes-3.md#provisioningproperties) | body |  | The provisioning properties of this Amazon DataZone environment. |
| `deploymentProperties` | [DeploymentProperties](shapes-1.md#deploymentproperties) | body |  | The deployment properties of the environment. |
| `environmentBlueprintId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The blueprint with which the environment is created. |
| `environmentConfigurationId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$`; sensitive | The configuration ID that is used to create the environment. |
| `environmentConfigurationName` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The configuration name that is used to create the environment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetEnvironmentAction`

- Gets the specified environment action.
- HTTP: `GET /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions/{identifier}` (success 200)
- CLI: `aws datazone get-environment-action`
- boto3: `get_environment_action` (client `datazone`)
- IAM actions: `datazone:GetEnvironmentAction`
- Read-only

Request (`GetEnvironmentActionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the `GetEnvironmentAction` API is invoked. |
| `environmentIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The environment ID of the environment action. |
| `identifier` | string | uri | yes |  | The ID of the environment action |

Response (`GetEnvironmentActionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the environment action lives. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The environment ID of the environment action. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment action. |
| `name` | string | body |  | The name of the environment action. |
| `parameters` | [ActionParameters](shapes-1.md#actionparameters) | body |  | The parameters of the environment action. |
| `description` | string | body |  | The description of the environment action. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetEnvironmentBlueprint`

- Gets an Amazon DataZone blueprint.
- HTTP: `GET /v2/domains/{domainIdentifier}/environment-blueprints/{identifier}` (success 200)
- CLI: `aws datazone get-environment-blueprint`
- boto3: `get_environment_blueprint` (client `datazone`)
- IAM actions: `datazone:GetEnvironmentBlueprint`
- Read-only

Request (`GetEnvironmentBlueprintInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the domain in which this blueprint exists. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of this Amazon DataZone blueprint. |

Response (`GetEnvironmentBlueprintOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of this Amazon DataZone blueprint. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$` | The name of this Amazon DataZone blueprint. |
| `description` | string | body | length ..2048; sensitive | The description of this Amazon DataZone blueprint. |
| `provider` | string | body |  | The provider of this Amazon DataZone blueprint. |
| `provisioningProperties` | [ProvisioningProperties](shapes-3.md#provisioningproperties) | body |  | The provisioning properties of this Amazon DataZone blueprint. |
| `deploymentProperties` | [DeploymentProperties](shapes-1.md#deploymentproperties) | body |  | The deployment properties of this Amazon DataZone blueprint. |
| `userParameters` | list<[CustomParameter](shapes-1.md#customparameter)> | body |  | The user parameters of this blueprint. |
| `glossaryTerms` | list<string> | body | length 1..20 | The glossary terms attached to this Amazon DataZone blueprint. |
| `blueprintCategory` | [BlueprintCategory](shapes-1.md#blueprintcategory) | body |  | The category of this Amazon DataZone blueprint. The only valid value is `TOOLING`, which indicates a blueprint that provisions the tooling resources of a project. |
| `createdAt` | timestamp | body |  | A timestamp of when this blueprint was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when this blueprint was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetEnvironmentBlueprintConfiguration`

- Gets the blueprint configuration in Amazon DataZone.
- HTTP: `GET /v2/domains/{domainIdentifier}/environment-blueprint-configurations/{environmentBlueprintIdentifier}` (success 200)
- CLI: `aws datazone get-environment-blueprint-configuration`
- boto3: `get_environment_blueprint_configuration` (client `datazone`)
- IAM actions: `datazone:GetEnvironmentBlueprintConfiguration`
- Read-only

Request (`GetEnvironmentBlueprintConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain where this blueprint exists. |
| `environmentBlueprintIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | He ID of the blueprint. |

Response (`GetEnvironmentBlueprintConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain where this blueprint exists. |
| `environmentBlueprintId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the blueprint. |
| `provisioningRoleArn` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The ARN of the provisioning role with which this blueprint is created. |
| `environmentRolePermissionBoundary` | string | body | pattern `^arn:aws[^:]*:iam::(aws\|\d{12}):policy/[\w+=,.@-]*$` | The environment role permissions boundary. |
| `manageAccessRoleArn` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The ARN of the manage access role with which this blueprint is created. |
| `enabledRegions` | list<string> | body | length 0.. | The Amazon Web Services regions in which this blueprint is enabled. |
| `regionalParameters` | map<string, map<string, string>> | body |  | The regional parameters of the blueprint. |
| `allowUserProvidedConfigurations` | boolean | body |  | Specifies whether user-provided resource configurations are allowed for the environment blueprint. |
| `createdAt` | timestamp | body |  | The timestamp of when this blueprint was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when this blueprint was upated. |
| `resourceConfigurations` | list<[ResourceConfiguration](shapes-3.md#resourceconfiguration)> | body | length 0..10 | The resource configurations of the environment blueprint. |
| `provisioningConfigurations` | list<[ProvisioningConfiguration](shapes-3.md#provisioningconfiguration)> | body |  | The provisioning configuration of a blueprint. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetEnvironmentCredentials`

- Gets the credentials of an environment in Amazon DataZone.
- HTTP: `GET /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/credentials` (success 200)
- CLI: `aws datazone get-environment-credentials`
- boto3: `get_environment_credentials` (client `datazone`)
- IAM actions: `datazone:GetEnvironmentCredentials`
- Read-only

Request (`GetEnvironmentCredentialsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this environment and its credentials exist. |
| `environmentIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment whose credentials this operation gets. |

Response (`GetEnvironmentCredentialsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessKeyId` | string | body |  | The access key ID of the environment. |
| `secretAccessKey` | string | body |  | The secret access key of the environment credentials. |
| `sessionToken` | string | body |  | The session token of the environment credentials. |
| `expiration` | timestamp | body |  | The expiration timestamp of the environment credentials. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetEnvironmentProfile`

- Gets an evinronment profile in Amazon DataZone.
- HTTP: `GET /v2/domains/{domainIdentifier}/environment-profiles/{identifier}` (success 200)
- CLI: `aws datazone get-environment-profile`
- boto3: `get_environment_profile` (client `datazone`)
- IAM actions: `datazone:GetEnvironmentProfile`
- Read-only

Request (`GetEnvironmentProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this environment profile exists. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{0,36}$` | The ID of the environment profile. |

Response (`GetEnvironmentProfileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{0,36}$` | The ID of the environment profile. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this environment profile exists. |
| `awsAccountId` | string | body | pattern `^\d{12}$` | The ID of the Amazon Web Services account where this environment profile exists. |
| `awsAccountRegion` | string | body | pattern `^[a-z]{2}-[a-z]{4,10}-\d$` | The Amazon Web Services region where this environment profile exists. |
| `createdBy` | string | body |  | The Amazon DataZone user who created this environment profile. |
| `createdAt` | timestamp | body |  | The timestamp of when this environment profile was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when this environment profile was upated. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the environment profile. |
| `description` | string | body | length ..2048; sensitive | The description of the environment profile. |
| `environmentBlueprintId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the blueprint with which this environment profile is created. |
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone project in which this environment profile is created. |
| `userParameters` | list<[CustomParameter](shapes-1.md#customparameter)> | body |  | The user parameters of the environment profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetFormType`

- Gets a metadata form type in Amazon DataZone.<br>Form types define the structure and validation rules for collecting metadata about assets in Amazon DataZone. They act as templates that ensure consistent metadata capture across similar types of assets, while allowing for customization to meet specific organizational needs. Form types can include required fields, validation rules, and dependencies, helping maintain high-quality metadata that makes data assets more discoverable and usable.<br>- The form type with the specified identifier must exist in the given domain.<br>- The domain must be valid and active.<br>- User must have permission on the form type.<br>- The form type should not be deleted or in an invalid state.<br>One use case for this API is to determine whether a form field is indexed for search.<br>A searchable field will be annotated with `@amazon.datazone#searchable`. By default, searchable fields are indexed for semantic search, where related query terms will match the attribute value even if they are not stemmed or keyword matches. If a field is indexed technical identifier search, it will be annotated with `@amazon.datazone#searchable(modes:["TECHNICAL"])`. If a field is indexed for lexical search (supports stemmed and prefix matches but not semantic matches), it will be annotated with `@amazon.datazone#searchable(modes:["LEXICAL"])`.<br>A field storing glossary term IDs (which is filterable) will be annotated with `@amazon.datazone#glossaryterm("${glossaryId}")`.
- HTTP: `GET /v2/domains/{domainIdentifier}/form-types/{formTypeIdentifier}` (success 200)
- CLI: `aws datazone get-form-type`
- boto3: `get_form_type` (client `datazone`)
- IAM actions: `datazone:GetFormType`
- Read-only

Request (`GetFormTypeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this metadata form type exists. |
| `formTypeIdentifier` | string | uri | yes | length 1..385; pattern `^(?!\.)[\w\.]*\w$` | The ID of the metadata form type. |
| `revision` | string | query `revision` | no | length 1..64 | The revision of this metadata form type. |

Response (`GetFormTypeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this metadata form type exists. |
| `name` | string | body | length 1..128; pattern `^(amazon.datazone.)?(?![0-9_])\w+$\|^_\w*[a-zA-Z0-9]\w*$`; sensitive | The name of the metadata form type. |
| `revision` | string | body | length 1..64 | The revision of the metadata form type. |
| `model` | [Model](shapes-2.md#model) | body | sensitive | The model of the metadata form type. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project that owns this metadata form type. |
| `originDomainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the metadata form type was originally created. |
| `originProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project in which this metadata form type was originally created. |
| `status` | [FormTypeStatus](shapes-1.md#formtypestatus) | body |  | The status of the metadata form type. |
| `createdAt` | timestamp | body |  | The timestamp of when this metadata form type was created. |
| `createdBy` | string | body |  | The Amazon DataZone user who created this metadata form type. |
| `description` | string | body | length ..2048; sensitive | The description of the metadata form type. |
| `imports` | list<[Import](shapes-2.md#import)> | body | length 1..10 | The imports of the metadata form type. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `DeleteDataSource`: `clientToken` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is no longer required for idempotency.", since "2024-12-02").
- Deprecated: output members of the operation `DeleteSubscriptionGrant`: `subscriptionId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Multiple subscriptions can exist for a single grant").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_datazone.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/datazone/2018-05-10/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/datazone/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
