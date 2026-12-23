---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight operations (quicksight) (part 6/7)

## Signature / Usage

Operations of `quicksight` (sdkId `QuickSight`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateAccountCustomPermission`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /accounts/{AwsAccountId}/custom-permission HTTP/1.1
```

## Options / Props

### `UpdateAccountCustomPermission`

- Applies a custom permissions profile to an account.
- HTTP: `PUT /accounts/{AwsAccountId}/custom-permission` (success 200)
- CLI: `aws quicksight update-account-custom-permission`
- boto3: `update_account_custom_permission` (client `quicksight`)
- IAM actions: `quicksight:UpdateAccountCustomPermission`

Request (`UpdateAccountCustomPermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CustomPermissionsName` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9+=,.@_-]+$` | The name of the custom permissions profile that you want to apply to an account. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account for which you want to apply a custom permissions profile. |

Response (`UpdateAccountCustomPermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | body | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateAccountCustomization`

- Updates Amazon Quick Sight customizations. Currently, the only customization that you can use is a theme.<br>You can use customizations for your Amazon Web Services account or, if you specify a namespace, for a Quick Sight namespace instead. Customizations that apply to a namespace override customizations that apply to an Amazon Web Services account. To find out which customizations apply, use the `DescribeAccountCustomization` API operation.
- HTTP: `PUT /accounts/{AwsAccountId}/customizations` (success 200)
- CLI: `aws quicksight update-account-customization`
- boto3: `update_account_customization` (client `quicksight`)
- IAM actions: `quicksight:UpdateAccountCustomization`

Request (`UpdateAccountCustomizationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that you want to update Quick Sight customizations for. |
| `Namespace` | string | query `namespace` | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that you want to update Quick Sight customizations for. |
| `AccountCustomization` | [AccountCustomization](shapes-1.md#accountcustomization) | body | yes |  | The Quick Sight customizations you're updating. |

Response (`UpdateAccountCustomizationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the updated customization for this Amazon Web Services account. |
| `AwsAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that you want to update Quick Sight customizations for. |
| `Namespace` | string | body | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace associated with the customization that you're updating. |
| `AccountCustomization` | [AccountCustomization](shapes-1.md#accountcustomization) | body |  | The Quick Sight customizations you're updating. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateAccountSettings`

- Updates the Amazon Quick Sight settings in your Amazon Web Services account.
- HTTP: `PUT /accounts/{AwsAccountId}/settings` (success 200)
- CLI: `aws quicksight update-account-settings`
- boto3: `update_account_settings` (client `quicksight`)
- IAM actions: `quicksight:UpdateAccountSettings`

Request (`UpdateAccountSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the Quick Sight settings that you want to list. |
| `DefaultNamespace` | string | body | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The default namespace for this Amazon Web Services account. Currently, the default is `default`. IAM users that register for the first time with Amazon Quick Sight provide an email address that becomes associated with the default namespace. |
| `NotificationEmail` | string | body | no |  | The email address that you want Quick Sight to send notifications to regarding your Amazon Web Services account or Quick Sight subscription. |
| `TerminationProtectionEnabled` | boolean | body | no | model default `false` | A boolean value that determines whether or not an Quick Sight account can be deleted. A `True` value doesn't allow the account to be deleted and results in an error message if a user tries to make a `DeleteAccountSubscription` request. A `False` value will allow the account to be deleted. |

Response (`UpdateAccountSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateActionConnector`

- Updates an existing action connector with new configuration details, authentication settings, or enabled actions. You can modify the connector's name, description, authentication configuration, and which actions are enabled. For more information, [https://docs.aws.amazon.com/quicksuite/latest/userguide/quick-action-auth.html](https://docs.aws.amazon.com/quicksuite/latest/userguide/quick-action-auth.html).
- HTTP: `PUT /accounts/{AwsAccountId}/action-connectors/{ActionConnectorId}` (success 200)
- CLI: `aws quicksight update-action-connector`
- boto3: `update_action_connector` (client `quicksight`)
- IAM actions: `quicksight:UpdateActionConnector`, `iam:PassRole`
- Idempotent

Request (`UpdateActionConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID that contains the action connector to update. |
| `ActionConnectorId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of the action connector to update. |
| `Name` | string | body | yes | length 1..255; pattern `^[A-Za-z0-9](?:[\w- ]*[A-Za-z0-9])?$`; sensitive | The new name for the action connector. |
| `AuthenticationConfig` | [AuthConfig](shapes-5.md#authconfig) | body | yes |  | The updated authentication configuration for connecting to the external service. |
| `Description` | string | body | no | length 1..2048; pattern `^[A-Za-z0-9 _.,!?-]*$`; sensitive | The updated description of the action connector. |
| `VpcConnectionArn` | string | body | no |  | The updated ARN of the VPC connection to use for secure connectivity. |

Response (`UpdateActionConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the updated action connector. |
| `ActionConnectorId` | string | body | length 1..512; pattern `^[\w\-]+$` | The unique identifier of the updated action connector. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `UpdateStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | The status of the update operation. |
| `Status` | integer | status code | model default `0` | The HTTP status code of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateActionConnectorPermissions`

- Updates the permissions for an action connector by granting or revoking access for specific users and groups. You can control who can view, use, or manage the action connector.
- HTTP: `POST /accounts/{AwsAccountId}/action-connectors/{ActionConnectorId}/permissions` (success 200)
- CLI: `aws quicksight update-action-connector-permissions`
- boto3: `update_action_connector_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateActionConnectorPermissions`

Request (`UpdateActionConnectorPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID that contains the action connector. |
| `ActionConnectorId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of the action connector whose permissions you want to update. |
| `GrantPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | The permissions to grant to users and groups for this action connector. |
| `RevokePermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | The permissions to revoke from users and groups for this action connector. |

Response (`UpdateActionConnectorPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the action connector. |
| `ActionConnectorId` | string | body | length 1..512; pattern `^[\w\-]+$` | The unique identifier of the action connector. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status code of the request. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | The updated permissions configuration for the action connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateAgent`

- Updates an existing agent.
- HTTP: `PUT /accounts/{AwsAccountId}/agents/{AgentId}` (success 200)
- CLI: `aws quicksight update-agent`
- boto3: `update_agent` (client `quicksight`)
- IAM actions: `quicksight:UpdateAgent`

Request (`UpdateAgentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AgentId` | string | uri | yes | length 1..256; pattern `^[0-9a-zA-Z-_.+]+$` | The unique identifier for the agent to update. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the agent. |
| `Name` | string | body | yes | length 1..50; pattern `^(?!\s*$).+$` | The name of the agent. |
| `Description` | string | body | no | length 0..1000; pattern `^\P{C}*$` | A description of the agent. |
| `IconId` | string | body | no | length 1..200 | The icon identifier for the agent. |
| `StarterPrompts` | list<string> | body | no | length 0..3; sensitive | A list of starter prompts that are displayed to users when they begin interacting with the agent. |
| `WelcomeMessage` | string | body | no | length 0..300; sensitive | The welcome message that is displayed when a user starts a conversation with the agent. |
| `CustomPromptInput` | [CustomPromptInput](shapes-13.md#custompromptinput) | body | no | sensitive | The custom prompt configuration for the agent. |
| `SpacesToAdd` | list<string> | body | no | length 0..10 | The Amazon Resource Names (ARNs) of the spaces to attach to the agent. |
| `SpacesToRemove` | list<string> | body | no | length 0..10 | The Amazon Resource Names (ARNs) of the spaces to detach from the agent. |
| `ActionConnectorsToAdd` | list<string> | body | no | length 0..10 | The Amazon Resource Names (ARNs) of the action connectors to attach to the agent. |
| `ActionConnectorsToRemove` | list<string> | body | no | length 0..10 | The Amazon Resource Names (ARNs) of the action connectors to detach from the agent. |

Response (`UpdateAgentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the agent. |
| `AgentId` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_.+]+$` | The unique identifier for the agent. |
| `AgentStatus` | [AgentStatus](shapes-1.md#agentstatus) | body |  | The status of the agent. |
| `FailedToAddSpaces` | list<[FailedToUpdateAssociation](shapes-3.md#failedtoupdateassociation)> | body |  | A list of per-ARN failures from the spaces that were requested to be added. |
| `FailedToRemoveSpaces` | list<[FailedToUpdateAssociation](shapes-3.md#failedtoupdateassociation)> | body |  | A list of per-ARN failures from the spaces that were requested to be removed. |
| `FailedToAddActionConnectors` | list<[FailedToUpdateAssociation](shapes-3.md#failedtoupdateassociation)> | body |  | A list of per-ARN failures from the action connectors that were requested to be added. |
| `FailedToRemoveActionConnectors` | list<[FailedToUpdateAssociation](shapes-3.md#failedtoupdateassociation)> | body |  | A list of per-ARN failures from the action connectors that were requested to be removed. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateAgentPermissions`

- Updates the resource permissions for an agent.
- HTTP: `PUT /accounts/{AwsAccountId}/agents/{AgentId}/permissions` (success 200)
- CLI: `aws quicksight update-agent-permissions`
- boto3: `update_agent_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateAgentPermissions`
- Idempotent

Request (`UpdateAgentPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AgentId` | string | uri | yes | length 1..256; pattern `^[0-9a-zA-Z-_.+]+$` | The unique identifier for the agent. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the agent. |
| `GrantPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | The resource permissions that you want to grant on the agent. |
| `RevokePermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | The resource permissions that you want to revoke from the agent. |

Response (`UpdateAgentPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the agent. |
| `AgentId` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_.+]+$` | The unique identifier for the agent. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | The resource permissions for the agent. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateAnalysis`

- Updates an analysis in Amazon Quick Sight
- HTTP: `PUT /accounts/{AwsAccountId}/analyses/{AnalysisId}` (success 200)
- CLI: `aws quicksight update-analysis`
- boto3: `update_analysis` (client `quicksight`)
- IAM actions: `quicksight:DescribeTemplate`, `quicksight:DescribeTheme`, `quicksight:PassDataSet`, `quicksight:PassTopic`, `quicksight:UpdateAnalysis`

Request (`UpdateAnalysisRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the analysis that you're updating. |
| `AnalysisId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the analysis that you're updating. This ID displays in the URL of the analysis. |
| `Name` | string | body | yes | length 1..2048 | A descriptive name for the analysis that you're updating. This name displays for the analysis in the Amazon Quick Sight console. |
| `Parameters` | [Parameters](shapes-8.md#parameters) | body | no |  | The parameter names and override values that you want to use. An analysis can have any parameter type, and some parameters might accept multiple values. |
| `SourceEntity` | [AnalysisSourceEntity](shapes-9.md#analysissourceentity) | body | no |  | A source entity to use for the analysis that you're updating. This metadata structure contains details that describe a source template and one or more datasets or topics. |
| `ThemeArn` | string | body | no |  | The Amazon Resource Name (ARN) for the theme to apply to the analysis that you're creating. To see the theme in the Amazon Quick Sight console, make sure that you have access to it. |
| `Definition` | [AnalysisDefinition](shapes-13.md#analysisdefinition) | body | no |  | The definition of an analysis.<br>A definition is the data model of all features in a Dashboard, Template, or Analysis. |
| `ValidationStrategy` | [ValidationStrategy](shapes-10.md#validationstrategy) | body | no |  | The option to relax the validation needed to update an analysis with definition objects. This skips the validation step for specific errors. |

Response (`UpdateAnalysisResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN of the analysis that you're updating. |
| `AnalysisId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the analysis. |
| `UpdateStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | The update status of the last update that was made to the analysis. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateAnalysisPermissions`

- Updates the read and write permissions for an analysis.
- HTTP: `PUT /accounts/{AwsAccountId}/analyses/{AnalysisId}/permissions` (success 200)
- CLI: `aws quicksight update-analysis-permissions`
- boto3: `update_analysis_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateAnalysisPermissions`

Request (`UpdateAnalysisPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the analysis whose permissions you're updating. You must be using the Amazon Web Services account that the analysis is in. |
| `AnalysisId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the analysis whose permissions you're updating. The ID is part of the analysis URL. |
| `GrantPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | A structure that describes the permissions to add and the principal to add them to. |
| `RevokePermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | A structure that describes the permissions to remove and the principal to remove them from. |

Response (`UpdateAnalysisPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AnalysisArn` | string | body |  | The Amazon Resource Name (ARN) of the analysis that you updated. |
| `AnalysisId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the analysis that you updated permissions for. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 0..100 | A structure that describes the principals and the resource-level permissions on an analysis. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateAppPermissions`

- Updates the resource permissions for an app. You can grant or revoke permissions and, optionally, change the app's visibility.
- HTTP: `PUT /accounts/{AwsAccountId}/apps/{AppId}/permissions` (success 200)
- CLI: `aws quicksight update-app-permissions`
- boto3: `update_app_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateAppPermissions`
- Idempotent

Request (`UpdateAppPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the app. |
| `AppId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the app. |
| `GrantPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | The permissions that you want to grant on the app. |
| `RevokePermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | The permissions that you want to revoke from the app. |
| `Visibility` | [AppVisibility](shapes-1.md#appvisibility) | body | no |  | The visibility to set for the app. Currently, only `PRIVATE` is accepted, which removes public (anonymous) access from the app. If you don't specify a value, the app's visibility is unchanged. Setting an app to `PUBLIC` through this operation is not supported. |

Response (`UpdateAppPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the app. |
| `AppId` | string | body | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the app. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | The updated resource permissions for the app. |
| `Visibility` | [AppVisibility](shapes-1.md#appvisibility) | body |  | The visibility of the app after the update (`PRIVATE` or `PUBLIC`). |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterException`](shapes-5.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateApplicationWithTokenExchangeGrant`

- Updates an Quick application with a token exchange grant. This operation only supports Quick applications that are registered with IAM Identity Center.
- HTTP: `PUT /accounts/{AwsAccountId}/application-with-token-exchange-grant` (success 200)
- CLI: `aws quicksight update-application-with-token-exchange-grant`
- boto3: `update_application_with_token_exchange_grant` (client `quicksight`)
- IAM actions: `quicksight:UpdateApplicationWithTokenExchangeGrant`

Request (`UpdateApplicationWithTokenExchangeGrantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account to be updated with a token exchange grant. |
| `Namespace` | string | query `namespace` | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace of the Quick application. |

Response (`UpdateApplicationWithTokenExchangeGrantResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateApprovalPolicy`

- Updates an approval policy in Quick Sight.
- HTTP: `PATCH /governance/approvalworkflows/policies/{PolicyId}` (success 200)
- CLI: `aws quicksight update-approval-policy`
- boto3: `update_approval_policy` (client `quicksight`)
- IAM actions: `quicksight:UpdateApprovalPolicy`

Request (`UpdateApprovalPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PolicyId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-_]+$` | The unique identifier of the approval policy to update. |
| `Name` | string | body | no | length 1..256 | The name of the approval policy. |
| `Description` | string | body | no | length 0..1024 | A description of the approval policy. |
| `Actions` | list<[GovernedAction](shapes-4.md#governedaction)> | body | no | length 1..10 | The list of governed actions that trigger the approval workflow. |
| `AssetTypes` | list<[AssetType](shapes-1.md#assettype)> | body | no | length 1.. | The list of asset types that the approval policy applies to. |
| `ApplicableTo` | [ApplicableTo](shapes-1.md#applicableto) | body | no |  | The scoping configuration that determines who the approval policy applies to. |
| `ApprovalGroups` | list<string> | body | no | length 1.. | The list of group ARNs whose members can approve requests. |

Response (`UpdateApprovalPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | [ApprovalPolicy](shapes-4.md#approvalpolicy) | body |  | The updated approval policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateBrand`

- Updates a brand.
- HTTP: `PUT /accounts/{AwsAccountId}/brands/{BrandId}` (success 200)
- CLI: `aws quicksight update-brand`
- boto3: `update_brand` (client `quicksight`)
- IAM actions: `quicksight:UpdateBrand`
- Idempotent

Request (`UpdateBrandRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the brand. |
| `BrandId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the Quick brand. |
| `BrandDefinition` | [BrandDefinition](shapes-5.md#branddefinition) | body | no |  | The definition of the brand. |

Response (`UpdateBrandResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `BrandDetail` | [BrandDetail](shapes-5.md#branddetail) | body |  | The details of the brand. |
| `BrandDefinition` | [BrandDefinition](shapes-5.md#branddefinition) | body |  | The definition of the brand. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalServerException`](shapes-5.md#internalserverexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateBrandAssignment`

- Updates a brand assignment.
- HTTP: `PUT /accounts/{AwsAccountId}/brandassignments` (success 200)
- CLI: `aws quicksight update-brand-assignment`
- boto3: `update_brand_assignment` (client `quicksight`)
- IAM actions: `quicksight:UpdateBrandAssignment`
- Idempotent

Request (`UpdateBrandAssignmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the brand assignment. |
| `BrandArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the brand. |

Response (`UpdateBrandAssignmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `BrandArn` | string | body |  | The Amazon Resource Name (ARN) of the brand. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalServerException`](shapes-5.md#internalserverexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateBrandPublishedVersion`

- Updates the published version of a brand.
- HTTP: `PUT /accounts/{AwsAccountId}/brands/{BrandId}/publishedversion` (success 200)
- CLI: `aws quicksight update-brand-published-version`
- boto3: `update_brand_published_version` (client `quicksight`)
- IAM actions: `quicksight:UpdateBrandPublishedVersion`
- Idempotent

Request (`UpdateBrandPublishedVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the brand. |
| `BrandId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the Quick brand. |
| `VersionId` | string | body | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the published version. |

Response (`UpdateBrandPublishedVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `VersionId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the published version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalServerException`](shapes-5.md#internalserverexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateCustomPermissions`

- Updates a custom permissions profile.
- HTTP: `PUT /accounts/{AwsAccountId}/custom-permissions/{CustomPermissionsName}` (success 200)
- CLI: `aws quicksight update-custom-permissions`
- boto3: `update_custom_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateCustomPermissions`

Request (`UpdateCustomPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the custom permissions profile that you want to update. |
| `CustomPermissionsName` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9+=,.@_-]+$` | The name of the custom permissions profile that you want to update. |
| `Capabilities` | [Capabilities](shapes-2.md#capabilities) | body | no |  | A set of actions to include in the custom permissions profile. |
| `Governance` | [Governance](shapes-4.md#governance) | body | no |  | The governance configuration for the custom permissions profile. The `UpdateCustomPermissions` operation replaces all existing `Capabilities` and `Governance` values. If you omit this parameter, Amazon Quick removes governance from the profile and the existing custom permission behavior applies. |

Response (`UpdateCustomPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | body | model default `0` | The HTTP status of the request. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the custom permissions profile. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateDashboard`

- Updates a dashboard in an Amazon Web Services account.<br>Note:<br>Updating a Dashboard creates a new dashboard version but does not immediately publish the new version. You can update the published version of a dashboard by using the `[UpdateDashboardPublishedVersion](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_UpdateDashboardPublishedVersion.html)` API operation.
- HTTP: `PUT /accounts/{AwsAccountId}/dashboards/{DashboardId}` (success 200)
- CLI: `aws quicksight update-dashboard`
- boto3: `update_dashboard` (client `quicksight`)
- IAM actions: `quicksight:DescribeTemplate`, `quicksight:DescribeTheme`, `quicksight:PassDataSet`, `quicksight:PassTopic`, `quicksight:UpdateDashboard`

Request (`UpdateDashboardRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the dashboard that you're updating. |
| `DashboardId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard. |
| `Name` | string | body | yes | length 1..2048 | The display name of the dashboard. |
| `SourceEntity` | [DashboardSourceEntity](shapes-9.md#dashboardsourceentity) | body | no |  | The entity that you are using as a source when you update the dashboard. In `SourceEntity`, you specify the type of object you're using as source. You can only update a dashboard from a template, so you use a `SourceTemplate` entity. If you need to update a dashboard from an analysis, first convert the analysis to a template by using the `[CreateTemplate](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_CreateTemplate.html)` API operation. For `SourceTemplate`, specify the Amazon Resource Name (ARN) of the source template. The `SourceTemplate` ARN can contain any Amazon Web Services account and any Amazon Quick Sight-supported Amazon Web Services Region.<br>Use the `DataSetReferences` entity within `SourceTemplate` to list the replacement datasets for the placeholders listed in the original. The schema in each dataset must match its placeholder. Use the `TopicReferences` entity to list the replacement topics for the topic placeholders listed in the original. The schema in each topic must match its placeholder. |
| `Parameters` | [Parameters](shapes-8.md#parameters) | body | no |  | A structure that contains the parameters of the dashboard. These are parameter overrides for a dashboard. A dashboard can have any type of parameters, and some parameters might accept multiple values. |
| `VersionDescription` | string | body | no | length 1..512 | A description for the first version of the dashboard being created. |
| `DashboardPublishOptions` | [DashboardPublishOptions](shapes-12.md#dashboardpublishoptions) | body | no |  | Options for publishing the dashboard when you create it:<br>- `AvailabilityStatus` for `AdHocFilteringOption` - This status can be either `ENABLED` or `DISABLED`. When this is set to `DISABLED`, Amazon Quick Sight disables the left filter pane on the published dashboard, which can be used for ad hoc (one-time) filtering. This option is `ENABLED` by default.<br>- `AvailabilityStatus` for `ExportToCSVOption` - This status can be either `ENABLED` or `DISABLED`. The visual option to export data to .CSV format isn't enabled when this is set to `DISABLED`. This option is `ENABLED` by default.<br>- `VisibilityState` for `SheetControlsOption` - This visibility state can be either `COLLAPSED` or `EXPANDED`. This option is `COLLAPSED` by default.<br>- `AvailabilityStatus` for `QuickSuiteActionsOption` - This status can be either `ENABLED` or `DISABLED`. Features related to Actions in Amazon Quick Suite on dashboards are disabled when this is set to `DISABLED`. This option is `DISABLED` by default.<br>- `AvailabilityStatus` for `ExecutiveSummaryOption` - This status can be either `ENABLED` or `DISABLED`. The option to build an executive summary is disabled when this is set to `DISABLED`. This option is `ENABLED` by default.<br>- `AvailabilityStatus` for `DataStoriesSharingOption` - This status can be either `ENABLED` or `DISABLED`. The option to share a data story is disabled when this is set to `DISABLED`. This option is `ENABLED` by default. |
| `ThemeArn` | string | body | no |  | The Amazon Resource Name (ARN) of the theme that is being used for this dashboard. If you add a value for this field, it overrides the value that was originally associated with the entity. The theme ARN must exist in the same Amazon Web Services account where you create the dashboard. |
| `Definition` | [DashboardVersionDefinition](shapes-13.md#dashboardversiondefinition) | body | no |  | The definition of a dashboard.<br>A definition is the data model of all features in a Dashboard, Template, or Analysis. |
| `ValidationStrategy` | [ValidationStrategy](shapes-10.md#validationstrategy) | body | no |  | The option to relax the validation needed to update a dashboard with definition objects. This skips the validation step for specific errors. |

Response (`UpdateDashboardResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the resource. |
| `VersionArn` | string | body |  | The ARN of the dashboard, including the version number. |
| `DashboardId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard. |
| `CreationStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | The creation status of the request. |
| `Status` | integer | body | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateDashboardLinks`

- Updates the linked analyses on a dashboard.
- HTTP: `PUT /accounts/{AwsAccountId}/dashboards/{DashboardId}/linked-entities` (success 200)
- CLI: `aws quicksight update-dashboard-links`
- boto3: `update_dashboard_links` (client `quicksight`)
- IAM actions: `quicksight:UpdateDashboardLinks`

Request (`UpdateDashboardLinksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the dashboard whose links you want to update. |
| `DashboardId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard. |
| `LinkEntities` | list<string> | body | yes | length 0..5 | list of analysis Amazon Resource Names (ARNs) to be linked to the dashboard. |

Response (`UpdateDashboardLinksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `DashboardArn` | string | body |  | The Amazon Resource Name (ARN) of the dashboard. |
| `LinkEntities` | list<string> | body | length 0..5 | A list of analysis Amazon Resource Names (ARNs) to be linked to the dashboard. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateDashboardPermissions`

- Updates read and write permissions on a dashboard.
- HTTP: `PUT /accounts/{AwsAccountId}/dashboards/{DashboardId}/permissions` (success 200)
- CLI: `aws quicksight update-dashboard-permissions`
- boto3: `update_dashboard_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateDashboardPermissions`

Request (`UpdateDashboardPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the dashboard whose permissions you're updating. |
| `DashboardId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard. |
| `GrantPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | The permissions that you want to grant on this resource. |
| `RevokePermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | The permissions that you want to revoke from this resource. |
| `GrantLinkPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | Grants link permissions to all users in a defined namespace. |
| `RevokeLinkPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 0..100 | Revokes link permissions from all users in a defined namespace. |

Response (`UpdateDashboardPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DashboardArn` | string | body |  | The Amazon Resource Name (ARN) of the dashboard. |
| `DashboardId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 0..100 | Information about the permissions on the dashboard. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `LinkSharingConfiguration` | [LinkSharingConfiguration](shapes-6.md#linksharingconfiguration) | body |  | Updates the permissions of a shared link to an Quick Sight dashboard. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateDashboardPublishedVersion`

- Updates the published version of a dashboard.
- HTTP: `PUT /accounts/{AwsAccountId}/dashboards/{DashboardId}/versions/{VersionNumber}` (success 200)
- CLI: `aws quicksight update-dashboard-published-version`
- boto3: `update_dashboard_published_version` (client `quicksight`)
- IAM actions: `quicksight:UpdateDashboardPublishedVersion`

Request (`UpdateDashboardPublishedVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the dashboard that you're updating. |
| `DashboardId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard. |
| `VersionNumber` | long | uri | yes | range 1.. | The version number of the dashboard. |

Response (`UpdateDashboardPublishedVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DashboardId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard. |
| `DashboardArn` | string | body |  | The Amazon Resource Name (ARN) of the dashboard. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateDashboardsQAConfiguration`

- Updates a Dashboard QA configuration.
- HTTP: `PUT /accounts/{AwsAccountId}/dashboards-qa-configuration` (success 200)
- CLI: `aws quicksight update-dashboards-qa-configuration`
- boto3: `update_dashboards_qa_configuration` (client `quicksight`)
- IAM actions: `quicksight:UpdateDashboardsQAConfiguration`

Request (`UpdateDashboardsQAConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the dashboard QA configuration that you want to update. |
| `DashboardsQAStatus` | [DashboardsQAStatus](shapes-3.md#dashboardsqastatus) | body | yes |  | The status of dashboards QA configuration that you want to update. |

Response (`UpdateDashboardsQAConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DashboardsQAStatus` | [DashboardsQAStatus](shapes-3.md#dashboardsqastatus) | body |  | A value that indicates whether the dashboard QA configuration is enabled or not. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateDataSet`

- Updates a dataset. Partial updates are not supported by this operation.
- HTTP: `PUT /accounts/{AwsAccountId}/data-sets/{DataSetId}` (success 200)
- CLI: `aws quicksight update-data-set`
- boto3: `update_data_set` (client `quicksight`)
- IAM actions: `quicksight:PassDataSet`, `quicksight:PassDataSource`, `quicksight:UpdateDataSet`

Request (`UpdateDataSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSetId` | string | uri | yes |  | The ID for the dataset that you want to update. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Name` | string | body | yes | length 1..128 | The display name for the dataset. |
| `PhysicalTableMap` | map<string, [PhysicalTable](shapes-9.md#physicaltable)> | body | yes | length 0..32 | Declares the physical tables that are available in the underlying data sources. |
| `LogicalTableMap` | map<string, [LogicalTable](shapes-9.md#logicaltable)> | body | no | length 1..64; deprecated: Only used in the legacy data preparation experience. | Configures the combination and transformation of the data from the physical tables. This parameter is used with the legacy data preparation experience. |
| `ImportMode` | [DataSetImportMode](shapes-3.md#datasetimportmode) | body | yes |  | Indicates whether you want to import the data into SPICE. |
| `ColumnGroups` | list<[ColumnGroup](shapes-4.md#columngroup)> | body | no | length 1..8 | Groupings of columns that work together in certain Amazon Quick Sight features. Currently, only geospatial hierarchy is supported. |
| `FieldFolders` | map<string, [FieldFolder](shapes-3.md#fieldfolder)> | body | no |  | The folder that contains fields and nested subfolders for your dataset. |
| `RowLevelPermissionDataSet` | [RowLevelPermissionDataSet](shapes-8.md#rowlevelpermissiondataset) | body | no | deprecated: Only used in the legacy data preparation experience. | The row-level security configuration for the data you want to create. This parameter is used with the legacy data preparation experience. |
| `RowLevelPermissionTagConfiguration` | [RowLevelPermissionTagConfiguration](shapes-8.md#rowlevelpermissiontagconfiguration) | body | no | deprecated: Only used in the legacy data preparation experience. | The configuration of tags on a dataset to set row-level security. Row-level security tags are currently supported for anonymous embedding only. This parameter is used with the legacy data preparation experience. |
| `ColumnLevelPermissionRules` | list<[ColumnLevelPermissionRule](shapes-2.md#columnlevelpermissionrule)> | body | no | length 1.. | A set of one or more definitions of a `[ColumnLevelPermissionRule](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_ColumnLevelPermissionRule.html)`. |
| `DataSetUsageConfiguration` | [DataSetUsageConfiguration](shapes-3.md#datasetusageconfiguration) | body | no |  |  |
| `DatasetParameters` | list<[DatasetParameter](shapes-8.md#datasetparameter)> | body | no | length 1..32 | The parameter declarations of the dataset. |
| `PerformanceConfiguration` | [PerformanceConfiguration](shapes-9.md#performanceconfiguration) | body | no |  | The configuration for the performance optimization of the dataset that contains a `UniqueKey` configuration. |
| `DataPrepConfiguration` | [DataPrepConfiguration](shapes-10.md#dataprepconfiguration) | body | no |  | The data preparation configuration for the dataset. This configuration defines the source tables, transformation steps, and destination tables used to prepare the data. Required when using the new data preparation experience. |
| `SemanticModelConfiguration` | [SemanticModelConfiguration](shapes-9.md#semanticmodelconfiguration) | body | no |  | The semantic model configuration for the dataset. This configuration defines how the prepared data is structured for an analysis, including table mappings and row-level security configurations. Required when using the new data preparation experience. |
| `UnmaterializedCalculatedColumns` | list<[UnmaterializedCalculatedColumn](shapes-9.md#unmaterializedcalculatedcolumn)> | body | no | length 0..512 | A list of unmaterialized calculated columns for the dataset. These columns are computed at analysis time and are not stored in the prepared data. You can only use this with the new data preparation experience. |

Response (`UpdateDataSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the dataset. |
| `DataSetId` | string | body |  | The ID for the dataset that you want to update. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `IngestionArn` | string | body |  | The ARN for the ingestion, which is triggered as a result of dataset creation if the import mode is SPICE. |
| `IngestionId` | string | body |  | The ID of the ingestion, which is triggered as a result of dataset creation if the import mode is SPICE. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidDataSetParameterValueException`](shapes-5.md#invaliddatasetparametervalueexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateDataSetPermissions`

- Updates the permissions on a dataset.<br>The permissions resource is `arn:aws:quicksight:region:aws-account-id:dataset/data-set-id`.
- HTTP: `POST /accounts/{AwsAccountId}/data-sets/{DataSetId}/permissions` (success 200)
- CLI: `aws quicksight update-data-set-permissions`
- boto3: `update_data_set_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateDataSetPermissions`

Request (`UpdateDataSetPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSetId` | string | uri | yes |  | The ID for the dataset whose permissions you want to update. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `GrantPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | The resource permissions that you want to grant to the dataset. |
| `RevokePermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | The resource permissions that you want to revoke from the dataset. |

Response (`UpdateDataSetPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSetArn` | string | body |  | The Amazon Resource Name (ARN) of the dataset. |
| `DataSetId` | string | body |  | The ID for the dataset whose permissions you want to update. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateDataSource`

- Updates a data source.
- HTTP: `PUT /accounts/{AwsAccountId}/data-sources/{DataSourceId}` (success 200)
- CLI: `aws quicksight update-data-source`
- boto3: `update_data_source` (client `quicksight`)
- IAM actions: `quicksight:UpdateDataSource`, `iam:PassRole`

Request (`UpdateDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSourceId` | string | uri | yes |  | The ID of the data source. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Name` | string | body | yes | length 1..128 | A display name for the data source. |
| `DataSourceParameters` | [DataSourceParameters](shapes-12.md#datasourceparameters) | body | no |  | The parameters that Amazon Quick Sight uses to connect to your underlying source. |
| `Credentials` | [DataSourceCredentials](shapes-12.md#datasourcecredentials) | body | no | sensitive | The credentials that Amazon Quick Sight that uses to connect to your underlying source. Currently, only credentials based on user name and password are supported. |
| `VpcConnectionProperties` | [VpcConnectionProperties](shapes-12.md#vpcconnectionproperties) | body | no |  | Use this parameter only when you want Amazon Quick Sight to use a VPC connection when connecting to your underlying source. |
| `SslProperties` | [SslProperties](shapes-8.md#sslproperties) | body | no |  | Secure Socket Layer (SSL) properties that apply when Amazon Quick Sight connects to your underlying source. |

Response (`UpdateDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the data source. |
| `DataSourceId` | string | body |  | The ID of the data source. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `UpdateStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | The update status of the data source's last update. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`CustomerManagedKeyUnavailableException`](shapes-13.md#customermanagedkeyunavailableexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateDataSourcePermissions`

- Updates the permissions to a data source.
- HTTP: `POST /accounts/{AwsAccountId}/data-sources/{DataSourceId}/permissions` (success 200)
- CLI: `aws quicksight update-data-source-permissions`
- boto3: `update_data_source_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateDataSourcePermissions`

Request (`UpdateDataSourcePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSourceId` | string | uri | yes |  | The ID of the data source. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `GrantPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | A list of resource permissions that you want to grant on the data source. |
| `RevokePermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | A list of resource permissions that you want to revoke on the data source. |

Response (`UpdateDataSourcePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSourceArn` | string | body |  | The Amazon Resource Name (ARN) of the data source. |
| `DataSourceId` | string | body |  | The ID of the data source. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateDefaultQBusinessApplication`

- Updates a Amazon Q Business application that is linked to a Quick Sight account.
- HTTP: `PUT /accounts/{AwsAccountId}/default-qbusiness-application` (success 200)
- CLI: `aws quicksight update-default-q-business-application`
- boto3: `update_default_q_business_application` (client `quicksight`)
- IAM actions: `quicksight:UpdateDefaultQBusinessApplication`

Request (`UpdateDefaultQBusinessApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Quick Sight account that is connected to the Amazon Q Business application that you want to update. |
| `Namespace` | string | query `namespace` | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The Quick Sight namespace that contains the linked Amazon Q Business application. If this field is left blank, the default namespace is used. Currently, the default namespace is the only valid value for this parameter. |
| `ApplicationId` | string | body | yes | length 0..256 | The ID of the Amazon Q Business application that you want to update. |

Response (`UpdateDefaultQBusinessApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateDlpSetting`

- Updates an existing DLP setting configuration in an Amazon Web Services account. Fields that are omitted from the request retain their current values.
- HTTP: `PUT /accounts/{AwsAccountId}/data-loss-prevention/settings/{DlpSettingId}` (success 200)
- CLI: `aws quicksight update-dlp-setting`
- boto3: `update_dlp_setting` (client `quicksight`)
- IAM actions: `quicksight:UpdateDlpSetting`
- Idempotent

Request (`UpdateDlpSettingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the DLP setting that you want to update. |
| `DlpSettingId` | string | uri | yes | length 1..256; pattern `^[a-zA-Z0-9\-_]+$` | The ID of the DLP setting that you want to update. |
| `Name` | string | body | no | length 1..255; pattern `^[A-Za-z0-9](?:[\w- &]*[A-Za-z0-9])?$` | An updated display name for the DLP setting. |
| `ProviderType` | [DlpProviderType](shapes-3.md#dlpprovidertype) | body | no |  | An updated DLP provider type. Currently, the only supported value is `MICROSOFT_PURVIEW`. |
| `ProviderConfig` | [ProviderConfig](shapes-6.md#providerconfig) | body | no |  | An updated provider-specific configuration for the DLP integration. This is a union type structure. For this structure to be valid, only one of the attributes can be defined. |
| `ProviderOutageAction` | [DlpAction](shapes-3.md#dlpaction) | body | no |  | An updated behavior to apply when the DLP provider is unreachable. Valid values are `ALLOW`, `WARN`, and `BLOCK`. |
| `Enabled` | boolean | body | no |  | Specifies whether DLP enforcement is active for this setting. Set to `true` to enable enforcement, or `false` to disable it. |

Response (`UpdateDlpSettingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the updated DLP setting. |
| `DlpSettingId` | string | body | length 1..256; pattern `^[a-zA-Z0-9\-_]+$` | The ID of the updated DLP setting. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateFlow`

- Updates an existing flow. Supply only the fields you want to change. Updates both DRAFT and PUBLISHED versions. When `FlowDefinition` is provided, all existing steps are replaced with the new definition.
- HTTP: `PUT /accounts/{AwsAccountId}/flows/{FlowId}` (success 200)
- CLI: `aws quicksight update-flow`
- boto3: `update_flow` (client `quicksight`)
- IAM actions: `quicksight:UpdateFlow`
- Idempotent

Request (`UpdateFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the flow that you are updating. |
| `FlowId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the flow to update. |
| `Name` | string | body | no | length 1..128; pattern `^(?!\s+$)[^{}"\\<>]*$` | Updated display name for the flow. Omit to preserve the existing name. |
| `Description` | string | body | no | length 0..1024; pattern `^(?!\s+$)[^{}"\\<>]*$` | Updated description for the flow. Omit to preserve the existing description. |
| `FlowDefinition` | document | body | no | sensitive | The definition of the flow, specifying the steps and configurations. This is the flow definition in Quick Flow's internal format. The format is subject to change. When provided, all existing steps are replaced. Omit to preserve the existing definition.<br>Note:<br>Always derive or depend on the flow definition from the `DescribeFlow` operation to ensure you are working with the latest format. |
| `ClientToken` | string | body | no | length 1..128 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`UpdateFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the flow. |
| `FlowId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the flow. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateFlowPermissions`

- Updates permissions against principals on a flow.
- HTTP: `PUT /accounts/{AwsAccountId}/flows/{FlowId}/permissions` (success 200)
- CLI: `aws quicksight update-flow-permissions`
- boto3: `update_flow_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateFlowPermissions`
- Idempotent

Request (`UpdateFlowPermissionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the flow you are updating permissions against. |
| `FlowId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the flow to update permissions for. |
| `GrantPermissions` | list<[Permission](shapes-5.md#permission)> | body | no | length 0..100 | The permissions that you want to grant on this flow. |
| `RevokePermissions` | list<[Permission](shapes-5.md#permission)> | body | no | length 0..100 | The permissions that you want to revoke from this flow. |

Response (`UpdateFlowPermissionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the flow you are updating permissions against. |
| `Permissions` | list<[Permission](shapes-5.md#permission)> | body |  | The permissions on the flow after they are updated. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `FlowId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the flow with updated permissions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateFolder`

- Updates the name of a folder.
- HTTP: `PUT /accounts/{AwsAccountId}/folders/{FolderId}` (success 200)
- CLI: `aws quicksight update-folder`
- boto3: `update_folder` (client `quicksight`)
- IAM actions: `quicksight:UpdateFolder`

Request (`UpdateFolderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the folder to update. |
| `FolderId` | string | uri | yes | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |
| `Name` | string | body | yes | length 1..200 | The name of the folder. |

Response (`UpdateFolderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the folder. |
| `FolderId` | string | body | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateFolderPermissions`

- Updates permissions of a folder.
- HTTP: `PUT /accounts/{AwsAccountId}/folders/{FolderId}/permissions` (success 200)
- CLI: `aws quicksight update-folder-permissions`
- boto3: `update_folder_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateFolderPermissions`

Request (`UpdateFolderPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the folder to update. |
| `FolderId` | string | uri | yes | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |
| `GrantPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | The permissions that you want to grant on a resource. Namespace ARNs are not supported `Principal` values for folder permissions. |
| `RevokePermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | The permissions that you want to revoke from a resource. Namespace ARNs are not supported `Principal` values for folder permissions. |

Response (`UpdateFolderPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | body | model default `0` | The HTTP status of the request. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the folder. |
| `FolderId` | string | body | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | Information about the permissions for the folder. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `UpdateGroup`

- Changes a group description.
- HTTP: `PUT /accounts/{AwsAccountId}/namespaces/{Namespace}/groups/{GroupName}` (success 200)
- CLI: `aws quicksight update-group`
- boto3: `update_group` (client `quicksight`)
- IAM actions: `quicksight:UpdateGroup`

Request (`UpdateGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The name of the group that you want to update. |
| `Description` | string | body | no | length 1..512 | The description for the group that you want to update. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the group is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace of the group that you want to update. |

Response (`UpdateGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Group` | [Group](shapes-4.md#group) | body |  | The name of the group. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateIAMPolicyAssignment`

- Updates an existing IAM policy assignment. This operation updates only the optional parameter or parameters that are specified in the request. This overwrites all of the users included in `Identities`.
- HTTP: `PUT /accounts/{AwsAccountId}/namespaces/{Namespace}/iam-policy-assignments/{AssignmentName}` (success 200)
- CLI: `aws quicksight update-iam-policy-assignment`
- boto3: `update_iam_policy_assignment` (client `quicksight`)
- IAM actions: `quicksight:UpdateIAMPolicyAssignment`

Request (`UpdateIAMPolicyAssignmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the IAM policy assignment. |
| `AssignmentName` | string | uri | yes | length 1..; pattern `^(?=^.{2,256}$)(?!.*\s)[0-9a-zA-Z-_.:=+@]*$` | The name of the assignment, also called a rule. The name must be unique within the Amazon Web Services account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace of the assignment. |
| `AssignmentStatus` | [AssignmentStatus](shapes-1.md#assignmentstatus) | body | no |  | The status of the assignment. Possible values are as follows:<br>- `ENABLED` - Anything specified in this assignment is used when creating the data source.<br>- `DISABLED` - This assignment isn't used when creating the data source.<br>- `DRAFT` - This assignment is an unfinished draft and isn't used when creating the data source. |
| `PolicyArn` | string | body | no |  | The ARN for the IAM policy to apply to the Amazon Quick Sight users and groups specified in this assignment. |
| `Identities` | map<string, list<string>> | body | no |  | The Amazon Quick Sight users, groups, or both that you want to assign the policy to. |

Response (`UpdateIAMPolicyAssignmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AssignmentName` | string | body | length 1..; pattern `^(?=^.{2,256}$)(?!.*\s)[0-9a-zA-Z-_.:=+@]*$` | The name of the assignment or rule. |
| `AssignmentId` | string | body |  | The ID of the assignment. |
| `PolicyArn` | string | body |  | The ARN for the IAM policy applied to the Amazon Quick Sight users and groups specified in this assignment. |
| `Identities` | map<string, list<string>> | body |  | The Amazon Quick Sight users, groups, or both that the IAM policy is assigned to. |
| `AssignmentStatus` | [AssignmentStatus](shapes-1.md#assignmentstatus) | body |  | The status of the assignment. Possible values are as follows:<br>- `ENABLED` - Anything specified in this assignment is used when creating the data source.<br>- `DISABLED` - This assignment isn't used when creating the data source.<br>- `DRAFT` - This assignment is an unfinished draft and isn't used when creating the data source. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentUpdatingException`](shapes-2.md#concurrentupdatingexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateIdentityPropagationConfig`

- Adds or updates services and authorized targets to configure what the Quick Sight IAM Identity Center application can access.<br>This operation is only supported for Quick Sight accounts using IAM Identity Center
- HTTP: `POST /accounts/{AwsAccountId}/identity-propagation-config/{Service}` (success 200)
- CLI: `aws quicksight update-identity-propagation-config`
- boto3: `update_identity_propagation_config` (client `quicksight`)
- IAM actions: `quicksight:UpdateIdentityPropagationConfig`

Request (`UpdateIdentityPropagationConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the identity propagation configuration that you want to update. |
| `Service` | [ServiceType](shapes-7.md#servicetype) | uri | yes |  | The name of the Amazon Web Services service that contains the authorized targets that you want to add or update. |
| `AuthorizedTargets` | list<string> | body | no |  | Specifies a list of application ARNs that represent the authorized targets for a service. |

Response (`UpdateIdentityPropagationConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateInboundConnector`

- Updates an inbound connector. You can change its name, description, status, and configuration. You can't change the connector type after the connector is created.
- HTTP: `PATCH /accounts/{AwsAccountId}/inbound-connectors/{InboundConnectorId}` (success 200)
- CLI: `aws quicksight update-inbound-connector`
- boto3: `update_inbound_connector` (client `quicksight`)
- IAM actions: `quicksight:UpdateInboundConnector`
- Idempotent

Request (`UpdateInboundConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight account. |
| `InboundConnectorId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the inbound connector. |
| `Name` | string | body | no | length 1..128 | The new name of the inbound connector. |
| `Description` | string | body | no | length 1..512; pattern `^[A-Za-z0-9 _.,!?\-]*$` | The new description of the inbound connector. |
| `InboundConnectorConfiguration` | [InboundConnectorConfig](shapes-4.md#inboundconnectorconfig) | body | no |  | The new configuration of the inbound connector. You can't change the `InboundConnectorType`. |
| `InboundConnectorStatus` | [InboundConnectorStatus](shapes-4.md#inboundconnectorstatus) | body | no |  | The new status of the inbound connector. |

Response (`UpdateInboundConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `InboundConnectorId` | string | body |  | The ID of the inbound connector. |
| `Arn` | string | body |  | The ARN of the inbound connector. |
| `InboundConnectorStatus` | [InboundConnectorStatus](shapes-4.md#inboundconnectorstatus) | body |  | The status of the inbound connector. |
| `LastUpdatedTime` | timestamp | body |  | The time when the inbound connector was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateInboundConnectorApplicationAssociations`

- Associates access control applications with an inbound connector, disassociates them from it, or both. You can add up to 20 associations and remove up to 20 associations in each request. An inbound connector supports up to 6,000 associations.
- HTTP: `PUT /accounts/{AwsAccountId}/inbound-connectors/{InboundConnectorId}/associations` (success 200)
- CLI: `aws quicksight update-inbound-connector-application-associations`
- boto3: `update_inbound_connector_application_associations` (client `quicksight`)
- IAM actions: `quicksight:UpdateInboundConnectorApplicationAssociations`
- Idempotent

Request (`UpdateInboundConnectorApplicationAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight account. |
| `InboundConnectorId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the inbound connector. |
| `AssociateAccessControlApplications` | list<string> | body | no | length 1..20 | The ARNs of up to 20 access control applications to associate with the inbound connector. ARNs that are already associated are ignored. |
| `DisassociateAccessControlApplications` | list<string> | body | no | length 1..20 | The ARNs of up to 20 access control applications to disassociate from the inbound connector. ARNs that aren't associated are ignored. |

Response (`UpdateInboundConnectorApplicationAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateIpRestriction`

- Updates the content and status of IP rules. Traffic from a source is allowed when the source satisfies either the `IpRestrictionRule`, `VpcIdRestrictionRule`, or `VpcEndpointIdRestrictionRule`. To use this operation, you must provide the entire map of rules. You can use the `DescribeIpRestriction` operation to get the current rule map.
- HTTP: `POST /accounts/{AwsAccountId}/ip-restriction` (success 200)
- CLI: `aws quicksight update-ip-restriction`
- boto3: `update_ip_restriction` (client `quicksight`)
- IAM actions: `quicksight:UpdateIpRestriction`

Request (`UpdateIpRestrictionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the IP rules. |
| `IpRestrictionRuleMap` | map<string, string> | body | no |  | A map that describes the updated IP rules with CIDR ranges and descriptions. |
| `VpcIdRestrictionRuleMap` | map<string, string> | body | no |  | A map of VPC IDs and their corresponding rules. When you configure this parameter, traffic from all VPC endpoints that are present in the specified VPC is allowed. |
| `VpcEndpointIdRestrictionRuleMap` | map<string, string> | body | no |  | A map of allowed VPC endpoint IDs and their corresponding rule descriptions. |
| `Enabled` | boolean | body | no |  | A value that specifies whether IP rules are turned on. |

Response (`UpdateIpRestrictionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AwsAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the IP rules. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateKeyRegistration`

- Updates a customer managed key in a Quick Sight account.
- HTTP: `POST /accounts/{AwsAccountId}/key-registration` (success 200)
- CLI: `aws quicksight update-key-registration`
- boto3: `update_key_registration` (client `quicksight`)
- IAM actions: `quicksight:RegisterCustomerManagedKey`, `quicksight:RemoveCustomerManagedKey`, `quicksight:UpdateKeyRegistration`

Request (`UpdateKeyRegistrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the customer managed key registration that you want to update. |
| `KeyRegistration` | list<[RegisteredCustomerManagedKey](shapes-6.md#registeredcustomermanagedkey)> | body | yes |  | A list of `RegisteredCustomerManagedKey` objects to be updated to the Quick Sight account. |

Response (`UpdateKeyRegistrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FailedKeyRegistration` | list<[FailedKeyRegistrationEntry](shapes-3.md#failedkeyregistrationentry)> | body |  | A list of all customer managed key registrations that failed to update. |
| `SuccessfulKeyRegistration` | list<[SuccessfulKeyRegistrationEntry](shapes-8.md#successfulkeyregistrationentry)> | body |  | A list of all customer managed key registrations that were successfully updated. |
| `RequestId` | string | body | pattern `\S` | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateKnowledgeBase`

- Updates the properties of an existing knowledge base.
- HTTP: `POST /v1/accounts/{AwsAccountId}/knowledge-bases/{KnowledgeBaseId}` (success 202)
- CLI: `aws quicksight update-knowledge-base`
- boto3: `update_knowledge_base` (client `quicksight`)
- IAM actions: `quicksight:UpdateKnowledgeBase`
- Idempotent

Request (`UpdateKnowledgeBaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]*$` | The ID of the Amazon Web Services account that contains the knowledge base. |
| `KnowledgeBaseId` | string | uri | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |
| `Name` | string | body | no | length 0..128; pattern `^[\p{L}\p{N}][\p{L}\p{N} _\-\.]*$` | The name of the knowledge base. If you don't specify a name, the existing name is retained. |
| `Description` | string | body | no | length 0..1000; pattern `^\P{C}*$` | A description for the knowledge base. If you don't specify a description, the existing description is retained. |
| `KnowledgeBaseConfiguration` | [KnowledgeBaseConfiguration](shapes-5.md#knowledgebaseconfiguration) | body | no | sensitive |  |
| `MediaExtractionConfiguration` | [MediaExtractionConfiguration](shapes-10.md#mediaextractionconfiguration) | body | no |  |  |
| `IsEmailNotificationOptedForIngestionFailures` | boolean | body | no |  | Specifies whether email notifications are enabled for ingestion failures. |
| `AccessControlConfiguration` | [AccessControlConfiguration](shapes-1.md#accesscontrolconfiguration) | body | no |  | The access control configuration for the knowledge base. If you don't specify this parameter, the existing setting is retained. |

Response (`UpdateKnowledgeBaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KnowledgeBaseArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the knowledge base. |
| `KnowledgeBaseId` | string | body | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code |  | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateKnowledgeBasePermissions`

- Updates the resource permissions for a knowledge base.
- HTTP: `POST /v1/accounts/{AwsAccountId}/knowledge-bases/{KnowledgeBaseId}/permissions` (success 200)
- CLI: `aws quicksight update-knowledge-base-permissions`
- boto3: `update_knowledge_base_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateKnowledgeBasePermissions`
- Idempotent

Request (`UpdateKnowledgeBasePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]*$` | The ID of the Amazon Web Services account that contains the knowledge base. |
| `KnowledgeBaseId` | string | uri | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |
| `GrantPermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | The resource permissions that you want to grant on the knowledge base. |
| `RevokePermissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | no | length 1..64 | The resource permissions that you want to revoke from the knowledge base. |

Response (`UpdateKnowledgeBasePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KnowledgeBaseArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the knowledge base. |
| `KnowledgeBaseId` | string | body | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | The resource permissions for the knowledge base. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code |  | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateKnowledgeBaseRefreshSchedule`

- Updates the refresh schedule for an Amazon Quick Sight knowledge base. Use this operation to change how often the knowledge base refreshes, or to enable or disable the schedule. Specify the schedule by its `ScheduleId`. The operation changes only the fields that you provide. Any field that you omit keeps its existing value.
- HTTP: `PUT /v1/accounts/{AwsAccountId}/knowledge-bases/{KnowledgeBaseId}/kb-refresh-schedules/{ScheduleId}` (success 200)
- CLI: `aws quicksight update-knowledge-base-refresh-schedule`
- boto3: `update_knowledge_base_refresh_schedule` (client `quicksight`)
- IAM actions: `quicksight:PassDataSource`, `quicksight:UpdateKnowledgeBaseRefreshSchedule`
- Idempotent

Request (`UpdateKnowledgeBaseRefreshScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]*$` | The ID of the Amazon Web Services account that contains the knowledge base. |
| `KnowledgeBaseId` | string | uri | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |
| `ScheduleId` | string | uri | yes | length 1..1024; pattern `^[0-9a-zA-Z_=-][0-9a-zA-Z_=.-]*$` | The unique identifier for the refresh schedule to update. |
| `ScheduleFrequency` | [KnowledgeBaseRefreshFrequency](shapes-5.md#knowledgebaserefreshfrequency) | body | no |  | The frequency configuration for the refresh schedule. The frequency configuration specifies how often the schedule runs and, for weekly or monthly schedules, the day on which it runs. If you don't specify this parameter, the schedule keeps its existing frequency. |
| `StartTime` | timestamp | body | no |  | The date and time, in ISO 8601 format, after which the schedule can start refreshing the knowledge base. The first refresh runs at the next scheduled time after this date and time. If you don't specify this parameter, the schedule keeps its existing start time. |
| `State` | [ScheduleState](shapes-7.md#schedulestate) | body | no |  | The state of the refresh schedule. A schedule that isn't `ENABLED` doesn't run refreshes. If you don't specify this parameter, the schedule keeps its existing state. |

Response (`UpdateKnowledgeBaseRefreshScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ScheduleId` | string | body | length 1..1024; pattern `^[0-9a-zA-Z_=-][0-9a-zA-Z_=.-]*$` | The unique identifier for the refresh schedule. |
| `KnowledgeBaseArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the knowledge base that the schedule applies to. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code |  | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateLimitsProfile`

- Updates the properties of an existing limits profile.
- HTTP: `PUT /governance/limits/accounts/{accountId}/profiles/{profileId}` (success 200)
- CLI: `aws quicksight update-limits-profile`
- boto3: `update_limits_profile` (client `quicksight`)
- IAM actions: `quicksight:UpdateLimitsProfile`

Request (`UpdateLimitsProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileId` | string | uri | yes | length 1..128; pattern `^lp-[a-f0-9-]+$` | The unique identifier for the limits profile to update. |
| `accountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the limits profile. |
| `profileName` | string | body | no | length 1..256 | A new display name for the limits profile. |
| `description` | string | body | no | length 0..1024 | A new description for the limits profile. |
| `resourceLimits` | map<[ResourceType](shapes-6.md#resourcetype), [ProfileLimitValue](shapes-6.md#profilelimitvalue)> | body | no |  | A map of resource types to their updated limit values. |

Response (`UpdateLimitsProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body |  | The Amazon Resource Name (ARN) of the updated limits profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateOAuthClientApplication`

- Updates an OAuthClientApplication.
- HTTP: `PUT /accounts/{AwsAccountId}/oauth-client-applications/{OAuthClientApplicationId}` (success 200)
- CLI: `aws quicksight update-o-auth-client-application`
- boto3: `update_o_auth_client_application` (client `quicksight`)
- IAM actions: `quicksight:UpdateOAuthClientApplication`

Request (`UpdateOAuthClientApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `OAuthClientApplicationId` | string | uri | yes | length 1..256; pattern `^[^/][^\p{Cc}]*$` | The ID of the OAuthClientApplication that you want to update. |
| `Name` | string | body | yes | length 1..128 | The display name for the OAuthClientApplication. |
| `ClientId` | string | body | no | length 1..256; pattern `^[^\p{Cc}]+$`; sensitive | The client ID of the OAuth application that is registered with the identity provider. |
| `ClientSecret` | string | body | no | length 1..2048; pattern `^[^\p{Cc}]+$`; sensitive | The client secret of the OAuth application that is registered with the identity provider. |
| `OAuthTokenEndpointUrl` | string | body | no | length 1..2048; pattern `^https://[^\p{Cc}]+$`; sensitive | The token endpoint URL of the identity provider that is used to obtain access tokens. |
| `OAuthAuthorizationEndpointUrl` | string | body | no | length 1..2048; pattern `^https://[^\p{Cc}]+$`; sensitive | The authorization endpoint URL of the identity provider that is used to obtain authorization codes. |
| `OAuthScopes` | string | body | no | length 1..4096; pattern `^[^\p{Cc}]+$` | The OAuth scopes that are requested when the OAuthClientApplication obtains an access token from the identity provider. |
| `DataSourceType` | [DataSourceType](shapes-3.md#datasourcetype) | body | no |  | The type of data source that the OAuthClientApplication is used with. Valid values are `SNOWFLAKE`. |
| `IdentityProviderVpcConnectionProperties` | [VpcConnectionProperties](shapes-12.md#vpcconnectionproperties) | body | no |  |  |

Response (`UpdateOAuthClientApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the OAuthClientApplication. |
| `OAuthClientApplicationId` | string | body | length 1..256; pattern `^[^/][^\p{Cc}]*$` | The ID of the OAuthClientApplication. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `UpdateStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | The status of updating the OAuthClientApplication. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdatePublicSharingSettings`

- Important:<br>This API controls public sharing settings for your entire Quick Sight account, affecting data security and access. When you enable public sharing:<br>- Dashboards can be shared publicly<br>- This setting affects your entire Amazon Web Services account and all Quick Sight users<br>Before proceeding: Ensure you understand the security implications and have proper IAM permissions configured.<br>Use the `UpdatePublicSharingSettings` operation to turn on or turn off the public sharing settings of an Amazon Quick Sight dashboard.<br>To use this operation, turn on session capacity pricing for your Amazon Quick Sight account.<br>Before you can turn on public sharing on your account, make sure to give public sharing permissions to an administrative user in the Identity and Access Management (IAM) console. For more information on using IAM with Amazon Quick Sight, see [Using Quick with IAM](https://docs.aws.amazon.com/quicksight/latest/user/security_iam_service-with-iam.html) in the Amazon Quick Sight User Guide.
- HTTP: `PUT /accounts/{AwsAccountId}/public-sharing-settings` (success 200)
- CLI: `aws quicksight update-public-sharing-settings`
- boto3: `update_public_sharing_settings` (client `quicksight`)
- IAM actions: `quicksight:UpdatePublicSharingSettings`

Request (`UpdatePublicSharingSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with your Amazon Quick Sight subscription. |
| `PublicSharingEnabled` | boolean | body | no | model default `false` | A Boolean value that indicates whether public sharing is turned on for an Quick account. |

Response (`UpdatePublicSharingSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedPricingPlanException`](shapes-9.md#unsupportedpricingplanexception)

### `UpdateQPersonalizationConfiguration`

- Updates a personalization configuration.
- HTTP: `PUT /accounts/{AwsAccountId}/q-personalization-configuration` (success 200)
- CLI: `aws quicksight update-q-personalization-configuration`
- boto3: `update_q_personalization_configuration` (client `quicksight`)
- IAM actions: `quicksight:UpdateQPersonalizationConfiguration`

Request (`UpdateQPersonalizationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account account that contains the personalization configuration that the user wants to update. |
| `PersonalizationMode` | [PersonalizationMode](shapes-6.md#personalizationmode) | body | yes |  | An option to allow Amazon Quick Sight to customize data stories with user specific metadata, specifically location and job information, in your IAM Identity Center instance. |

Response (`UpdateQPersonalizationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PersonalizationMode` | [PersonalizationMode](shapes-6.md#personalizationmode) | body |  | The personalization mode that is used for the personalization configuration. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateQuickSightQSearchConfiguration`

- Updates the state of a Quick Sight Q Search configuration.
- HTTP: `PUT /accounts/{AwsAccountId}/quicksight-q-search-configuration` (success 200)
- CLI: `aws quicksight update-quick-sight-q-search-configuration`
- boto3: `update_quick_sight_q_search_configuration` (client `quicksight`)
- IAM actions: `quicksight:UpdateQuickSightQSearchConfiguration`

Request (`UpdateQuickSightQSearchConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight Q Search configuration that you want to update. |
| `QSearchStatus` | [QSearchStatus](shapes-6.md#qsearchstatus) | body | yes |  | The status of the Quick Sight Q Search configuration that the user wants to update. |

Response (`UpdateQuickSightQSearchConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `QSearchStatus` | [QSearchStatus](shapes-6.md#qsearchstatus) | body |  | The status of the Quick Sight Q Search configuration. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateRefreshSchedule`

- Updates a refresh schedule for a dataset.
- HTTP: `PUT /accounts/{AwsAccountId}/data-sets/{DataSetId}/refresh-schedules` (success 200)
- CLI: `aws quicksight update-refresh-schedule`
- boto3: `update_refresh_schedule` (client `quicksight`)
- IAM actions: `quicksight:UpdateRefreshSchedule`

Request (`UpdateRefreshScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSetId` | string | uri | yes |  | The ID of the dataset. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `Schedule` | [RefreshSchedule](shapes-7.md#refreshschedule) | body | yes |  | The refresh schedule. |

Response (`UpdateRefreshScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `ScheduleId` | string | body |  | The ID of the refresh schedule. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the refresh schedule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateResourcePermissions`

- Updates the service role configuration that Amazon Quick Sight uses to access resources in your Amazon Web Services account. To use this operation, you must have the `quicksight:UpdateResourcePermissions` and `iam:PassRole` permissions.<br>Call this operation in the Amazon Web Services Region where your Amazon Quick Sight account is registered (the home Region). You can switch from a role managed by Amazon Quick Sight to a customer-managed role, or replace one customer-managed role with another. You can't use this operation to switch back to a role managed by Amazon Quick Sight.
- HTTP: `PUT /accounts/{AwsAccountId}/account-resource-permissions` (success 200)
- CLI: `aws quicksight update-resource-permissions`
- boto3: `update_resource_permissions` (client `quicksight`)
- IAM actions: `quicksight:UpdateResourcePermissions`, `iam:PassRole`

Request (`UpdateResourcePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account whose service role configuration you want to update. |
| `RoleType` | [ServiceRoleType](shapes-7.md#serviceroletype) | body | yes |  | The type of service role that you want Amazon Quick Sight to use. The only supported value for this operation is `CUSTOMER_MANAGED`. Requests that specify `QUICKSIGHT_MANAGED` are rejected. |
| `CustomerManagedRoleArn` | string | body | yes | length 20..2048 | The ARN of the customer-managed role that you want Amazon Quick Sight to use. To use this operation, you must have the `iam:PassRole` permission for the role.<br>Configure the role as follows:<br>- The role must belong to the Amazon Web Services account specified by `AwsAccountId`.<br>- Configure the role trust policy to allow the Amazon Quick Sight service principal to call `sts:AssumeRole`.<br>- Attach a permissions policy that allows access to the resources that you want Amazon Quick Sight to use.<br>- To use features that rely on session tags, configure the role trust policy to allow the Amazon Quick Sight service principal to call `sts:TagSession`.<br>If the role doesn't exist or its trust policy doesn't allow `sts:AssumeRole`, the request returns an `AccessDeniedException`.<br>When you call this operation, Amazon Quick Sight attempts to assume the role with session tags and records whether the attempt succeeds. If you later add or remove `sts:TagSession` from the trust policy, call this operation again with the same role ARN to refresh the stored capability. |

Response (`UpdateResourcePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RoleType` | [ServiceRoleType](shapes-7.md#serviceroletype) | body |  | The type of service role that Amazon Quick Sight uses for your account after the update. This value is `CUSTOMER_MANAGED`. |
| `CustomerManagedRoleArn` | string | body |  | The ARN of the customer-managed role that Amazon Quick Sight uses for your account after the update. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateRoleCustomPermission`

- Updates the custom permissions that are associated with a role.
- HTTP: `PUT /accounts/{AwsAccountId}/namespaces/{Namespace}/roles/{Role}/custom-permission` (success 200)
- CLI: `aws quicksight update-role-custom-permission`
- boto3: `update_role_custom_permission` (client `quicksight`)
- IAM actions: `quicksight:UpdateRoleCustomPermission`

Request (`UpdateRoleCustomPermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CustomPermissionsName` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9+=,.@_-]+$` | The name of the custom permission that you want to update the role with. |
| `Role` | [Role](shapes-6.md#role) | uri | yes |  | The name of role tht you want to update. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that you want to create a group in. The Amazon Web Services account ID that you provide must be the same Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that contains the role that you want to update. |

Response (`UpdateRoleCustomPermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | body | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `UpdateSPICECapacityConfiguration`

- Updates the SPICE capacity configuration for a Quick Sight account.
- HTTP: `POST /accounts/{AwsAccountId}/spice-capacity-configuration` (success 200)
- CLI: `aws quicksight update-spice-capacity-configuration`
- boto3: `update_spice_capacity_configuration` (client `quicksight`)
- IAM actions: `quicksight:UpdateSPICECapacityConfiguration`

Request (`UpdateSPICECapacityConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the SPICE configuration that you want to update. |
| `PurchaseMode` | [PurchaseMode](shapes-6.md#purchasemode) | body | yes |  | Determines how SPICE capacity can be purchased. The following options are available.<br>- `MANUAL`: SPICE capacity can only be purchased manually.<br>- `AUTO_PURCHASE`: Extra SPICE capacity is automatically purchased on your behalf as needed. SPICE capacity can also be purchased manually with this option. |

Response (`UpdateSPICECapacityConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `UpdateDataSet`: `LogicalTableMap` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Only used in the legacy data preparation experience.", since "2025-10-23"); `RowLevelPermissionDataSet` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Only used in the legacy data preparation experience.", since "2025-10-23"); `RowLevelPermissionTagConfiguration` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Only used in the legacy data preparation experience.", since "2025-10-23").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_quicksight.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/quicksight/2018-04-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/quicksight/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
