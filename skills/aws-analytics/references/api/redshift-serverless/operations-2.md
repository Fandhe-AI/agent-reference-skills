---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift-serverless/service/2021-04-21/redshift-serverless-2021-04-21.json
---

# Redshift Serverless operations (redshift-serverless) (part 2/2)

## Signature / Usage

Operations of `redshift-serverless` (sdkId `Redshift Serverless`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateRoleAssociation`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: RedshiftServerless.CreateRoleAssociation
```

## Options / Props

### `CreateRoleAssociation`

- Associates an IAM principal with an Amazon Redshift system-defined role on Amazon Redshift Serverless with express configuration. When the principal connects to the regional endpoint, its database user gets the associated system-defined role for monitoring, operational, or administrative tasks. A role association doesn't give access to your data. You must also have separate permissions to obtain credentials and connect to the regional endpoint. To associate multiple principals or role types, submit a separate request for each association. You can associate up to 10 principals with each role type.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.CreateRoleAssociation`
- CLI: `aws redshift-serverless create-role-association`
- boto3: `create_role_association` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:CreateRoleAssociation`

Request (`CreateRoleAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the default endpoint. Only `express-default` is supported, and it must be in the same Amazon Web Services account as the caller. The ARN format is `arn:aws-partition:redshift-serverless:region:account-id:workgroup/express/express-default`, for example `arn:aws:redshift-serverless:us-east-1:111122223333:workgroup/express/express-default`. |
| `roleType` | string | yes | length 1..128 | The case-sensitive system-defined role to associate the principal with. Valid values are `sys:superuser`, `sys:operator`, `sys:dba`, `sys:secadmin`, and `sys:monitor`. On the express configuration, `sys:operator`, `sys:dba`, and `sys:superuser` give the same permissions. |
| `principal` | [PrincipalInput](shapes-1.md#principalinput) | yes |  | The IAM role or IAM user to associate with the role type, specified by its ARN. The principal must exist and must be in the same Amazon Web Services account as the caller. |

Response (`CreateRoleAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `targetArn` | string | length 1..1011 | The Amazon Resource Name (ARN) of the default endpoint. |
| `roleType` | string | length 1..128 | The system-defined role the principal is associated with. |
| `principal` | [PrincipalOutput](shapes-1.md#principaloutput) |  | The associated principal, including its resolved unique ID. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRoleAssociation`

- Removes the association, if it exists, between an IAM principal and an Amazon Redshift system-defined role on Amazon Redshift Serverless with express configuration. This operation is idempotent. If the association doesn't exist, the request still succeeds.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.DeleteRoleAssociation`
- CLI: `aws redshift-serverless delete-role-association`
- boto3: `delete_role_association` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:DeleteRoleAssociation`
- Idempotent

Request (`DeleteRoleAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the default endpoint. Only `express-default` is supported, and it must be in the same Amazon Web Services account as the caller. The ARN format is `arn:aws-partition:redshift-serverless:region:account-id:workgroup/express/express-default`, for example `arn:aws:redshift-serverless:us-east-1:111122223333:workgroup/express/express-default`. |
| `roleType` | string | yes | length 1..128 | The case-sensitive system-defined role to remove the principal from. Valid values are `sys:superuser`, `sys:operator`, `sys:dba`, `sys:secadmin`, and `sys:monitor`. |
| `principal` | [PrincipalInput](shapes-1.md#principalinput) | yes |  | The IAM role or IAM user to remove from the role type. Specify the ARN used to create the association. The IAM principal doesn't need to exist when you delete the association. |

Response (`DeleteRoleAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `targetArn` | string | length 1..1011 | The Amazon Resource Name (ARN) of the default endpoint. |
| `roleType` | string | length 1..128 | The system-defined role specified in the request. |
| `principal` | [PrincipalOutput](shapes-1.md#principaloutput) |  | The principal from the request. If the request removed an existing association, the response includes its resolved unique ID. If no association existed, the response omits the resolved unique ID. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetExpressConfiguration`

- Returns the configuration of Amazon Redshift Serverless with express configuration. The first call in an Amazon Web Services account and Amazon Web Services Region activates Amazon Redshift Serverless with express configuration in that Region. To use this operation, you must have the `redshift-serverless:GetExpressConfiguration` permission, and the `iam:CreateServiceLinkedRole` permission if the account doesn't already have the Amazon Redshift service-linked role.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetExpressConfiguration`
- CLI: `aws redshift-serverless get-express-configuration`
- boto3: `get_express_configuration` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetExpressConfiguration`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `iam:CreateServiceLinkedRole`
- Read-only

Request (`GetExpressConfigurationRequest`):

(no members)

Response (`GetExpressConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `expressConfiguration` | [ExpressConfiguration](shapes-1.md#expressconfiguration) |  | The configuration of Amazon Redshift Serverless with express configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRoleAssociations`

- Returns the role associations on Amazon Redshift Serverless with express configuration, grouped by role type. The response isn't paginated: it contains at most five role types with up to 10 principals each.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListRoleAssociations`
- CLI: `aws redshift-serverless list-role-associations`
- boto3: `list_role_associations` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListRoleAssociations`
- Read-only

Request (`ListRoleAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the default endpoint. Only `express-default` is supported, and it must be in the same Amazon Web Services account as the caller. The ARN format is `arn:aws-partition:redshift-serverless:region:account-id:workgroup/express/express-default`, for example `arn:aws:redshift-serverless:us-east-1:111122223333:workgroup/express/express-default`. |
| `roleType` | string | no | length 1..128 | The case-sensitive system-defined role to list principals for. Valid values are `sys:superuser`, `sys:operator`, `sys:dba`, `sys:secadmin`, and `sys:monitor`. When omitted, returns all existing role associations for the target, grouped by role type. |

Response (`ListRoleAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `targetArn` | string | length 1..1011 | The Amazon Resource Name (ARN) of the default endpoint. |
| `roleAssociations` | list<[RoleAssociationEntry](shapes-1.md#roleassociationentry)> |  | The existing role associations, grouped by role type. The list is empty when no associations match the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateCustomDomainAssociation`

- Updates an Amazon Redshift Serverless certificate associated with a custom domain.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.UpdateCustomDomainAssociation`
- CLI: `aws redshift-serverless update-custom-domain-association`
- boto3: `update_custom_domain_association` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:UpdateCustomDomainAssociation`

Request (`UpdateCustomDomainAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workgroupName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup associated with the database. |
| `customDomainName` | string | yes | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name associated with the workgroup. |
| `customDomainCertificateArn` | string | yes | length 20..2048; pattern `arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*` | The custom domain name’s certificate Amazon resource name (ARN). This is optional. |

Response (`UpdateCustomDomainAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `customDomainName` | string | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name associated with the workgroup. |
| `workgroupName` | string | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup associated with the database. |
| `customDomainCertificateArn` | string | length 20..2048; pattern `arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*` | The custom domain name’s certificate Amazon resource name (ARN). |
| `customDomainCertificateExpiryTime` | timestamp |  | The expiration time for the certificate. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateEndpointAccess`

- Updates an Amazon Redshift Serverless managed endpoint.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.UpdateEndpointAccess`
- CLI: `aws redshift-serverless update-endpoint-access`
- boto3: `update_endpoint_access` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:UpdateEndpointAccess`

Request (`UpdateEndpointAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpointName` | string | yes |  | The name of the VPC endpoint to update. |
| `vpcSecurityGroupIds` | list<string> | no |  | The list of VPC security groups associated with the endpoint after the endpoint is modified. |

Response (`UpdateEndpointAccessResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `endpoint` | [EndpointAccess](shapes-1.md#endpointaccess) |  | The updated VPC endpoint. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateExpressConfiguration`

- Updates the configuration of Amazon Redshift Serverless with express configuration. Each request can update only one of `configParameters`, `maxCapacity`, or `loggingConfiguration`.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.UpdateExpressConfiguration`
- CLI: `aws redshift-serverless update-express-configuration`
- boto3: `update_express_configuration` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:UpdateExpressConfiguration`
- Idempotent

Request (`UpdateExpressConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configParameters` | list<[ConfigParameter](shapes-1.md#configparameter)> | no |  | An array of parameters to set for advanced control over a database. The update merges with the current parameters: a parameter that you leave out of the request keeps its current value. You can set the following parameters:<br>- `datestyle`, `enable_case_sensitive_identifier`, `enable_large_strings_opt_in`, `enable_user_activity_logging`, `query_group`, `search_path`, and `use_fips_ssl`.<br>- Query monitoring rules. To remove a rule, set its value to `-1`. Setting `max_query_execution_time` to `-1` also removes its default limit. The rules and their valid ranges are as follows:<br>- `max_io_skew` – 0–99<br>- `max_join_row_count` – 0–999,999,999,999,999<br>- `max_nested_loop_join_row_count` – 0–999,999,999,999,999<br>- `max_query_blocks_read` – 0–1,048,575 (1 MB blocks)<br>- `max_query_execution_time` – 0–86,399 seconds (default `14400`)<br>- `max_query_queue_time` – 0–86,399 seconds<br>- `max_query_temp_blocks_to_disk` – 0–319,815,679 (1 MB blocks)<br>- `max_return_row_count` – 0–999,999,999,999,999<br>- `max_scan_row_count` – 0–999,999,999,999,999<br>The following parameters, which Amazon Redshift Serverless supports, aren't supported on the express configuration: `wlm_json_configuration`, `require_ssl`, `max_query_cpu_time`, `max_query_cpu_usage_percent`, and `max_cpu_skew`. TLS is always required. |
| `maxCapacity` | integer | no |  | The maximum capacity that Amazon Redshift Serverless with express configuration uses to serve queries, in Redshift Processing Units (RPUs). Valid values are 64–1024, in multiples of 8. To remove a previously set maximum capacity, specify `-1`. Without a maximum capacity, capacity scales up to 512 RPUs. |
| `loggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) | no |  | The logging configuration to update: either the audit logs exported to Amazon CloudWatch, or publishing system tables to Amazon S3 Tables. You can change only one of the two in a single request. |

Response (`UpdateExpressConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `expressConfiguration` | [ExpressConfiguration](shapes-1.md#expressconfiguration) |  | The updated configuration of Amazon Redshift Serverless with express configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateLakehouseConfiguration`

- Modifies the lakehouse configuration for a namespace. This operation allows you to manage Amazon Redshift federated permissions and Amazon Web Services IAM Identity Center trusted identity propagation.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.UpdateLakehouseConfiguration`
- CLI: `aws redshift-serverless update-lakehouse-configuration`
- boto3: `update_lakehouse_configuration` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:UpdateLakehouseConfiguration`, `iam:PassRole`, `redshift:AssociateDataShareConsumer`, `redshift:DeregisterNamespace`, `redshift:RegisterNamespace`

Request (`UpdateLakehouseConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace whose lakehouse configuration you want to modify. |
| `lakehouseRegistration` | string | no |  | Specifies whether to register or deregister the namespace with Amazon Redshift federated permissions. Valid values are `Register` or `Deregister`. |
| `catalogName` | string | no | length 1..64; pattern `^[a-z0-9_-]*[a-z]+[a-z0-9_-]*$` | The name of the Glue Data Catalog that will be associated with the namespace enabled with Amazon Redshift federated permissions.<br>Pattern: `^[a-z0-9_-]*[a-z]+[a-z0-9_-]*$` |
| `lakehouseIdcRegistration` | string | no |  | Modifies the Amazon Web Services IAM Identity Center trusted identity propagation on a namespace enabled with Amazon Redshift federated permissions. Valid values are `Associate` or `Disassociate`. |
| `lakehouseIdcApplicationArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM Identity Center application used for enabling Amazon Web Services IAM Identity Center trusted identity propagation on a namespace enabled with Amazon Redshift federated permissions. |
| `dryRun` | boolean | no |  | A boolean value that, if `true`, validates the request without actually updating the lakehouse configuration. Use this to check for errors before making changes. |

Response (`UpdateLakehouseConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `namespaceName` | string | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace. |
| `lakehouseIdcApplicationArn` | string |  | The Amazon Resource Name (ARN) of the IAM Identity Center application used for enabling Amazon Web Services IAM Identity Center trusted identity propagation. |
| `lakehouseRegistrationStatus` | string |  | The current status of the lakehouse registration. Indicates whether the namespace is successfully registered with Amazon Redshift federated permissions. |
| `catalogArn` | string |  | The Amazon Resource Name (ARN) of the Glue Data Catalog associated with the lakehouse configuration. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`DryRunException`](shapes-1.md#dryrunexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateNamespace`

- Updates a namespace with the specified settings. Unless required, you can't update multiple parameters in one request. For example, you must specify both `adminUsername` and `adminUserPassword` to update either field, but you can't update both `kmsKeyId` and `logExports` in a single request.<br>Similarly, an S3 Tables log-publishing update (a request where `logDestinationType` is `s3table`) cannot be combined with any other namespace configuration change and must be submitted as its own request.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.UpdateNamespace`
- CLI: `aws redshift-serverless update-namespace`
- boto3: `update_namespace` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:UpdateNamespace`, `iam:PassRole`

Request (`UpdateNamespaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace to update. You can't update the name of a namespace once it is created. |
| `adminUserPassword` | string | no | sensitive | The password of the administrator for the first database created in the namespace. This parameter must be updated together with `adminUsername`.<br>You can't use `adminUserPassword` if `manageAdminPassword` is true.<br>If your admin user account is locked, this operation also unlocks your account and resets the failed-login counter. This option is available only when account lockout security is enabled for the namespace. |
| `adminUsername` | string | no | sensitive | The username of the administrator for the first database created in the namespace. This parameter must be updated together with `adminUserPassword`. |
| `kmsKeyId` | string | no |  | The ID of the Amazon Web Services Key Management Service key used to encrypt your data. |
| `defaultIamRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role to set as a default in the namespace. This parameter must be updated together with `iamRoles`. |
| `iamRoles` | list<string> | no |  | A list of IAM roles to associate with the namespace. This parameter must be updated together with `defaultIamRoleArn`. |
| `logExports` | list<string> | no | length 0..16 | The types of logs the namespace can export. The export types are `userlog`, `connectionlog`, and `useractivitylog`. |
| `manageAdminPassword` | boolean | no |  | If `true`, Amazon Redshift uses Secrets Manager to manage the namespace's admin credentials. You can't use `adminUserPassword` if `manageAdminPassword` is true. If `manageAdminPassword` is false or not set, Amazon Redshift uses `adminUserPassword` for the admin user account's password. |
| `adminPasswordSecretKmsKeyId` | string | no |  | The ID of the Key Management Service (KMS) key used to encrypt and store the namespace's admin credentials secret. You can only use this parameter if `manageAdminPassword` is true. |
| `logDestinationType` | string | no |  | The destination for the log data. Valid values are `s3table` and `cloudwatch`.<br>Set this to `s3table` to manage Amazon S3 Tables system-table publishing for the namespace. |
| `s3TableAction` | string | no |  | Whether to enable or disable Amazon S3 Tables publishing. Valid values are `Enable` and `Disable`, matched case-insensitively.<br>When omitted, defaults to `Enable`. Valid only when `logDestinationType` is `s3table`. |
| `s3TableNames` | list<string> | no | length 0..256 | The system tables to publish (on enable) or to stop publishing (on disable). Each value is either a system table view name that begins with `sys_` or the keyword `all`.<br>Omitting this parameter, passing an empty list, or including `all` each select every current and future system table. Each name must be 1-128 characters, and the list can contain up to 256 names.<br>Valid only when `logDestinationType` is `s3table`. |
| `s3TableKmsKeyId` | string | no |  | The identifier of the Key Management Service key used to encrypt the published Amazon S3 Tables data. When omitted, the data is encrypted with SSE-S3 (Amazon S3 managed keys).<br>Valid only when `logDestinationType` is `s3table`. |
| `s3TableGranularity` | string | no |  | The scope of the Amazon S3 Tables destination. Valid values are `namespace` and `account`, matched case-insensitively. `namespace` scopes the published tables to this namespace; `account` scopes them to the Amazon Web Services account.<br>Required when enabling. Omitting this parameter or passing a blank value fails with `ValidationException`. Valid only when `logDestinationType` is `s3table`. |
| `identityConfiguration` | [IdentityConfiguration](shapes-1.md#identityconfiguration) | no |  | The identity configuration for the namespace. |

Response (`UpdateNamespaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `namespace` | [Namespace](shapes-1.md#namespace) |  | A list of tag instances. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateScheduledAction`

- Updates a scheduled action.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.UpdateScheduledAction`
- CLI: `aws redshift-serverless update-scheduled-action`
- boto3: `update_scheduled_action` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:CreateSnapshot`, `redshift-serverless:UpdateScheduledAction`, `iam:PassRole`
- Idempotent

Request (`UpdateScheduledActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheduledActionName` | string | yes | length 3..60; pattern `^[a-z0-9-]+$` | The name of the scheduled action to update to. |
| `targetAction` | [TargetAction](shapes-1.md#targetaction) | no |  |  |
| `schedule` | [Schedule](shapes-1.md#schedule) | no |  | The schedule for a one-time (at timestamp format) or recurring (cron format) scheduled action. Schedule invocations must be separated by at least one hour. Times are in UTC.<br>- Format of at timestamp is `yyyy-mm-ddThh:mm:ss`. For example, `2016-03-04T17:27:00`.<br>- Format of cron expression is `(Minutes Hours Day-of-month Month Day-of-week Year)`. For example, `"(0 10 ? * MON *)"`. For more information, see [Cron Expressions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/events/ScheduledEvents.html#CronExpressions) in the Amazon CloudWatch Events User Guide. |
| `roleArn` | string | no |  | The ARN of the IAM role to assume to run the scheduled action. This IAM role must have permission to run the Amazon Redshift Serverless API operation in the scheduled action. This IAM role must allow the Amazon Redshift scheduler to schedule creating snapshots (Principal scheduler.redshift.amazonaws.com) to assume permissions on your behalf. For more information about the IAM role to use with the Amazon Redshift scheduler, see [Using Identity-Based Policies for Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-access-control-identity-based.html) in the Amazon Redshift Management Guide |
| `enabled` | boolean | no |  | Specifies whether to enable the scheduled action. |
| `scheduledActionDescription` | string | no |  | The descripion of the scheduled action to update to. |
| `startTime` | timestamp | no |  | The start time in UTC of the scheduled action to update to. |
| `endTime` | timestamp | no |  | The end time in UTC of the scheduled action to update. |

Response (`UpdateScheduledActionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `scheduledAction` | [ScheduledActionResponse](shapes-1.md#scheduledactionresponse) |  | The ScheduledAction object that was updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateSnapshot`

- Updates a snapshot.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.UpdateSnapshot`
- CLI: `aws redshift-serverless update-snapshot`
- boto3: `update_snapshot` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:UpdateSnapshot`

Request (`UpdateSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `snapshotName` | string | yes |  | The name of the snapshot. |
| `retentionPeriod` | integer | no |  | The new retention period of the snapshot. |

Response (`UpdateSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `snapshot` | [Snapshot](shapes-1.md#snapshot) |  | The updated snapshot object. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateSnapshotCopyConfiguration`

- Updates a snapshot copy configuration.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.UpdateSnapshotCopyConfiguration`
- CLI: `aws redshift-serverless update-snapshot-copy-configuration`
- boto3: `update_snapshot_copy_configuration` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:UpdateSnapshotCopyConfiguration`

Request (`UpdateSnapshotCopyConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `snapshotCopyConfigurationId` | string | yes |  | The ID of the snapshot copy configuration to update. |
| `snapshotRetentionPeriod` | integer | no |  | The new retention period of how long to keep a snapshot in the destination Amazon Web Services Region. |

Response (`UpdateSnapshotCopyConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `snapshotCopyConfiguration` | [SnapshotCopyConfiguration](shapes-1.md#snapshotcopyconfiguration) |  | The updated snapshot copy configuration object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateUsageLimit`

- Update a usage limit in Amazon Redshift Serverless. You can't update the usage type or period of a usage limit.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.UpdateUsageLimit`
- CLI: `aws redshift-serverless update-usage-limit`
- boto3: `update_usage_limit` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:UpdateUsageLimit`

Request (`UpdateUsageLimitRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usageLimitId` | string | yes |  | The identifier of the usage limit to update. |
| `amount` | long | no |  | The new limit amount. If time-based, this amount is in Redshift Processing Units (RPU) consumed per hour. If data-based, this amount is in terabytes (TB) of data transferred between Regions in cross-account sharing. The value must be a positive number. |
| `breachAction` | string | no |  | The new action that Amazon Redshift Serverless takes when the limit is reached. |

Response (`UpdateUsageLimitResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `usageLimit` | [UsageLimit](shapes-1.md#usagelimit) |  | The updated usage limit object. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateWorkgroup`

- Updates a workgroup with the specified configuration settings. You can't update multiple parameters in one request. For example, you can update `baseCapacity` or `port` in a single request, but you can't update both in the same request.<br>VPC Block Public Access (BPA) enables you to block resources in VPCs and subnets that you own in a Region from reaching or being reached from the internet through internet gateways and egress-only internet gateways. If a workgroup is in an account with VPC BPA turned on, the following capabilities are blocked:<br>- Creating a public access workgroup<br>- Modifying a private workgroup to public<br>- Adding a subnet with VPC BPA turned on to the workgroup when the workgroup is public<br>For more information about VPC BPA, see [Block public access to VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/security-vpc-bpa.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.UpdateWorkgroup`
- CLI: `aws redshift-serverless update-workgroup`
- boto3: `update_workgroup` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:UpdateWorkgroup`

Request (`UpdateWorkgroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workgroupName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup to update. You can't update the name of a workgroup once it is created. |
| `baseCapacity` | integer | no |  | The new base data warehouse capacity in Redshift Processing Units (RPUs). |
| `enhancedVpcRouting` | boolean | no |  | The value that specifies whether to turn on enhanced virtual private cloud (VPC) routing, which forces Amazon Redshift Serverless to route traffic through your VPC. |
| `configParameters` | list<[ConfigParameter](shapes-1.md#configparameter)> | no |  | An array of parameters to set for advanced control over a database. The options are `auto_mv`, `datestyle`, `enable_case_sensitive_identifier`, `enable_large_strings_opt_in`, `enable_user_activity_logging`, `query_group`, `search_path`, `require_ssl`, `use_fips_ssl`, and either `wlm_json_configuration` or query monitoring metrics that let you define performance boundaries. You can either specify individual query monitoring metrics (such as `max_scan_row_count`, `max_query_execution_time`) or use `wlm_json_configuration` to define query queues with rules, but not both. If you're using `wlm_json_configuration`, the maximum size of `parameterValue` is 8000 characters. For more information about query monitoring rules and available metrics, see [Query monitoring metrics for Amazon Redshift Serverless](https://docs.aws.amazon.com/redshift/latest/dg/cm-c-wlm-query-monitoring-rules.html#cm-c-wlm-query-monitoring-metrics-serverless). |
| `publiclyAccessible` | boolean | no |  | A value that specifies whether the workgroup can be accessible from a public network. |
| `subnetIds` | list<string> | no |  | An array of VPC subnet IDs to associate with the workgroup. |
| `securityGroupIds` | list<string> | no |  | An array of security group IDs to associate with the workgroup. |
| `port` | integer | no |  | The custom port to use when connecting to a workgroup. Valid port ranges are 5431-5455 and 8191-8215. The default is 5439. |
| `maxCapacity` | integer | no |  | The maximum data-warehouse capacity Amazon Redshift Serverless uses to serve queries. The max capacity is specified in RPUs. |
| `ipAddressType` | string | no | pattern `^(ipv4\|dualstack)$` | The IP address type that the workgroup supports. Possible values are `ipv4` and `dualstack`. |
| `pricePerformanceTarget` | [PerformanceTarget](shapes-1.md#performancetarget) | no |  | An object that represents the price performance target settings for the workgroup. |
| `trackName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_]+$` | An optional parameter for the name of the track for the workgroup. If you don't provide a track name, the workgroup is assigned to the `current` track. |
| `extraComputeForAutomaticOptimization` | boolean | no |  | If `true`, allocates additional compute resources for running automatic optimization operations.<br>Default: false |

Response (`UpdateWorkgroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `workgroup` | [Workgroup](shapes-1.md#workgroup) |  | The updated workgroup object. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InsufficientCapacityException`](shapes-1.md#insufficientcapacityexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`Ipv6CidrBlockNotFoundException`](shapes-1.md#ipv6cidrblocknotfoundexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift-serverless/service/2021-04-21/redshift-serverless-2021-04-21.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift-serverless.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/redshift-serverless/2021-04-21/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/redshift-serverless/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
