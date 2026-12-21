---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appintegrations/service/2020-07-29/appintegrations-2020-07-29.json
---

# Amazon AppIntegrations Service operations (appintegrations)

## Signature / Usage

Operations of `appintegrations` (sdkId `AppIntegrations`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateApplication`

- Creates and persists an Application resource.
- HTTP: `POST /applications` (success 200)
- CLI: `aws appintegrations create-application`
- boto3: `create_application` (client `appintegrations`)
- IAM actions: `app-integrations:CreateApplication`, `app-integrations:TagResource`

Request (`CreateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255; pattern `^[a-zA-Z0-9\/\._ \-]+$` | The name of the application. |
| `Namespace` | string | body | yes | length 1..211; pattern `^[a-zA-Z0-9\/\._\-]+$` | The namespace of the application. |
| `Description` | string | body | no | length 0..1000; pattern `.*` | The description of the application. |
| `ApplicationSourceConfig` | [ApplicationSourceConfig](shapes-1.md#applicationsourceconfig) | body | yes |  | The configuration for where the application should be loaded from. |
| `Subscriptions` | list<[Subscription](shapes-1.md#subscription)> | body | no | length 0..50; deprecated: Subscriptions has been replaced with Permissions | The events that the application subscribes. |
| `Publications` | list<[Publication](shapes-1.md#publication)> | body | no | length 0..50; deprecated: Publications has been replaced with Permissions | The events that the application publishes. |
| `ClientToken` | string | body | no | length 1..2048; pattern `.*` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services SDK populates this field. For more information about idempotency, see [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). |
| `Tags` | map<string, string> | body | no | length 1..200 | The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |
| `Permissions` | list<string> | body | no | length 0..150 | The configuration of events or requests that the application has access to. |
| `IsService` | boolean | body | no | model default `false`; deprecated: IsService has been deprecated in favor of ApplicationType | Indicates whether the application is a service. |
| `InitializationTimeout` | integer | body | no | range 1..600000 | The maximum time in milliseconds allowed to establish a connection with the workspace. |
| `ApplicationConfig` | [ApplicationConfig](shapes-1.md#applicationconfig) | body | no |  | The configuration settings for the application. |
| `IframeConfig` | [IframeConfig](shapes-1.md#iframeconfig) | body | no |  | The iframe configuration for the application. |
| `ApplicationType` | [ApplicationType](shapes-1.md#applicationtype) | body | no |  | The type of application. |
| `AuthConfig` | [AuthConfig](shapes-1.md#authconfig) | body | no |  | The authentication settings that Connect Customer uses when calling the external application. |

Response (`CreateApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the Application. |
| `Id` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier for the Application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DuplicateResourceException`](shapes-1.md#duplicateresourceexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceQuotaExceededException`](shapes-1.md#resourcequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `CreateApplication`, lines 1409-1426 of the model file, verbatim): To create an application

```json
          {
            "title": "To create an application",
            "documentation": "The following creates an application named My Application with access url https://example.com.",
            "input": {
              "Name": "My Application",
              "Namespace": "myapplication",
              "Description": "My first application.",
              "ApplicationSourceConfig": {
                "ExternalUrlConfig": {
                  "AccessUrl": "https://example.com"
                }
              }
            },
            "output": {
              "Id": "98542c53-e8ac-4570-9c85-c6552c8d9c5e",
              "Arn": "arn:aws:app-integrations:us-west-2:0123456789012:application/98542c53-e8ac-4570-9c85-c6552c8d9c5e"
            }
          }
```

### `CreateDataIntegration`

- Creates and persists a DataIntegration resource.<br>Note:<br>You cannot create a DataIntegration association for a DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the DataIntegration using the `CreateDataIntegration` API.
- HTTP: `POST /dataIntegrations` (success 200)
- CLI: `aws appintegrations create-data-integration`
- boto3: `create_data_integration` (client `appintegrations`)
- IAM actions: `app-integrations:CreateDataIntegration`, `app-integrations:TagResource`

Request (`CreateDataIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The name of the DataIntegration. |
| `Description` | string | body | no | length 0..1000; pattern `.*` | A description of the DataIntegration. |
| `KmsKey` | string | body | yes | length 1..255; pattern `\S` | The KMS key ARN for the DataIntegration. |
| `SourceURI` | string | body | no | length 1..1000; pattern `^((\w+\:\/\/[\w.-]+[\w/!@#+=.-]+)\|(\w+\:\/\/[\w.-]+[\w/!@#+=.-]+[\w/!@#+=.-]+[\w/!@#+=.,-]+))$` | The URI of the data source. |
| `ScheduleConfig` | [ScheduleConfiguration](shapes-1.md#scheduleconfiguration) | body | no |  | The name of the data and how often it should be pulled from the source. |
| `Tags` | map<string, string> | body | no | length 1..200 | The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |
| `ClientToken` | string | body | no | length 1..2048; pattern `.*` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services SDK populates this field. For more information about idempotency, see [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). |
| `FileConfiguration` | [FileConfiguration](shapes-1.md#fileconfiguration) | body | no |  | The configuration for what files should be pulled from the source. |
| `ObjectConfiguration` | map<string, map<string, list<string>>> | body | no |  | The configuration for what data should be pulled from the source. |

Response (`CreateDataIntegrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) |
| `Id` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier. |
| `Name` | string | body | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The name of the DataIntegration. |
| `Description` | string | body | length 0..1000; pattern `.*` | A description of the DataIntegration. |
| `KmsKey` | string | body | length 1..255; pattern `\S` | The KMS key ARN for the DataIntegration. |
| `SourceURI` | string | body | length 1..1000; pattern `^((\w+\:\/\/[\w.-]+[\w/!@#+=.-]+)\|(\w+\:\/\/[\w.-]+[\w/!@#+=.-]+[\w/!@#+=.-]+[\w/!@#+=.,-]+))$` | The URI of the data source. |
| `ScheduleConfiguration` | [ScheduleConfiguration](shapes-1.md#scheduleconfiguration) | body |  | The name of the data and how often it should be pulled from the source. |
| `Tags` | map<string, string> | body | length 1..200 | The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |
| `ClientToken` | string | body | length 1..2048; pattern `.*` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services SDK populates this field. For more information about idempotency, see [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). |
| `FileConfiguration` | [FileConfiguration](shapes-1.md#fileconfiguration) | body |  | The configuration for what files should be pulled from the source. |
| `ObjectConfiguration` | map<string, map<string, list<string>>> | body |  | The configuration for what data should be pulled from the source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DuplicateResourceException`](shapes-1.md#duplicateresourceexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceQuotaExceededException`](shapes-1.md#resourcequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateDataIntegrationAssociation`

- Creates and persists a DataIntegrationAssociation resource.
- HTTP: `POST /dataIntegrations/{DataIntegrationIdentifier}/associations` (success 200)
- CLI: `aws appintegrations create-data-integration-association`
- boto3: `create_data_integration_association` (client `appintegrations`)
- IAM actions: `app-integrations:CreateDataIntegrationAssociation`

Request (`CreateDataIntegrationAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataIntegrationIdentifier` | string | uri | yes | length 1..255; pattern `\S` | A unique identifier for the DataIntegration. |
| `ClientId` | string | body | no | length 1..255; pattern `.*` | The identifier for the client that is associated with the DataIntegration association. |
| `ObjectConfiguration` | map<string, map<string, list<string>>> | body | no |  |  |
| `DestinationURI` | string | body | no | length 1..1000; pattern `^((\w+\:\/\/[\w.-]+[\w/!@#+=.-]+)\|(\w+\:\/\/[\w.-]+[\w/!@#+=.-]+[\w/!@#+=.-]+[\w/!@#+=.,-]+))$` | The URI of the data destination. |
| `ClientAssociationMetadata` | map<string, string> | body | no |  | The mapping of metadata to be extracted from the data. |
| `ClientToken` | string | body | no | length 1..2048; pattern `.*` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services SDK populates this field. For more information about idempotency, see [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). |
| `ExecutionConfiguration` | [ExecutionConfiguration](shapes-1.md#executionconfiguration) | body | no |  | The configuration for how the files should be pulled from the source. |

Response (`CreateDataIntegrationAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataIntegrationAssociationId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier. for the DataIntegrationAssociation. |
| `DataIntegrationArn` | string | body | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) for the DataIntegration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceQuotaExceededException`](shapes-1.md#resourcequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateEventIntegration`

- Creates an EventIntegration, given a specified name, description, and a reference to an Amazon EventBridge bus in your account and a partner event source that pushes events to that bus. No objects are created in the your account, only metadata that is persisted on the EventIntegration control plane.
- HTTP: `POST /eventIntegrations` (success 200)
- CLI: `aws appintegrations create-event-integration`
- boto3: `create_event_integration` (client `appintegrations`)
- IAM actions: `app-integrations:CreateEventIntegration`, `app-integrations:TagResource`

Request (`CreateEventIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The name of the event integration. |
| `Description` | string | body | no | length 0..1000; pattern `.*` | The description of the event integration. |
| `EventFilter` | [EventFilter](shapes-1.md#eventfilter) | body | yes |  | The event filter. |
| `EventBridgeBus` | string | body | yes | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The EventBridge bus. |
| `ClientToken` | string | body | no | length 1..2048; pattern `.*` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services SDK populates this field. For more information about idempotency, see [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). |
| `Tags` | map<string, string> | body | no | length 1..200 | The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |

Response (`CreateEventIntegrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EventIntegrationArn` | string | body | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the event integration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DuplicateResourceException`](shapes-1.md#duplicateresourceexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceQuotaExceededException`](shapes-1.md#resourcequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteApplication`

- Deletes an application. If the application has associations, you must delete them first. Alternatively, use the `force` option to delete the application and remove its associations.
- HTTP: `DELETE /applications/{Arn}` (success 200)
- CLI: `aws appintegrations delete-application`
- boto3: `delete_application` (client `appintegrations`)
- IAM actions: `app-integrations:DeleteApplication`

Request (`DeleteApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length 1..2048; pattern `^(arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}\|[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})(:[\w\$]+)?$` | The Amazon Resource Name (ARN) of the Application. |
| `Force` | boolean | query `force` | no | model default `false` | Specifies whether to delete the application even if it still has application associations. If `true`, the operation removes the application and its associations. If `false` or absent, the delete fails when associations exist.<br>Important:<br>Setting this parameter to `true` permanently removes all of the application's associations. Doing so might impact other resources that rely on and reference the application. This action can't be undone. |

Response (`DeleteApplicationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

Example from the model (`smithy.api#examples` of `DeleteApplication`, lines 2069-2076 of the model file, verbatim): To delete an application

```json
          {
            "title": "To delete an application",
            "documentation": "The following deletes an application.",
            "input": {
              "Arn": "arn:aws:app-integrations:us-west-2:0123456789012:application/98542c53-e8ac-4570-9c85-c6552c8d9c5e"
            },
            "output": {}
          }
```

### `DeleteDataIntegration`

- Deletes the DataIntegration. Only DataIntegrations that don't have any DataIntegrationAssociations can be deleted. Deleting a DataIntegration also deletes the underlying Amazon AppFlow flow and service linked role.<br>Note:<br>You cannot create a DataIntegration association for a DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the DataIntegration using the [CreateDataIntegration](https://docs.aws.amazon.com/appintegrations/latest/APIReference/API_CreateDataIntegration.html) API.
- HTTP: `DELETE /dataIntegrations/{DataIntegrationIdentifier}` (success 200)
- CLI: `aws appintegrations delete-data-integration`
- boto3: `delete_data_integration` (client `appintegrations`)
- IAM actions: `app-integrations:DeleteDataIntegration`

Request (`DeleteDataIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataIntegrationIdentifier` | string | uri | yes | length 1..255; pattern `\S` | A unique identifier for the DataIntegration. |

Response (`DeleteDataIntegrationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteEventIntegration`

- Deletes the specified existing event integration. If the event integration is associated with clients, the request is rejected.
- HTTP: `DELETE /eventIntegrations/{Name}` (success 200)
- CLI: `aws appintegrations delete-event-integration`
- boto3: `delete_event_integration` (client `appintegrations`)
- IAM actions: `app-integrations:DeleteEventIntegration`

Request (`DeleteEventIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The name of the event integration. |

Response (`DeleteEventIntegrationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetApplication`

- Get an Application resource.
- HTTP: `GET /applications/{Arn}` (success 200)
- CLI: `aws appintegrations get-application`
- boto3: `get_application` (client `appintegrations`)
- IAM actions: `app-integrations:GetApplication`

Request (`GetApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length 1..2048; pattern `^(arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}\|[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})(:[\w\$]+)?$` | The Amazon Resource Name (ARN) of the Application. |

Response (`GetApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the Application. |
| `Id` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier for the Application. |
| `Name` | string | body | length 1..255; pattern `^[a-zA-Z0-9\/\._ \-]+$` | The name of the application. |
| `Namespace` | string | body | length 1..211; pattern `^[a-zA-Z0-9\/\._\-]+$` | The namespace of the application. |
| `Description` | string | body | length 0..1000; pattern `.*` | The description of the application. |
| `ApplicationSourceConfig` | [ApplicationSourceConfig](shapes-1.md#applicationsourceconfig) | body |  | The configuration for where the application should be loaded from. |
| `Subscriptions` | list<[Subscription](shapes-1.md#subscription)> | body | length 0..50; deprecated: Subscriptions has been replaced with Permissions | The events that the application subscribes. |
| `Publications` | list<[Publication](shapes-1.md#publication)> | body | length 0..50; deprecated: Publications has been replaced with Permissions | The events that the application publishes. |
| `CreatedTime` | timestamp | body |  | The created time of the Application. |
| `LastModifiedTime` | timestamp | body |  | The last modified time of the Application. |
| `LastModifiedRegion` | string | body | length 1..25; pattern `^[a-z]{2,4}(-[a-z0-9]+){1,3}$` | The Amazon Web Services Region where the application was last modified. |
| `Tags` | map<string, string> | body | length 1..200 | The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |
| `Permissions` | list<string> | body | length 0..150 | The configuration of events or requests that the application has access to. |
| `IsService` | boolean | body | model default `false`; deprecated: IsService has been deprecated in favor of ApplicationType | Indicates whether the application is a service. |
| `InitializationTimeout` | integer | body | range 1..600000 | The maximum time in milliseconds allowed to establish a connection with the workspace. |
| `ApplicationConfig` | [ApplicationConfig](shapes-1.md#applicationconfig) | body |  | The configuration settings for the application. |
| `IframeConfig` | [IframeConfig](shapes-1.md#iframeconfig) | body |  | The iframe configuration for the application. |
| `ApplicationType` | [ApplicationType](shapes-1.md#applicationtype) | body |  | The type of application. |
| `AuthConfig` | [AuthConfig](shapes-1.md#authconfig) | body |  | The authentication settings that Connect Customer uses when calling the external application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

Example from the model (`smithy.api#examples` of `GetApplication`, lines 2604-2620 of the model file, verbatim): To get an application

```json
          {
            "title": "To get an application",
            "documentation": "The following retrives an application.",
            "input": {
              "Arn": "arn:aws:app-integrations:us-west-2:0123456789012:application/98542c53-e8ac-4570-9c85-c6552c8d9c5e"
            },
            "output": {
              "Name": "My Application",
              "Namespace": "myapplication",
              "Description": "My first application.",
              "ApplicationSourceConfig": {
                "ExternalUrlConfig": {
                  "AccessUrl": "https://example.com"
                }
              }
            }
          }
```

### `GetDataIntegration`

- Returns information about the DataIntegration.<br>Note:<br>You cannot create a DataIntegration association for a DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the DataIntegration using the [CreateDataIntegration](https://docs.aws.amazon.com/appintegrations/latest/APIReference/API_CreateDataIntegration.html) API.
- HTTP: `GET /dataIntegrations/{Identifier}` (success 200)
- CLI: `aws appintegrations get-data-integration`
- boto3: `get_data_integration` (client `appintegrations`)
- IAM actions: `app-integrations:GetDataIntegration`

Request (`GetDataIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | length 1..255; pattern `\S` | A unique identifier. |

Response (`GetDataIntegrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) for the DataIntegration. |
| `Id` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier. |
| `Name` | string | body | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The name of the DataIntegration. |
| `Description` | string | body | length 0..1000; pattern `.*` | The KMS key ARN for the DataIntegration. |
| `KmsKey` | string | body | length 1..255; pattern `\S` | The KMS key ARN for the DataIntegration. |
| `SourceURI` | string | body | length 1..1000; pattern `^((\w+\:\/\/[\w.-]+[\w/!@#+=.-]+)\|(\w+\:\/\/[\w.-]+[\w/!@#+=.-]+[\w/!@#+=.-]+[\w/!@#+=.,-]+))$` | The URI of the data source. |
| `ScheduleConfiguration` | [ScheduleConfiguration](shapes-1.md#scheduleconfiguration) | body |  | The name of the data and how often it should be pulled from the source. |
| `Tags` | map<string, string> | body | length 1..200 | The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |
| `FileConfiguration` | [FileConfiguration](shapes-1.md#fileconfiguration) | body |  | The configuration for what files should be pulled from the source. |
| `ObjectConfiguration` | map<string, map<string, list<string>>> | body |  | The configuration for what data should be pulled from the source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetEventIntegration`

- Returns information about the event integration.
- HTTP: `GET /eventIntegrations/{Name}` (success 200)
- CLI: `aws appintegrations get-event-integration`
- boto3: `get_event_integration` (client `appintegrations`)
- IAM actions: `app-integrations:GetEventIntegration`

Request (`GetEventIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The name of the event integration. |

Response (`GetEventIntegrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The name of the event integration. |
| `Description` | string | body | length 0..1000; pattern `.*` | The description of the event integration. |
| `EventIntegrationArn` | string | body | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) for the event integration. |
| `EventBridgeBus` | string | body | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The EventBridge bus. |
| `EventFilter` | [EventFilter](shapes-1.md#eventfilter) | body |  | The event filter. |
| `Tags` | map<string, string> | body | length 1..200 | The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListApplicationAssociations`

- Returns a paginated list of application associations for an application.
- HTTP: `GET /applications/{ApplicationId}/associations` (success 200)
- CLI: `aws appintegrations list-application-associations`
- boto3: `list_application_associations` (client `appintegrations`)
- IAM actions: `app-integrations:ListApplicationAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ApplicationAssociations`, pageSize `MaxResults`

Request (`ListApplicationAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..2048; pattern `^(arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}\|[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})(:[\w\$]+)?$` | A unique identifier for the Application. |
| `NextToken` | string | query `nextToken` | no | length 1..1000; pattern `.*` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return per page. |

Response (`ListApplicationAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationAssociations` | list<[ApplicationAssociationSummary](shapes-1.md#applicationassociationsummary)> | body | length 1..50 | List of Application Associations for the Application. |
| `NextToken` | string | body | length 1..1000; pattern `.*` | If there are additional results, this is the token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

Example from the model (`smithy.api#examples` of `ListApplicationAssociations`, lines 3137-3153 of the model file, verbatim): To list application associations of an application

```json
          {
            "title": "To list application associations of an application",
            "documentation": "The following retrives application associations of an application",
            "input": {
              "ApplicationId": "98542c53-e8ac-4570-9c85-c6552c8d9c5e"
            },
            "output": {
              "ApplicationAssociations": [
                {
                  "ApplicationArn": "arn:aws:app-integrations:us-west-2:0123456789012:application/98542c53-e8ac-4570-9c85-c6552c8d9c5e",
                  "ApplicationAssociationArn": "arn:aws:app-integrations:us-west-2:0123456789012:application-association/98542c53-e8ac-4570-9c85-c6552c8d9c5e/461dfb57-320a-454d-9bba-bb560845ff38",
                  "ClientId": "connect.amazonaws.com"
                }
              ],
              "NextToken": "abc"
            }
          }
```

### `ListApplications`

- Lists applications in the account.
- HTTP: `GET /applications` (success 200)
- CLI: `aws appintegrations list-applications`
- boto3: `list_applications` (client `appintegrations`)
- IAM actions: `app-integrations:ListApplications`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Applications`, pageSize `MaxResults`

Request (`ListApplicationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no | length 1..1000; pattern `.*` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return per page. |
| `ApplicationType` | [ApplicationType](shapes-1.md#applicationtype) | query `applicationType` | no |  | The type of application. |

Response (`ListApplicationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Applications` | list<[ApplicationSummary](shapes-1.md#applicationsummary)> | body | length 1..50 | The Applications associated with this account. |
| `NextToken` | string | body | length 1..1000; pattern `.*` | If there are additional results, this is the token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

Example from the model (`smithy.api#examples` of `ListApplications`, lines 3243-3260 of the model file, verbatim): To list applications in the account

```json
          {
            "title": "To list applications in the account",
            "documentation": "The following lists application summary in the account.",
            "input": {
              "MaxResults": 1
            },
            "output": {
              "Applications": [
                {
                  "Id": "98542c53-e8ac-4570-9c85-c6552c8d9c5e",
                  "Arn": "arn:aws:app-integrations:us-west-2:0123456789012:application/98542c53-e8ac-4570-9c85-c6552c8d9c5e",
                  "Name": "My Application",
                  "Namespace": "myapplication"
                }
              ],
              "NextToken": "abc"
            }
          }
```

### `ListDataIntegrationAssociations`

- Returns a paginated list of DataIntegration associations in the account.<br>Note:<br>You cannot create a DataIntegration association for a DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the DataIntegration using the [CreateDataIntegration](https://docs.aws.amazon.com/appintegrations/latest/APIReference/API_CreateDataIntegration.html) API.
- HTTP: `GET /dataIntegrations/{DataIntegrationIdentifier}/associations` (success 200)
- CLI: `aws appintegrations list-data-integration-associations`
- boto3: `list_data_integration_associations` (client `appintegrations`)
- IAM actions: `app-integrations:ListDataIntegrationAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DataIntegrationAssociations`, pageSize `MaxResults`

Request (`ListDataIntegrationAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataIntegrationIdentifier` | string | uri | yes | length 1..255; pattern `\S` | A unique identifier for the DataIntegration. |
| `NextToken` | string | query `nextToken` | no | length 1..1000; pattern `.*` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return per page. |

Response (`ListDataIntegrationAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataIntegrationAssociations` | list<[DataIntegrationAssociationSummary](shapes-1.md#dataintegrationassociationsummary)> | body | length 1..50 | The Amazon Resource Name (ARN) and unique ID of the DataIntegration association. |
| `NextToken` | string | body | length 1..1000; pattern `.*` | If there are additional results, this is the token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListDataIntegrations`

- Returns a paginated list of DataIntegrations in the account.<br>Note:<br>You cannot create a DataIntegration association for a DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the DataIntegration using the [CreateDataIntegration](https://docs.aws.amazon.com/appintegrations/latest/APIReference/API_CreateDataIntegration.html) API.
- HTTP: `GET /dataIntegrations` (success 200)
- CLI: `aws appintegrations list-data-integrations`
- boto3: `list_data_integrations` (client `appintegrations`)
- IAM actions: `app-integrations:ListDataIntegrations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DataIntegrations`, pageSize `MaxResults`

Request (`ListDataIntegrationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no | length 1..1000; pattern `.*` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return per page. |

Response (`ListDataIntegrationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataIntegrations` | list<[DataIntegrationSummary](shapes-1.md#dataintegrationsummary)> | body | length 1..50 | The DataIntegrations associated with this account. |
| `NextToken` | string | body | length 1..1000; pattern `.*` | If there are additional results, this is the token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListEventIntegrationAssociations`

- Returns a paginated list of event integration associations in the account.
- HTTP: `GET /eventIntegrations/{EventIntegrationName}/associations` (success 200)
- CLI: `aws appintegrations list-event-integration-associations`
- boto3: `list_event_integration_associations` (client `appintegrations`)
- IAM actions: `app-integrations:ListEventIntegrationAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EventIntegrationAssociations`, pageSize `MaxResults`

Request (`ListEventIntegrationAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EventIntegrationName` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The name of the event integration. |
| `NextToken` | string | query `nextToken` | no | length 1..1000; pattern `.*` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return per page. |

Response (`ListEventIntegrationAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EventIntegrationAssociations` | list<[EventIntegrationAssociation](shapes-1.md#eventintegrationassociation)> | body | length 1..50 | The event integration associations. |
| `NextToken` | string | body | length 1..1000; pattern `.*` | If there are additional results, this is the token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListEventIntegrations`

- Returns a paginated list of event integrations in the account.
- HTTP: `GET /eventIntegrations` (success 200)
- CLI: `aws appintegrations list-event-integrations`
- boto3: `list_event_integrations` (client `appintegrations`)
- IAM actions: `app-integrations:ListEventIntegrations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EventIntegrations`, pageSize `MaxResults`

Request (`ListEventIntegrationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no | length 1..1000; pattern `.*` | The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return per page. |

Response (`ListEventIntegrationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EventIntegrations` | list<[EventIntegration](shapes-1.md#eventintegration)> | body | length 1..50 | The event integrations. |
| `NextToken` | string | body | length 1..1000; pattern `.*` | If there are additional results, this is the token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListTagsForResource`

- Lists the tags for the specified resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws appintegrations list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `appintegrations`)
- IAM actions: `app-integrations:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 1..200 | Information about the tags. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `TagResource`

- Adds the specified tags to the specified resource.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws appintegrations tag-resource`
- boto3: `tag_resource` (client `appintegrations`)
- IAM actions: `app-integrations:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the resource. |
| `tags` | map<string, string> | body | yes | length 1..200 | The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UntagResource`

- Removes the specified tags from the specified resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 200)
- CLI: `aws appintegrations untag-resource`
- boto3: `untag_resource` (client `appintegrations`)
- IAM actions: `app-integrations:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the resource. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..200 | The tag keys. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateApplication`

- Updates and persists an Application resource.
- HTTP: `PATCH /applications/{Arn}` (success 200)
- CLI: `aws appintegrations update-application`
- boto3: `update_application` (client `appintegrations`)
- IAM actions: `app-integrations:UpdateApplication`

Request (`UpdateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length 1..2048; pattern `^(arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}\|[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})(:[\w\$]+)?$` | The Amazon Resource Name (ARN) of the Application. |
| `Name` | string | body | no | length 1..255; pattern `^[a-zA-Z0-9\/\._ \-]+$` | The name of the application. |
| `Description` | string | body | no | length 0..1000; pattern `.*` | The description of the application. |
| `ApplicationSourceConfig` | [ApplicationSourceConfig](shapes-1.md#applicationsourceconfig) | body | no |  | The configuration for where the application should be loaded from. |
| `Subscriptions` | list<[Subscription](shapes-1.md#subscription)> | body | no | length 0..50; deprecated: Subscriptions has been replaced with Permissions | The events that the application subscribes. |
| `Publications` | list<[Publication](shapes-1.md#publication)> | body | no | length 0..50; deprecated: Publications has been replaced with Permissions | The events that the application publishes. |
| `Permissions` | list<string> | body | no | length 0..150 | The configuration of events or requests that the application has access to. |
| `IsService` | boolean | body | no | deprecated: IsService has been deprecated in favor of ApplicationType | Indicates whether the application is a service. |
| `InitializationTimeout` | integer | body | no | range 1..600000 | The maximum time in milliseconds allowed to establish a connection with the workspace. |
| `ApplicationConfig` | [ApplicationConfig](shapes-1.md#applicationconfig) | body | no |  | The configuration settings for the application. |
| `IframeConfig` | [IframeConfig](shapes-1.md#iframeconfig) | body | no |  | The iframe configuration for the application. |
| `ApplicationType` | [ApplicationType](shapes-1.md#applicationtype) | body | no |  | The type of application. |
| `AuthConfig` | [AuthConfig](shapes-1.md#authconfig) | body | no |  | The authentication settings that Connect Customer uses when calling the external application. |

Response (`UpdateApplicationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `UpdateApplication`, lines 4259-4267 of the model file, verbatim): To update an application

```json
          {
            "title": "To update an application",
            "documentation": "The following updates an existing application named with a new name.",
            "input": {
              "Arn": "arn:aws:app-integrations:us-west-2:0123456789012:application/98542c53-e8ac-4570-9c85-c6552c8d9c5e",
              "Name": "My New Application Name"
            },
            "output": {}
          }
```

### `UpdateDataIntegration`

- Updates the description of a DataIntegration.<br>Note:<br>You cannot create a DataIntegration association for a DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the DataIntegration using the [CreateDataIntegration](https://docs.aws.amazon.com/appintegrations/latest/APIReference/API_CreateDataIntegration.html) API.
- HTTP: `PATCH /dataIntegrations/{Identifier}` (success 200)
- CLI: `aws appintegrations update-data-integration`
- boto3: `update_data_integration` (client `appintegrations`)
- IAM actions: `app-integrations:UpdateDataIntegration`

Request (`UpdateDataIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | length 1..255; pattern `\S` | A unique identifier for the DataIntegration. |
| `Name` | string | body | no | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The name of the DataIntegration. |
| `Description` | string | body | no | length 0..1000; pattern `.*` | A description of the DataIntegration. |

Response (`UpdateDataIntegrationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateDataIntegrationAssociation`

- Updates and persists a DataIntegrationAssociation resource.<br>Note:<br>Updating a DataIntegrationAssociation with ExecutionConfiguration will rerun the on-demand job.
- HTTP: `PATCH /dataIntegrations/{DataIntegrationIdentifier}/associations/{DataIntegrationAssociationIdentifier}` (success 200)
- CLI: `aws appintegrations update-data-integration-association`
- boto3: `update_data_integration_association` (client `appintegrations`)
- IAM actions: `app-integrations:UpdateDataIntegrationAssociation`

Request (`UpdateDataIntegrationAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataIntegrationIdentifier` | string | uri | yes | length 1..255; pattern `\S` | A unique identifier for the DataIntegration. |
| `DataIntegrationAssociationIdentifier` | string | uri | yes | length 1..255; pattern `\S` | A unique identifier. of the DataIntegrationAssociation resource |
| `ExecutionConfiguration` | [ExecutionConfiguration](shapes-1.md#executionconfiguration) | body | yes |  | The configuration for how the files should be pulled from the source. |

Response (`UpdateDataIntegrationAssociationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateEventIntegration`

- Updates the description of an event integration.
- HTTP: `PATCH /eventIntegrations/{Name}` (success 200)
- CLI: `aws appintegrations update-event-integration`
- boto3: `update_event_integration` (client `appintegrations`)
- IAM actions: `app-integrations:UpdateEventIntegration`

Request (`UpdateEventIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The name of the event integration. |
| `Description` | string | body | no | length 0..1000; pattern `.*` | The description of the event integration. |

Response (`UpdateEventIntegrationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appintegrations/service/2020-07-29/appintegrations-2020-07-29.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateApplication`: `Subscriptions` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Subscriptions has been replaced with Permissions"); `Publications` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Publications has been replaced with Permissions"); `IsService` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "IsService has been deprecated in favor of ApplicationType", since "2025-12-01").
- Deprecated: output members of the operation `GetApplication`: `Subscriptions` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Subscriptions has been replaced with Permissions"); `Publications` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Publications has been replaced with Permissions"); `IsService` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "IsService has been deprecated in favor of ApplicationType", since "2025-12-01").
- Deprecated: input members of the operation `UpdateApplication`: `Subscriptions` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Subscriptions has been replaced with Permissions"); `Publications` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Publications has been replaced with Permissions"); `IsService` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "IsService has been deprecated in favor of ApplicationType", since "2025-12-01").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appintegrations.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/appintegrations/2020-07-29/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/appintegrations/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
