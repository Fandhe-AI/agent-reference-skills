---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift-serverless/service/2021-04-21/redshift-serverless-2021-04-21.json
---

# Redshift Serverless data types (redshift-serverless)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `redshift-serverless`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift-serverless/service/2021-04-21/redshift-serverless-2021-04-21.json#L7976-L7986 (shape `TargetAction`, lines 7976-7986 of the model file, verbatim):

```json
    "com.amazonaws.redshiftserverless#TargetAction": {
      "type": "union",
      "members": {
        "createSnapshot": {
          "target": "com.amazonaws.redshiftserverless#CreateSnapshotScheduleActionParameters"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A JSON format string of the Amazon Redshift Serverless API operation with input parameters. The following is an example of a target action.</p> <p> <code>\"{\"CreateSnapshot\": {\"NamespaceName\": \"sampleNamespace\",\"SnapshotName\": \"sampleSnapshot\", \"retentionPeriod\": \"1\"}}\"</code> </p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  |  |
| `message` | string | no |  |  |

### Association

- Kind: structure
- An object that represents the custom domain name association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customDomainCertificateArn` | string | no | length 20..2048; pattern `arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*` | The custom domain name’s certificate Amazon resource name (ARN). |
| `customDomainCertificateExpiryTime` | timestamp | no |  | The expiration time for the certificate. |
| `customDomainName` | string | no | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name associated with the workgroup. |
| `workgroupName` | string | no | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup associated with the database. |

### ConfigParameter

- Kind: structure
- An array of key-value pairs to set for advanced control over Amazon Redshift Serverless.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `parameterKey` | string | no |  | The key of the parameter. The options are `auto_mv`, `datestyle`, `enable_case_sensitive_identifier`, `enable_large_strings_opt_in`, `enable_user_activity_logging`, `query_group`, `search_path`, `require_ssl`, `use_fips_ssl`, and either `wlm_json_configuration` or query monitoring metrics that let you define performance boundaries. You can either specify individual query monitoring metrics (such as `max_scan_row_count`, `max_query_execution_time`) or use `wlm_json_configuration` to define query queues with rules, but not both. If you're using `wlm_json_configuration`, the maximum size of `parameterValue` is 8000 characters. For more information about query monitoring rules and available metrics, see [Query monitoring metrics for Amazon Redshift Serverless](https://docs.aws.amazon.com/redshift/latest/dg/cm-c-wlm-query-monitoring-rules.html#cm-c-wlm-query-monitoring-metrics-serverless). |
| `parameterValue` | string | no |  | The value of the parameter to set. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The submitted action has conflicts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### CreateSnapshotScheduleActionParameters

