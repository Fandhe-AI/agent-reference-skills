---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mq/service/2017-11-27/mq-2017-11-27.json
---

# AmazonMQ operations (mq)

## Signature / Usage

Operations of `mq` (sdkId `mq`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateBroker`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v1/brokers HTTP/1.1
```

## Options / Props

### `CreateBroker`

- Creates a broker. Note: This API is asynchronous.<br>To create a broker, you must either use the AmazonMQFullAccess IAM policy or include the following EC2 permissions in your IAM policy.<br>- ec2:CreateNetworkInterface<br>This permission is required to allow Amazon MQ to create an elastic network interface (ENI) on behalf of your account.<br>- ec2:CreateNetworkInterfacePermission<br>This permission is required to attach the ENI to the broker instance.<br>- ec2:DeleteNetworkInterface<br>- ec2:DeleteNetworkInterfacePermission<br>- ec2:DetachNetworkInterface<br>- ec2:DescribeInternetGateways<br>- ec2:DescribeNetworkInterfaces<br>- ec2:DescribeNetworkInterfacePermissions<br>- ec2:DescribeRouteTables<br>- ec2:DescribeSecurityGroups<br>- ec2:DescribeSubnets<br>- ec2:DescribeVpcs<br>For more information, see [Create an IAM User and Get Your Amazon Web Services Credentials](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/amazon-mq-setting-up.html#create-iam-user) and [Never Modify or Delete the Amazon MQ Elastic Network Interface](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/connecting-to-amazon-mq.html#never-modify-delete-elastic-network-interface) in the Amazon MQ Developer Guide.
- HTTP: `POST /v1/brokers` (success 200)
- CLI: `aws mq create-broker`
- boto3: `create_broker` (client `mq`)
- IAM actions: `mq:CreateBroker`, `mq:CreateTags`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `ec2:CreateNetworkInterface`, `ec2:CreateNetworkInterfacePermission`, `ec2:DeleteNetworkInterface`, `ec2:DeleteNetworkInterfacePermission`, `ec2:DetachNetworkInterface`, `ec2:DescribeInternetGateways`, `ec2:DescribeNetworkInterfaces`, `ec2:DescribeNetworkInterfacePermissions`, `ec2:DescribeRouteTables`, `ec2:DescribeSecurityGroups`, `ec2:DescribeSubnets`, `ec2:DescribeVpcs`

Request (`CreateBrokerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AuthenticationStrategy` | [AuthenticationStrategy](shapes-1.md#authenticationstrategy) | body | no |  | Optional. The authentication strategy used to secure the broker. The default is SIMPLE. |
| `AutoMinorVersionUpgrade` | boolean | body | no |  | Enables automatic upgrades to new patch versions for brokers as new versions are released and supported by Amazon MQ. Automatic upgrades occur during the scheduled maintenance window or after a manual broker reboot. Set to true by default, if no value is specified.<br>Note:<br>Must be set to true for ActiveMQ brokers version 5.18 and above and for RabbitMQ brokers version 3.13 and above. |
| `BrokerName` | string | body | yes |  | Required. The broker's name. This value must be unique in your Amazon Web Services account, 1-50 characters long, must contain only letters, numbers, dashes, and underscores, and must not contain white spaces, brackets, wildcard characters, or special characters.<br>Important:<br>Do not add personally identifiable information (PII) or other confidential or sensitive information in broker names. Broker names are accessible to other Amazon Web Services services, including CloudWatch Logs. Broker names are not intended to be used for private or sensitive data. |
| `Configuration` | [ConfigurationId](shapes-1.md#configurationid) | body | no |  | A list of information about the configuration. |
| `CreatorRequestId` | string | body | no |  | The unique ID that the requester receives for the created broker. Amazon MQ passes your ID with the API action.<br>Note:<br>We recommend using a Universally Unique Identifier (UUID) for the creatorRequestId. You may omit the creatorRequestId if your application doesn't require idempotency. |
| `DeploymentMode` | [DeploymentMode](shapes-1.md#deploymentmode) | body | yes |  | Required. The broker's deployment mode. |
| `EncryptionOptions` | [EncryptionOptions](shapes-1.md#encryptionoptions) | body | no |  | Encryption options for the broker. |
| `EngineType` | [EngineType](shapes-1.md#enginetype) | body | yes |  | Required. The type of broker engine. Currently, Amazon MQ supports ACTIVEMQ and RABBITMQ. |
| `EngineVersion` | string | body | no |  | The broker engine version. Defaults to the latest available version for the specified broker engine type. For more information, see the [ActiveMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/activemq-version-management.html) and the [RabbitMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/rabbitmq-version-management.html) sections in the Amazon MQ Developer Guide. |
| `HostInstanceType` | string | body | yes |  | Required. The broker's instance type. |
| `LdapServerMetadata` | [LdapServerMetadataInput](shapes-1.md#ldapservermetadatainput) | body | no |  | Optional. The metadata of the LDAP server used to authenticate and authorize connections to the broker. Does not apply to RabbitMQ brokers. |
| `Logs` | [Logs](shapes-1.md#logs) | body | no |  | Enables Amazon CloudWatch logging for brokers. |
| `MaintenanceWindowStartTime` | [WeeklyStartTime](shapes-1.md#weeklystarttime) | body | no |  | The parameters that determine the WeeklyStartTime. |
| `PubliclyAccessible` | boolean | body | yes |  | Enables connections from applications outside of the VPC that hosts the broker's subnets. Set to false by default, if no value is provided. |
| `SecurityGroups` | list<string> | body | no |  | The list of rules (1 minimum, 125 maximum) that authorize connections to brokers. |
| `StorageSize` | integer | body | no |  | The broker's storage size in GB. |
| `StorageType` | [BrokerStorageType](shapes-1.md#brokerstoragetype) | body | no |  | The broker's storage type. |
| `SubnetIds` | list<string> | body | no |  | The list of groups that define which subnets and IP ranges the broker can use from different Availability Zones. If you specify more than one subnet, the subnets must be in different Availability Zones. Amazon MQ will not be able to create VPC endpoints for your broker with multiple subnets in the same Availability Zone. A SINGLE_INSTANCE deployment requires one subnet (for example, the default subnet). An ACTIVE_STANDBY_MULTI_AZ Amazon MQ for ActiveMQ deployment requires two subnets. A CLUSTER_MULTI_AZ Amazon MQ for RabbitMQ deployment has no subnet requirements when deployed with public accessibility. Deployment without public accessibility requires at least one subnet.<br>Important:<br>If you specify subnets in a [shared VPC](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-sharing.html) for a RabbitMQ broker, the associated VPC to which the specified subnets belong must be owned by your Amazon Web Services account. Amazon MQ will not be able to create VPC endpoints in VPCs that are not owned by your Amazon Web Services account. |
| `Tags` | map<string, string> | body | no |  | Create tags when creating the broker. |
| `Users` | list<[User](shapes-1.md#user)> | body | no |  | The list of broker users (persons or applications) who can access queues and topics. For Amazon MQ for RabbitMQ brokers, an administrative user is required if using simple authentication and authorization. For brokers using OAuth2, this user is optional. When provided, one and only one administrative user is accepted and created when a broker is first provisioned. All subsequent broker users are created by making RabbitMQ API calls directly to brokers or via the RabbitMQ web console. |
| `DataReplicationMode` | [DataReplicationMode](shapes-1.md#datareplicationmode) | body | no |  | Defines whether this broker is a part of a data replication pair. |
| `DataReplicationPrimaryBrokerArn` | string | body | no |  | The Amazon Resource Name (ARN) of the primary broker that is used to replicate data from in a data replication pair, and is applied to the replica broker. Must be set when dataReplicationMode is set to CRDR. |

Response (`CreateBrokerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BrokerArn` | string | body |  | The broker's Amazon Resource Name (ARN). |
| `BrokerId` | string | body |  | The unique ID that Amazon MQ generates for the broker. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateConfiguration`

- Creates a new configuration for the specified configuration name. Amazon MQ uses the default configuration (the engine type and version).
- HTTP: `POST /v1/configurations` (success 200)
- CLI: `aws mq create-configuration`
- boto3: `create_configuration` (client `mq`)
- IAM actions: `mq:CreateConfiguration`, `mq:CreateTags`

Request (`CreateConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AuthenticationStrategy` | [AuthenticationStrategy](shapes-1.md#authenticationstrategy) | body | no |  | Optional. The authentication strategy associated with the configuration. The default is SIMPLE. |
| `EngineType` | [EngineType](shapes-1.md#enginetype) | body | yes |  | Required. The type of broker engine. Currently, Amazon MQ supports ACTIVEMQ and RABBITMQ. |
| `EngineVersion` | string | body | no |  | The broker engine version. Defaults to the latest available version for the specified broker engine type. For more information, see the [ActiveMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/activemq-version-management.html) and the [RabbitMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/rabbitmq-version-management.html) sections in the Amazon MQ Developer Guide. |
| `Name` | string | body | yes |  | Required. The name of the configuration. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 1-150 characters long. |
| `Tags` | map<string, string> | body | no |  | Create tags when creating the configuration. |

Response (`CreateConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | Required. The Amazon Resource Name (ARN) of the configuration. |
| `AuthenticationStrategy` | [AuthenticationStrategy](shapes-1.md#authenticationstrategy) | body |  | Optional. The authentication strategy associated with the configuration. The default is SIMPLE. |
| `Created` | timestamp | body |  | Required. The date and time of the configuration. |
| `Id` | string | body |  | Required. The unique ID that Amazon MQ generates for the configuration. |
| `LatestRevision` | [ConfigurationRevision](shapes-1.md#configurationrevision) | body |  | The latest revision of the configuration. |
| `Name` | string | body |  | Required. The name of the configuration. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 1-150 characters long. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception)

### `CreateTags`

- Add a tag to a resource.
- HTTP: `POST /v1/tags/{ResourceArn}` (success 204)
- CLI: `aws mq create-tags`
- boto3: `create_tags` (client `mq`)
- IAM actions: `mq:CreateTags`

Request (`CreateTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource tag. |
| `Tags` | map<string, string> | body | no |  | The key-value pair for the resource tag. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `CreateUser`

- Creates an ActiveMQ user.<br>Important:<br>Do not add personally identifiable information (PII) or other confidential or sensitive information in broker usernames. Broker usernames are accessible to other Amazon Web Services services, including CloudWatch Logs. Broker usernames are not intended to be used for private or sensitive data.
- HTTP: `POST /v1/brokers/{BrokerId}/users/{Username}` (success 200)
- CLI: `aws mq create-user`
- boto3: `create_user` (client `mq`)
- IAM actions: `mq:CreateUser`

Request (`CreateUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BrokerId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the broker. |
| `ConsoleAccess` | boolean | body | no |  | Enables access to the ActiveMQ Web Console for the ActiveMQ user. |
| `Groups` | list<string> | body | no |  | The list of groups (20 maximum) to which the ActiveMQ user belongs. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 2-100 characters long. |
| `Password` | string | body | yes |  | Required. The password of the user. This value must be at least 12 characters long, must contain at least 4 unique characters, and must not contain commas, colons, or equal signs (,:=). |
| `Username` | string | uri | yes |  | The username of the ActiveMQ user. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 2-100 characters long. |
| `ReplicationUser` | boolean | body | no |  | Defines if this user is intended for CRDR replication purposes. |

Response (`CreateUserResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DeleteBroker`

- Deletes a broker. Note: This API is asynchronous.
- HTTP: `DELETE /v1/brokers/{BrokerId}` (success 200)
- CLI: `aws mq delete-broker`
- boto3: `delete_broker` (client `mq`)
- IAM actions: `mq:DeleteBroker`

Request (`DeleteBrokerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BrokerId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the broker. |

Response (`DeleteBrokerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BrokerId` | string | body |  | The unique ID that Amazon MQ generates for the broker. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DeleteConfiguration`

- Deletes the specified configuration.
- HTTP: `DELETE /v1/configurations/{ConfigurationId}` (success 200)
- CLI: `aws mq delete-configuration`
- boto3: `delete_configuration` (client `mq`)
- IAM actions: `mq:DeleteConfiguration`

Request (`DeleteConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the configuration. |

Response (`DeleteConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationId` | string | body |  | The unique ID that Amazon MQ generates for the configuration. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DeleteTags`

- Removes a tag from a resource.
- HTTP: `DELETE /v1/tags/{ResourceArn}` (success 204)
- CLI: `aws mq delete-tags`
- boto3: `delete_tags` (client `mq`)
- IAM actions: `mq:DeleteTags`

Request (`DeleteTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource tag. |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | An array of tag keys to delete |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DeleteUser`

- Deletes an ActiveMQ user.
- HTTP: `DELETE /v1/brokers/{BrokerId}/users/{Username}` (success 200)
- CLI: `aws mq delete-user`
- boto3: `delete_user` (client `mq`)
- IAM actions: `mq:DeleteUser`

Request (`DeleteUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BrokerId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the broker. |
| `Username` | string | uri | yes |  | The username of the ActiveMQ user. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 2-100 characters long. |

Response (`DeleteUserResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DescribeBroker`

- Returns information about the specified broker.
- HTTP: `GET /v1/brokers/{BrokerId}` (success 200)
- CLI: `aws mq describe-broker`
- boto3: `describe_broker` (client `mq`)
- IAM actions: `mq:DescribeBroker`

Request (`DescribeBrokerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BrokerId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the broker. |

Response (`DescribeBrokerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ActionsRequired` | list<[ActionRequired](shapes-1.md#actionrequired)> | body |  | Actions required for a broker. |
| `AuthenticationStrategy` | [AuthenticationStrategy](shapes-1.md#authenticationstrategy) | body |  | The authentication strategy used to secure the broker. The default is SIMPLE. |
| `AutoMinorVersionUpgrade` | boolean | body |  | Enables automatic upgrades to new patch versions for brokers as new versions are released and supported by Amazon MQ. Automatic upgrades occur during the scheduled maintenance window or after a manual broker reboot. |
| `BrokerArn` | string | body |  | The broker's Amazon Resource Name (ARN). |
| `BrokerId` | string | body |  | The unique ID that Amazon MQ generates for the broker. |
| `BrokerInstances` | list<[BrokerInstance](shapes-1.md#brokerinstance)> | body |  | A list of information about allocated brokers. |
| `BrokerName` | string | body |  | The broker's name. This value must be unique in your Amazon Web Services account account, 1-50 characters long, must contain only letters, numbers, dashes, and underscores, and must not contain white spaces, brackets, wildcard characters, or special characters. |
| `BrokerState` | [BrokerState](shapes-1.md#brokerstate) | body |  | The broker's status. |
| `Configurations` | [Configurations](shapes-1.md#configurations) | body |  | The list of all revisions for the specified configuration. |
| `Created` | timestamp | body |  | The time when the broker was created. |
| `DeploymentMode` | [DeploymentMode](shapes-1.md#deploymentmode) | body |  | The broker's deployment mode. |
| `EncryptionOptions` | [EncryptionOptions](shapes-1.md#encryptionoptions) | body |  | Encryption options for the broker. |
| `EngineType` | [EngineType](shapes-1.md#enginetype) | body |  | The type of broker engine. Currently, Amazon MQ supports ACTIVEMQ and RABBITMQ. |
| `EngineVersion` | string | body |  | The broker engine version. For more information, see the [ActiveMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/activemq-version-management.html) and the [RabbitMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/rabbitmq-version-management.html) sections in the Amazon MQ Developer Guide. |
| `HostInstanceType` | string | body |  | The broker's instance type. |
| `LdapServerMetadata` | [LdapServerMetadataOutput](shapes-1.md#ldapservermetadataoutput) | body |  | The metadata of the LDAP server used to authenticate and authorize connections to the broker. |
| `Logs` | [LogsSummary](shapes-1.md#logssummary) | body |  | The list of information about logs currently enabled and pending to be deployed for the specified broker. |
| `MaintenanceWindowStartTime` | [WeeklyStartTime](shapes-1.md#weeklystarttime) | body |  | The parameters that determine the WeeklyStartTime. |
| `PendingAuthenticationStrategy` | [AuthenticationStrategy](shapes-1.md#authenticationstrategy) | body |  | The authentication strategy that will be applied when the broker is rebooted. The default is SIMPLE. |
| `PendingEngineVersion` | string | body |  | The broker engine version to upgrade to. For more information, see the [ActiveMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/activemq-version-management.html) and the [RabbitMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/rabbitmq-version-management.html) sections in the Amazon MQ Developer Guide. |
| `PendingHostInstanceType` | string | body |  | The broker's host instance type to upgrade to. For a list of supported instance types, see [Broker instance types](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/broker.html#broker-instance-types). |
| `PendingLdapServerMetadata` | [LdapServerMetadataOutput](shapes-1.md#ldapservermetadataoutput) | body |  | The metadata of the LDAP server that will be used to authenticate and authorize connections to the broker after it is rebooted. |
| `PendingSecurityGroups` | list<string> | body |  | The list of pending security groups to authorize connections to brokers. |
| `PendingStorageSize` | integer | body |  | The pending storage size in GB, to be applied on the next broker restart. |
| `PubliclyAccessible` | boolean | body |  | Enables connections from applications outside of the VPC that hosts the broker's subnets. |
| `SecurityGroups` | list<string> | body |  | The list of rules (1 minimum, 125 maximum) that authorize connections to brokers. |
| `StorageSize` | integer | body |  | The broker's storage size in GB. |
| `StorageType` | [BrokerStorageType](shapes-1.md#brokerstoragetype) | body |  | The broker's storage type. |
| `SubnetIds` | list<string> | body |  | The list of groups that define which subnets and IP ranges the broker can use from different Availability Zones. |
| `Tags` | map<string, string> | body |  | The list of all tags associated with this broker. |
| `Users` | list<[UserSummary](shapes-1.md#usersummary)> | body |  | The list of all broker usernames for the specified broker. |
| `DataReplicationMetadata` | [DataReplicationMetadataOutput](shapes-1.md#datareplicationmetadataoutput) | body |  | The replication details of the data replication-enabled broker. Only returned if dataReplicationMode is set to CRDR. |
| `DataReplicationMode` | [DataReplicationMode](shapes-1.md#datareplicationmode) | body |  | Describes whether this broker is a part of a data replication pair. |
| `PendingDataReplicationMetadata` | [DataReplicationMetadataOutput](shapes-1.md#datareplicationmetadataoutput) | body |  | The pending replication details of the data replication-enabled broker. Only returned if pendingDataReplicationMode is set to CRDR. |
| `PendingDataReplicationMode` | [DataReplicationMode](shapes-1.md#datareplicationmode) | body |  | Describes whether this broker will be a part of a data replication pair after reboot. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DescribeBrokerEngineTypes`

- Describe available engine types and versions.
- HTTP: `GET /v1/broker-engine-types` (success 200)
- CLI: `aws mq describe-broker-engine-types`
- boto3: `describe_broker_engine_types` (client `mq`)
- IAM actions: `mq:DescribeBrokerEngineTypes`

Request (`DescribeBrokerEngineTypesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EngineType` | string | query `engineType` | no |  | Filter response by engine type. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of brokers that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100. |
| `NextToken` | string | query `nextToken` | no |  | The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty. |

Response (`DescribeBrokerEngineTypesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BrokerEngineTypes` | list<[BrokerEngineType](shapes-1.md#brokerenginetype)> | body |  | List of available engine types and versions. |
| `MaxResults` | integer | body | range 5..100 | Required. The maximum number of engine types that can be returned per page (20 by default). This value must be an integer from 5 to 100. |
| `NextToken` | string | body |  | The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception)

### `DescribeBrokerInstanceOptions`

- Describe available broker instance options.
- HTTP: `GET /v1/broker-instance-options` (success 200)
- CLI: `aws mq describe-broker-instance-options`
- boto3: `describe_broker_instance_options` (client `mq`)
- IAM actions: `mq:DescribeBrokerInstanceOptions`

Request (`DescribeBrokerInstanceOptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EngineType` | string | query `engineType` | no |  | Filter response by engine type. |
| `HostInstanceType` | string | query `hostInstanceType` | no |  | Filter response by host instance type. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of brokers that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100. |
| `NextToken` | string | query `nextToken` | no |  | The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty. |
| `StorageType` | string | query `storageType` | no |  | Filter response by storage type. |

Response (`DescribeBrokerInstanceOptionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BrokerInstanceOptions` | list<[BrokerInstanceOption](shapes-1.md#brokerinstanceoption)> | body |  | List of available broker instance options. |
| `MaxResults` | integer | body | range 5..100 | Required. The maximum number of instance options that can be returned per page (20 by default). This value must be an integer from 5 to 100. |
| `NextToken` | string | body |  | The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception)

### `DescribeConfiguration`

- Returns information about the specified configuration.
- HTTP: `GET /v1/configurations/{ConfigurationId}` (success 200)
- CLI: `aws mq describe-configuration`
- boto3: `describe_configuration` (client `mq`)
- IAM actions: `mq:DescribeConfiguration`

Request (`DescribeConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the configuration. |

Response (`DescribeConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | Required. The ARN of the configuration. |
| `AuthenticationStrategy` | [AuthenticationStrategy](shapes-1.md#authenticationstrategy) | body |  | Optional. The authentication strategy associated with the configuration. The default is SIMPLE. |
| `Created` | timestamp | body |  | Required. The date and time of the configuration revision. |
| `Description` | string | body |  | Required. The description of the configuration. |
| `EngineType` | [EngineType](shapes-1.md#enginetype) | body |  | Required. The type of broker engine. Currently, Amazon MQ supports ACTIVEMQ and RABBITMQ. |
| `EngineVersion` | string | body |  | The broker engine version. Defaults to the latest available version for the specified broker engine type. For a list of supported engine versions, see the [ActiveMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/activemq-version-management.html) and the [RabbitMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/rabbitmq-version-management.html) sections in the Amazon MQ Developer Guide. |
| `Id` | string | body |  | Required. The unique ID that Amazon MQ generates for the configuration. |
| `LatestRevision` | [ConfigurationRevision](shapes-1.md#configurationrevision) | body |  | Required. The latest revision of the configuration. |
| `Name` | string | body |  | Required. The name of the configuration. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 1-150 characters long. |
| `Tags` | map<string, string> | body |  | The list of all tags associated with this configuration. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DescribeConfigurationRevision`

- Returns the specified configuration revision for the specified configuration.
- HTTP: `GET /v1/configurations/{ConfigurationId}/revisions/{ConfigurationRevision}` (success 200)
- CLI: `aws mq describe-configuration-revision`
- boto3: `describe_configuration_revision` (client `mq`)
- IAM actions: `mq:DescribeConfigurationRevision`

Request (`DescribeConfigurationRevisionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the configuration. |
| `ConfigurationRevision` | string | uri | yes |  | The revision of the configuration. |

Response (`DescribeConfigurationRevisionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationId` | string | body |  | Required. The unique ID that Amazon MQ generates for the configuration. |
| `Created` | timestamp | body |  | Required. The date and time of the configuration. |
| `Data` | string | body |  | Amazon MQ for ActiveMQ: the base64-encoded XML configuration. Amazon MQ for RabbitMQ: base64-encoded Cuttlefish. |
| `Description` | string | body |  | The description of the configuration. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DescribeSharedResources`

- Returns the resources shared to a broker.
- HTTP: `GET /v1/brokers/{BrokerId}/shared-resources` (success 200)
- CLI: `aws mq describe-shared-resources`
- boto3: `describe_shared_resources` (client `mq`)
- IAM actions: `mq:DescribeSharedResources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SharedResources`, pageSize `MaxResults`

Request (`DescribeSharedResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BrokerId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the broker. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of resources that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100. |
| `NextToken` | string | query `nextToken` | no |  | The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty. |

Response (`DescribeSharedResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty. |
| `SharedResources` | list<[SharedResource](shapes-1.md#sharedresource)> | body |  | A list of resources shared to the broker. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DescribeUser`

- Returns information about an ActiveMQ user.
- HTTP: `GET /v1/brokers/{BrokerId}/users/{Username}` (success 200)
- CLI: `aws mq describe-user`
- boto3: `describe_user` (client `mq`)
- IAM actions: `mq:DescribeUser`

Request (`DescribeUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BrokerId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the broker. |
| `Username` | string | uri | yes |  | The username of the ActiveMQ user. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 2-100 characters long. |

Response (`DescribeUserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BrokerId` | string | body |  | Required. The unique ID that Amazon MQ generates for the broker. |
| `ConsoleAccess` | boolean | body |  | Enables access to the the ActiveMQ Web Console for the ActiveMQ user. |
| `Groups` | list<string> | body |  | The list of groups (20 maximum) to which the ActiveMQ user belongs. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 2-100 characters long. |
| `Pending` | [UserPendingChanges](shapes-1.md#userpendingchanges) | body |  | The status of the changes pending for the ActiveMQ user. |
| `Username` | string | body |  | Required. The username of the ActiveMQ user. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 2-100 characters long. |
| `ReplicationUser` | boolean | body |  | Describes whether the user is intended for data replication |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `ListBrokers`

- Returns a list of all brokers.
- HTTP: `GET /v1/brokers` (success 200)
- CLI: `aws mq list-brokers`
- boto3: `list_brokers` (client `mq`)
- IAM actions: `mq:ListBrokers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `BrokerSummaries`, pageSize `MaxResults`

Request (`ListBrokersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of brokers that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100. |
| `NextToken` | string | query `nextToken` | no |  | The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty. |

Response (`ListBrokersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BrokerSummaries` | list<[BrokerSummary](shapes-1.md#brokersummary)> | body |  | A list of information about all brokers. |
| `NextToken` | string | body |  | The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception)

### `ListConfigurationRevisions`

- Returns a list of all revisions for the specified configuration.
- HTTP: `GET /v1/configurations/{ConfigurationId}/revisions` (success 200)
- CLI: `aws mq list-configuration-revisions`
- boto3: `list_configuration_revisions` (client `mq`)
- IAM actions: `mq:ListConfigurationRevisions`

Request (`ListConfigurationRevisionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the configuration. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of brokers that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100. |
| `NextToken` | string | query `nextToken` | no |  | The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty. |

Response (`ListConfigurationRevisionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationId` | string | body |  | The unique ID that Amazon MQ generates for the configuration. |
| `MaxResults` | integer | body |  | The maximum number of configuration revisions that can be returned per page (20 by default). This value must be an integer from 5 to 100. |
| `NextToken` | string | body |  | The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty. |
| `Revisions` | list<[ConfigurationRevision](shapes-1.md#configurationrevision)> | body |  | The list of all revisions for the specified configuration. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `ListConfigurations`

- Returns a list of all configurations.
- HTTP: `GET /v1/configurations` (success 200)
- CLI: `aws mq list-configurations`
- boto3: `list_configurations` (client `mq`)
- IAM actions: `mq:ListConfigurations`

Request (`ListConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of brokers that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100. |
| `NextToken` | string | query `nextToken` | no |  | The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty. |

Response (`ListConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Configurations` | list<[Configuration](shapes-1.md#configuration)> | body |  | The list of all revisions for the specified configuration. |
| `MaxResults` | integer | body |  | The maximum number of configurations that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100. |
| `NextToken` | string | body |  | The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception)

### `ListTags`

- Lists tags for a resource.
- HTTP: `GET /v1/tags/{ResourceArn}` (success 200)
- CLI: `aws mq list-tags`
- boto3: `list_tags` (client `mq`)
- IAM actions: `mq:ListTags`

Request (`ListTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource tag. |

Response (`ListTagsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | The key-value pair for the resource tag. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `ListUsers`

- Returns a list of all ActiveMQ users.
- HTTP: `GET /v1/brokers/{BrokerId}/users` (success 200)
- CLI: `aws mq list-users`
- boto3: `list_users` (client `mq`)
- IAM actions: `mq:ListUsers`

Request (`ListUsersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BrokerId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the broker. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of brokers that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100. |
| `NextToken` | string | query `nextToken` | no |  | The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty. |

Response (`ListUsersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BrokerId` | string | body |  | Required. The unique ID that Amazon MQ generates for the broker. |
| `MaxResults` | integer | body | range 5..100 | Required. The maximum number of ActiveMQ users that can be returned per page (20 by default). This value must be an integer from 5 to 100. |
| `NextToken` | string | body |  | The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty. |
| `Users` | list<[UserSummary](shapes-1.md#usersummary)> | body |  | Required. The list of all ActiveMQ usernames for the specified broker. Does not apply to RabbitMQ brokers. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `Promote`

- Promotes a data replication replica broker to the primary broker role.
- HTTP: `POST /v1/brokers/{BrokerId}/promote` (success 200)
- CLI: `aws mq promote`
- boto3: `promote` (client `mq`)
- IAM actions: `mq:Promote`

Request (`PromoteRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BrokerId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the broker. |
| `Mode` | [PromoteMode](shapes-1.md#promotemode) | body | yes |  | The Promote mode requested. Note: Valid values for the parameter are SWITCHOVER, FAILOVER. |

Response (`PromoteResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BrokerId` | string | body |  | The unique ID that Amazon MQ generates for the broker. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `RebootBroker`

- Reboots a broker. Note: This API is asynchronous.
- HTTP: `POST /v1/brokers/{BrokerId}/reboot` (success 200)
- CLI: `aws mq reboot-broker`
- boto3: `reboot_broker` (client `mq`)
- IAM actions: `mq:RebootBroker`

Request (`RebootBrokerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BrokerId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the broker. |

Response (`RebootBrokerResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UpdateBroker`

- Adds a pending configuration change to a broker.
- HTTP: `PUT /v1/brokers/{BrokerId}` (success 200)
- CLI: `aws mq update-broker`
- boto3: `update_broker` (client `mq`)
- IAM actions: `mq:UpdateBroker`, `mq:UpdateBrokerAccessConfiguration`, `iam:PassRole`

Request (`UpdateBrokerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AuthenticationStrategy` | [AuthenticationStrategy](shapes-1.md#authenticationstrategy) | body | no |  | Optional. The authentication strategy used to secure the broker. The default is SIMPLE. |
| `AutoMinorVersionUpgrade` | boolean | body | no |  | Enables automatic upgrades to new patch versions for brokers as new versions are released and supported by Amazon MQ. Automatic upgrades occur during the scheduled maintenance window or after a manual broker reboot.<br>Note:<br>Must be set to true for ActiveMQ brokers version 5.18 and above and for RabbitMQ brokers version 3.13 and above. |
| `BrokerId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the broker. |
| `Configuration` | [ConfigurationId](shapes-1.md#configurationid) | body | no |  | A list of information about the configuration. |
| `EngineVersion` | string | body | no |  | The broker engine version. For more information, see the [ActiveMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/activemq-version-management.html) and the [RabbitMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/rabbitmq-version-management.html) sections in the Amazon MQ Developer Guide.<br>Note:<br>When upgrading to ActiveMQ version 5.18 and above or RabbitMQ version 3.13 and above, you must have autoMinorVersionUpgrade set to true for the broker. |
| `HostInstanceType` | string | body | no |  | The broker's host instance type to upgrade to. For a list of supported instance types, see [Broker instance types](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/broker.html#broker-instance-types). |
| `LdapServerMetadata` | [LdapServerMetadataInput](shapes-1.md#ldapservermetadatainput) | body | no |  | Optional. The metadata of the LDAP server used to authenticate and authorize connections to the broker. Does not apply to RabbitMQ brokers. |
| `Logs` | [Logs](shapes-1.md#logs) | body | no |  | Enables Amazon CloudWatch logging for brokers. |
| `MaintenanceWindowStartTime` | [WeeklyStartTime](shapes-1.md#weeklystarttime) | body | no |  | The parameters that determine the WeeklyStartTime. |
| `ResourceShareArns` | list<string> | body | no |  | The list of resource shares to update on the broker |
| `SecurityGroups` | list<string> | body | no |  | The list of security groups (1 minimum, 5 maximum) that authorizes connections to brokers. |
| `StorageSize` | integer | body | no |  | The broker's storage size in GB. |
| `DataReplicationMode` | [DataReplicationMode](shapes-1.md#datareplicationmode) | body | no |  | Defines whether this broker is a part of a data replication pair. |

Response (`UpdateBrokerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationStrategy` | [AuthenticationStrategy](shapes-1.md#authenticationstrategy) | body |  | Optional. The authentication strategy used to secure the broker. The default is SIMPLE. |
| `AutoMinorVersionUpgrade` | boolean | body |  | Enables automatic upgrades to new patch versions for brokers as new versions are released and supported by Amazon MQ. Automatic upgrades occur during the scheduled maintenance window or after a manual broker reboot. |
| `BrokerId` | string | body |  | Required. The unique ID that Amazon MQ generates for the broker. |
| `Configuration` | [ConfigurationId](shapes-1.md#configurationid) | body |  | The ID of the updated configuration. |
| `EngineVersion` | string | body |  | The broker engine version to upgrade to. For more information, see the [ActiveMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/activemq-version-management.html) and the [RabbitMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/rabbitmq-version-management.html) sections in the Amazon MQ Developer Guide. |
| `HostInstanceType` | string | body |  | The broker's host instance type to upgrade to. For a list of supported instance types, see [Broker instance types](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/broker.html#broker-instance-types). |
| `LdapServerMetadata` | [LdapServerMetadataOutput](shapes-1.md#ldapservermetadataoutput) | body |  | Optional. The metadata of the LDAP server used to authenticate and authorize connections to the broker. Does not apply to RabbitMQ brokers. |
| `Logs` | [Logs](shapes-1.md#logs) | body |  | The list of information about logs to be enabled for the specified broker. |
| `MaintenanceWindowStartTime` | [WeeklyStartTime](shapes-1.md#weeklystarttime) | body |  | The parameters that determine the WeeklyStartTime. |
| `ResourceShareArns` | list<string> | body |  | The pending broker's target list of resource shares |
| `SecurityGroups` | list<string> | body |  | The list of security groups (1 minimum, 5 maximum) that authorizes connections to brokers. |
| `DataReplicationMetadata` | [DataReplicationMetadataOutput](shapes-1.md#datareplicationmetadataoutput) | body |  | The replication details of the data replication-enabled broker. Only returned if dataReplicationMode is set to CRDR. |
| `DataReplicationMode` | [DataReplicationMode](shapes-1.md#datareplicationmode) | body |  | Describes whether this broker is a part of a data replication pair. |
| `PendingDataReplicationMetadata` | [DataReplicationMetadataOutput](shapes-1.md#datareplicationmetadataoutput) | body |  | The pending replication details of the data replication-enabled broker. Only returned if pendingDataReplicationMode is set to CRDR. |
| `PendingDataReplicationMode` | [DataReplicationMode](shapes-1.md#datareplicationmode) | body |  | Describes whether this broker will be a part of a data replication pair after reboot. |
| `StorageSize` | integer | body |  | The broker's storage size in GB. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UpdateConfiguration`

- Updates the specified configuration.
- HTTP: `PUT /v1/configurations/{ConfigurationId}` (success 200)
- CLI: `aws mq update-configuration`
- boto3: `update_configuration` (client `mq`)
- IAM actions: `mq:UpdateConfiguration`

Request (`UpdateConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the configuration. |
| `Data` | string | body | yes |  | Amazon MQ for Active MQ: The base64-encoded XML configuration. Amazon MQ for RabbitMQ: the base64-encoded Cuttlefish configuration. |
| `Description` | string | body | no |  | The description of the configuration. |

Response (`UpdateConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the configuration. |
| `Created` | timestamp | body |  | Required. The date and time of the configuration. |
| `Id` | string | body |  | The unique ID that Amazon MQ generates for the configuration. |
| `LatestRevision` | [ConfigurationRevision](shapes-1.md#configurationrevision) | body |  | The latest revision of the configuration. |
| `Name` | string | body |  | The name of the configuration. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 1-150 characters long. |
| `Warnings` | list<[SanitizationWarning](shapes-1.md#sanitizationwarning)> | body |  | The list of the first 20 warnings about the configuration elements or attributes that were sanitized. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UpdateUser`

- Updates the information for an ActiveMQ user.
- HTTP: `PUT /v1/brokers/{BrokerId}/users/{Username}` (success 200)
- CLI: `aws mq update-user`
- boto3: `update_user` (client `mq`)
- IAM actions: `mq:UpdateUser`

Request (`UpdateUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BrokerId` | string | uri | yes |  | The unique ID that Amazon MQ generates for the broker. |
| `ConsoleAccess` | boolean | body | no |  | Enables access to the the ActiveMQ Web Console for the ActiveMQ user. |
| `Groups` | list<string> | body | no |  | The list of groups (20 maximum) to which the ActiveMQ user belongs. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 2-100 characters long. |
| `Password` | string | body | no |  | The password of the user. This value must be at least 12 characters long, must contain at least 4 unique characters, and must not contain commas, colons, or equal signs (,:=). |
| `Username` | string | uri | yes |  | The username of the ActiveMQ user. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 2-100 characters long. |
| `ReplicationUser` | boolean | body | no |  | Defines whether the user is intended for data replication. |

Response (`UpdateUserResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mq/service/2017-11-27/mq-2017-11-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mq.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/mq/2017-11-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/mq/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
