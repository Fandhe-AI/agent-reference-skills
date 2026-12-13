---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mq/service/2017-11-27/mq-2017-11-27.json
---

# AmazonMQ data types (mq)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `mq`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mq/service/2017-11-27/mq-2017-11-27.json#L80-L94 (shape `AvailabilityZone`, lines 80-94 of the model file, verbatim):

```json
    "com.amazonaws.mq#AvailabilityZone": {
      "type": "structure",
      "members": {
        "Name": {
          "target": "com.amazonaws.mq#__string",
          "traits": {
            "smithy.api#documentation": "<p>Id for the availability zone.</p>",
            "smithy.api#jsonName": "name"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Name of the availability zone.</p>"
      }
    },
```

## Options / Props

### ActionRequired

- Kind: structure
- Action required for a broker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionRequiredCode` | string | no |  | The code you can use to find instructions on the action required to resolve your broker issue. |
| `ActionRequiredInfo` | string | no |  | Information about the action required to resolve your broker issue. |

### AuthenticationStrategy

- Kind: enum
- Optional. The authentication strategy used to secure the broker. The default is SIMPLE.

| Value | Description |
|---|---|
| `SIMPLE` |  |
| `LDAP` |  |
| `CONFIG_MANAGED` |  |

### AvailabilityZone

- Kind: structure
- Name of the availability zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Id for the availability zone. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorAttribute` | string | no |  | The attribute which caused the error. |
| `Message` | string | no |  | The explanation of the error. |
| `ResourceShareErrors` | list<[ResourceShareError](shapes-1.md#resourceshareerror)> | no |  | The list of resource share errors. |

### BrokerEngineType

- Kind: structure
- Types of broker engines.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngineType` | [EngineType](shapes-1.md#enginetype) | no |  | The broker's engine type. |
| `EngineVersions` | list<[EngineVersion](shapes-1.md#engineversion)> | no |  | The list of engine versions. |

### BrokerInstance

- Kind: structure
- Returns information about all brokers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConsoleURL` | string | no |  | The brokers web console URL. |
| `Endpoints` | list<string> | no |  | The broker's wire-level protocol endpoints. |
| `IpAddress` | string | no |  | The IP address of the Elastic Network Interface (ENI) attached to the broker. Does not apply to RabbitMQ brokers. |

### BrokerInstanceOption

- Kind: structure
- Option for host instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<[AvailabilityZone](shapes-1.md#availabilityzone)> | no |  | The list of available az. |
| `EngineType` | [EngineType](shapes-1.md#enginetype) | no |  | The broker's engine type. |
| `HostInstanceType` | string | no |  | The broker's instance type. |
| `StorageType` | [BrokerStorageType](shapes-1.md#brokerstoragetype) | no |  | The broker's storage type. |
| `SupportedDeploymentModes` | list<[DeploymentMode](shapes-1.md#deploymentmode)> | no |  | The list of supported deployment modes. |
| `SupportedEngineVersions` | list<string> | no |  | The list of supported engine versions. |

### BrokerState

- Kind: enum
- The broker's status.

| Value | Description |
|---|---|
| `CREATION_IN_PROGRESS` |  |
| `CREATION_FAILED` |  |
| `DELETION_IN_PROGRESS` |  |
| `RUNNING` |  |
| `REBOOT_IN_PROGRESS` |  |
| `CRITICAL_ACTION_REQUIRED` |  |
| `REPLICA` |  |

### BrokerStorageType

- Kind: enum
- The broker's storage type.<br>Important:<br>EFS is not supported for RabbitMQ engine type.

| Value | Description |
|---|---|
| `EBS` |  |
| `EFS` |  |

### BrokerSummary

- Kind: structure
- Returns information about all brokers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BrokerArn` | string | no |  | The broker's Amazon Resource Name (ARN). |
| `BrokerId` | string | no |  | The unique ID that Amazon MQ generates for the broker. |
| `BrokerName` | string | no |  | The broker's name. This value is unique in your Amazon Web Services account, 1-50 characters long, and containing only letters, numbers, dashes, and underscores, and must not contain white spaces, brackets, wildcard characters, or special characters. |
| `BrokerState` | [BrokerState](shapes-1.md#brokerstate) | no |  | The broker's status. |
| `Created` | timestamp | no |  | The time when the broker was created. |
| `DeploymentMode` | [DeploymentMode](shapes-1.md#deploymentmode) | yes |  | The broker's deployment mode. |
| `EngineType` | [EngineType](shapes-1.md#enginetype) | yes |  | The type of broker engine. |
| `HostInstanceType` | string | no |  | The broker's instance type. |

### ChangeType

- Kind: enum
- The type of change pending for the ActiveMQ user.

| Value | Description |
|---|---|
| `CREATE` |  |
| `UPDATE` |  |
| `DELETE` |  |

### Configuration

- Kind: structure
- Returns information about all configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | Required. The ARN of the configuration. |
| `AuthenticationStrategy` | [AuthenticationStrategy](shapes-1.md#authenticationstrategy) | yes |  | Optional. The authentication strategy associated with the configuration. The default is SIMPLE. |
| `Created` | timestamp | yes |  | Required. The date and time of the configuration revision. |
| `Description` | string | yes |  | Required. The description of the configuration. |
| `EngineType` | [EngineType](shapes-1.md#enginetype) | yes |  | Required. The type of broker engine. Currently, Amazon MQ supports ACTIVEMQ and RABBITMQ. |
| `EngineVersion` | string | yes |  | The broker engine version. Defaults to the latest available version for the specified broker engine type. For a list of supported engine versions, see the [ActiveMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/activemq-version-management.html) and the [RabbitMQ version management](https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/rabbitmq-version-management.html) sections in the Amazon MQ Developer Guide. |
| `Id` | string | yes |  | Required. The unique ID that Amazon MQ generates for the configuration. |
| `LatestRevision` | [ConfigurationRevision](shapes-1.md#configurationrevision) | yes |  | Required. The latest revision of the configuration. |
| `Name` | string | yes |  | Required. The name of the configuration. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 1-150 characters long. |
| `Tags` | map<string, string> | no |  | The list of all tags associated with this configuration. |

### ConfigurationId

- Kind: structure
- A list of information about the configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | Required. The unique ID that Amazon MQ generates for the configuration. |
| `Revision` | integer | no |  | The revision number of the configuration. |

### ConfigurationRevision

- Kind: structure
- Returns information about the specified configuration revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Created` | timestamp | yes |  | Required. The date and time of the configuration revision. |
| `Description` | string | no |  | The description of the configuration revision. |
| `Revision` | integer | yes |  | Required. The revision number of the configuration. |

### Configurations

- Kind: structure
- Broker configuration information

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Current` | [ConfigurationId](shapes-1.md#configurationid) | no |  | The broker's current configuration. |
| `History` | list<[ConfigurationId](shapes-1.md#configurationid)> | no |  | The history of configurations applied to the broker. |
| `Pending` | [ConfigurationId](shapes-1.md#configurationid) | no |  | The broker's pending configuration. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorAttribute` | string | no |  | The attribute which caused the error. |
| `Message` | string | no |  | The explanation of the error. |
| `ResourceShareErrors` | list<[ResourceShareError](shapes-1.md#resourceshareerror)> | no |  | The list of resource share errors. |

### DataReplicationCounterpart

- Kind: structure
- Specifies a broker in a data replication pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BrokerId` | string | yes |  | Required. The unique broker id generated by Amazon MQ. |
| `Region` | string | yes |  | Required. The region of the broker. |

### DataReplicationMetadataOutput

- Kind: structure
- The replication details of the data replication-enabled broker. Only returned if dataReplicationMode or pendingDataReplicationMode is set to CRDR.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataReplicationCounterpart` | [DataReplicationCounterpart](shapes-1.md#datareplicationcounterpart) | no |  | Describes the replica/primary broker. Only returned if this broker is currently set as a primary or replica in the broker's dataReplicationRole property. |
| `DataReplicationRole` | string | yes |  | Defines the role of this broker in a data replication pair. When a replica broker is promoted to primary, this role is interchanged. |

### DataReplicationMode

- Kind: enum
- Specifies whether a broker is a part of a data replication pair.

| Value | Description |
|---|---|
| `NONE` |  |
| `CRDR` |  |

### DayOfWeek

- Kind: enum

| Value | Description |
|---|---|
| `MONDAY` |  |
| `TUESDAY` |  |
| `WEDNESDAY` |  |
| `THURSDAY` |  |
| `FRIDAY` |  |
| `SATURDAY` |  |
| `SUNDAY` |  |

### DeploymentMode

- Kind: enum
- The broker's deployment mode.

| Value | Description |
|---|---|
| `SINGLE_INSTANCE` |  |
| `ACTIVE_STANDBY_MULTI_AZ` |  |
| `CLUSTER_MULTI_AZ` |  |

### EncryptionOptions

- Kind: structure
- Encryption options for the broker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | no |  | The customer master key (CMK) to use for the A KMS (KMS). This key is used to encrypt your data at rest. If not provided, Amazon MQ will use a default CMK to encrypt your data. |
| `UseAwsOwnedKey` | boolean | yes |  | Enables the use of an Amazon Web Services owned CMK using KMS (KMS). Set to true by default, if no value is provided, for example, for RabbitMQ brokers. |

### EngineType

- Kind: enum
- The type of broker engine. Amazon MQ supports ActiveMQ and RabbitMQ.

| Value | Description |
|---|---|
| `ACTIVEMQ` |  |
| `RABBITMQ` |  |

### EngineVersion

- Kind: structure
- Id of the engine version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Id for the version. |

### ForbiddenException

- Kind: structure (error, client, HTTP 403)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorAttribute` | string | no |  | The attribute which caused the error. |
| `Message` | string | no |  | The explanation of the error. |
| `ResourceShareErrors` | list<[ResourceShareError](shapes-1.md#resourceshareerror)> | no |  | The list of resource share errors. |

### InternalServerErrorException

- Kind: structure (error, server, HTTP 500)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorAttribute` | string | no |  | The attribute which caused the error. |
| `Message` | string | no |  | The explanation of the error. |
| `ResourceShareErrors` | list<[ResourceShareError](shapes-1.md#resourceshareerror)> | no |  | The list of resource share errors. |

### LdapServerMetadataInput

- Kind: structure
- Optional. The metadata of the LDAP server used to authenticate and authorize connections to the broker.<br>Important:<br>Does not apply to RabbitMQ brokers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Hosts` | list<string> | yes |  | Specifies the location of the LDAP server such as Directory Service for Microsoft Active Directory. Optional failover server. |
| `RoleBase` | string | yes |  | The distinguished name of the node in the directory information tree (DIT) to search for roles or groups. For example, ou=group, ou=corp, dc=corp, dc=example, dc=com. |
| `RoleName` | string | no |  | Specifies the LDAP attribute that identifies the group name attribute in the object returned from the group membership query. |
| `RoleSearchMatching` | string | yes |  | The LDAP search filter used to find roles within the roleBase. The distinguished name of the user matched by userSearchMatching is substituted into the {0} placeholder in the search filter. The client's username is substituted into the {1} placeholder. For example, if you set this option to (member=uid={1})for the user janedoe, the search filter becomes (member=uid=janedoe) after string substitution. It matches all role entries that have a member attribute equal to uid=janedoe under the subtree selected by the roleBase. |
| `RoleSearchSubtree` | boolean | no |  | The directory search scope for the role. If set to true, scope is to search the entire subtree. |
| `ServiceAccountPassword` | string | yes |  | Service account password. A service account is an account in your LDAP server that has access to initiate a connection. For example, cn=admin,dc=corp, dc=example, dc=com. |
| `ServiceAccountUsername` | string | yes |  | Service account username. A service account is an account in your LDAP server that has access to initiate a connection. For example, cn=admin,dc=corp, dc=example, dc=com. |
| `UserBase` | string | yes |  | Select a particular subtree of the directory information tree (DIT) to search for user entries. The subtree is specified by a DN, which specifies the base node of the subtree. For example, by setting this option to ou=Users,ou=corp, dc=corp, dc=example, dc=com, the search for user entries is restricted to the subtree beneath ou=Users, ou=corp, dc=corp, dc=example, dc=com. |
| `UserRoleName` | string | no |  | Specifies the name of the LDAP attribute for the user group membership. |
| `UserSearchMatching` | string | yes |  | The LDAP search filter used to find users within the userBase. The client's username is substituted into the {0} placeholder in the search filter. For example, if this option is set to (uid={0}) and the received username is janedoe, the search filter becomes (uid=janedoe) after string substitution. It will result in matching an entry like uid=janedoe, ou=Users,ou=corp, dc=corp, dc=example, dc=com. |
| `UserSearchSubtree` | boolean | no |  | The directory search scope for the user. If set to true, scope is to search the entire subtree. |

### LdapServerMetadataOutput

- Kind: structure
- Optional. The metadata of the LDAP server used to authenticate and authorize connections to the broker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Hosts` | list<string> | yes |  | Specifies the location of the LDAP server such as Directory Service for Microsoft Active Directory. Optional failover server. |
| `RoleBase` | string | yes |  | The distinguished name of the node in the directory information tree (DIT) to search for roles or groups. For example, ou=group, ou=corp, dc=corp, dc=example, dc=com. |
| `RoleName` | string | no |  | Specifies the LDAP attribute that identifies the group name attribute in the object returned from the group membership query. |
| `RoleSearchMatching` | string | yes |  | The LDAP search filter used to find roles within the roleBase. The distinguished name of the user matched by userSearchMatching is substituted into the {0} placeholder in the search filter. The client's username is substituted into the {1} placeholder. For example, if you set this option to (member=uid={1})for the user janedoe, the search filter becomes (member=uid=janedoe) after string substitution. It matches all role entries that have a member attribute equal to uid=janedoe under the subtree selected by the roleBase. |
| `RoleSearchSubtree` | boolean | no |  | The directory search scope for the role. If set to true, scope is to search the entire subtree. |
| `ServiceAccountUsername` | string | yes |  | Service account username. A service account is an account in your LDAP server that has access to initiate a connection. For example, cn=admin,dc=corp, dc=example, dc=com. |
| `UserBase` | string | yes |  | Select a particular subtree of the directory information tree (DIT) to search for user entries. The subtree is specified by a DN, which specifies the base node of the subtree. For example, by setting this option to ou=Users,ou=corp, dc=corp, dc=example, dc=com, the search for user entries is restricted to the subtree beneath ou=Users, ou=corp, dc=corp, dc=example, dc=com. |
| `UserRoleName` | string | no |  | Specifies the name of the LDAP attribute for the user group membership. |
| `UserSearchMatching` | string | yes |  | The LDAP search filter used to find users within the userBase. The client's username is substituted into the {0} placeholder in the search filter. For example, if this option is set to (uid={0}) and the received username is janedoe, the search filter becomes (uid=janedoe) after string substitution. It will result in matching an entry like uid=janedoe, ou=Users,ou=corp, dc=corp, dc=example, dc=com. |
| `UserSearchSubtree` | boolean | no |  | The directory search scope for the user. If set to true, scope is to search the entire subtree. |

### Logs

- Kind: structure
- The list of information about logs to be enabled for the specified broker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Audit` | boolean | no |  | Enables audit logging. Every user management action made using JMX or the ActiveMQ Web Console is logged. Does not apply to RabbitMQ brokers. |
| `General` | boolean | no |  | Enables general logging. |

### LogsSummary

- Kind: structure
- The list of information about logs currently enabled and pending to be deployed for the specified broker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Audit` | boolean | no |  | Enables audit logging. Every user management action made using JMX or the ActiveMQ Web Console is logged. |
| `AuditLogGroup` | string | no |  | The location of the CloudWatch Logs log group where audit logs are sent. |
| `General` | boolean | yes |  | Enables general logging. |
| `GeneralLogGroup` | string | yes |  | The location of the CloudWatch Logs log group where general logs are sent. |
| `Pending` | [PendingLogs](shapes-1.md#pendinglogs) | no |  | The list of information about logs pending to be deployed for the specified broker. |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorAttribute` | string | no |  | The attribute which caused the error. |
| `Message` | string | no |  | The explanation of the error. |
| `ResourceShareErrors` | list<[ResourceShareError](shapes-1.md#resourceshareerror)> | no |  | The list of resource share errors. |

### PendingLogs

- Kind: structure
- The list of information about logs to be enabled for the specified broker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Audit` | boolean | no |  | Enables audit logging. Every user management action made using JMX or the ActiveMQ Web Console is logged. |
| `General` | boolean | no |  | Enables general logging. |

### PromoteMode

- Kind: enum
- The Promote mode requested.

| Value | Description |
|---|---|
| `SWITCHOVER` |  |
| `FAILOVER` |  |

### ResourceShareError

- Kind: structure
- Returns info about the resource share error after updating the broker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | The error code of the resource share. |
| `ResourceShareArn` | string | no |  | The ARN of the resource share. |
| `Status` | string | no |  | The status of the resource share. |

### SanitizationWarning

- Kind: structure
- Returns information about the configuration element or attribute that was sanitized in the configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no |  | The name of the configuration attribute that has been sanitized. |
| `ElementName` | string | no |  | The name of the configuration element that has been sanitized. |
| `Reason` | [SanitizationWarningReason](shapes-1.md#sanitizationwarningreason) | yes |  | The reason for which the configuration elements or attributes were sanitized. |

### SanitizationWarningReason

- Kind: enum
- The reason for which the configuration elements or attributes were sanitized.

| Value | Description |
|---|---|
| `DISALLOWED_ELEMENT_REMOVED` |  |
| `DISALLOWED_ATTRIBUTE_REMOVED` |  |
| `INVALID_ATTRIBUTE_VALUE_REMOVED` |  |

### SharedResource

- Kind: structure
- Represents a resource that is shared with the broker, including its type, ARN, and current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsNames` | list<string> | no |  | The DNS names accessible by the broker. |
| `Error` | [SharedResourceError](shapes-1.md#sharedresourceerror) | no |  | Information on the error encountered by the resource. |
| `ResourceArn` | string | yes |  | The ARN of the shared resource. |
| `ResourceShareArns` | list<string> | no |  | The resource share ARNs to which the resource belongs. |
| `Status` | [SharedResourceStatus](shapes-1.md#sharedresourcestatus) | yes |  | The status of the shared resource. |
| `Type` | [SharedResourceType](shapes-1.md#sharedresourcetype) | yes |  | The type of shared resource. |

### SharedResourceError

- Kind: structure
- Information on the error encountered by the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [SharedResourceErrorCode](shapes-1.md#sharedresourceerrorcode) | yes |  | The error code associated with the error. |
| `Message` | string | yes |  | The error message. |

### SharedResourceErrorCode

- Kind: enum
- The error code associated with the error.

| Value | Description |
|---|---|
| `QUOTA_EXCEEDED` |  |
| `SHARE_NOT_FOUND` |  |
| `INVITE_FAILED` |  |
| `SETUP_INCOMPLETE` |  |
| `INTERNAL_ERROR` |  |
| `AZ_MISMATCH` |  |
| `RESOURCE_CONFIGURATION_NOT_FOUND` |  |

### SharedResourceStatus

- Kind: enum
- The status of the shared resource.

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `SETUP_IN_PROGRESS` |  |
| `DELETION_IN_PROGRESS` |  |
| `PENDING_CREATE` |  |
| `PENDING_DELETE` |  |
| `ERROR` |  |

### SharedResourceType

- Kind: enum
- The type of shared resource.

| Value | Description |
|---|---|
| `RESOURCE_SHARE` |  |
| `RESOURCE` |  |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorAttribute` | string | no |  | The attribute which caused the error. |
| `Message` | string | no |  | The explanation of the error. |
| `ResourceShareErrors` | list<[ResourceShareError](shapes-1.md#resourceshareerror)> | no |  | The list of resource share errors. |

### User

- Kind: structure
- A user associated with the broker. For Amazon MQ for RabbitMQ brokers, one and only one administrative user is accepted and created when a broker is first provisioned. All subsequent broker users are created by making RabbitMQ API calls directly to brokers or via the RabbitMQ web console.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConsoleAccess` | boolean | no |  | Enables access to the ActiveMQ Web Console for the ActiveMQ user. Does not apply to RabbitMQ brokers. |
| `Groups` | list<string> | no |  | The list of groups (20 maximum) to which the ActiveMQ user belongs. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 2-100 characters long. Does not apply to RabbitMQ brokers. |
| `Password` | string | yes |  | Required. The password of the user. This value must be at least 12 characters long, must contain at least 4 unique characters, and must not contain commas, colons, or equal signs (,:=). |
| `Username` | string | yes |  | The username of the broker user. The following restrictions apply to broker usernames:<br>- For Amazon MQ for ActiveMQ brokers, this value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 2-100 characters long.<br>- para>For Amazon MQ for RabbitMQ brokers, this value can contain only alphanumeric characters, dashes, periods, underscores (- . \_). This value must not contain a tilde (~) character. Amazon MQ prohibts using guest as a valid usename. This value must be 2-100 characters long.<br>\</para><br>Important:<br>Do not add personally identifiable information (PII) or other confidential or sensitive information in broker usernames. Broker usernames are accessible to other Amazon Web Services services, including CloudWatch Logs. Broker usernames are not intended to be used for private or sensitive data. |
| `ReplicationUser` | boolean | no |  | Defines if this user is intended for CRDR replication purposes. |

### UserPendingChanges

- Kind: structure
- Returns information about the status of the changes pending for the ActiveMQ user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConsoleAccess` | boolean | no |  | Enables access to the the ActiveMQ Web Console for the ActiveMQ user. |
| `Groups` | list<string> | no |  | The list of groups (20 maximum) to which the ActiveMQ user belongs. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 2-100 characters long. |
| `PendingChange` | [ChangeType](shapes-1.md#changetype) | yes |  | Required. The type of change pending for the ActiveMQ user. |

### UserSummary

- Kind: structure
- Returns a list of all broker users. Does not apply to RabbitMQ brokers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PendingChange` | [ChangeType](shapes-1.md#changetype) | no |  | The type of change pending for the broker user. |
| `Username` | string | yes |  | Required. The username of the broker user. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . \_ ~). This value must be 2-100 characters long. |

### WeeklyStartTime

- Kind: structure
- The scheduled time period relative to UTC during which Amazon MQ begins to apply pending updates or patches to the broker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DayOfWeek` | [DayOfWeek](shapes-1.md#dayofweek) | yes |  | Required. The day of the week. |
| `TimeOfDay` | string | yes |  | Required. The time, in 24-hour format. |
| `TimeZone` | string | no |  | The time zone, UTC by default, in either the Country/City format, or the UTC offset format. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mq/service/2017-11-27/mq-2017-11-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
