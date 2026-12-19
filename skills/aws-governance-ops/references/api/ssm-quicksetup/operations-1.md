---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-quicksetup/service/2018-05-10/ssm-quicksetup-2018-05-10.json
---

# AWS Systems Manager QuickSetup operations (ssm-quicksetup)

## Signature / Usage

Operations of `ssm-quicksetup` (sdkId `SSM QuickSetup`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateConfigurationManager`, built from the `smithy.api#http` trait; no values or body.

```http
POST /configurationManager HTTP/1.1
```

## Options / Props

### `CreateConfigurationManager`

- Creates a Quick Setup configuration manager resource. This object is a collection of desired state configurations for multiple configuration definitions and summaries describing the deployments of those definitions.
- HTTP: `POST /configurationManager` (success 200)
- CLI: `aws ssm-quicksetup create-configuration-manager`
- boto3: `create_configuration_manager` (client `ssm-quicksetup`)
- IAM actions: `ssm-quicksetup:CreateConfigurationManager`, `ssm-quicksetup:TagResource`, `iam:PassRole`

Request (`CreateConfigurationManagerInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | no | pattern `^[ A-Za-z0-9._-]{0,120}$` | A name for the configuration manager. |
| `Description` | string | body | no | pattern `^.{0,512}$` | A description of the configuration manager. |
| `ConfigurationDefinitions` | list<[ConfigurationDefinitionInput](shapes-1.md#configurationdefinitioninput)> | body | yes |  | The definition of the Quick Setup configuration that the configuration manager deploys. |
| `Tags` | map<string, string> | body | no | sensitive | Key-value pairs of metadata to assign to the configuration manager. |

Response (`CreateConfigurationManagerOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ManagerArn` | string | body |  | The ARN for the newly created configuration manager. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteConfigurationManager`

- Deletes a configuration manager.
- HTTP: `DELETE /configurationManager/{ManagerArn}` (success 200)
- CLI: `aws ssm-quicksetup delete-configuration-manager`
- boto3: `delete_configuration_manager` (client `ssm-quicksetup`)
- IAM actions: `ssm-quicksetup:DeleteConfigurationManager`, `iam:PassRole`
- Idempotent

Request (`DeleteConfigurationManagerInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ManagerArn` | string | uri | yes | pattern `^arn:aws:ssm-quicksetup:([^:]+):(\d{12}):configuration-manager/[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | The ID of the configuration manager. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetConfiguration`

- Returns details about the specified configuration.
- HTTP: `GET /getConfiguration/{ConfigurationId}` (success 200)
- CLI: `aws ssm-quicksetup get-configuration`
- boto3: `get_configuration` (client `ssm-quicksetup`)
- IAM actions: `ssm-quicksetup:GetConfiguration`
- Read-only

Request (`GetConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationId` | string | uri | yes | pattern `^[a-zA-Z0-9-_/:]{1,100}$` | A service generated identifier for the configuration. |

Response (`GetConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body |  | A service generated identifier for the configuration. |
| `ManagerArn` | string | body |  | The ARN of the configuration manager. |
| `ConfigurationDefinitionId` | string | body |  | The ID of the configuration definition. |
| `Type` | string | body |  | The type of the Quick Setup configuration. |
| `TypeVersion` | string | body |  | The version of the Quick Setup type used. |
| `Account` | string | body |  | The ID of the Amazon Web Services account where the configuration was deployed. |
| `Region` | string | body |  | The Amazon Web Services Region where the configuration was deployed. |
| `CreatedAt` | timestamp | body |  | The datetime stamp when the configuration manager was created. |
| `LastModifiedAt` | timestamp | body |  | The datetime stamp when the configuration manager was last updated. |
| `StatusSummaries` | list<[StatusSummary](shapes-1.md#statussummary)> | body |  | A summary of the state of the configuration manager. This includes deployment statuses, association statuses, drift statuses, health checks, and more. |
| `Parameters` | map<string, string> | body |  | The parameters for the configuration definition type. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetConfigurationManager`

- Returns a configuration manager.
- HTTP: `GET /configurationManager/{ManagerArn}` (success 200)
- CLI: `aws ssm-quicksetup get-configuration-manager`
- boto3: `get_configuration_manager` (client `ssm-quicksetup`)
- IAM actions: `ssm-quicksetup:GetConfigurationManager`
- Read-only

Request (`GetConfigurationManagerInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ManagerArn` | string | uri | yes | length 1..; pattern `^arn:aws:ssm-quicksetup:([^:]+):(\d{12}):configuration-manager/[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | The ARN of the configuration manager. |

Response (`GetConfigurationManagerOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ManagerArn` | string | body |  | The ARN of the configuration manager. |
| `Description` | string | body |  | The description of the configuration manager. |
| `Name` | string | body |  | The name of the configuration manager. |
| `CreatedAt` | timestamp | body |  | The datetime stamp when the configuration manager was created. |
| `LastModifiedAt` | timestamp | body |  | The datetime stamp when the configuration manager was last updated. |
| `StatusSummaries` | list<[StatusSummary](shapes-1.md#statussummary)> | body |  | A summary of the state of the configuration manager. This includes deployment statuses, association statuses, drift statuses, health checks, and more. |
| `ConfigurationDefinitions` | list<[ConfigurationDefinition](shapes-1.md#configurationdefinition)> | body |  | The configuration definitions association with the configuration manager. |
| `Tags` | map<string, string> | body | sensitive | Key-value pairs of metadata to assign to the configuration manager. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceSettings`

- Returns settings configured for Quick Setup in the requesting Amazon Web Services account and Amazon Web Services Region.
- HTTP: `GET /serviceSettings` (success 200)
- CLI: `aws ssm-quicksetup get-service-settings`
- boto3: `get_service_settings` (client `ssm-quicksetup`)
- IAM actions: `ssm-quicksetup:GetServiceSettings`
- Read-only

Request: none

Response (`GetServiceSettingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ServiceSettings` | [ServiceSettings](shapes-1.md#servicesettings) | body |  | Returns details about the settings for Quick Setup in the requesting Amazon Web Services account and Amazon Web Services Region. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListConfigurationManagers`

- Returns Quick Setup configuration managers.
- HTTP: `POST /listConfigurationManagers` (success 200)
- CLI: `aws ssm-quicksetup list-configuration-managers`
- boto3: `list_configuration_managers` (client `ssm-quicksetup`)
- IAM actions: `ssm-quicksetup:ListConfigurationManagers`
- Paginated: items `ConfigurationManagersList`, inputToken `StartingToken`, outputToken `NextToken`, pageSize `MaxItems`

Request (`ListConfigurationManagersInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartingToken` | string | body | no | length ..1024; pattern `^[A-Za-z0-9+=@_\/\s-]*$` | The token to use when requesting a specific set of items from a list. |
| `MaxItems` | integer | body | no | range 1..100 | Specifies the maximum number of configuration managers that are returned by the request. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | body | no |  | Filters the results returned by the request. |

Response (`ListConfigurationManagersOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationManagersList` | list<[ConfigurationManagerSummary](shapes-1.md#configurationmanagersummary)> | body |  | The configuration managers returned by the request. |
| `NextToken` | string | body |  | The token to use when requesting the next set of configuration managers. If there are no additional operations to return, the string is empty. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListConfigurations`

- Returns configurations deployed by Quick Setup in the requesting Amazon Web Services account and Amazon Web Services Region.
- HTTP: `POST /listConfigurations` (success 200)
- CLI: `aws ssm-quicksetup list-configurations`
- boto3: `list_configurations` (client `ssm-quicksetup`)
- IAM actions: `ssm-quicksetup:ListConfigurations`
- Paginated: items `ConfigurationsList`, inputToken `StartingToken`, outputToken `NextToken`, pageSize `MaxItems`
- Read-only

Request (`ListConfigurationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartingToken` | string | body | no | length ..1024; pattern `^[A-Za-z0-9+=@_\|\/\s-]*$` | The token to use when requesting a specific set of items from a list. |
| `MaxItems` | integer | body | no | range 1..100 | Specifies the maximum number of configurations that are returned by the request. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | body | no |  | Filters the results returned by the request. |
| `ManagerArn` | string | body | no | pattern `^arn:aws:ssm-quicksetup:([^:]+):(\d{12}):configuration-manager/[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | The ARN of the configuration manager. |
| `ConfigurationDefinitionId` | string | body | no | pattern `^[a-z0-9-]{1,20}$` | The ID of the configuration definition. |

Response (`ListConfigurationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationsList` | list<[ConfigurationSummary](shapes-1.md#configurationsummary)> | body |  | An array of configurations. |
| `NextToken` | string | body |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListQuickSetupTypes`

- Returns the available Quick Setup types.
- HTTP: `GET /listQuickSetupTypes` (success 200)
- CLI: `aws ssm-quicksetup list-quick-setup-types`
- boto3: `list_quick_setup_types` (client `ssm-quicksetup`)
- IAM actions: `ssm-quicksetup:ListQuickSetupTypes`
- Read-only

Request: none

Response (`ListQuickSetupTypesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `QuickSetupTypeList` | list<[QuickSetupTypeOutput](shapes-1.md#quicksetuptypeoutput)> | body |  | An array of Quick Setup types. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListTagsForResource`

- Returns tags assigned to the resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws ssm-quicksetup list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `ssm-quicksetup`)
- IAM actions: `ssm-quicksetup:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The ARN of the resource the tag is assigned to. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[TagEntry](shapes-1.md#tagentry)> | body | sensitive | Key-value pairs of metadata assigned to the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Assigns key-value pairs of metadata to Amazon Web Services resources.
- HTTP: `PUT /tags/{ResourceArn}` (success 200)
- CLI: `aws ssm-quicksetup tag-resource`
- boto3: `tag_resource` (client `ssm-quicksetup`)
- IAM actions: `ssm-quicksetup:TagResource`, `iam:PassRole`
- Idempotent

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The ARN of the resource to tag. |
| `Tags` | map<string, string> | body | yes | sensitive | Key-value pairs of metadata to assign to the resource. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from the specified resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 200)
- CLI: `aws ssm-quicksetup untag-resource`
- boto3: `untag_resource` (client `ssm-quicksetup`)
- IAM actions: `ssm-quicksetup:UntagResource`, `iam:PassRole`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The ARN of the resource to remove tags from. |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | The keys of the tags to remove from the resource. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateConfigurationDefinition`

- Updates a Quick Setup configuration definition.
- HTTP: `PUT /configurationDefinition/{ManagerArn}/{Id}` (success 200)
- CLI: `aws ssm-quicksetup update-configuration-definition`
- boto3: `update_configuration_definition` (client `ssm-quicksetup`)
- IAM actions: `ssm-quicksetup:UpdateConfigurationDefinition`, `iam:PassRole`
- Idempotent

Request (`UpdateConfigurationDefinitionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ManagerArn` | string | uri | yes | pattern `^arn:aws:ssm-quicksetup:([^:]+):(\d{12}):configuration-manager/[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | The ARN of the configuration manager associated with the definition to update. |
| `Id` | string | uri | yes | pattern `^[a-z0-9-]{1,20}$` | The ID of the configuration definition you want to update. |
| `TypeVersion` | string | body | no | pattern `^\d{1,3}(\.\d{1,3})?$\|^LATEST$` | The version of the Quick Setup type to use. |
| `Parameters` | map<string, string> | body | no |  | The parameters for the configuration definition type. |
| `LocalDeploymentExecutionRoleName` | string | body | no | pattern `^[\w+=,.@-]{1,64}$` | The name of the IAM role used to deploy local configurations. |
| `LocalDeploymentAdministrationRoleArn` | string | body | no |  | The ARN of the IAM role used to administrate local configuration deployments. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateConfigurationManager`

- Updates a Quick Setup configuration manager.
- HTTP: `PUT /configurationManager/{ManagerArn}` (success 200)
- CLI: `aws ssm-quicksetup update-configuration-manager`
- boto3: `update_configuration_manager` (client `ssm-quicksetup`)
- IAM actions: `ssm-quicksetup:UpdateConfigurationManager`
- Idempotent

Request (`UpdateConfigurationManagerInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ManagerArn` | string | uri | yes | pattern `^arn:aws:ssm-quicksetup:([^:]+):(\d{12}):configuration-manager/[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | The ARN of the configuration manager. |
| `Name` | string | body | no | pattern `^[ A-Za-z0-9._-]{0,120}$` | A name for the configuration manager. |
| `Description` | string | body | no | pattern `^.{0,512}$` | A description of the configuration manager. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateServiceSettings`

- Updates settings configured for Quick Setup.
- HTTP: `PUT /serviceSettings` (success 200)
- CLI: `aws ssm-quicksetup update-service-settings`
- boto3: `update_service_settings` (client `ssm-quicksetup`)
- IAM actions: `ssm-quicksetup:UpdateServiceSettings`, `iam:PassRole`
- Idempotent

Request (`UpdateServiceSettingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ExplorerEnablingRoleArn` | string | body | no |  | The IAM role used to enable Explorer. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-quicksetup/service/2018-05-10/ssm-quicksetup-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-quicksetup.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ssm-quicksetup/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ssm-quicksetup/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