- Kind: structure
- The parameters that you can use to configure a [scheduled action](https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/API_CreateScheduledAction.html) to create a snapshot. For more information about creating a scheduled action, see [CreateScheduledAction](https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/API_CreateScheduledAction.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace for which you want to configure a scheduled action to create a snapshot. |
| `snapshotNamePrefix` | string | yes | length 1..235 | A string prefix that is attached to the name of the snapshot created by the scheduled action. The final name of the snapshot is the string prefix appended by the date and time of when the snapshot was created. |
| `retentionPeriod` | integer | no |  | The retention period of the snapshot created by the scheduled action. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | An array of [Tag objects](https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/API_Tag.html) to associate with the snapshot. |

### DryRunException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the request was successful, but dry run was enabled so no action was taken.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Endpoint

- Kind: structure
- The VPC endpoint object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `address` | string | no |  | The DNS address of the VPC endpoint. |
| `port` | integer | no |  | The port that Amazon Redshift Serverless listens on. |
| `vpcEndpoints` | list<[VpcEndpoint](shapes-1.md#vpcendpoint)> | no |  | An array of `VpcEndpoint` objects. |

### EndpointAccess

- Kind: structure
- Information about an Amazon Redshift Serverless VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpointName` | string | no |  | The name of the VPC endpoint. |
| `endpointStatus` | string | no |  | The status of the VPC endpoint. |
| `workgroupName` | string | no |  | The name of the workgroup associated with the endpoint. |
| `endpointCreateTime` | timestamp | no |  | The time that the endpoint was created. |
| `port` | integer | no |  | The port number on which Amazon Redshift Serverless accepts incoming connections. |
| `address` | string | no |  | The DNS address of the endpoint. |
| `subnetIds` | list<string> | no |  | The unique identifier of subnets where Amazon Redshift Serverless choose to deploy the VPC endpoint. |
| `vpcSecurityGroups` | list<[VpcSecurityGroupMembership](shapes-1.md#vpcsecuritygroupmembership)> | no |  | The security groups associated with the endpoint. |
| `vpcEndpoint` | [VpcEndpoint](shapes-1.md#vpcendpoint) | no |  | The connection endpoint for connecting to Amazon Redshift Serverless. |
| `endpointArn` | string | no |  | The Amazon Resource Name (ARN) of the VPC endpoint. |

### ExpressConfiguration

- Kind: structure
- The configuration of Amazon Redshift Serverless with express configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workgroupArn` | string | no |  | The Amazon Resource Name (ARN) of the default endpoint, in the form `arn:aws-partition:redshift-serverless:region:account-id:workgroup/express/express-default`. |
| `workgroupName` | string | no | length 3..63; pattern `^[a-z0-9-]+$` | The name of the default endpoint. The value is always `express-default`. |
| `configParameters` | list<[ConfigParameter](shapes-1.md#configparameter)> | no |  | An array of parameters that are set for Amazon Redshift Serverless with express configuration. The response includes default values for parameters that you haven't set. Query monitoring rule parameters such as `max_join_row_count` are not returned when they are not set or are set to `-1`. The exception is `max_query_execution_time`, which defaults to `14400`. |
| `maxCapacity` | integer | no |  | The maximum capacity that Amazon Redshift Serverless with express configuration uses to serve queries, in Redshift Processing Units (RPUs). The response omits this field when no maximum capacity is set. In that case, capacity scales up to 512 RPUs. |
| `endpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | The service-managed regional endpoint that you run queries against, in the form `express-default.express.region.redshift-serverless.amazonaws.com`. The port is always `5439`. |
| `dbName` | string | no |  | The name of the database. The value is always `dev`. |
| `loggingConfiguration` | [LoggingConfigurationStatus](shapes-1.md#loggingconfigurationstatus) | no |  | The logging configuration of Amazon Redshift Serverless with express configuration: the audit logs exported to Amazon CloudWatch and the status of publishing system tables to Amazon S3 Tables. |

### ExpressS3TablePublishStatus

- Kind: structure
- Describes the state of publishing system tables to Amazon S3 Tables for Amazon Redshift Serverless with express configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Tables` | list<string> | no | length 0..256 | The system tables currently being published. |
| `s3TableNamespace` | string | no |  | The identifier of the namespace in the S3 table bucket that holds the published tables. |
| `s3TableGranularity` | string | no |  | The scope currently in effect: `workgroup` (Amazon Redshift Serverless with express configuration) or `account` (the Amazon Web Services account). |
| `enabledAll` | boolean | no |  | `true` when every current and future system table is published, rather than an explicit list of tables. |
| `lastIngestionTimes` | map<string, string> | no |  | A map of system table name to the time that table last received data, as an ISO-8601 timestamp. A table that hasn't been ingested yet is absent from the map. Use it to judge data freshness. |

### IamPrincipalInput

- Kind: structure
- An IAM role or IAM user, identified by its ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes |  | The ARN of the IAM role or IAM user. The principal must be in the same account as the caller. |

### IamPrincipalOutput

- Kind: structure
- An IAM role or IAM user in a role association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes |  | The ARN of the IAM role or IAM user. |
| `resolvedUniqueId` | string | no | length 16..128; pattern `^(AROA\|AIDA)[A-Z0-9]+$` | The unique ID that IAM assigned to the principal. Amazon Redshift looks up this ID from the principal ARN when it creates the association. Role IDs begin with `AROA`, and user IDs begin with `AIDA`. The association is tied to this ID. A deleted and recreated IAM principal with the same ARN doesn't inherit the previous principal's association. The response omits this field when an idempotent `DeleteRoleAssociation` request finds no existing association. |

### IdentityConfiguration

- Kind: structure
- The identity configuration of a namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identityFederation` | [IdentityFederationSetting](shapes-1.md#identityfederationsetting) | no |  | The identity federation setting for the namespace, which controls how a TIP for IAM federated user's login is handled. |
| `systemRolesFederation` | [SystemRolesFederationSetting](shapes-1.md#systemrolesfederationsetting) | no |  | The system roles federation setting for the namespace, which controls the Amazon Redshift system-defined roles that an identity provider (IdP) group can grant. |

### IdentityFederationSetting

- Kind: structure
- The identity federation setting for a namespace, which controls how a TIP for IAM federated user's login is handled, and whether it is inherited from the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mode` | string | no |  | The identity federation mode for the namespace, which determines how a TIP for IAM federated user's login is handled.<br>Valid values are:<br>- `DEFAULT` – Preserves existing IAM role-based access and records the IAM federated user's subject in [STL_CONNECTION_LOG](https://docs.aws.amazon.com/redshift/latest/dg/r_STL_CONNECTION_LOG.html). If the IAM role has no database user, the federated user logs in as the database user with the same name, which is created if it doesn't exist. The login fails if that database user exists but is not enabled for federation. Does not associate IdP groups with database roles.<br>- `FEDERATED` – Logs the IAM federated user in as the database user with the same name, or creates that user if none exists. Does not associate IdP groups with database roles.<br>- `FEDERATED_WITH_GROUPS` – Everything in `FEDERATED`. In addition, associates each IdP group with the existing database role with the same name. Associates a group with a system-defined role only if the system roles federation setting allows it. |
| `inherited` | boolean | no |  | Whether the identity federation mode is inherited from the account. If `false`, the account-level mode is overridden for this namespace. |

### InsufficientCapacityException

- Kind: structure (error, client, HTTP 400)
- There is an insufficient capacity to perform the action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InvalidPaginationException

- Kind: structure (error, client, HTTP 400)
- The provided pagination token is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Ipv6CidrBlockNotFoundException

- Kind: structure (error, client, HTTP 400)
- There are no subnets in your VPC with associated IPv6 CIDR blocks. To use dual-stack mode, associate an IPv6 CIDR block with each subnet in your VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### LoggingConfiguration

- Kind: structure
- Specifies a change to the logging configuration of Amazon Redshift Serverless with express configuration. `logDestinationType` selects the destination. When it is `s3table`, the S3 Tables members apply. Omit `logExports` in this case. When it is `cloudwatch` or omitted, `logExports` is required. Omit the S3 Tables members in this case.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logExports` | list<string> | no | length 0..16 | The types of logs to export to Amazon CloudWatch. Available export types are `userlog`, `connectionlog`, and `useractivitylog`. Specify an empty list to stop exporting logs. Required when `logDestinationType` is `cloudwatch` or omitted. Can't be specified when `logDestinationType` is `s3table`. |
| `logDestinationType` | string | no |  | The destination for the log data. Valid values:<br>- `cloudwatch` - Exports audit logs to Amazon CloudWatch. This is the default.<br>- `s3table` - Publishes system tables to Amazon S3 Tables. |
| `s3TableAction` | string | no |  | Whether to enable or disable publishing system tables to Amazon S3 Tables. Valid values are `Enable` and `Disable`, and they are case-sensitive. When omitted, defaults to `Enable`. Valid only when `logDestinationType` is `s3table`. |
| `s3TableNames` | list<string> | no | length 0..256 | The system tables to publish (on enable) or to stop publishing (on disable). Each value is either a system table view name that begins with `sys_` or the keyword `all`, in lowercase. Omitting this field, passing an empty list, or including `all` each select every current and future system table. Each name must be 1-128 characters, and the list can contain up to 256 names. Valid only when `logDestinationType` is `s3table`. |
| `s3TableKmsKeyId` | string | no |  | The identifier of the Key Management Service key used to encrypt the published Amazon S3 Tables data. When omitted, the data is encrypted with SSE-S3 (Amazon S3 managed keys). Valid only when `logDestinationType` is `s3table`. |
| `s3TableGranularity` | string | no |  | The scope of the Amazon S3 Tables destination. Valid only when `logDestinationType` is `s3table`. Valid values are case-sensitive:<br>- `workgroup` - Scopes the published tables to Amazon Redshift Serverless with express configuration. This is the default.<br>- `account` - Scopes the published tables to the Amazon Web Services account. |

### LoggingConfigurationStatus

- Kind: structure
- The current logging configuration of Amazon Redshift Serverless with express configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logExports` | list<string> | no | length 0..16 | The types of logs exported to Amazon CloudWatch for Amazon Redshift Serverless with express configuration. An empty list means no logs are exported. |
| `s3TablePublishStatus` | [ExpressS3TablePublishStatus](shapes-1.md#expresss3tablepublishstatus) | no |  | The current status of publishing system tables to Amazon S3 Tables. This field is present only when publishing to S3 Tables is configured. An `UpdateExpressConfiguration` response includes it only when the request enables publishing to S3 Tables. To read the status after any other update, call `GetExpressConfiguration`. |

### ManagedWorkgroupListItem

- Kind: structure
- A collection of Amazon Redshift compute resources managed by Glue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `managedWorkgroupName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_:\-]+$` | The name of the managed workgroup. |
| `managedWorkgroupId` | string | no |  | The unique identifier of the managed workgroup. |
| `sourceArn` | string | no | pattern `^arn:aws[a-z-]*:glue:[a-z0-9-]+:\d+:(database\|catalog)[a-z0-9-:]*(?:/[A-Za-z0-9-_]{1,255})*$` | The Amazon Resource Name (ARN) for the managed workgroup in the Glue Data Catalog. |
| `status` | [ManagedWorkgroupStatus](shapes-1.md#managedworkgroupstatus) | no |  | The status of the managed workgroup. |
| `creationDate` | timestamp | no |  | The creation date of the managed workgroup. |

### ManagedWorkgroupStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `DELETING` |  |
| `MODIFYING` |  |
| `AVAILABLE` |  |
| `NOT_AVAILABLE` |  |

### Namespace

- Kind: structure
- A collection of database objects and users.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceArn` | string | no |  | The Amazon Resource Name (ARN) associated with a namespace. |
| `namespaceId` | string | no |  | The unique identifier of a namespace. |
| `namespaceName` | string | no | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace. Must be between 3-64 alphanumeric characters in lowercase, and it cannot be a reserved word. A list of reserved words can be found in [Reserved Words](https://docs.aws.amazon.com/redshift/latest/dg/r_pg_keywords.html) in the Amazon Redshift Database Developer Guide. |
| `adminUsername` | string | no | sensitive | The username of the administrator for the first database created in the namespace. |
| `dbName` | string | no |  | The name of the first database created in the namespace. |
| `kmsKeyId` | string | no |  | The ID of the Amazon Web Services Key Management Service key used to encrypt your data. |
| `defaultIamRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role to set as a default in the namespace. |
| `iamRoles` | list<string> | no |  | A list of IAM roles to associate with the namespace. |
| `logExports` | list<string> | no | length 0..16 | The types of logs the namespace can export. Available export types are User log, Connection log, and User activity log. |
| `status` | string | no |  | The status of the namespace. |
| `creationDate` | timestamp | no |  | The date of when the namespace was created. |
| `adminPasswordSecretArn` | string | no |  | The Amazon Resource Name (ARN) for the namespace's admin user credentials secret. |
| `adminPasswordSecretKmsKeyId` | string | no |  | The ID of the Key Management Service (KMS) key used to encrypt and store the namespace's admin credentials secret. |
| `lakehouseRegistrationStatus` | string | no |  | The status of the lakehouse registration for the namespace. Indicates whether the namespace is successfully registered with Amazon Redshift federated permissions. |
| `catalogArn` | string | no |  | The Amazon Resource Name (ARN) of the Glue Data Catalog associated with the namespace enabled with Amazon Redshift federated permissions. |
| `s3TablePublishStatus` | [S3TablePublishStatus](shapes-1.md#s3tablepublishstatus) | no |  | The current Amazon S3 Tables log-publishing status for the namespace. Not returned when S3 Tables publishing has never been configured for the namespace. |
| `identityConfiguration` | [IdentityConfiguration](shapes-1.md#identityconfiguration) | no |  | The identity configuration of the namespace. |

### NetworkInterface

- Kind: structure
- Contains information about a network interface in an Amazon Redshift Serverless managed VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `networkInterfaceId` | string | no |  | The unique identifier of the network interface. |
| `subnetId` | string | no |  | The unique identifier of the subnet. |
| `privateIpAddress` | string | no |  | The IPv4 address of the network interface within the subnet. |
| `availabilityZone` | string | no |  | The availability Zone. |
| `ipv6Address` | string | no |  | The IPv6 address of the network interface within the subnet. |

### PerformanceTarget

- Kind: structure
- An object that represents the price performance target settings for the workgroup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | no |  | Whether the price performance target is enabled for the workgroup. |
| `level` | integer | no | range 1..100 | The target price performance level for the workgroup. Valid values include 1, 25, 50, 75, and 100. These correspond to the price performance levels LOW_COST, ECONOMICAL, BALANCED, RESOURCEFUL, and HIGH_PERFORMANCE. |

### PrincipalInput

- Kind: union
- An identity principal to associate with or remove from a role type. Only IAM principals are supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `iam` | [IamPrincipalInput](shapes-1.md#iamprincipalinput) | no |  | An IAM role or IAM user. |

### PrincipalOutput

- Kind: union
- An identity principal returned in a role association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `iam` | [IamPrincipalOutput](shapes-1.md#iamprincipaloutput) | no |  | An IAM role or IAM user. |

### RecoveryPoint

- Kind: structure
- The automatically created recovery point of a namespace. Recovery points are created every 30 minutes and kept for 24 hours.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recoveryPointId` | string | no |  | The unique identifier of the recovery point. |
| `recoveryPointCreateTime` | timestamp | no |  | The time the recovery point is created. |
| `totalSizeInMegaBytes` | double | no |  | The total size of the data in the recovery point in megabytes. |
| `namespaceName` | string | no | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace the recovery point is associated with. |
| `workgroupName` | string | no | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup the recovery point is associated with. |
| `namespaceArn` | string | no |  | The Amazon Resource Name (ARN) of the namespace the recovery point is associated with. |

### Reservation

- Kind: structure
- Represents an Amazon Redshift Serverless reservation, which gives you the option to commit to a specified number of Redshift Processing Units (RPUs) for a year at a discount from Serverless on-demand (OD) rates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reservationId` | string | no | length 1..64 | The identifier that uniquely identifies the serverless reservation. |
| `reservationArn` | string | no | length 1..128 | The Amazon Resource Name (ARN) that uniquely identifies the serverless reservation. |
| `startDate` | timestamp | no |  | The start date for the serverless reservation. This is the date you created the reservation. |
| `endDate` | timestamp | no |  | The end date for the serverless reservation. This date is one year after the start date that you specify. |
| `capacity` | integer | no | model default `0` | The number of Redshift Processing Units (RPUs) to reserve. |
| `offering` | [ReservationOffering](shapes-1.md#reservationoffering) | no |  | The type of offering for the reservation. The offering class determines the payment schedule for the reservation. |
| `status` | string | no | length 1..16 | The status of the reservation. Possible values include the following:<br>- `payment-pending`<br>- `active`<br>- `payment-failed`<br>- `retired` |

### ReservationOffering

- Kind: structure
- The class of offering for the reservation. The offering class determines the payment schedule for the reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `offeringId` | string | no | length 1..64 | The offering identifier. |
| `duration` | integer | no | model default `0` | The duration, in seconds, for which the reservation reserves the RPUs. |
| `upfrontCharge` | double | no | model default `0` | The up-front price you are charged for the reservation. |
| `hourlyCharge` | double | no | model default `0` | The rate you are charged for each hour the reservation is active. |
| `currencyCode` | string | no |  | The currency code for the offering. |
| `offeringType` | string | no |  | Determines the payment schedule for the reservation. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceName` | string | no | length 1..1011 | The name of the resource that could not be found. |

### ResourcePolicy

- Kind: structure
- The resource policy object. Currently, you can use policies to share snapshots across Amazon Web Services accounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | no |  | The Amazon Resource Name (ARN) of the policy. |
| `policy` | string | no |  | The resource policy. |

### RoleAssociationEntry

- Kind: structure
- A system-defined role and the principals associated with it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleType` | string | yes | length 1..128 | The system-defined role. |
| `principals` | list<[PrincipalOutput](shapes-1.md#principaloutput)> | yes |  | The principals associated with the role type. |

### S3TablePublishStatus

- Kind: structure
- Describes the state of Amazon S3 Tables system-table log publishing for a namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Tables` | list<string> | no | length 0..256 | The system tables currently being published. |
| `s3TableNamespace` | string | no |  | The identifier of the namespace in the S3 table bucket that holds the published tables. |
| `s3TableGranularity` | string | no |  | The scope currently in effect. Values are `namespace` or `account`. |
| `enabledAll` | boolean | no |  | `true` when the namespace is enrolled in every current and future system table rather than an explicit list of tables. |
| `lastIngestionTimes` | map<string, string> | no |  | A map of system table name to the time that table last received data, as an ISO-8601 timestamp. A table that has not yet been ingested is absent from the map. Use it to judge data freshness. |

### Schedule

- Kind: union
- The schedule of when Amazon Redshift Serverless should run the scheduled action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `at` | timestamp | no |  | The timestamp of when Amazon Redshift Serverless should run the scheduled action. Timestamp is in UTC. Format of at expression is `yyyy-mm-ddThh:mm:ss`. For example, `2016-03-04T17:27:00`. |
| `cron` | string | no |  | The cron expression to use to schedule a recurring scheduled action. Schedule invocations must be separated by at least one hour. Times are in UTC.<br>Format of cron expressions is `(Minutes Hours Day-of-month Month Day-of-week Year)`. For example, `"(0 10 ? * MON *)"`. For more information, see [Cron Expressions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/events/ScheduledEvents.html#CronExpressions) in the Amazon CloudWatch Events User Guide. |

### ScheduledActionAssociation

- Kind: structure
- Contains names of objects associated with a scheduled action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceName` | string | no | length 3..64; pattern `^[a-z0-9-]+$` | Name of associated Amazon Redshift Serverless namespace. |
| `scheduledActionName` | string | no | length 3..60; pattern `^[a-z0-9-]+$` | Name of associated scheduled action. |

### ScheduledActionResponse

- Kind: structure
- The returned scheduled action object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheduledActionName` | string | no | length 3..60; pattern `^[a-z0-9-]+$` | The name of the scheduled action. |
| `schedule` | [Schedule](shapes-1.md#schedule) | no |  | The schedule for a one-time (at timestamp format) or recurring (cron format) scheduled action. Schedule invocations must be separated by at least one hour. Times are in UTC.<br>- Format of at timestamp is `yyyy-mm-ddThh:mm:ss`. For example, `2016-03-04T17:27:00`.<br>- Format of cron expression is `(Minutes Hours Day-of-month Month Day-of-week Year)`. For example, `"(0 10 ? * MON *)"`. For more information, see [Cron Expressions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/events/ScheduledEvents.html#CronExpressions) in the Amazon CloudWatch Events User Guide. |
| `scheduledActionDescription` | string | no |  | The description of the scheduled action. |
| `nextInvocations` | list<timestamp> | no |  | An array of timestamps of when the next scheduled actions will trigger. |
| `roleArn` | string | no |  | The ARN of the IAM role to assume to run the scheduled action. This IAM role must have permission to run the Amazon Redshift Serverless API operation in the scheduled action. This IAM role must allow the Amazon Redshift scheduler to schedule creating snapshots. (Principal scheduler.redshift.amazonaws.com) to assume permissions on your behalf. For more information about the IAM role to use with the Amazon Redshift scheduler, see [Using Identity-Based Policies for Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-access-control-identity-based.html) in the Amazon Redshift Management Guide |
| `state` | string | no |  | The state of the scheduled action. |
| `startTime` | timestamp | no |  | The start time in UTC when the schedule is active. Before this time, the scheduled action does not trigger. |
| `endTime` | timestamp | no |  | The end time of |
| `targetAction` | [TargetAction](shapes-1.md#targetaction) | no |  |  |
| `namespaceName` | string | no | length 3..64; pattern `^[a-z0-9-]+$` | The end time in UTC when the schedule is no longer active. After this time, the scheduled action does not trigger. |
| `scheduledActionUuid` | string | no |  | The uuid of the scheduled action. |

### ServerlessTrack

- Kind: structure
- Defines a track that determines which Amazon Redshift version to apply after a new version is released. If the value for `ServerlessTrack` is `current`, the workgroup is updated to the most recently certified release. If the value is `trailing`, the workgroup is updated to the previously certified release.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trackName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_]+$` | The name of the track. Valid values are `current` and `trailing`. |
| `workgroupVersion` | string | no |  | The workgroup version number for the workgroup release. |
| `updateTargets` | list<[UpdateTarget](shapes-1.md#updatetarget)> | no |  | An array of `UpdateTarget` objects to update with the track. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The service limit was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Snapshot

- Kind: structure
- A snapshot object that contains databases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceName` | string | no |  | The name of the namepsace. |
| `namespaceArn` | string | no |  | The Amazon Resource Name (ARN) of the namespace the snapshot was created from. |
| `snapshotName` | string | no |  | The name of the snapshot. |
| `snapshotCreateTime` | timestamp | no |  | The timestamp of when the snapshot was created. |
| `adminUsername` | string | no |  | The username of the database within a snapshot. |
| `status` | string | no |  | The status of the snapshot. |
| `kmsKeyId` | string | no |  | The unique identifier of the KMS key used to encrypt the snapshot. |
| `ownerAccount` | string | no |  | The owner Amazon Web Services; account of the snapshot. |
| `totalBackupSizeInMegaBytes` | double | no |  | The total size, in megabytes, of how big the snapshot is. |
| `actualIncrementalBackupSizeInMegaBytes` | double | no |  | The size of the incremental backup in megabytes. |
| `backupProgressInMegaBytes` | double | no |  | The size in megabytes of the data that has been backed up to a snapshot. |
| `currentBackupRateInMegaBytesPerSecond` | double | no |  | The rate at which data is backed up into a snapshot in megabytes per second. |
| `estimatedSecondsToCompletion` | long | no |  | The estimated amount of seconds until the snapshot completes backup. |
| `elapsedTimeInSeconds` | long | no |  | The amount of time it took to back up data into a snapshot. |
| `snapshotRetentionPeriod` | integer | no |  | The period of time, in days, of how long the snapshot is retained. |
| `snapshotRemainingDays` | integer | no |  | The amount of days until the snapshot is deleted. |
| `snapshotRetentionStartTime` | timestamp | no |  | The timestamp of when data within the snapshot started getting retained. |
| `snapshotArn` | string | no |  | The Amazon Resource Name (ARN) of the snapshot. |
| `accountsWithRestoreAccess` | list<string> | no |  | All of the Amazon Web Services accounts that have access to restore a snapshot to a namespace. |
| `accountsWithProvisionedRestoreAccess` | list<string> | no |  | All of the Amazon Web Services accounts that have access to restore a snapshot to a provisioned cluster. |
| `adminPasswordSecretArn` | string | no |  | The Amazon Resource Name (ARN) for the namespace's admin user credentials secret. |
| `adminPasswordSecretKmsKeyId` | string | no |  | The ID of the Key Management Service (KMS) key used to encrypt and store the namespace's admin credentials secret. |

### SnapshotCopyConfiguration

- Kind: structure
- The object that you configure to copy snapshots from one namespace to a namespace in another Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `snapshotCopyConfigurationId` | string | no |  | The ID of the snapshot copy configuration object. |
| `snapshotCopyConfigurationArn` | string | no |  | The ARN of the snapshot copy configuration object. |
| `namespaceName` | string | no | length 3..64; pattern `^[a-z0-9-]+$` | The name of the namespace to copy snapshots from in the source Amazon Web Services Region. |
| `destinationRegion` | string | no |  | The destination Amazon Web Services Region to copy snapshots to. |
| `snapshotRetentionPeriod` | integer | no |  | The retention period of snapshots that are copied to the destination Amazon Web Services Region. |
| `destinationKmsKeyId` | string | no |  | The ID of the KMS key to use to encrypt your snapshots in the destination Amazon Web Services Region. |

### SystemRolesFederationSetting

- Kind: structure
- The system roles federation setting for a namespace, which controls the Amazon Redshift system-defined roles that an identity provider (IdP) group can grant to a TIP for IAM federated user with groups, and whether it is inherited from the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roles` | list<string> | no | length 0..20 | The Amazon Redshift system-defined roles that an IdP group can grant to a TIP for IAM federated user with groups. An empty list means no system-defined roles. For the available roles, see [System-defined roles](https://docs.aws.amazon.com/redshift/latest/dg/r_roles-default.html) in the Amazon Redshift Database Developer Guide. |
| `inherited` | boolean | no |  | Whether the system roles federation setting is inherited from the account. If `false`, the account-level setting is overridden for this namespace. |

### TableRestoreStatus

- Kind: structure
- Contains information about a table restore request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tableRestoreRequestId` | string | no |  | The ID of the RestoreTableFromSnapshot request. |
| `status` | string | no |  | A value that describes the current state of the table restore request. Possible values are `SUCCEEDED`, `FAILED`, `CANCELED`, `PENDING`, and `IN_PROGRESS`. |
| `message` | string | no |  | A message that explains the returned status. For example, if the status of the operation is `FAILED`, the message explains why the operation failed. |
| `requestTime` | timestamp | no |  | The time that the table restore request was made, in Universal Coordinated Time (UTC). |
| `namespaceName` | string | no |  | The namespace of the table being restored from. |
| `workgroupName` | string | no |  | The name of the workgroup being restored from. |
| `snapshotName` | string | no |  | The name of the snapshot being restored from. |
| `progressInMegaBytes` | long | no |  | The amount of data restored to the new table so far, in megabytes (MB). |
| `totalDataInMegaBytes` | long | no |  | The total amount of data to restore to the new table, in megabytes (MB). |
| `sourceDatabaseName` | string | no |  | The name of the source database being restored from. |
| `sourceSchemaName` | string | no |  | The name of the source schema being restored from. |
| `sourceTableName` | string | no |  | The name of the source table being restored from. |
| `targetDatabaseName` | string | no |  | The name of the database to restore to. |
| `targetSchemaName` | string | no |  | The name of the schema to restore to. |
| `newTableName` | string | no |  | The name of the table to create from the restore operation. |
| `recoveryPointId` | string | no |  | The ID of the recovery point being restored from. |

### Tag

- Kind: structure
- A map of key-value pairs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The key to use in the tag. |
| `value` | string | yes | length 0..256 | The value of the tag. |

### TargetAction

- Kind: union
- A JSON format string of the Amazon Redshift Serverless API operation with input parameters. The following is an example of a target action.<br>`"{"CreateSnapshot": {"NamespaceName": "sampleNamespace","SnapshotName": "sampleSnapshot", "retentionPeriod": "1"}}"`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createSnapshot` | [CreateSnapshotScheduleActionParameters](shapes-1.md#createsnapshotscheduleactionparameters) | no |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  |  |
| `message` | string | no |  |  |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- The request exceeded the number of tags allowed for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `resourceName` | string | no | length 1..1011 | The name of the resource that exceeded the number of tags allowed for a resource. |

### UpdateTarget

- Kind: structure
- A track that you can switch the current track to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trackName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_]+$` | The name of the new track. |
| `workgroupVersion` | string | no |  | The workgroup version for the new track. |

### UsageLimit

- Kind: structure
- The usage limit object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usageLimitId` | string | no |  | The identifier of the usage limit. |
| `usageLimitArn` | string | no |  | The Amazon Resource Name (ARN) of the resource associated with the usage limit. |
| `resourceArn` | string | no |  | The Amazon Resource Name (ARN) that identifies the Amazon Redshift Serverless resource. |
| `usageType` | string | no |  | The Amazon Redshift Serverless feature to limit. |
| `amount` | long | no |  | The limit amount. If time-based, this amount is in RPUs consumed per hour. If data-based, this amount is in terabytes (TB). The value must be a positive number. |
| `period` | string | no |  | The time period that the amount applies to. A weekly period begins on Sunday. The default is monthly. |
| `breachAction` | string | no |  | The action that Amazon Redshift Serverless takes when the limit is reached. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input failed to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### VpcEndpoint

- Kind: structure
- The connection endpoint for connecting to Amazon Redshift Serverless through the proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcEndpointId` | string | no |  | The connection endpoint ID for connecting to Amazon Redshift Serverless. |
| `vpcId` | string | no |  | The VPC identifier that the endpoint is associated with. |
| `networkInterfaces` | list<[NetworkInterface](shapes-1.md#networkinterface)> | no |  | One or more network interfaces of the endpoint. Also known as an interface endpoint. |

### VpcSecurityGroupMembership

- Kind: structure
- Describes the members of a VPC security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcSecurityGroupId` | string | no |  | The unique identifier of the VPC security group. |
| `status` | string | no |  | The status of the VPC security group. |

### Workgroup

- Kind: structure
- The collection of computing resources from which an endpoint is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workgroupId` | string | no |  | The unique identifier of the workgroup. |
| `workgroupArn` | string | no |  | The Amazon Resource Name (ARN) that links to the workgroup. |
| `workgroupName` | string | no | length 3..64; pattern `^[a-z0-9-]+$` | The name of the workgroup. |
| `namespaceName` | string | no |  | The namespace the workgroup is associated with. |
| `baseCapacity` | integer | no |  | The base data warehouse capacity of the workgroup in Redshift Processing Units (RPUs). |
| `enhancedVpcRouting` | boolean | no |  | The value that specifies whether to enable enhanced virtual private cloud (VPC) routing, which forces Amazon Redshift Serverless to route traffic through your VPC. |
| `configParameters` | list<[ConfigParameter](shapes-1.md#configparameter)> | no |  | An array of parameters to set for advanced control over a database. The options are `auto_mv`, `datestyle`, `enable_case_sensitive_identifier`, `enable_large_strings_opt_in`, `enable_user_activity_logging`, `query_group`, `search_path`, `require_ssl`, `use_fips_ssl`, and either `wlm_json_configuration` or query monitoring metrics that let you define performance boundaries. You can either specify individual query monitoring metrics (such as `max_scan_row_count`, `max_query_execution_time`) or use `wlm_json_configuration` to define query queues with rules, but not both. If you're using `wlm_json_configuration`, the maximum size of `parameterValue` is 8000 characters. For more information about query monitoring rules and available metrics, see [Query monitoring metrics for Amazon Redshift Serverless](https://docs.aws.amazon.com/redshift/latest/dg/cm-c-wlm-query-monitoring-rules.html#cm-c-wlm-query-monitoring-metrics-serverless). |
| `securityGroupIds` | list<string> | no |  | An array of security group IDs to associate with the workgroup. |
| `subnetIds` | list<string> | no |  | An array of subnet IDs the workgroup is associated with. |
| `status` | string | no |  | The status of the workgroup. |
| `endpoint` | [Endpoint](shapes-1.md#endpoint) | no |  | The endpoint that is created from the workgroup. |
| `publiclyAccessible` | boolean | no |  | A value that specifies whether the workgroup can be accessible from a public network. |
| `creationDate` | timestamp | no |  | The creation date of the workgroup. |
| `port` | integer | no |  | The custom port to use when connecting to a workgroup. Valid port ranges are 5431-5455 and 8191-8215. The default is 5439. |
| `customDomainName` | string | no | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name associated with the workgroup. |
| `customDomainCertificateArn` | string | no | length 20..2048; pattern `arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*` | The custom domain name’s certificate Amazon resource name (ARN). |
| `customDomainCertificateExpiryTime` | timestamp | no |  | The expiration time for the certificate. |
| `workgroupVersion` | string | no |  | The Amazon Redshift Serverless version of your workgroup. For more information about Amazon Redshift Serverless versions, see[Cluster versions for Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/cluster-versions.html). |
| `patchVersion` | string | no |  | The patch version of your Amazon Redshift Serverless workgroup. For more information about patch versions, see [Cluster versions for Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/cluster-versions.html). |
| `maxCapacity` | integer | no |  | The maximum data-warehouse capacity Amazon Redshift Serverless uses to serve queries. The max capacity is specified in RPUs. |
| `crossAccountVpcs` | list<string> | no |  | A list of VPCs. Each entry is the unique identifier of a virtual private cloud with access to Amazon Redshift Serverless. If all of the VPCs for the grantee are allowed, it shows an asterisk. |
| `ipAddressType` | string | no | pattern `^(ipv4\|dualstack)$` | The IP address type that the workgroup supports. Possible values are `ipv4` and `dualstack`. |
| `pricePerformanceTarget` | [PerformanceTarget](shapes-1.md#performancetarget) | no |  | An object that represents the price performance target settings for the workgroup. |
| `trackName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_]+$` | The name of the track for the workgroup. |
| `pendingTrackName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_]+$` | The name for the track that you want to assign to the workgroup. When the track changes, the workgroup is switched to the latest workgroup release available for the track. At this point, the track name is applied. |
| `extraComputeForAutomaticOptimization` | boolean | no |  | A boolean value that, if `true`, indicates that the workgroup allocates additional compute resources to run automatic optimization operations.<br>Default: false |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift-serverless/service/2021-04-21/redshift-serverless-2021-04-21.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
