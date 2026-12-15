---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securitylake/service/2018-05-10/securitylake-2018-05-10.json
---

# Amazon Security Lake operations (securitylake)

## Signature / Usage

Operations of `securitylake` (sdkId `SecurityLake`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateAwsLogSource`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v1/datalake/logsources/aws HTTP/1.1
```

## Options / Props

### `CreateAwsLogSource`

- Adds a natively supported Amazon Web Services service as an Amazon Security Lake source. Enables source types for member accounts in required Amazon Web Services Regions, based on the parameters you specify. You can choose any source type in any Region for either accounts that are part of a trusted organization or standalone accounts. Once you add an Amazon Web Services service as a source, Security Lake starts collecting logs and events from it.<br>You can use this API only to enable natively supported Amazon Web Services services as a source. Use `CreateCustomLogSource` to enable data collection from a custom source.
- HTTP: `POST /v1/datalake/logsources/aws` (success 200)
- CLI: `aws securitylake create-aws-log-source`
- boto3: `create_aws_log_source` (client `securitylake`)
- IAM actions: `securitylake:CreateAwsLogSource`

Request (`CreateAwsLogSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sources` | list<[AwsLogSourceConfiguration](shapes-1.md#awslogsourceconfiguration)> | body | yes | length 1..50 | Specify the natively-supported Amazon Web Services service to add as a source in Security Lake. |

Response (`CreateAwsLogSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `failed` | list<string> | body |  | Lists all accounts in which enabling a natively supported Amazon Web Services service as a Security Lake source failed. The failure occurred as these accounts are not part of an organization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateCustomLogSource`

- Adds a third-party custom source in Amazon Security Lake, from the Amazon Web Services Region where you want to create a custom source. Security Lake can collect logs and events from third-party custom sources. After creating the appropriate IAM role to invoke Glue crawler, use this API to add a custom source name in Security Lake. This operation creates a partition in the Amazon S3 bucket for Security Lake as the target location for log files from the custom source. In addition, this operation also creates an associated Glue table and an Glue crawler.
- HTTP: `POST /v1/datalake/logsources/custom` (success 200)
- CLI: `aws securitylake create-custom-log-source`
- boto3: `create_custom_log_source` (client `securitylake`)
- IAM actions: `securitylake:CreateCustomLogSource`, `iam:PassRole`
- Idempotent

Request (`CreateCustomLogSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceName` | string | body | yes | length 1..64; pattern `^[\w\-\_\:\.]*$` | Specify the name for a third-party custom source. This must be a Regionally unique value. The `sourceName` you enter here, is used in the `LogProviderRole` name which follows the convention `AmazonSecurityLake-Provider-{name of the custom source}-{region}`. You must use a `CustomLogSource` name that is shorter than or equal to 20 characters. This ensures that the `LogProviderRole` name is below the 64 character limit. |
| `sourceVersion` | string | body | no | length 1..32; pattern `^[A-Za-z0-9\-\.\_]*$` | Specify the source version for the third-party custom source, to limit log collection to a specific version of custom data source. |
| `eventClasses` | list<string> | body | no |  | The Open Cybersecurity Schema Framework (OCSF) event classes which describes the type of data that the custom source will send to Security Lake. For the list of supported event classes, see the [Amazon Security Lake User Guide](https://docs.aws.amazon.com/security-lake/latest/userguide/adding-custom-sources.html#ocsf-eventclass). |
| `configuration` | [CustomLogSourceConfiguration](shapes-1.md#customlogsourceconfiguration) | body | yes |  | The configuration used for the third-party custom source. |

Response (`CreateCustomLogSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `source` | [CustomLogSourceResource](shapes-1.md#customlogsourceresource) | body |  | The third-party custom source that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateDataLake`

- Initializes an Amazon Security Lake instance with the provided (or default) configuration. You can enable Security Lake in Amazon Web Services Regions with customized settings before enabling log collection in Regions. To specify particular Regions, configure these Regions using the `configurations` parameter. If you have already enabled Security Lake in a Region when you call this command, the command will update the Region if you provide new configuration parameters. If you have not already enabled Security Lake in the Region when you call this API, it will set up the data lake in the Region with the specified configurations.<br>When you enable Security Lake, it starts ingesting security data after the `CreateAwsLogSource` call and after you create subscribers using the `CreateSubscriber` API. This includes ingesting security data from sources, storing data, and making data accessible to subscribers. Security Lake also enables all the existing settings and resources that it stores or maintains for your Amazon Web Services account in the current Region, including security log and event data. For more information, see the [Amazon Security Lake User Guide](https://docs.aws.amazon.com/security-lake/latest/userguide/what-is-security-lake.html).
- HTTP: `POST /v1/datalake` (success 200)
- CLI: `aws securitylake create-data-lake`
- boto3: `create_data_lake` (client `securitylake`)
- IAM actions: `securitylake:CreateDataLake`, `securitylake:TagResource`, `iam:PassRole`

Request (`CreateDataLakeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configurations` | list<[DataLakeConfiguration](shapes-1.md#datalakeconfiguration)> | body | yes | length 1.. | Specify the Region or Regions that will contribute data to the rollup region. |
| `metaStoreManagerRoleArn` | string | body | yes | pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) used to create and update the Glue table. This table contains partitions generated by the ingestion and normalization of Amazon Web Services log sources and custom sources. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..50 | An array of objects, one for each tag to associate with the data lake configuration. For each tag, you must specify both a tag key and a tag value. A tag value cannot be null, but it can be an empty string. |

Response (`CreateDataLakeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `dataLakes` | list<[DataLakeResource](shapes-1.md#datalakeresource)> | body |  | The created Security Lake configuration object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateDataLakeExceptionSubscription`

- Creates the specified notification subscription in Amazon Security Lake for the organization you specify. The notification subscription is created for exceptions that cannot be resolved by Security Lake automatically.
- HTTP: `POST /v1/datalake/exceptions/subscription` (success 200)
- CLI: `aws securitylake create-data-lake-exception-subscription`
- boto3: `create_data_lake_exception_subscription` (client `securitylake`)
- IAM actions: `securitylake:CreateDataLakeExceptionSubscription`

Request (`CreateDataLakeExceptionSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `subscriptionProtocol` | string | body | yes | pattern `^[a-z\-]*$` | The subscription protocol to which exception notifications are posted. |
| `notificationEndpoint` | string | body | yes | pattern `^[\\\w\-_:/.@=+]*$` | The Amazon Web Services account where you want to receive exception notifications. |
| `exceptionTimeToLive` | long | body | no | range 1.. | The expiration period and time-to-live (TTL). It is the duration of time until which the exception message remains. |

Response (`CreateDataLakeExceptionSubscriptionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateDataLakeOrganizationConfiguration`

- Automatically enables Amazon Security Lake for new member accounts in your organization. Security Lake is not automatically enabled for any existing member accounts in your organization.<br>This operation merges the new data lake organization configuration with the existing configuration for Security Lake in your organization. If you want to create a new data lake organization configuration, you must delete the existing one using [DeleteDataLakeOrganizationConfiguration](https://docs.aws.amazon.com/security-lake/latest/APIReference/API_DeleteDataLakeOrganizationConfiguration.html).
- HTTP: `POST /v1/datalake/organization/configuration` (success 200)
- CLI: `aws securitylake create-data-lake-organization-configuration`
- boto3: `create_data_lake_organization_configuration` (client `securitylake`)
- IAM actions: `securitylake:CreateDataLakeOrganizationConfiguration`

Request (`CreateDataLakeOrganizationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `autoEnableNewAccount` | list<[DataLakeAutoEnableNewAccountConfiguration](shapes-1.md#datalakeautoenablenewaccountconfiguration)> | body | no | length 1.. | Enable Security Lake with the specified configuration settings, to begin collecting security data for new accounts in your organization. |

Response (`CreateDataLakeOrganizationConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateSubscriber`

- Creates a subscriber for accounts that are already enabled in Amazon Security Lake. You can create a subscriber with access to data in the current Amazon Web Services Region.
- HTTP: `POST /v1/subscribers` (success 200)
- CLI: `aws securitylake create-subscriber`
- boto3: `create_subscriber` (client `securitylake`)
- IAM actions: `securitylake:CreateSubscriber`, `securitylake:TagResource`

Request (`CreateSubscriberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `subscriberIdentity` | [AwsIdentity](shapes-1.md#awsidentity) | body | yes |  | The Amazon Web Services identity used to access your data. |
| `subscriberName` | string | body | yes | length ..64 | The name of your Security Lake subscriber account. |
| `subscriberDescription` | string | body | no | pattern `^[\\\w\s\-_:/,.@=+]*$` | The description for your subscriber account in Security Lake. |
| `sources` | list<[LogSourceResource](shapes-1.md#logsourceresource)> | body | yes |  | The supported Amazon Web Services services from which logs and events are collected. Security Lake supports log and event collection for natively supported Amazon Web Services services. |
| `accessTypes` | list<[AccessType](shapes-1.md#accesstype)> | body | no |  | The Amazon S3 or Lake Formation access type. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..50 | An array of objects, one for each tag to associate with the subscriber. For each tag, you must specify both a tag key and a tag value. A tag value cannot be null, but it can be an empty string. |

Response (`CreateSubscriberResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscriber` | [SubscriberResource](shapes-1.md#subscriberresource) | body |  | Retrieve information about the subscriber created using the `CreateSubscriber` API. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateSubscriberNotification`

- Notifies the subscriber when new data is written to the data lake for the sources that the subscriber consumes in Security Lake. You can create only one subscriber notification per subscriber.
- HTTP: `POST /v1/subscribers/{subscriberId}/notification` (success 200)
- CLI: `aws securitylake create-subscriber-notification`
- boto3: `create_subscriber_notification` (client `securitylake`)
- IAM actions: `securitylake:CreateSubscriberNotification`, `iam:PassRole`

Request (`CreateSubscriberNotificationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `subscriberId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The subscriber ID for the notification subscription. |
| `configuration` | [NotificationConfiguration](shapes-1.md#notificationconfiguration) | body | yes |  | Specify the configuration using which you want to create the subscriber notification. |

Response (`CreateSubscriberNotificationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscriberEndpoint` | string | body | pattern `^[\\\w\-_:/.@=+]*$` | The subscriber endpoint to which exception messages are posted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteAwsLogSource`

- Removes a natively supported Amazon Web Services service as an Amazon Security Lake source. You can remove a source for one or more Regions. When you remove the source, Security Lake stops collecting data from that source in the specified Regions and accounts, and subscribers can no longer consume new data from the source. However, subscribers can still consume data that Security Lake collected from the source before removal.<br>You can choose any source type in any Amazon Web Services Region for either accounts that are part of a trusted organization or standalone accounts.
- HTTP: `POST /v1/datalake/logsources/aws/delete` (success 200)
- CLI: `aws securitylake delete-aws-log-source`
- boto3: `delete_aws_log_source` (client `securitylake`)
- IAM actions: `securitylake:DeleteAwsLogSource`

Request (`DeleteAwsLogSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sources` | list<[AwsLogSourceConfiguration](shapes-1.md#awslogsourceconfiguration)> | body | yes | length 1..50 | Specify the natively-supported Amazon Web Services service to remove as a source in Security Lake. |

Response (`DeleteAwsLogSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `failed` | list<string> | body |  | Deletion of the Amazon Web Services sources failed as the account is not a part of the organization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteCustomLogSource`

- Removes a custom log source from Amazon Security Lake, to stop sending data from the custom source to Security Lake.
- HTTP: `DELETE /v1/datalake/logsources/custom/{sourceName}` (success 200)
- CLI: `aws securitylake delete-custom-log-source`
- boto3: `delete_custom_log_source` (client `securitylake`)
- IAM actions: `securitylake:DeleteCustomLogSource`
- Idempotent

Request (`DeleteCustomLogSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceName` | string | uri | yes | length 1..64; pattern `^[\w\-\_\:\.]*$` | The source name of custom log source that you want to delete. |
| `sourceVersion` | string | query `sourceVersion` | no | length 1..32; pattern `^[A-Za-z0-9\-\.\_]*$` | The source version for the third-party custom source. You can limit the custom source removal to the specified source version. |

Response (`DeleteCustomLogSourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteDataLake`

- When you disable Amazon Security Lake from your account, Security Lake is disabled in all Amazon Web Services Regions and it stops collecting data from your sources. Also, this API automatically takes steps to remove the account from Security Lake. However, Security Lake retains all of your existing settings and the resources that it created in your Amazon Web Services account in the current Amazon Web Services Region.<br>The `DeleteDataLake` operation does not delete the data that is stored in your Amazon S3 bucket, which is owned by your Amazon Web Services account. For more information, see the [Amazon Security Lake User Guide](https://docs.aws.amazon.com/security-lake/latest/userguide/disable-security-lake.html).
- HTTP: `POST /v1/datalake/delete` (success 200)
- CLI: `aws securitylake delete-data-lake`
- boto3: `delete_data_lake` (client `securitylake`)
- IAM actions: `securitylake:DeleteDataLake`
- Idempotent

Request (`DeleteDataLakeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `regions` | list<string> | body | yes |  | The list of Regions where Security Lake is enabled. |

Response (`DeleteDataLakeResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteDataLakeExceptionSubscription`

- Deletes the specified notification subscription in Amazon Security Lake for the organization you specify.
- HTTP: `DELETE /v1/datalake/exceptions/subscription` (success 200)
- CLI: `aws securitylake delete-data-lake-exception-subscription`
- boto3: `delete_data_lake_exception_subscription` (client `securitylake`)
- IAM actions: `securitylake:DeleteDataLakeExceptionSubscription`
- Idempotent

Request (`DeleteDataLakeExceptionSubscriptionRequest`):

(no members)

Response (`DeleteDataLakeExceptionSubscriptionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteDataLakeOrganizationConfiguration`

- Turns off automatic enablement of Amazon Security Lake for member accounts that are added to an organization in Organizations. Only the delegated Security Lake administrator for an organization can perform this operation. If the delegated Security Lake administrator performs this operation, new member accounts won't automatically contribute data to the data lake.
- HTTP: `POST /v1/datalake/organization/configuration/delete` (success 200)
- CLI: `aws securitylake delete-data-lake-organization-configuration`
- boto3: `delete_data_lake_organization_configuration` (client `securitylake`)
- IAM actions: `securitylake:DeleteDataLakeOrganizationConfiguration`

Request (`DeleteDataLakeOrganizationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `autoEnableNewAccount` | list<[DataLakeAutoEnableNewAccountConfiguration](shapes-1.md#datalakeautoenablenewaccountconfiguration)> | body | no | length 1.. | Turns off automatic enablement of Security Lake for member accounts that are added to an organization. |

Response (`DeleteDataLakeOrganizationConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteSubscriber`

- Deletes the subscription permission and all notification settings for accounts that are already enabled in Amazon Security Lake. When you run `DeleteSubscriber`, the subscriber will no longer consume data from Security Lake and the subscriber is removed. This operation deletes the subscriber and removes access to data in the current Amazon Web Services Region.
- HTTP: `DELETE /v1/subscribers/{subscriberId}` (success 200)
- CLI: `aws securitylake delete-subscriber`
- boto3: `delete_subscriber` (client `securitylake`)
- IAM actions: `securitylake:DeleteSubscriber`
- Idempotent

Request (`DeleteSubscriberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `subscriberId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A value created by Security Lake that uniquely identifies your `DeleteSubscriber` API request. |

Response (`DeleteSubscriberResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteSubscriberNotification`

- Deletes the specified subscription notification in Amazon Security Lake for the organization you specify.
- HTTP: `DELETE /v1/subscribers/{subscriberId}/notification` (success 200)
- CLI: `aws securitylake delete-subscriber-notification`
- boto3: `delete_subscriber_notification` (client `securitylake`)
- IAM actions: `securitylake:DeleteSubscriberNotification`
- Idempotent

Request (`DeleteSubscriberNotificationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `subscriberId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID of the Security Lake subscriber account. |

Response (`DeleteSubscriberNotificationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeregisterDataLakeDelegatedAdministrator`

- Deletes the Amazon Security Lake delegated administrator account for the organization. This API can only be called by the organization management account. The organization management account cannot be the delegated administrator account.
- HTTP: `DELETE /v1/datalake/delegate` (success 200)
- CLI: `aws securitylake deregister-data-lake-delegated-administrator`
- boto3: `deregister_data_lake_delegated_administrator` (client `securitylake`)
- IAM actions: `securitylake:DeregisterDataLakeDelegatedAdministrator`
- Idempotent

Request (`DeregisterDataLakeDelegatedAdministratorRequest`):

(no members)

Response (`DeregisterDataLakeDelegatedAdministratorResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetDataLakeExceptionSubscription`

- Retrieves the protocol and endpoint that were provided when subscribing to Amazon SNS topics for exception notifications.
- HTTP: `GET /v1/datalake/exceptions/subscription` (success 200)
- CLI: `aws securitylake get-data-lake-exception-subscription`
- boto3: `get_data_lake_exception_subscription` (client `securitylake`)
- IAM actions: `securitylake:GetDataLakeExceptionSubscription`
- Read-only

Request (`GetDataLakeExceptionSubscriptionRequest`):

(no members)

Response (`GetDataLakeExceptionSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscriptionProtocol` | string | body | pattern `^[a-z\-]*$` | The subscription protocol to which exception notifications are posted. |
| `notificationEndpoint` | string | body | pattern `^[\\\w\-_:/.@=+]*$` | The Amazon Web Services account where you receive exception notifications. |
| `exceptionTimeToLive` | long | body |  | The expiration period and time-to-live (TTL). It is the duration of time until which the exception message remains. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetDataLakeOrganizationConfiguration`

- Retrieves the configuration that will be automatically set up for accounts added to the organization after the organization has onboarded to Amazon Security Lake. This API does not take input parameters.
- HTTP: `GET /v1/datalake/organization/configuration` (success 200)
- CLI: `aws securitylake get-data-lake-organization-configuration`
- boto3: `get_data_lake_organization_configuration` (client `securitylake`)
- IAM actions: `securitylake:GetDataLakeOrganizationConfiguration`
- Read-only

Request (`GetDataLakeOrganizationConfigurationRequest`):

(no members)

Response (`GetDataLakeOrganizationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `autoEnableNewAccount` | list<[DataLakeAutoEnableNewAccountConfiguration](shapes-1.md#datalakeautoenablenewaccountconfiguration)> | body | length 1.. | The configuration used for new accounts in Security Lake. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetDataLakeSources`

- Retrieves a snapshot of the current Region, including whether Amazon Security Lake is enabled for those accounts and which sources Security Lake is collecting data from.
- HTTP: `POST /v1/datalake/sources` (success 200)
- CLI: `aws securitylake get-data-lake-sources`
- boto3: `get_data_lake_sources` (client `securitylake`)
- IAM actions: `securitylake:GetDataLakeSources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `dataLakeSources`

Request (`GetDataLakeSourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accounts` | list<string> | body | no |  | The Amazon Web Services account ID for which a static snapshot of the current Amazon Web Services Region, including enabled accounts and log sources, is retrieved. |
| `maxResults` | integer | body | no | range 1..100; model default `50` | The maximum limit of accounts for which the static snapshot of the current Region, including enabled accounts and log sources, is retrieved. |
| `nextToken` | string | body | no | length ..2048 | Lists if there are more results available. The value of nextToken is a unique pagination token for each page. Repeat the call using the returned token to retrieve the next page. Keep all other arguments unchanged.<br>Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |

Response (`GetDataLakeSourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `dataLakeArn` | string | body | length 1..1011; pattern `^arn:(aws\|aws-us-gov\|aws-cn):securitylake:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9][A-Za-z0-9_/.\-]{0,127}$` | The Amazon Resource Name (ARN) created by you to provide to the subscriber. For more information about ARNs and how to use them in policies, see the [Amazon Security Lake User Guide](https://docs.aws.amazon.com/security-lake/latest/userguide/subscriber-management.html). |
| `dataLakeSources` | list<[DataLakeSource](shapes-1.md#datalakesource)> | body |  | The list of enabled accounts and enabled sources. |
| `nextToken` | string | body | length ..2048 | Lists if there are more results available. The value of nextToken is a unique pagination token for each page. Repeat the call using the returned token to retrieve the next page. Keep all other arguments unchanged.<br>Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetSubscriber`

- Retrieves the subscription information for the specified subscription ID. You can get information about a specific subscriber.
- HTTP: `GET /v1/subscribers/{subscriberId}` (success 200)
- CLI: `aws securitylake get-subscriber`
- boto3: `get_subscriber` (client `securitylake`)
- IAM actions: `securitylake:GetSubscriber`
- Read-only

Request (`GetSubscriberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `subscriberId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A value created by Amazon Security Lake that uniquely identifies your `GetSubscriber` API request. |

Response (`GetSubscriberResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscriber` | [SubscriberResource](shapes-1.md#subscriberresource) | body |  | The subscriber information for the specified subscriber ID. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListDataLakeExceptions`

- Lists the Amazon Security Lake exceptions that you can use to find the source of problems and fix them.
- HTTP: `POST /v1/datalake/exceptions` (success 200)
- CLI: `aws securitylake list-data-lake-exceptions`
- boto3: `list_data_lake_exceptions` (client `securitylake`)
- IAM actions: `securitylake:ListDataLakeExceptions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `exceptions`
- Read-only

Request (`ListDataLakeExceptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `regions` | list<string> | body | no |  | The Amazon Web Services Regions from which exceptions are retrieved. |
| `maxResults` | integer | body | no | range 1..100; model default `50` | Lists the maximum number of failures in Security Lake. |
| `nextToken` | string | body | no | length ..2048 | Lists if there are more results available. The value of nextToken is a unique pagination token for each page. Repeat the call using the returned token to retrieve the next page. Keep all other arguments unchanged.<br>Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |

Response (`ListDataLakeExceptionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `exceptions` | list<[DataLakeException](shapes-1.md#datalakeexception)> | body |  | Lists the failures that cannot be retried. |
| `nextToken` | string | body | length ..2048 | Lists if there are more results available. The value of nextToken is a unique pagination token for each page. Repeat the call using the returned token to retrieve the next page. Keep all other arguments unchanged.<br>Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListDataLakes`

- Retrieves the Amazon Security Lake configuration object for the specified Amazon Web Services Regions. You can use this operation to determine whether Security Lake is enabled for a Region.
- HTTP: `GET /v1/datalakes` (success 200)
- CLI: `aws securitylake list-data-lakes`
- boto3: `list_data_lakes` (client `securitylake`)
- IAM actions: `securitylake:ListDataLakes`
- Read-only

Request (`ListDataLakesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `regions` | list<string> | query `regions` | no |  | The list of Regions where Security Lake is enabled. |

Response (`ListDataLakesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `dataLakes` | list<[DataLakeResource](shapes-1.md#datalakeresource)> | body |  | Retrieves the Security Lake configuration object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListLogSources`

- Retrieves the log sources.
- HTTP: `POST /v1/datalake/logsources/list` (success 200)
- CLI: `aws securitylake list-log-sources`
- boto3: `list_log_sources` (client `securitylake`)
- IAM actions: `securitylake:ListLogSources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `sources`
- Read-only

Request (`ListLogSourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accounts` | list<string> | body | no |  | The list of Amazon Web Services accounts for which log sources are displayed. |
| `regions` | list<string> | body | no |  | The list of Regions for which log sources are displayed. |
| `sources` | list<[LogSourceResource](shapes-1.md#logsourceresource)> | body | no |  | The list of sources for which log sources are displayed. |
| `maxResults` | integer | body | no | range 1..100; model default `50` | The maximum number of accounts for which the log sources are displayed. |
| `nextToken` | string | body | no | length ..2048 | If nextToken is returned, there are more results available. You can repeat the call using the returned token to retrieve the next page. |

Response (`ListLogSourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sources` | list<[LogSource](shapes-1.md#logsource)> | body |  | The list of log sources in your organization that send data to the data lake. |
| `nextToken` | string | body | length ..2048 | If nextToken is returned, there are more results available. You can repeat the call using the returned token to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListSubscribers`

- Lists all subscribers for the specific Amazon Security Lake account ID. You can retrieve a list of subscriptions associated with a specific organization or Amazon Web Services account.
- HTTP: `GET /v1/subscribers` (success 200)
- CLI: `aws securitylake list-subscribers`
- boto3: `list_subscribers` (client `securitylake`)
- IAM actions: `securitylake:ListSubscribers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `subscribers`
- Read-only

Request (`ListSubscribersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length ..2048 | If nextToken is returned, there are more results available. You can repeat the call using the returned token to retrieve the next page. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `50` | The maximum number of accounts for which the configuration is displayed. |

Response (`ListSubscribersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscribers` | list<[SubscriberResource](shapes-1.md#subscriberresource)> | body |  | The subscribers available for the specified Security Lake account ID. |
| `nextToken` | string | body | length ..2048 | If nextToken is returned, there are more results available. You can repeat the call using the returned token to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListTagsForResource`

- Retrieves the tags (keys and values) that are associated with an Amazon Security Lake resource: a subscriber, or the data lake configuration for your Amazon Web Services account in a particular Amazon Web Services Region.
- HTTP: `GET /v1/tags/{resourceArn}` (success 200)
- CLI: `aws securitylake list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `securitylake`)
- IAM actions: `securitylake:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011; pattern `^arn:(aws\|aws-us-gov\|aws-cn):securitylake:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9][A-Za-z0-9_/.\-]{0,127}$` | The Amazon Resource Name (ARN) of the Amazon Security Lake resource for which you want to retrieve the tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> | body | length 0..50 | An array of objects, one for each tag (key and value) that’s associated with the Amazon Security Lake resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `RegisterDataLakeDelegatedAdministrator`

- Designates the Amazon Security Lake delegated administrator account for the organization. This API can only be called by the organization management account. The organization management account cannot be the delegated administrator account.
- HTTP: `POST /v1/datalake/delegate` (success 200)
- CLI: `aws securitylake register-data-lake-delegated-administrator`
- boto3: `register_data_lake_delegated_administrator` (client `securitylake`)
- IAM actions: `securitylake:RegisterDataLakeDelegatedAdministrator`

Request (`RegisterDataLakeDelegatedAdministratorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | body | yes | pattern `^[\\\w\-_:/.@=+]*$` | The Amazon Web Services account ID of the Security Lake delegated administrator. |

Response (`RegisterDataLakeDelegatedAdministratorResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `TagResource`

- Adds or updates one or more tags that are associated with an Amazon Security Lake resource: a subscriber, or the data lake configuration for your Amazon Web Services account in a particular Amazon Web Services Region. A tag is a label that you can define and associate with Amazon Web Services resources. Each tag consists of a required tag key and an associated tag value. A tag key is a general label that acts as a category for a more specific tag value. A tag value acts as a descriptor for a tag key. Tags can help you identify, categorize, and manage resources in different ways, such as by owner, environment, or other criteria. For more information, see [Tagging Amazon Security Lake resources](https://docs.aws.amazon.com/security-lake/latest/userguide/tagging-resources.html) in the Amazon Security Lake User Guide.
- HTTP: `POST /v1/tags/{resourceArn}` (success 200)
- CLI: `aws securitylake tag-resource`
- boto3: `tag_resource` (client `securitylake`)
- IAM actions: `securitylake:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011; pattern `^arn:(aws\|aws-us-gov\|aws-cn):securitylake:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9][A-Za-z0-9_/.\-]{0,127}$` | The Amazon Resource Name (ARN) of the Amazon Security Lake resource to add or update the tags for. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | yes | length 0..50 | An array of objects, one for each tag (key and value) to associate with the Amazon Security Lake resource. For each tag, you must specify both a tag key and a tag value. A tag value cannot be null, but it can be an empty string. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UntagResource`

- Removes one or more tags (keys and values) from an Amazon Security Lake resource: a subscriber, or the data lake configuration for your Amazon Web Services account in a particular Amazon Web Services Region.
- HTTP: `DELETE /v1/tags/{resourceArn}` (success 200)
- CLI: `aws securitylake untag-resource`
- boto3: `untag_resource` (client `securitylake`)
- IAM actions: `securitylake:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011; pattern `^arn:(aws\|aws-us-gov\|aws-cn):securitylake:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9][A-Za-z0-9_/.\-]{0,127}$` | The Amazon Resource Name (ARN) of the Amazon Security Lake resource to remove one or more tags from. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..50 | A list of one or more tag keys. For each value in the list, specify the tag key for a tag to remove from the Amazon Security Lake resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateDataLake`

- You can use `UpdateDataLake` to specify where to store your security data, how it should be encrypted at rest and for how long. You can add a [Rollup Region](https://docs.aws.amazon.com/security-lake/latest/userguide/manage-regions.html#add-rollup-region) to consolidate data from multiple Amazon Web Services Regions, replace default encryption (SSE-S3) with [Customer Manged Key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-cmk), or specify transition and expiration actions through storage [Lifecycle management](https://docs.aws.amazon.com/security-lake/latest/userguide/lifecycle-management.html). The `UpdateDataLake` API works as an "upsert" operation that performs an insert if the specified item or record does not exist, or an update if it already exists. Security Lake securely stores your data at rest using Amazon Web Services encryption solutions. For more details, see [Data protection in Amazon Security Lake](https://docs.aws.amazon.com/security-lake/latest/userguide/data-protection.html).<br>For example, omitting the key `encryptionConfiguration` from a Region that is included in an update call that currently uses KMS will leave that Region's KMS key in place, but specifying `encryptionConfiguration: {kmsKeyId: 'S3_MANAGED_KEY'}` for that same Region will reset the key to `S3-managed`.<br>For more details about lifecycle management and how to update retention settings for one or more Regions after enabling Security Lake, see the [Amazon Security Lake User Guide](https://docs.aws.amazon.com/security-lake/latest/userguide/lifecycle-management.html).
- HTTP: `PUT /v1/datalake` (success 200)
- CLI: `aws securitylake update-data-lake`
- boto3: `update_data_lake` (client `securitylake`)
- IAM actions: `securitylake:UpdateDataLake`, `iam:PassRole`
- Idempotent

Request (`UpdateDataLakeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configurations` | list<[DataLakeConfiguration](shapes-1.md#datalakeconfiguration)> | body | yes | length 1.. | Specifies the Region or Regions that will contribute data to the rollup region. |
| `metaStoreManagerRoleArn` | string | body | no | pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) used to create and update the Glue table. This table contains partitions generated by the ingestion and normalization of Amazon Web Services log sources and custom sources. |

Response (`UpdateDataLakeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `dataLakes` | list<[DataLakeResource](shapes-1.md#datalakeresource)> | body |  | The created Security Lake configuration object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateDataLakeExceptionSubscription`

- Updates the specified notification subscription in Amazon Security Lake for the organization you specify.
- HTTP: `PUT /v1/datalake/exceptions/subscription` (success 200)
- CLI: `aws securitylake update-data-lake-exception-subscription`
- boto3: `update_data_lake_exception_subscription` (client `securitylake`)
- IAM actions: `securitylake:UpdateDataLakeExceptionSubscription`
- Idempotent

Request (`UpdateDataLakeExceptionSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `subscriptionProtocol` | string | body | yes | pattern `^[a-z\-]*$` | The subscription protocol to which exception messages are posted. |
| `notificationEndpoint` | string | body | yes | pattern `^[\\\w\-_:/.@=+]*$` | The account that is subscribed to receive exception notifications. |
| `exceptionTimeToLive` | long | body | no | range 1.. | The time-to-live (TTL) for the exception message to remain. It is the duration of time until which the exception message remains. |

Response (`UpdateDataLakeExceptionSubscriptionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateSubscriber`

- Updates an existing subscription for the given Amazon Security Lake account ID. You can update a subscriber by changing the sources that the subscriber consumes data from.
- HTTP: `PUT /v1/subscribers/{subscriberId}` (success 200)
- CLI: `aws securitylake update-subscriber`
- boto3: `update_subscriber` (client `securitylake`)
- IAM actions: `securitylake:UpdateSubscriber`
- Idempotent

Request (`UpdateSubscriberRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `subscriberId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A value created by Security Lake that uniquely identifies your subscription. |
| `subscriberIdentity` | [AwsIdentity](shapes-1.md#awsidentity) | body | no |  | The Amazon Web Services identity used to access your data. |
| `subscriberName` | string | body | no | length ..64; pattern `^[\\\w\-_:/.@=+]*$` | The name of the Security Lake account subscriber. |
| `subscriberDescription` | string | body | no | pattern `^[\\\w\s\-_:/,.@=+]*$` | The description of the Security Lake account subscriber. |
| `sources` | list<[LogSourceResource](shapes-1.md#logsourceresource)> | body | no |  | The supported Amazon Web Services services from which logs and events are collected. For the list of supported Amazon Web Services services, see the [Amazon Security Lake User Guide](https://docs.aws.amazon.com/security-lake/latest/userguide/internal-sources.html). |

Response (`UpdateSubscriberResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscriber` | [SubscriberResource](shapes-1.md#subscriberresource) | body |  | The updated subscriber information. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateSubscriberNotification`

- Updates an existing notification method for the subscription (SQS or HTTPs endpoint) or switches the notification subscription endpoint for a subscriber.
- HTTP: `PUT /v1/subscribers/{subscriberId}/notification` (success 200)
- CLI: `aws securitylake update-subscriber-notification`
- boto3: `update_subscriber_notification` (client `securitylake`)
- IAM actions: `securitylake:UpdateSubscriberNotification`, `iam:PassRole`
- Idempotent

Request (`UpdateSubscriberNotificationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `subscriberId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The subscription ID for which the subscription notification is specified. |
| `configuration` | [NotificationConfiguration](shapes-1.md#notificationconfiguration) | body | yes |  | The configuration for subscriber notification. |

Response (`UpdateSubscriberNotificationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscriberEndpoint` | string | body | pattern `^[\\\w\-_:/.@=+]*$` | The subscriber endpoint to which exception messages are posted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securitylake/service/2018-05-10/securitylake-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securitylake.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/securitylake/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/securitylake/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
