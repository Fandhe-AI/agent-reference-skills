---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/redshift-serverless/service/2021-04-21/redshift-serverless-2021-04-21.json
---

# Redshift Serverless operations (redshift-serverless) (part 1/2)

## Signature / Usage

Operations of `redshift-serverless` (sdkId `Redshift Serverless`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ConvertRecoveryPointToSnapshot`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: RedshiftServerless.ConvertRecoveryPointToSnapshot
```

## Options / Props

### `ConvertRecoveryPointToSnapshot`

- Converts a recovery point to a snapshot. For more information about recovery points and snapshots, see [Working with snapshots and recovery points](https://docs.aws.amazon.com/redshift/latest/mgmt/serverless-snapshots-recovery-points.html).
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ConvertRecoveryPointToSnapshot`
- CLI: `aws redshift-serverless convert-recovery-point-to-snapshot`
- boto3: `convert_recovery_point_to_snapshot` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ConvertRecoveryPointToSnapshot`, `redshift-serverless:TagResource`

Request (`ConvertRecoveryPointToSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recoveryPointId` | string | yes |  | The unique identifier of the recovery point. |
| `snapshotName` | string | yes |  | The name of the snapshot. |
| `retentionPeriod` | integer | no |  | How long to retain the snapshot. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | An array of [Tag objects](https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/API_Tag.html) to associate with the created snapshot. |

Response (`ConvertRecoveryPointToSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `snapshot` | [Snapshot](shapes-1.md#snapshot) |  | The snapshot converted from the recovery point. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateCustomDomainAssociation`

- Creates a custom domain association for Amazon Redshift Serverless.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.CreateCustomDomainAssociation`
- CLI: `aws redshift-serverless create-custom-domain-association`
- boto3: `create_custom_domain_association` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:CreateCustomDomainAssociation`

Request (`CreateCustomDomainAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workgroupName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup associated with the database. |
| `customDomainName` | string | yes | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name to associate with the workgroup. |
| `customDomainCertificateArn` | string | yes | length 20..2048; pattern `arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*` | The custom domain name’s certificate Amazon resource name (ARN). |

Response (`CreateCustomDomainAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `customDomainName` | string | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name to associate with the workgroup. |
| `workgroupName` | string | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup associated with the database. |
| `customDomainCertificateArn` | string | length 20..2048; pattern `arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*` | The custom domain name’s certificate Amazon resource name (ARN). |
| `customDomainCertificateExpiryTime` | timestamp |  | The expiration time for the certificate. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateEndpointAccess`

- Creates an Amazon Redshift Serverless managed VPC endpoint.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.CreateEndpointAccess`
- CLI: `aws redshift-serverless create-endpoint-access`
- boto3: `create_endpoint_access` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:CreateEndpointAccess`
- Idempotent

Request (`CreateEndpointAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpointName` | string | yes |  | The name of the VPC endpoint. An endpoint name must contain 1-30 characters. Valid characters are A-Z, a-z, 0-9, and hyphen(-). The first character must be a letter. The name can't contain two consecutive hyphens or end with a hyphen. |
| `subnetIds` | list<string> | yes |  | The unique identifers of subnets from which Amazon Redshift Serverless chooses one to deploy a VPC endpoint. |
| `workgroupName` | string | yes |  | The name of the workgroup to associate with the VPC endpoint. |
| `vpcSecurityGroupIds` | list<string> | no |  | The unique identifiers of the security group that defines the ports, protocols, and sources for inbound traffic that you are authorizing into your endpoint. |
| `ownerAccount` | string | no | length 1..12; pattern `(\d{12})` | The owner Amazon Web Services account for the Amazon Redshift Serverless workgroup. |

Response (`CreateEndpointAccessResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `endpoint` | [EndpointAccess](shapes-1.md#endpointaccess) |  | The created VPC endpoint. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateNamespace`

- Creates a namespace in Amazon Redshift Serverless.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.CreateNamespace`
- CLI: `aws redshift-serverless create-namespace`
- boto3: `create_namespace` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:CreateNamespace`, `redshift-serverless:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateNamespaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace. |
| `adminUsername` | string | no | sensitive | The username of the administrator for the first database created in the namespace. |
| `adminUserPassword` | string | no | sensitive | The password of the administrator for the first database created in the namespace.<br>You can't use `adminUserPassword` if `manageAdminPassword` is true. |
| `dbName` | string | no |  | The name of the first database created in the namespace. |
| `kmsKeyId` | string | no |  | The ID of the Amazon Web Services Key Management Service key used to encrypt your data. |
| `defaultIamRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role to set as a default in the namespace. |
| `iamRoles` | list<string> | no |  | A list of IAM roles to associate with the namespace. |
| `logExports` | list<string> | no | length 0..16 | The types of logs the namespace can export. Available export types are `userlog`, `connectionlog`, and `useractivitylog`. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of tag instances. |
| `manageAdminPassword` | boolean | no |  | If `true`, Amazon Redshift uses Secrets Manager to manage the namespace's admin credentials. You can't use `adminUserPassword` if `manageAdminPassword` is true. If `manageAdminPassword` is false or not set, Amazon Redshift uses `adminUserPassword` for the admin user account's password. |
| `adminPasswordSecretKmsKeyId` | string | no |  | The ID of the Key Management Service (KMS) key used to encrypt and store the namespace's admin credentials secret. You can only use this parameter if `manageAdminPassword` is true. |
| `redshiftIdcApplicationArn` | string | no | length 1..1024 | The ARN for the Redshift application that integrates with IAM Identity Center. |
| `identityConfiguration` | [IdentityConfiguration](shapes-1.md#identityconfiguration) | no |  | The identity configuration for the namespace. |

Response (`CreateNamespaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `namespace` | [Namespace](shapes-1.md#namespace) |  | The created namespace object. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateReservation`

- Creates an Amazon Redshift Serverless reservation, which gives you the option to commit to a specified number of Redshift Processing Units (RPUs) for a year at a discount from Serverless on-demand (OD) rates.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.CreateReservation`
- CLI: `aws redshift-serverless create-reservation`
- boto3: `create_reservation` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:CreateReservation`
- Idempotent

Request (`CreateReservationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacity` | integer | yes | model default `0` | The number of Redshift Processing Units (RPUs) to reserve. |
| `offeringId` | string | yes | length 1..64 | The ID of the offering associated with the reservation. The offering determines the payment schedule for the reservation. |
| `clientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services SDK populates this field. This token must be a valid UUIDv4 value. For more information about idempotency, see [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). |

Response (`CreateReservationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `reservation` | [Reservation](shapes-1.md#reservation) |  | The reservation object that the `CreateReservation` action created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateScheduledAction`

- Creates a scheduled action. A scheduled action contains a schedule and an Amazon Redshift API action. For example, you can create a schedule of when to run the `CreateSnapshot` API operation.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.CreateScheduledAction`
- CLI: `aws redshift-serverless create-scheduled-action`
- boto3: `create_scheduled_action` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:CreateScheduledAction`, `redshift-serverless:CreateSnapshot`, `iam:PassRole`
- Idempotent

Request (`CreateScheduledActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheduledActionName` | string | yes | length 3..60; pattern `^[a-z0-9-]+$` | The name of the scheduled action. |
| `targetAction` | [TargetAction](shapes-1.md#targetaction) | yes |  |  |
| `schedule` | [Schedule](shapes-1.md#schedule) | yes |  | The schedule for a one-time (at timestamp format) or recurring (cron format) scheduled action. Schedule invocations must be separated by at least one hour. Times are in UTC.<br>- Format of at timestamp is `yyyy-mm-ddThh:mm:ss`. For example, `2016-03-04T17:27:00`.<br>- Format of cron expression is `(Minutes Hours Day-of-month Month Day-of-week Year)`. For example, `"(0 10 ? * MON *)"`. For more information, see [Cron Expressions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/events/ScheduledEvents.html#CronExpressions) in the Amazon CloudWatch Events User Guide. |
| `roleArn` | string | yes |  | The ARN of the IAM role to assume to run the scheduled action. This IAM role must have permission to run the Amazon Redshift Serverless API operation in the scheduled action. This IAM role must allow the Amazon Redshift scheduler to schedule creating snapshots. (Principal scheduler.redshift.amazonaws.com) to assume permissions on your behalf. For more information about the IAM role to use with the Amazon Redshift scheduler, see [Using Identity-Based Policies for Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-access-control-identity-based.html) in the Amazon Redshift Management Guide |
| `namespaceName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace for which to create a scheduled action. |
| `enabled` | boolean | no |  | Indicates whether the schedule is enabled. If false, the scheduled action does not trigger. For more information about `state` of the scheduled action, see [ScheduledAction](https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/API_ScheduledAction.html). |
| `scheduledActionDescription` | string | no |  | The description of the scheduled action. |
| `startTime` | timestamp | no |  | The start time in UTC when the schedule is active. Before this time, the scheduled action does not trigger. |
| `endTime` | timestamp | no |  | The end time in UTC when the schedule is no longer active. After this time, the scheduled action does not trigger. |

Response (`CreateScheduledActionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `scheduledAction` | [ScheduledActionResponse](shapes-1.md#scheduledactionresponse) |  | The returned `ScheduledAction` object that describes the properties of a scheduled action. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateSnapshot`

- Creates a snapshot of all databases in a namespace. For more information about snapshots, see [Working with snapshots and recovery points](https://docs.aws.amazon.com/redshift/latest/mgmt/serverless-snapshots-recovery-points.html).
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.CreateSnapshot`
- CLI: `aws redshift-serverless create-snapshot`
- boto3: `create_snapshot` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:CreateSnapshot`, `redshift-serverless:TagResource`
- Idempotent

Request (`CreateSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceName` | string | yes |  | The namespace to create a snapshot for. |
| `snapshotName` | string | yes |  | The name of the snapshot. |
| `retentionPeriod` | integer | no |  | How long to retain the created snapshot. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | An array of [Tag objects](https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/API_Tag.html) to associate with the snapshot. |

Response (`CreateSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `snapshot` | [Snapshot](shapes-1.md#snapshot) |  | The created snapshot object. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateSnapshotCopyConfiguration`

- Creates a snapshot copy configuration that lets you copy snapshots to another Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.CreateSnapshotCopyConfiguration`
- CLI: `aws redshift-serverless create-snapshot-copy-configuration`
- boto3: `create_snapshot_copy_configuration` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:CreateSnapshotCopyConfiguration`
- Idempotent

Request (`CreateSnapshotCopyConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace to copy snapshots from. |
| `destinationRegion` | string | yes |  | The destination Amazon Web Services Region that you want to copy snapshots to. |
| `snapshotRetentionPeriod` | integer | no |  | The retention period of the snapshots that you copy to the destination Amazon Web Services Region. |
| `destinationKmsKeyId` | string | no |  | The KMS key to use to encrypt your snapshots in the destination Amazon Web Services Region. |

Response (`CreateSnapshotCopyConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `snapshotCopyConfiguration` | [SnapshotCopyConfiguration](shapes-1.md#snapshotcopyconfiguration) |  | The snapshot copy configuration object that is returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateUsageLimit`

- Creates a usage limit for a specified Amazon Redshift Serverless usage type. The usage limit is identified by the returned usage limit identifier.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.CreateUsageLimit`
- CLI: `aws redshift-serverless create-usage-limit`
- boto3: `create_usage_limit` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:CreateUsageLimit`
- Idempotent

Request (`CreateUsageLimitRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon Redshift Serverless resource to create the usage limit for. |
| `usageType` | string | yes |  | The type of Amazon Redshift Serverless usage to create a usage limit for. |
| `amount` | long | yes |  | The limit amount. If time-based, this amount is in Redshift Processing Units (RPU) consumed per hour. If data-based, this amount is in terabytes (TB) of data transferred between Regions in cross-account sharing. The value must be a positive number. |
| `period` | string | no |  | The time period that the amount applies to. A weekly period begins on Sunday. The default is monthly. |
| `breachAction` | string | no |  | The action that Amazon Redshift Serverless takes when the limit is reached. The default is log. |

Response (`CreateUsageLimitResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `usageLimit` | [UsageLimit](shapes-1.md#usagelimit) |  | The returned usage limit object. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateWorkgroup`

- Creates an workgroup in Amazon Redshift Serverless.<br>VPC Block Public Access (BPA) enables you to block resources in VPCs and subnets that you own in a Region from reaching or being reached from the internet through internet gateways and egress-only internet gateways. If a workgroup is in an account with VPC BPA turned on, the following capabilities are blocked:<br>- Creating a public access workgroup<br>- Modifying a private workgroup to public<br>- Adding a subnet with VPC BPA turned on to the workgroup when the workgroup is public<br>For more information about VPC BPA, see [Block public access to VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/security-vpc-bpa.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.CreateWorkgroup`
- CLI: `aws redshift-serverless create-workgroup`
- boto3: `create_workgroup` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:CreateWorkgroup`, `redshift-serverless:TagResource`
- Idempotent

Request (`CreateWorkgroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workgroupName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the created workgroup. |
| `namespaceName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace to associate with the workgroup. |
| `baseCapacity` | integer | no |  | The base data warehouse capacity of the workgroup in Redshift Processing Units (RPUs). |
| `enhancedVpcRouting` | boolean | no |  | The value that specifies whether to turn on enhanced virtual private cloud (VPC) routing, which forces Amazon Redshift Serverless to route traffic through your VPC instead of over the internet. |
| `configParameters` | list<[ConfigParameter](shapes-1.md#configparameter)> | no |  | An array of parameters to set for advanced control over a database. The options are `auto_mv`, `datestyle`, `enable_case_sensitive_identifier`, `enable_large_strings_opt_in`, `enable_user_activity_logging`, `query_group`, `search_path`, `require_ssl`, `use_fips_ssl`, and either `wlm_json_configuration` or query monitoring metrics that let you define performance boundaries. You can either specify individual query monitoring metrics (such as `max_scan_row_count`, `max_query_execution_time`) or use `wlm_json_configuration` to define query queues with rules, but not both. If you're using `wlm_json_configuration`, the maximum size of `parameterValue` is 8000 characters. For more information about query monitoring rules and available metrics, see [Query monitoring metrics for Amazon Redshift Serverless](https://docs.aws.amazon.com/redshift/latest/dg/cm-c-wlm-query-monitoring-rules.html#cm-c-wlm-query-monitoring-metrics-serverless). |
| `securityGroupIds` | list<string> | no |  | An array of security group IDs to associate with the workgroup. |
| `subnetIds` | list<string> | no |  | An array of VPC subnet IDs to associate with the workgroup. |
| `publiclyAccessible` | boolean | no |  | A value that specifies whether the workgroup can be accessed from a public network. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A array of tag instances. |
| `port` | integer | no |  | The custom port to use when connecting to a workgroup. Valid port ranges are 5431-5455 and 8191-8215. The default is 5439. |
| `maxCapacity` | integer | no |  | The maximum data-warehouse capacity Amazon Redshift Serverless uses to serve queries. The max capacity is specified in RPUs. |
| `pricePerformanceTarget` | [PerformanceTarget](shapes-1.md#performancetarget) | no |  | An object that represents the price performance target settings for the workgroup. |
| `ipAddressType` | string | no | pattern `^(ipv4\|dualstack)$` | The IP address type that the workgroup supports. Possible values are `ipv4` and `dualstack`. |
| `trackName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_]+$` | An optional parameter for the name of the track for the workgroup. If you don't provide a track name, the workgroup is assigned to the `current` track. |
| `extraComputeForAutomaticOptimization` | boolean | no |  | If `true`, allocates additional compute resources for running automatic optimization operations.<br>Default: false |

Response (`CreateWorkgroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `workgroup` | [Workgroup](shapes-1.md#workgroup) |  | The created workgroup object. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InsufficientCapacityException`](shapes-1.md#insufficientcapacityexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`Ipv6CidrBlockNotFoundException`](shapes-1.md#ipv6cidrblocknotfoundexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCustomDomainAssociation`

- Deletes a custom domain association for Amazon Redshift Serverless.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.DeleteCustomDomainAssociation`
- CLI: `aws redshift-serverless delete-custom-domain-association`
- boto3: `delete_custom_domain_association` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:DeleteCustomDomainAssociation`

Request (`DeleteCustomDomainAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workgroupName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup associated with the database. |
| `customDomainName` | string | yes | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name associated with the workgroup. |

Response (`DeleteCustomDomainAssociationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEndpointAccess`

- Deletes an Amazon Redshift Serverless managed VPC endpoint.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.DeleteEndpointAccess`
- CLI: `aws redshift-serverless delete-endpoint-access`
- boto3: `delete_endpoint_access` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:DeleteEndpointAccess`
- Idempotent

Request (`DeleteEndpointAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpointName` | string | yes |  | The name of the VPC endpoint to delete. |

Response (`DeleteEndpointAccessResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `endpoint` | [EndpointAccess](shapes-1.md#endpointaccess) |  | The deleted VPC endpoint. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteNamespace`

- Deletes a namespace from Amazon Redshift Serverless. Before you delete the namespace, you can create a final snapshot that has all of the data within the namespace.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.DeleteNamespace`
- CLI: `aws redshift-serverless delete-namespace`
- boto3: `delete_namespace` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:DeleteNamespace`
- Idempotent

Request (`DeleteNamespaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace to delete. |
| `finalSnapshotName` | string | no |  | The name of the snapshot to be created before the namespace is deleted. |
| `finalSnapshotRetentionPeriod` | integer | no |  | How long to retain the final snapshot. |

Response (`DeleteNamespaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `namespace` | [Namespace](shapes-1.md#namespace) |  | The deleted namespace object. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourcePolicy`

- Deletes the specified resource policy.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.DeleteResourcePolicy`
- CLI: `aws redshift-serverless delete-resource-policy`
- boto3: `delete_resource_policy` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:DeleteResourcePolicy`

Request (`DeleteResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the policy to delete. |

Response (`DeleteResourcePolicyResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteScheduledAction`

- Deletes a scheduled action.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.DeleteScheduledAction`
- CLI: `aws redshift-serverless delete-scheduled-action`
- boto3: `delete_scheduled_action` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:DeleteScheduledAction`
- Idempotent

Request (`DeleteScheduledActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheduledActionName` | string | yes | length 3..60; pattern `^[a-z0-9-]+$` | The name of the scheduled action to delete. |

Response (`DeleteScheduledActionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `scheduledAction` | [ScheduledActionResponse](shapes-1.md#scheduledactionresponse) |  | The deleted scheduled action object. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteSnapshot`

- Deletes a snapshot from Amazon Redshift Serverless.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.DeleteSnapshot`
- CLI: `aws redshift-serverless delete-snapshot`
- boto3: `delete_snapshot` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:DeleteSnapshot`
- Idempotent

Request (`DeleteSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `snapshotName` | string | yes |  | The name of the snapshot to be deleted. |

Response (`DeleteSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `snapshot` | [Snapshot](shapes-1.md#snapshot) |  | The deleted snapshot object. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteSnapshotCopyConfiguration`

- Deletes a snapshot copy configuration
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.DeleteSnapshotCopyConfiguration`
- CLI: `aws redshift-serverless delete-snapshot-copy-configuration`
- boto3: `delete_snapshot_copy_configuration` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:DeleteSnapshotCopyConfiguration`
- Idempotent

Request (`DeleteSnapshotCopyConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `snapshotCopyConfigurationId` | string | yes |  | The ID of the snapshot copy configuration to delete. |

Response (`DeleteSnapshotCopyConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `snapshotCopyConfiguration` | [SnapshotCopyConfiguration](shapes-1.md#snapshotcopyconfiguration) |  | The deleted snapshot copy configuration object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteUsageLimit`

- Deletes a usage limit from Amazon Redshift Serverless.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.DeleteUsageLimit`
- CLI: `aws redshift-serverless delete-usage-limit`
- boto3: `delete_usage_limit` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:DeleteUsageLimit`
- Idempotent

Request (`DeleteUsageLimitRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usageLimitId` | string | yes |  | The unique identifier of the usage limit to delete. |

Response (`DeleteUsageLimitResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `usageLimit` | [UsageLimit](shapes-1.md#usagelimit) |  | The deleted usage limit object. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteWorkgroup`

- Deletes a workgroup.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.DeleteWorkgroup`
- CLI: `aws redshift-serverless delete-workgroup`
- boto3: `delete_workgroup` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:DeleteWorkgroup`
- Idempotent

Request (`DeleteWorkgroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workgroupName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup to be deleted. |

Response (`DeleteWorkgroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `workgroup` | [Workgroup](shapes-1.md#workgroup) |  | The deleted workgroup object. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCredentials`

- Returns a database user name and temporary password with temporary authorization to log in to Amazon Redshift Serverless.<br>By default, the temporary credentials expire in 900 seconds. You can optionally specify a duration between 900 seconds (15 minutes) and 3600 seconds (60 minutes).<br>The Identity and Access Management (IAM) user or role that runs GetCredentials must have an IAM policy attached that allows access to all necessary actions and resources.<br>If the `DbName` parameter is specified, the IAM policy must allow access to the resource dbname for the specified database name.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetCredentials`
- CLI: `aws redshift-serverless get-credentials`
- boto3: `get_credentials` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetCredentials`

Request (`GetCredentialsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbName` | string | no |  | The name of the database to get temporary authorization to log on to.<br>Constraints:<br>- Must be 1 to 64 alphanumeric characters or hyphens.<br>- Must contain only uppercase or lowercase letters, numbers, underscore, plus sign, period (dot), at symbol (@), or hyphen.<br>- The first character must be a letter.<br>- Must not contain a colon ( : ) or slash ( / ).<br>- Cannot be a reserved word. A list of reserved words can be found in [Reserved Words](https://docs.aws.amazon.com/redshift/latest/dg/r_pg_keywords.html) in the Amazon Redshift Database Developer Guide |
| `durationSeconds` | integer | no |  | The number of seconds until the returned temporary password expires. The minimum is 900 seconds, and the maximum is 3600 seconds. |
| `workgroupName` | string | no | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup associated with the database. |
| `customDomainName` | string | no | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name associated with the workgroup. The custom domain name or the workgroup name must be included in the request. |

Response (`GetCredentialsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `dbUser` | string | sensitive | A database user name that is authorized to log on to the database `DbName` using the password `DbPassword`. If the specified `DbUser` exists in the database, the new user name has the same database privileges as the the user named in `DbUser`. By default, the user is added to PUBLIC. |
| `dbPassword` | string | sensitive | A temporary password that authorizes the user name returned by `DbUser` to log on to the database `DbName`. |
| `expiration` | timestamp |  | The date and time the password in `DbPassword` expires. |
| `nextRefreshTime` | timestamp |  | The date and time of when the `DbUser` and `DbPassword` authorization refreshes. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCustomDomainAssociation`

- Gets information about a specific custom domain association.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetCustomDomainAssociation`
- CLI: `aws redshift-serverless get-custom-domain-association`
- boto3: `get_custom_domain_association` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetCustomDomainAssociation`

Request (`GetCustomDomainAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customDomainName` | string | yes | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name associated with the workgroup. |
| `workgroupName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup associated with the database. |

Response (`GetCustomDomainAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `customDomainName` | string | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name associated with the workgroup. |
| `workgroupName` | string | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup associated with the database. |
| `customDomainCertificateArn` | string | length 20..2048; pattern `arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*` | The custom domain name’s certificate Amazon resource name (ARN). |
| `customDomainCertificateExpiryTime` | timestamp |  | The expiration time for the certificate. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEndpointAccess`

- Returns information, such as the name, about a VPC endpoint.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetEndpointAccess`
- CLI: `aws redshift-serverless get-endpoint-access`
- boto3: `get_endpoint_access` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetEndpointAccess`
- Read-only

Request (`GetEndpointAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpointName` | string | yes |  | The name of the VPC endpoint to return information for. |

Response (`GetEndpointAccessResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `endpoint` | [EndpointAccess](shapes-1.md#endpointaccess) |  | The returned VPC endpoint. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetIdentityCenterAuthToken`

- Returns an Identity Center authentication token for accessing Amazon Redshift Serverless workgroups.<br>The token provides secure access to data within the specified workgroups using Identity Center identity propagation. The token expires after a specified duration and must be refreshed for continued access.<br>The Identity and Access Management (IAM) user or role that runs GetIdentityCenterAuthToken must have appropriate permissions to access the specified workgroups and Identity Center integration must be configured for the workgroups.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetIdentityCenterAuthToken`
- CLI: `aws redshift-serverless get-identity-center-auth-token`
- boto3: `get_identity_center_auth_token` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetIdentityCenterAuthToken`

Request (`GetIdentityCenterAuthTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workgroupNames` | list<string> | yes | length 1..20 | A list of workgroup names for which to generate the Identity Center authentication token.<br>Constraints:<br>- Must contain between 1 and 20 workgroup names.<br>- Each workgroup name must be a valid Amazon Redshift Serverless workgroup identifier.<br>- All specified workgroups must have Identity Center integration enabled. |

Response (`GetIdentityCenterAuthTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `token` | string |  | The Identity Center authentication token that can be used to access data in the specified workgroups.<br>This token contains the Identity Center identity information and is encrypted for secure transmission. |
| `expirationTime` | timestamp |  | The date and time when the Identity Center authentication token expires.<br>After this time, a new token must be requested for continued access. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DryRunException`](shapes-1.md#dryrunexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetNamespace`

- Returns information about a namespace in Amazon Redshift Serverless.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetNamespace`
- CLI: `aws redshift-serverless get-namespace`
- boto3: `get_namespace` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetNamespace`
- Read-only

Request (`GetNamespaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace to retrieve information for. |

Response (`GetNamespaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `namespace` | [Namespace](shapes-1.md#namespace) |  | The returned namespace object. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRecoveryPoint`

- Returns information about a recovery point.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetRecoveryPoint`
- CLI: `aws redshift-serverless get-recovery-point`
- boto3: `get_recovery_point` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetRecoveryPoint`
- Read-only

Request (`GetRecoveryPointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recoveryPointId` | string | yes |  | The unique identifier of the recovery point to return information for. |

Response (`GetRecoveryPointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recoveryPoint` | [RecoveryPoint](shapes-1.md#recoverypoint) |  | The returned recovery point object. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetReservation`

- Gets an Amazon Redshift Serverless reservation. A reservation gives you the option to commit to a specified number of Redshift Processing Units (RPUs) for a year at a discount from Serverless on-demand (OD) rates.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetReservation`
- CLI: `aws redshift-serverless get-reservation`
- boto3: `get_reservation` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetReservation`
- Read-only

Request (`GetReservationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reservationId` | string | yes | length 1..64 | The ID of the reservation to retrieve. |

Response (`GetReservationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `reservation` | [Reservation](shapes-1.md#reservation) |  | The returned reservation object. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetReservationOffering`

- Returns the reservation offering. The offering determines the payment schedule for the reservation.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetReservationOffering`
- CLI: `aws redshift-serverless get-reservation-offering`
- boto3: `get_reservation_offering` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetReservationOffering`
- Read-only

Request (`GetReservationOfferingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `offeringId` | string | yes | length 1..64 | The identifier for the offering.. |

Response (`GetReservationOfferingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `reservationOffering` | [ReservationOffering](shapes-1.md#reservationoffering) |  | The returned reservation offering. The offering determines the payment schedule for the reservation. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourcePolicy`

- Returns a resource policy.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetResourcePolicy`
- CLI: `aws redshift-serverless get-resource-policy`
- boto3: `get_resource_policy` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetResourcePolicy`
- Read-only

Request (`GetResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resource to return. |

Response (`GetResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourcePolicy` | [ResourcePolicy](shapes-1.md#resourcepolicy) |  | The returned resource policy. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetScheduledAction`

- Returns information about a scheduled action.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetScheduledAction`
- CLI: `aws redshift-serverless get-scheduled-action`
- boto3: `get_scheduled_action` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetScheduledAction`
- Read-only

Request (`GetScheduledActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheduledActionName` | string | yes | length 3..60; pattern `^[a-z0-9-]+$` | The name of the scheduled action. |

Response (`GetScheduledActionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `scheduledAction` | [ScheduledActionResponse](shapes-1.md#scheduledactionresponse) |  | The returned scheduled action object. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSnapshot`

- Returns information about a specific snapshot.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetSnapshot`
- CLI: `aws redshift-serverless get-snapshot`
- boto3: `get_snapshot` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetSnapshot`
- Read-only

Request (`GetSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `snapshotName` | string | no |  | The name of the snapshot to return. |
| `ownerAccount` | string | no |  | The owner Amazon Web Services account of a snapshot shared with another user. |
| `snapshotArn` | string | no |  | The Amazon Resource Name (ARN) of the snapshot to return. |

Response (`GetSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `snapshot` | [Snapshot](shapes-1.md#snapshot) |  | The returned snapshot object. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTableRestoreStatus`

- Returns information about a `TableRestoreStatus` object.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetTableRestoreStatus`
- CLI: `aws redshift-serverless get-table-restore-status`
- boto3: `get_table_restore_status` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetTableRestoreStatus`
- Read-only

Request (`GetTableRestoreStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tableRestoreRequestId` | string | yes |  | The ID of the `RestoreTableFromSnapshot` request to return status for. |

Response (`GetTableRestoreStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tableRestoreStatus` | [TableRestoreStatus](shapes-1.md#tablerestorestatus) |  | The returned `TableRestoreStatus` object that contains information about the status of your `RestoreTableFromSnapshot` request. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTrack`

- Get the Redshift Serverless version for a specified track.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetTrack`
- CLI: `aws redshift-serverless get-track`
- boto3: `get_track` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetTrack`
- Read-only

Request (`GetTrackRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trackName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_]+$` | The name of the track of which its version is fetched. |

Response (`GetTrackResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `track` | [ServerlessTrack](shapes-1.md#serverlesstrack) |  | The version of the specified track. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DryRunException`](shapes-1.md#dryrunexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetUsageLimit`

- Returns information about a usage limit.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetUsageLimit`
- CLI: `aws redshift-serverless get-usage-limit`
- boto3: `get_usage_limit` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetUsageLimit`
- Read-only

Request (`GetUsageLimitRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usageLimitId` | string | yes |  | The unique identifier of the usage limit to return information for. |

Response (`GetUsageLimitResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `usageLimit` | [UsageLimit](shapes-1.md#usagelimit) |  | The returned usage limit object. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetWorkgroup`

- Returns information about a specific workgroup.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.GetWorkgroup`
- CLI: `aws redshift-serverless get-workgroup`
- boto3: `get_workgroup` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:GetWorkgroup`
- Read-only

Request (`GetWorkgroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workgroupName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup to return information for. |

Response (`GetWorkgroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `workgroup` | [Workgroup](shapes-1.md#workgroup) |  | The returned workgroup object. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCustomDomainAssociations`

- Lists custom domain associations for Amazon Redshift Serverless.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListCustomDomainAssociations`
- CLI: `aws redshift-serverless list-custom-domain-associations`
- boto3: `list_custom_domain_associations` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListCustomDomainAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `associations`
- Read-only

Request (`ListCustomDomainAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 8..1024 | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to display the next page of results. |
| `customDomainName` | string | no | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name associated with the workgroup. |
| `customDomainCertificateArn` | string | no | length 20..2048; pattern `arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*` | The custom domain name’s certificate Amazon resource name (ARN). |

Response (`ListCustomDomainAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 8..1024 | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `associations` | list<[Association](shapes-1.md#association)> |  | A list of Association objects. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidPaginationException`](shapes-1.md#invalidpaginationexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEndpointAccess`

- Returns an array of `EndpointAccess` objects and relevant information.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListEndpointAccess`
- CLI: `aws redshift-serverless list-endpoint-access`
- boto3: `list_endpoint_access` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListEndpointAccess`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `endpoints`
- Read-only

Request (`ListEndpointAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | If your initial `ListEndpointAccess` operation returns a `nextToken`, you can include the returned `nextToken` in following `ListEndpointAccess` operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to display the next page of results. |
| `workgroupName` | string | no |  | The name of the workgroup associated with the VPC endpoint to return. |
| `vpcId` | string | no |  | The unique identifier of the virtual private cloud with access to Amazon Redshift Serverless. |
| `ownerAccount` | string | no | length 1..12; pattern `(\d{12})` | The owner Amazon Web Services account for the Amazon Redshift Serverless workgroup. |

Response (`ListEndpointAccessResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `endpoints` | list<[EndpointAccess](shapes-1.md#endpointaccess)> |  | The returned VPC endpoints. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListManagedWorkgroups`

- Returns information about a list of specified managed workgroups in your account.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListManagedWorkgroups`
- CLI: `aws redshift-serverless list-managed-workgroups`
- boto3: `list_managed_workgroups` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListManagedWorkgroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `managedWorkgroups`

Request (`ListManagedWorkgroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceArn` | string | no | pattern `^arn:aws[a-z-]*:glue:[a-z0-9-]+:\d+:(database\|catalog)[a-z0-9-:]*(?:/[A-Za-z0-9-_]{1,255})*$` | The Amazon Resource Name (ARN) for the managed workgroup in the Glue Data Catalog. |
| `nextToken` | string | no | length 8..1024 | If your initial ListManagedWorkgroups operation returns a nextToken, you can include the returned nextToken in following ListManagedWorkgroups operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use nextToken to display the next page of results. |

Response (`ListManagedWorkgroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 8..1024 | If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token. |
| `managedWorkgroups` | list<[ManagedWorkgroupListItem](shapes-1.md#managedworkgrouplistitem)> |  | The returned array of managed workgroups. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception)

### `ListNamespaces`

- Returns information about a list of specified namespaces.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListNamespaces`
- CLI: `aws redshift-serverless list-namespaces`
- boto3: `list_namespaces` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListNamespaces`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `namespaces`
- Read-only

Request (`ListNamespacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | If your initial `ListNamespaces` operation returns a `nextToken`, you can include the returned `nextToken` in following `ListNamespaces` operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to display the next page of results. |

Response (`ListNamespacesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `namespaces` | list<[Namespace](shapes-1.md#namespace)> |  | The list of returned namespaces. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRecoveryPoints`

- Returns an array of recovery points.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListRecoveryPoints`
- CLI: `aws redshift-serverless list-recovery-points`
- boto3: `list_recovery_points` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListRecoveryPoints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `recoveryPoints`
- Read-only

Request (`ListRecoveryPointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | If your initial `ListRecoveryPoints` operation returns a `nextToken`, you can include the returned `nextToken` in following `ListRecoveryPoints` operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to display the next page of results. |
| `startTime` | timestamp | no |  | The time when the recovery point's creation was initiated. |
| `endTime` | timestamp | no |  | The time when creation of the recovery point finished. |
| `namespaceName` | string | no | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace to list recovery points for. |
| `namespaceArn` | string | no |  | The Amazon Resource Name (ARN) of the namespace from which to list recovery points. |

Response (`ListRecoveryPointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recoveryPoints` | list<[RecoveryPoint](shapes-1.md#recoverypoint)> |  | The returned recovery point objects. |
| `nextToken` | string |  | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListReservationOfferings`

- Returns the current reservation offerings in your account.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListReservationOfferings`
- CLI: `aws redshift-serverless list-reservation-offerings`
- boto3: `list_reservation_offerings` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListReservationOfferings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `reservationOfferingsList`
- Read-only

Request (`ListReservationOfferingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 8..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `maxResults` | integer | no | range 1..100 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`ListReservationOfferingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `reservationOfferingsList` | list<[ReservationOffering](shapes-1.md#reservationoffering)> |  | The returned list of reservation offerings. |
| `nextToken` | string | length 8..1024 | The token to use when requesting the next set of items. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListReservations`

- Returns a list of Reservation objects.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListReservations`
- CLI: `aws redshift-serverless list-reservations`
- boto3: `list_reservations` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListReservations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `reservationsList`
- Read-only

Request (`ListReservationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 8..1024 | The token for the next set of items to return. (You received this token from a previous call.) |
| `maxResults` | integer | no | range 1..100 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`ListReservationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `reservationsList` | list<[Reservation](shapes-1.md#reservation)> |  | The serverless reservations returned by the request. |
| `nextToken` | string | length 8..1024 | The token to use when requesting the next set of items. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListScheduledActions`

- Returns a list of scheduled actions. You can use the flags to filter the list of returned scheduled actions.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListScheduledActions`
- CLI: `aws redshift-serverless list-scheduled-actions`
- boto3: `list_scheduled_actions` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListScheduledActions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `scheduledActions`
- Read-only

Request (`ListScheduledActionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 8..1024 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. Use `nextToken` to display the next page of results. |
| `namespaceName` | string | no | length 3..64; pattern `^[a-z0-9-]+$` | The name of namespace associated with the scheduled action to retrieve. |

Response (`ListScheduledActionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 8..1024 | If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `scheduledActions` | list<[ScheduledActionAssociation](shapes-1.md#scheduledactionassociation)> |  | All of the returned scheduled action association objects. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidPaginationException`](shapes-1.md#invalidpaginationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSnapshotCopyConfigurations`

- Returns a list of snapshot copy configurations.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListSnapshotCopyConfigurations`
- CLI: `aws redshift-serverless list-snapshot-copy-configurations`
- boto3: `list_snapshot_copy_configurations` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListSnapshotCopyConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `snapshotCopyConfigurations`
- Read-only

Request (`ListSnapshotCopyConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceName` | string | no | length 3..64; pattern `^[a-z0-9-]+$` | The namespace from which to list all snapshot copy configurations. |
| `nextToken` | string | no | length 8..1024 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to display the next page of results. |

Response (`ListSnapshotCopyConfigurationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 8..1024 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `snapshotCopyConfigurations` | list<[SnapshotCopyConfiguration](shapes-1.md#snapshotcopyconfiguration)> | length 1..100 | All of the returned snapshot copy configurations. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidPaginationException`](shapes-1.md#invalidpaginationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSnapshots`

- Returns a list of snapshots.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListSnapshots`
- CLI: `aws redshift-serverless list-snapshots`
- boto3: `list_snapshots` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListSnapshots`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `snapshots`
- Read-only

Request (`ListSnapshotsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to display the next page of results. |
| `namespaceName` | string | no |  | The namespace from which to list all snapshots. |
| `namespaceArn` | string | no |  | The Amazon Resource Name (ARN) of the namespace from which to list all snapshots. |
| `ownerAccount` | string | no |  | The owner Amazon Web Services account of the snapshot. |
| `startTime` | timestamp | no |  | The time when the creation of the snapshot was initiated. |
| `endTime` | timestamp | no |  | The timestamp showing when the snapshot creation finished. |

Response (`ListSnapshotsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `snapshots` | list<[Snapshot](shapes-1.md#snapshot)> |  | All of the returned snapshot objects. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTableRestoreStatus`

- Returns information about an array of `TableRestoreStatus` objects.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListTableRestoreStatus`
- CLI: `aws redshift-serverless list-table-restore-status`
- boto3: `list_table_restore_status` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListTableRestoreStatus`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `tableRestoreStatuses`
- Read-only

Request (`ListTableRestoreStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 8..1024 | If your initial `ListTableRestoreStatus` operation returns a nextToken, you can include the returned `nextToken` in following `ListTableRestoreStatus` operations. This will return results on the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use nextToken to display the next page of results. |
| `namespaceName` | string | no |  | The namespace from which to list all of the statuses of `RestoreTableFromSnapshot` operations . |
| `workgroupName` | string | no |  | The workgroup from which to list all of the statuses of `RestoreTableFromSnapshot` operations. |

Response (`ListTableRestoreStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 8..1024 | If your initial `ListTableRestoreStatus` operation returns a `nextToken`, you can include the returned `nextToken` in following `ListTableRestoreStatus` operations. This will returns results on the next page. |
| `tableRestoreStatuses` | list<[TableRestoreStatus](shapes-1.md#tablerestorestatus)> |  | The array of returned `TableRestoreStatus` objects. |

Errors: [`InvalidPaginationException`](shapes-1.md#invalidpaginationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags assigned to a resource.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListTagsForResource`
- CLI: `aws redshift-serverless list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to list tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | A map of the key-value pairs assigned to the resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTracks`

- List the Amazon Redshift Serverless versions.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListTracks`
- CLI: `aws redshift-serverless list-tracks`
- boto3: `list_tracks` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListTracks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `tracks`
- Read-only

Request (`ListTracksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 8..1024 | If your initial `ListTracksRequest` operation returns a `nextToken`, you can include the returned `nextToken` in following `ListTracksRequest` operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified MaxRecords value, a value is returned in a marker field of the response. You can retrieve the next set of records by retrying the command with the returned marker value. |

Response (`ListTracksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tracks` | list<[ServerlessTrack](shapes-1.md#serverlesstrack)> |  | The returned tracks. |
| `nextToken` | string | length 8..1024 | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidPaginationException`](shapes-1.md#invalidpaginationexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListUsageLimits`

- Lists all usage limits within Amazon Redshift Serverless.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListUsageLimits`
- CLI: `aws redshift-serverless list-usage-limits`
- boto3: `list_usage_limits` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListUsageLimits`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `usageLimits`
- Read-only

Request (`ListUsageLimitsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | no |  | The Amazon Resource Name (ARN) associated with the resource whose usage limits you want to list. |
| `usageType` | string | no |  | The Amazon Redshift Serverless feature whose limits you want to see. |
| `nextToken` | string | no | length 8..1024 | If your initial `ListUsageLimits` operation returns a `nextToken`, you can include the returned `nextToken` in following `ListUsageLimits` operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. The default is 100. |

Response (`ListUsageLimitsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `usageLimits` | list<[UsageLimit](shapes-1.md#usagelimit)> | length 1..100 | An array of returned usage limit objects. |
| `nextToken` | string | length 8..1024 | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidPaginationException`](shapes-1.md#invalidpaginationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListWorkgroups`

- Returns information about a list of specified workgroups.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.ListWorkgroups`
- CLI: `aws redshift-serverless list-workgroups`
- boto3: `list_workgroups` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:ListWorkgroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `workgroups`
- Read-only

Request (`ListWorkgroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | If your initial ListWorkgroups operation returns a `nextToken`, you can include the returned `nextToken` in following ListNamespaces operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to display the next page of results. |
| `ownerAccount` | string | no | length 1..12; pattern `(\d{12})` | The owner Amazon Web Services account for the Amazon Redshift Serverless workgroup. |

Response (`ListWorkgroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token. |
| `workgroups` | list<[Workgroup](shapes-1.md#workgroup)> |  | The returned array of workgroups. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutResourcePolicy`

- Creates or updates a resource policy. Currently, you can use policies to share snapshots across Amazon Web Services accounts.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.PutResourcePolicy`
- CLI: `aws redshift-serverless put-resource-policy`
- boto3: `put_resource_policy` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:PutResourcePolicy`

Request (`PutResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the account to create or update a resource policy for. |
| `policy` | string | yes |  | The policy to create or update. For example, the following policy grants a user authorization to restore a snapshot.<br>`"{\"Version\": \"2012-10-17\", \"Statement\" : [{ \"Sid\": \"AllowUserRestoreFromSnapshot\", \"Principal\":{\"AWS\": [\"739247239426\"]}, \"Action\": [\"redshift-serverless:RestoreFromSnapshot\"] , \"Effect\": \"Allow\" }]}"` |

Response (`PutResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourcePolicy` | [ResourcePolicy](shapes-1.md#resourcepolicy) |  | The policy that was created or updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `RestoreFromRecoveryPoint`

- Restore the data from a recovery point.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.RestoreFromRecoveryPoint`
- CLI: `aws redshift-serverless restore-from-recovery-point`
- boto3: `restore_from_recovery_point` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:RestoreFromRecoveryPoint`

Request (`RestoreFromRecoveryPointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recoveryPointId` | string | yes |  | The unique identifier of the recovery point to restore from. |
| `namespaceName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace to restore data into. |
| `workgroupName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup used to restore data. |
| `maintainIntegration` | boolean | no |  | If `true`, maintain existing data sharing, zero-ETL and S3 event integrations when restoring. Otherwise, integrations will not be maintained after the restore operation. Integrations are only maintained when restored to the same serverless namespace.<br>Default: true |

Response (`RestoreFromRecoveryPointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recoveryPointId` | string |  | The unique identifier of the recovery point used for the restore. |
| `namespace` | [Namespace](shapes-1.md#namespace) |  | The namespace that data was restored into. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `RestoreFromSnapshot`

- Restores a namespace from a snapshot.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.RestoreFromSnapshot`
- CLI: `aws redshift-serverless restore-from-snapshot`
- boto3: `restore_from_snapshot` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:RestoreFromSnapshot`
- Idempotent

Request (`RestoreFromSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace to restore the snapshot to. |
| `workgroupName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup used to restore the snapshot. |
| `snapshotName` | string | no |  | The name of the snapshot to restore from. Must not be specified at the same time as `snapshotArn`. |
| `snapshotArn` | string | no |  | The Amazon Resource Name (ARN) of the snapshot to restore from. Required if restoring from a provisioned cluster to Amazon Redshift Serverless. Must not be specified at the same time as `snapshotName`.<br>The format of the ARN is arn:aws:redshift:\<region>:\<account_id>:snapshot:\<cluster_identifier>/\<snapshot_identifier>. |
| `ownerAccount` | string | no |  | The Amazon Web Services account that owns the snapshot. |
| `manageAdminPassword` | boolean | no |  | If `true`, Amazon Redshift uses Secrets Manager to manage the restored snapshot's admin credentials. If `MmanageAdminPassword` is false or not set, Amazon Redshift uses the admin credentials that the namespace or cluster had at the time the snapshot was taken. |
| `adminPasswordSecretKmsKeyId` | string | no |  | The ID of the Key Management Service (KMS) key used to encrypt and store the namespace's admin credentials secret. |
| `maintainIntegration` | boolean | no |  | If `true`, maintain existing data sharing, zero-ETL and S3 event integrations when restoring. Otherwise, integrations will not be maintained after the restore operation. Integrations are only maintained when restored to the same serverless namespace.<br>Default: true |

Response (`RestoreFromSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `snapshotName` | string |  | The name of the snapshot used to restore the namespace. |
| `ownerAccount` | string |  | The owner Amazon Web Services; account of the snapshot that was restored. |
| `namespace` | [Namespace](shapes-1.md#namespace) |  |  |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `RestoreTableFromRecoveryPoint`

- Restores a table from a recovery point to your Amazon Redshift Serverless instance. You can't use this operation to restore tables with interleaved sort keys.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.RestoreTableFromRecoveryPoint`
- CLI: `aws redshift-serverless restore-table-from-recovery-point`
- boto3: `restore_table_from_recovery_point` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:RestoreTableFromRecoveryPoint`

Request (`RestoreTableFromRecoveryPointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceName` | string | yes |  | Namespace of the recovery point to restore from. |
| `workgroupName` | string | yes |  | The workgroup to restore the table to. |
| `recoveryPointId` | string | yes |  | The ID of the recovery point to restore the table from. |
| `sourceDatabaseName` | string | yes |  | The name of the source database that contains the table being restored. |
| `sourceSchemaName` | string | no |  | The name of the source schema that contains the table being restored. |
| `sourceTableName` | string | yes |  | The name of the source table being restored. |
| `targetDatabaseName` | string | no |  | The name of the database to restore the table to. |
| `targetSchemaName` | string | no |  | The name of the schema to restore the table to. |
| `newTableName` | string | yes |  | The name of the table to create from the restore operation. |
| `activateCaseSensitiveIdentifier` | boolean | no |  | Indicates whether name identifiers for database, schema, and table are case sensitive. If true, the names are case sensitive. If false, the names are not case sensitive. The default is false. |

Response (`RestoreTableFromRecoveryPointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tableRestoreStatus` | [TableRestoreStatus](shapes-1.md#tablerestorestatus) |  |  |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `RestoreTableFromSnapshot`

- Restores a table from a snapshot to your Amazon Redshift Serverless instance. You can't use this operation to restore tables with [interleaved sort keys](https://docs.aws.amazon.com/redshift/latest/dg/t_Sorting_data.html#t_Sorting_data-interleaved).
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.RestoreTableFromSnapshot`
- CLI: `aws redshift-serverless restore-table-from-snapshot`
- boto3: `restore_table_from_snapshot` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:RestoreTableFromSnapshot`

Request (`RestoreTableFromSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceName` | string | yes |  | The namespace of the snapshot to restore from. |
| `workgroupName` | string | yes |  | The workgroup to restore the table to. |
| `snapshotName` | string | yes |  | The name of the snapshot to restore the table from. |
| `sourceDatabaseName` | string | yes |  | The name of the source database that contains the table being restored. |
| `sourceSchemaName` | string | no |  | The name of the source schema that contains the table being restored. |
| `sourceTableName` | string | yes |  | The name of the source table being restored. |
| `targetDatabaseName` | string | no |  | The name of the database to restore the table to. |
| `targetSchemaName` | string | no |  | The name of the schema to restore the table to. |
| `newTableName` | string | yes |  | The name of the table to create from the restore operation. |
| `activateCaseSensitiveIdentifier` | boolean | no |  | Indicates whether name identifiers for database, schema, and table are case sensitive. If true, the names are case sensitive. If false, the names are not case sensitive. The default is false. |

Response (`RestoreTableFromSnapshotResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tableRestoreStatus` | [TableRestoreStatus](shapes-1.md#tablerestorestatus) |  | The TableRestoreStatus object that contains the status of the restore operation. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Assigns one or more tags to a resource.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.TagResource`
- CLI: `aws redshift-serverless tag-resource`
- boto3: `tag_resource` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to tag. |
| `tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | The map of the key-value pairs used to tag the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes a tag or set of tags from a resource.
- HTTP: `POST /` with `X-Amz-Target: RedshiftServerless.UntagResource`
- CLI: `aws redshift-serverless untag-resource`
- boto3: `untag_resource` (client `redshift-serverless`)
- IAM actions: `redshift-serverless:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to remove tags from. |
| `tagKeys` | list<string> | yes | length 0..200 | The tag or set of tags to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/redshift-serverless/service/2021-04-21/redshift-serverless-2021-04-21.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift-serverless.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/redshift-serverless/2021-04-21/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/redshift-serverless/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
