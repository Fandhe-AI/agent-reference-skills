---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appintegrations/service/2020-07-29/appintegrations-2020-07-29.json
---

# Amazon AppIntegrations Service data types (appintegrations)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `appintegrations`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appintegrations/service/2020-07-29/appintegrations-2020-07-29.json#L32-L44 (shape `AccessDeniedException`, lines 32-44 of the model file, verbatim):

```json
    "com.amazonaws.appintegrations#AccessDeniedException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.appintegrations#Message"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You do not have sufficient access to perform this action.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ApplicationAssociationSummary

- Kind: structure
- Summary information about the Application Association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationAssociationArn` | string | no | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the Application Association. |
| `ApplicationArn` | string | no | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the Application. |
| `ClientId` | string | no | length 1..255; pattern `.*` | The identifier for the client that is associated with the Application Association. |

### ApplicationConfig

- Kind: structure
- The configuration settings for the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactHandling` | [ContactHandling](shapes-1.md#contacthandling) | no |  | The contact handling configuration for the application. |

### ApplicationSourceConfig

- Kind: structure
- The configuration for where the application should be loaded from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExternalUrlConfig` | [ExternalUrlConfig](shapes-1.md#externalurlconfig) | no |  | The external URL source for the application. |

### ApplicationSummary

- Kind: structure
- Summary information about the Application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the Application. |
| `Id` | string | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier for the Application. |
| `Name` | string | no | length 1..255; pattern `^[a-zA-Z0-9\/\._ \-]+$` | The name of the application. |
| `Namespace` | string | no | length 1..211; pattern `^[a-zA-Z0-9\/\._\-]+$` | The namespace of the application. |
| `CreatedTime` | timestamp | no |  | The time when the application was created. |
| `LastModifiedTime` | timestamp | no |  | The time when the application was last modified. |
| `LastModifiedRegion` | string | no | length 1..25; pattern `^[a-z]{2,4}(-[a-z0-9]+){1,3}$` | The Amazon Web Services Region where the application was last modified. |
| `IsService` | boolean | no | model default `false`; deprecated: IsService has been deprecated in favor of ApplicationType | Indicates whether the application is a service. |
| `ApplicationType` | [ApplicationType](shapes-1.md#applicationtype) | no |  | The type of application. |

### ApplicationType

- Kind: enum
- \<value>The type of application\</value>

| Value | Description |
|---|---|
| `STANDARD` |  |
| `SERVICE` |  |
| `MCP_SERVER` |  |
| `A2A_SERVER` |  |

### AuthConfig

- Kind: structure
- Contains the authentication settings that Connect Customer uses to call an external application endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthType` | [AuthType](shapes-1.md#authtype) | no |  | The type of authentication that Connect Customer uses to call the external application endpoint. You must specify an authentication type for `A2A_SERVER` applications. Valid values:<br>- `API_KEY`: Connect Customer sends an API key that is stored in the Secrets Manager secret that you specify in `CredentialProviderIdentifier`.<br>- `CONNECT_JWT`: Connect Customer issues a short-lived, signed JSON Web Token (JWT). This authentication type doesn't require a stored credential. |
| `CredentialProviderIdentifier` | string | no | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The ARN of the Secrets Manager secret that stores the credentials. The secret must be accessible to Connect Customer.<br>You must specify this ARN when `AuthType` is `API_KEY`. Don't specify it when `AuthType` is `CONNECT_JWT`. |
| `AudienceOverride` | string | no | length 1..255; pattern `\S` | The value that Connect Customer uses as the audience (`aud`) claim of the JSON Web Token (JWT) that it issues. You can specify this parameter only when `AuthType` is `CONNECT_JWT`. If you don't specify it, the audience is the `AccessUrl` of the application. The value can't contain `connect.amazonaws.com`. |

### AuthType

- Kind: enum

| Value | Description |
|---|---|
| `API_KEY` |  |
| `CONNECT_JWT` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource. Verify the resource's current state and retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ContactHandling

- Kind: structure
- The contact handling configuration for the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [ContactHandlingScope](shapes-1.md#contacthandlingscope) | no |  | Indicates whether the application refreshes for each contact or refreshes only with each new browser session. |

### ContactHandlingScope

- Kind: enum

| Value | Description |
|---|---|
| `CROSS_CONTACTS` |  |
| `PER_CONTACT` |  |

### DataIntegrationAssociationSummary

- Kind: structure
- Summary information about the DataIntegration association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataIntegrationAssociationArn` | string | no | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the DataIntegration association. |
| `DataIntegrationArn` | string | no | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the DataIntegration. |
| `ClientId` | string | no | length 1..255; pattern `.*` | The identifier for the client that is associated with the DataIntegration association. |
| `DestinationURI` | string | no | length 1..1000; pattern `^((\w+\:\/\/[\w.-]+[\w/!@#+=.-]+)\|(\w+\:\/\/[\w.-]+[\w/!@#+=.-]+[\w/!@#+=.-]+[\w/!@#+=.,-]+))$` | The URI of the data destination. |
| `LastExecutionStatus` | [LastExecutionStatus](shapes-1.md#lastexecutionstatus) | no |  | The execution status of the last job. |
| `ExecutionConfiguration` | [ExecutionConfiguration](shapes-1.md#executionconfiguration) | no |  |  |

### DataIntegrationSummary

- Kind: structure
- Summary information about the DataIntegration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the DataIntegration. |
| `Name` | string | no | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The name of the DataIntegration. |
| `SourceURI` | string | no | length 1..1000; pattern `^((\w+\:\/\/[\w.-]+[\w/!@#+=.-]+)\|(\w+\:\/\/[\w.-]+[\w/!@#+=.-]+[\w/!@#+=.-]+[\w/!@#+=.,-]+))$` | The URI of the data source. |

### DuplicateResourceException

- Kind: structure (error, client, HTTP 409)
- A resource with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EventFilter

- Kind: structure
- The event filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | string | yes | length 1..256; pattern `^(aws\.(partner\/.*\|cases\|cases\-test))\|Pipe\s.[a-zA-Z0-9\/\._\-]+$\|app\-integrations\.webhooks\/[a-zA-Z0-9\-_.\/]+$` | The source of the events. |

### EventIntegration

- Kind: structure
- The event integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventIntegrationArn` | string | no | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the event integration. |
| `Name` | string | no | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The name of the event integration. |
| `Description` | string | no | length 0..1000; pattern `.*` | The event integration description. |
| `EventFilter` | [EventFilter](shapes-1.md#eventfilter) | no |  | The event integration filter. |
| `EventBridgeBus` | string | no | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The Amazon EventBridge bus for the event integration. |
| `Tags` | map<string, string> | no | length 1..200 | The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |

### EventIntegrationAssociation

- Kind: structure
- The event integration association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventIntegrationAssociationArn` | string | no | length 1..2048; pattern `^arn:aws:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) for the event integration association. |
| `EventIntegrationAssociationId` | string | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier for the event integration association. |
| `EventIntegrationName` | string | no | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The name of the event integration. |
| `ClientId` | string | no | length 1..255; pattern `.*` | The identifier for the client that is associated with the event integration. |
| `EventBridgeRuleName` | string | no | length 1..2048; pattern `^[a-zA-Z0-9\/\._\-]+$` | The name of the EventBridge rule. |
| `ClientAssociationMetadata` | map<string, string> | no |  | The metadata associated with the client. |

### ExecutionConfiguration

- Kind: structure
- The configuration for how the files should be pulled from the source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionMode` | [ExecutionMode](shapes-1.md#executionmode) | yes |  | The mode for data import/export execution. |
| `OnDemandConfiguration` | [OnDemandConfiguration](shapes-1.md#ondemandconfiguration) | no |  |  |
| `ScheduleConfiguration` | [ScheduleConfiguration](shapes-1.md#scheduleconfiguration) | no |  |  |

### ExecutionMode

- Kind: enum

| Value | Description |
|---|---|
| `ON_DEMAND` |  |
| `SCHEDULED` |  |

### ExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETED` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |

### ExternalUrlConfig

- Kind: structure
- The external URL source for the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessUrl` | string | yes | length 1..1000; pattern `^\w+\:\/\/.*$` | The URL to access the application. |
| `ApprovedOrigins` | list<string> | no | length 1..50 | Additional URLs to allow list if different than the access URL. |

### FileConfiguration

- Kind: structure
- The configuration for what files should be pulled from the source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Folders` | list<string> | yes | length 1..10 | Identifiers for the source folders to pull all files from recursively. |
| `Filters` | map<string, list<string>> | no |  | Restrictions for what files should be pulled from the source. |

### IframeConfig

- Kind: structure
- The iframe configuration for the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Allow` | list<string> | no | length 0..25 | The list of features that are allowed in the iframe. |
| `Sandbox` | list<string> | no | length 0..25 | The list of sandbox attributes for the iframe. |

### InternalServiceError

- Kind: structure (error, server, HTTP 500)
- Request processing failed due to an error or failure with the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidRequestException

- Kind: structure (error, client, HTTP 400)
- The request is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LastExecutionStatus

- Kind: structure
- The execution status of the last job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionStatus` | [ExecutionStatus](shapes-1.md#executionstatus) | no |  | The job status enum string. |
| `StatusMessage` | string | no | length 1..255; pattern `\S` | The status message of a job. |

### OnDemandConfiguration

- Kind: structure
- The start and end time for data pull from the source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | string | yes | length 1..255; pattern `\S` | The start time for data pull from the source as an Unix/epoch string in milliseconds |
| `EndTime` | string | no | length 1..255; pattern `\S` | The end time for data pull from the source as an Unix/epoch string in milliseconds |

### Publication

- Kind: structure
- The configuration of an event that the application publishes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Event` | string | yes | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+::[a-zA-Z0-9\/\._\-]+(?:\*)?$` | The name of the publication. |
| `Schema` | string | yes | length 1..10240; pattern `^.*$` | The JSON schema of the publication event. |
| `Description` | string | no | length 0..1000; pattern `.*` | The description of the publication. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceQuotaExceededException

- Kind: structure (error, client, HTTP 429)
- The allowed quota for the resource has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ScheduleConfiguration

- Kind: structure
- The name of the data and how often it should be pulled from the source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirstExecutionFrom` | string | no | length 1..255; pattern `\S` | The start date for objects to import in the first flow run as an Unix/epoch timestamp in milliseconds or in ISO-8601 format. |
| `Object` | string | no | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+$` | The name of the object to pull from the data source. |
| `ScheduleExpression` | string | yes | length 1..255; pattern `\S` | How often the data should be pulled from data source. |

### Subscription

- Kind: structure
- The configuration of an event that the application subscribes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Event` | string | yes | length 1..255; pattern `^[a-zA-Z0-9\/\._\-]+::[a-zA-Z0-9\/\._\-]+(?:\*)?$` | The name of the subscription. |
| `Description` | string | no | length 0..1000; pattern `.*` | The description of the subscription. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The throttling limit has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UnsupportedOperationException

- Kind: structure (error, client, HTTP 400)
- The operation is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appintegrations/service/2020-07-29/appintegrations-2020-07-29.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `ApplicationSummary`: `IsService` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "IsService has been deprecated in favor of ApplicationType", since "2025-12-01").

## Related

- [README](README.md)
