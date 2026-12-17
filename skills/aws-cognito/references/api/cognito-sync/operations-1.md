---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cognito-sync/service/2014-06-30/cognito-sync-2014-06-30.json
---

# Amazon Cognito Sync operations (cognito-sync)

## Signature / Usage

Operations of `cognito-sync` (sdkId `Cognito Sync`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BulkPublish`, built from the `smithy.api#http` trait; no values or body.

```http
POST /identitypools/{IdentityPoolId}/bulkpublish HTTP/1.1
```

## Options / Props

### `BulkPublish`

- Initiates a bulk publish of all existing datasets for an Identity Pool to the configured stream. Customers are limited to one successful bulk publish per 24 hours. Bulk publish is an asynchronous request, customers can see the status of the request via the GetBulkPublishDetails operation.<br>This API can only be called with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity.
- HTTP: `POST /identitypools/{IdentityPoolId}/bulkpublish` (success 200)
- CLI: `aws cognito-sync bulk-publish`
- boto3: `bulk_publish` (client `cognito-sync`)
- IAM actions: `cognito-sync:BulkPublish`

Request (`BulkPublishRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |

Response (`BulkPublishResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | body | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |

Errors: [`AlreadyStreamedException`](shapes-1.md#alreadystreamedexception), [`DuplicateRequestException`](shapes-1.md#duplicaterequestexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteDataset`

- Deletes the specific dataset. The dataset will be deleted permanently, and the action can't be undone. Datasets that this dataset was merged with will no longer report the merge. Any subsequent operation on this dataset will result in a ResourceNotFoundException.<br>This API can be called with temporary user credentials provided by Cognito Identity or with developer credentials.
- HTTP: `DELETE /identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}` (success 200)
- CLI: `aws cognito-sync delete-dataset`
- boto3: `delete_dataset` (client `cognito-sync`)
- IAM actions: `cognito-sync:DeleteDataset`

Request (`DeleteDatasetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `IdentityId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `DatasetName` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.:-]+$` | A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '\_' (underscore), '-' (dash), and '.' (dot). |

Response (`DeleteDatasetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Dataset` | [Dataset](shapes-1.md#dataset) | body |  | A collection of data for an identity pool. An identity pool can have multiple datasets. A dataset is per identity and can be general or associated with a particular entity in an application (like a saved game). Datasets are automatically created if they don't exist. Data is synced by dataset, and a dataset can hold up to 1MB of key-value pairs. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DescribeDataset`

- Gets meta data about a dataset by identity and dataset name. With Amazon Cognito Sync, each identity has access only to its own data. Thus, the credentials used to make this API call need to have access to the identity data.<br>This API can be called with temporary user credentials provided by Cognito Identity or with developer credentials. You should use Cognito Identity credentials to make this API call.
- HTTP: `GET /identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}` (success 200)
- CLI: `aws cognito-sync describe-dataset`
- boto3: `describe_dataset` (client `cognito-sync`)
- IAM actions: `cognito-sync:DescribeDataset`

Request (`DescribeDatasetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `IdentityId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `DatasetName` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.:-]+$` | A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '\_' (underscore), '-' (dash), and '.' (dot). |

Response (`DescribeDatasetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Dataset` | [Dataset](shapes-1.md#dataset) | body |  | Meta data for a collection of data for an identity. An identity can have multiple datasets. A dataset can be general or associated with a particular entity in an application (like a saved game). Datasets are automatically created if they don't exist. Data is synced by dataset, and a dataset can hold up to 1MB of key-value pairs. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DescribeIdentityPoolUsage`

- Gets usage details (for example, data storage) about a particular identity pool.<br>This API can only be called with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity.<br>\<examples> \<example> \<name>DescribeIdentityPoolUsage\</name> \<description>The following examples have been edited for readability.\</description> \<request> POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: 8dc0e749-c8cd-48bd-8520-da6be00d528b X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.DescribeIdentityPoolUsage HOST: cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T205737Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=\<credential>, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature=\<signature> { "Operation": "com.amazonaws.cognito.sync.model#DescribeIdentityPoolUsage", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID" } } \</request> \<response> 1.1 200 OK x-amzn-requestid: 8dc0e749-c8cd-48bd-8520-da6be00d528b content-type: application/json content-length: 271 date: Tue, 11 Nov 2014 20:57:37 GMT { "Output": { "\_\_type": "com.amazonaws.cognito.sync.model#DescribeIdentityPoolUsageResponse", "IdentityPoolUsage": { "DataStorage": 0, "IdentityPoolId": "IDENTITY_POOL_ID", "LastModifiedDate": 1.413231134115E9, "SyncSessionsCount": null } }, "Version": "1.0" } \</response> \</example> \</examples>
- HTTP: `GET /identitypools/{IdentityPoolId}` (success 200)
- CLI: `aws cognito-sync describe-identity-pool-usage`
- boto3: `describe_identity_pool_usage` (client `cognito-sync`)
- IAM actions: `cognito-sync:DescribeIdentityPoolUsage`

Request (`DescribeIdentityPoolUsageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |

Response (`DescribeIdentityPoolUsageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolUsage` | [IdentityPoolUsage](shapes-1.md#identitypoolusage) | body |  | Information about the usage of the identity pool. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DescribeIdentityUsage`

- Gets usage information for an identity, including number of datasets and data usage.<br>This API can be called with temporary user credentials provided by Cognito Identity or with developer credentials.<br>\<examples> \<example> \<name>DescribeIdentityUsage\</name> \<description>The following examples have been edited for readability.\</description> \<request> POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: 33f9b4e4-a177-4aad-a3bb-6edb7980b283 X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.DescribeIdentityUsage HOST: cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T215129Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=\<credential>, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature=\<signature> { "Operation": "com.amazonaws.cognito.sync.model#DescribeIdentityUsage", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID", "IdentityId": "IDENTITY_ID" } } \</request> \<response> 1.1 200 OK x-amzn-requestid: 33f9b4e4-a177-4aad-a3bb-6edb7980b283 content-type: application/json content-length: 318 date: Tue, 11 Nov 2014 21:51:29 GMT { "Output": { "\_\_type": "com.amazonaws.cognito.sync.model#DescribeIdentityUsageResponse", "IdentityUsage": { "DataStorage": 16, "DatasetCount": 1, "IdentityId": "IDENTITY_ID", "IdentityPoolId": "IDENTITY_POOL_ID", "LastModifiedDate": 1.412974081336E9 } }, "Version": "1.0" } \</response> \</example> \</examples>
- HTTP: `GET /identitypools/{IdentityPoolId}/identities/{IdentityId}` (success 200)
- CLI: `aws cognito-sync describe-identity-usage`
- boto3: `describe_identity_usage` (client `cognito-sync`)
- IAM actions: `cognito-sync:DescribeIdentityUsage`

Request (`DescribeIdentityUsageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `IdentityId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |

Response (`DescribeIdentityUsageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityUsage` | [IdentityUsage](shapes-1.md#identityusage) | body |  | Usage information for the identity. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetBulkPublishDetails`

- Get the status of the last BulkPublish operation for an identity pool.<br>This API can only be called with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity.
- HTTP: `POST /identitypools/{IdentityPoolId}/getBulkPublishDetails` (success 200)
- CLI: `aws cognito-sync get-bulk-publish-details`
- boto3: `get_bulk_publish_details` (client `cognito-sync`)
- IAM actions: `cognito-sync:GetBulkPublishDetails`

Request (`GetBulkPublishDetailsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |

Response (`GetBulkPublishDetailsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | body | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `BulkPublishStartTime` | timestamp | body |  | The date/time at which the last bulk publish was initiated. |
| `BulkPublishCompleteTime` | timestamp | body |  | If BulkPublishStatus is SUCCEEDED, the time the last bulk publish operation completed. |
| `BulkPublishStatus` | [BulkPublishStatus](shapes-1.md#bulkpublishstatus) | body |  | Status of the last bulk publish operation, valid values are:<br>NOT_STARTED - No bulk publish has been requested for this identity pool<br>IN_PROGRESS - Data is being published to the configured stream<br>SUCCEEDED - All data for the identity pool has been published to the configured stream<br>FAILED - Some portion of the data has failed to publish, check FailureMessage for the cause. |
| `FailureMessage` | string | body |  | If BulkPublishStatus is FAILED this field will contain the error message that caused the bulk publish to fail. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetCognitoEvents`

- Gets the events and the corresponding Lambda functions associated with an identity pool.<br>This API can only be called with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity.
- HTTP: `GET /identitypools/{IdentityPoolId}/events` (success 200)
- CLI: `aws cognito-sync get-cognito-events`
- boto3: `get_cognito_events` (client `cognito-sync`)
- IAM actions: `cognito-sync:GetCognitoEvents`

Request (`GetCognitoEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | The Cognito Identity Pool ID for the request |

Response (`GetCognitoEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Events` | map<string, string> | body | length 0..1 | The Cognito Events returned from the GetCognitoEvents request |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetIdentityPoolConfiguration`

- Gets the configuration settings of an identity pool.<br>This API can only be called with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity.<br>\<examples> \<example> \<name>GetIdentityPoolConfiguration\</name> \<description>The following examples have been edited for readability.\</description> \<request> POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: b1cfdd4b-f620-4fe4-be0f-02024a1d33da X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.GetIdentityPoolConfiguration HOST: cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195722Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=\<credential>, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature=\<signature> { "Operation": "com.amazonaws.cognito.sync.model#GetIdentityPoolConfiguration", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID" } } \</request> \<response> 1.1 200 OK x-amzn-requestid: b1cfdd4b-f620-4fe4-be0f-02024a1d33da date: Sat, 04 Oct 2014 19:57:22 GMT content-type: application/json content-length: 332 { "Output": { "\_\_type": "com.amazonaws.cognito.sync.model#GetIdentityPoolConfigurationResponse", "IdentityPoolId": "ID_POOL_ID", "PushSync": { "ApplicationArns": ["PLATFORMARN1", "PLATFORMARN2"], "RoleArn": "ROLEARN" } }, "Version": "1.0" } \</response> \</example> \</examples>
- HTTP: `GET /identitypools/{IdentityPoolId}/configuration` (success 200)
- CLI: `aws cognito-sync get-identity-pool-configuration`
- boto3: `get_identity_pool_configuration` (client `cognito-sync`)
- IAM actions: `cognito-sync:GetIdentityPoolConfiguration`

Request (`GetIdentityPoolConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. This is the ID of the pool for which to return a configuration. |

Response (`GetIdentityPoolConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | body | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. |
| `PushSync` | [PushSync](shapes-1.md#pushsync) | body |  | Options to apply to this identity pool for push synchronization. |
| `CognitoStreams` | [CognitoStreams](shapes-1.md#cognitostreams) | body |  | Options to apply to this identity pool for Amazon Cognito streams. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListDatasets`

- Lists datasets for an identity. With Amazon Cognito Sync, each identity has access only to its own data. Thus, the credentials used to make this API call need to have access to the identity data.<br>ListDatasets can be called with temporary user credentials provided by Cognito Identity or with developer credentials. You should use the Cognito Identity credentials to make this API call.<br>\<examples> \<example> \<name>ListDatasets\</name> \<description>The following examples have been edited for readability.\</description> \<request> POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: 15225768-209f-4078-aaed-7494ace9f2db X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListDatasets HOST: cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T215640Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=\<credential>, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature=\<signature> { "Operation": "com.amazonaws.cognito.sync.model#ListDatasets", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID", "IdentityId": "IDENTITY_ID", "MaxResults": "3" } } \</request> \<response> 1.1 200 OK x-amzn-requestid: 15225768-209f-4078-aaed-7494ace9f2db, 15225768-209f-4078-aaed-7494ace9f2db content-type: application/json content-length: 355 date: Tue, 11 Nov 2014 21:56:40 GMT { "Output": { "\_\_type": "com.amazonaws.cognito.sync.model#ListDatasetsResponse", "Count": 1, "Datasets": [ { "CreationDate": 1.412974057151E9, "DataStorage": 16, "DatasetName": "my_list", "IdentityId": "IDENTITY_ID", "LastModifiedBy": "123456789012", "LastModifiedDate": 1.412974057244E9, "NumRecords": 1 }], "NextToken": null }, "Version": "1.0" } \</response> \</example> \</examples>
- HTTP: `GET /identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets` (success 200)
- CLI: `aws cognito-sync list-datasets`
- boto3: `list_datasets` (client `cognito-sync`)
- IAM actions: `cognito-sync:ListDatasets`

Request (`ListDatasetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `IdentityId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `NextToken` | string | query `nextToken` | no |  | A pagination token for obtaining the next page of results. |
| `MaxResults` | integer | query `maxResults` | no |  | The maximum number of results to be returned. |

Response (`ListDatasetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Datasets` | list<[Dataset](shapes-1.md#dataset)> | body |  | A set of datasets. |
| `Count` | integer | body | model default `0` | Number of datasets returned. |
| `NextToken` | string | body |  | A pagination token for obtaining the next page of results. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListIdentityPoolUsage`

- Gets a list of identity pools registered with Cognito.<br>ListIdentityPoolUsage can only be called with developer credentials. You cannot make this API call with the temporary user credentials provided by Cognito Identity.<br>\<examples> \<example> \<name>ListIdentityPoolUsage\</name> \<description>The following examples have been edited for readability.\</description> \<request> POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: 9be7c425-ef05-48c0-aef3-9f0ff2fe17d3 X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListIdentityPoolUsage HOST: cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T211414Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=\<credential>, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature=\<signature> { "Operation": "com.amazonaws.cognito.sync.model#ListIdentityPoolUsage", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "MaxResults": "2" } } \</request> \<response> 1.1 200 OK x-amzn-requestid: 9be7c425-ef05-48c0-aef3-9f0ff2fe17d3 content-type: application/json content-length: 519 date: Tue, 11 Nov 2014 21:14:14 GMT { "Output": { "\_\_type": "com.amazonaws.cognito.sync.model#ListIdentityPoolUsageResponse", "Count": 2, "IdentityPoolUsages": [ { "DataStorage": 0, "IdentityPoolId": "IDENTITY_POOL_ID", "LastModifiedDate": 1.413836234607E9, "SyncSessionsCount": null }, { "DataStorage": 0, "IdentityPoolId": "IDENTITY_POOL_ID", "LastModifiedDate": 1.410892165601E9, "SyncSessionsCount": null }], "MaxResults": 2, "NextToken": "dXMtZWFzdC0xOjBjMWJhMDUyLWUwOTgtNDFmYS1hNzZlLWVhYTJjMTI1Zjg2MQ==" }, "Version": "1.0" } \</response> \</example> \</examples>
- HTTP: `GET /identitypools` (success 200)
- CLI: `aws cognito-sync list-identity-pool-usage`
- boto3: `list_identity_pool_usage` (client `cognito-sync`)
- IAM actions: `cognito-sync:ListIdentityPoolUsage`

Request (`ListIdentityPoolUsageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no |  | A pagination token for obtaining the next page of results. |
| `MaxResults` | integer | query `maxResults` | no |  | The maximum number of results to be returned. |

Response (`ListIdentityPoolUsageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolUsages` | list<[IdentityPoolUsage](shapes-1.md#identitypoolusage)> | body |  | Usage information for the identity pools. |
| `MaxResults` | integer | body | model default `0` | The maximum number of results to be returned. |
| `Count` | integer | body | model default `0` | Total number of identities for the identity pool. |
| `NextToken` | string | body |  | A pagination token for obtaining the next page of results. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListRecords`

- Gets paginated records, optionally changed after a particular sync count for a dataset and identity. With Amazon Cognito Sync, each identity has access only to its own data. Thus, the credentials used to make this API call need to have access to the identity data.<br>ListRecords can be called with temporary user credentials provided by Cognito Identity or with developer credentials. You should use Cognito Identity credentials to make this API call.<br>\<examples> \<example> \<name>ListRecords\</name> \<description>The following examples have been edited for readability.\</description> \<request> POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: b3d2e31e-d6b7-4612-8e84-c9ba288dab5d X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListRecords HOST: cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T183230Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=\<credential>, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature=\<signature> { "Operation": "com.amazonaws.cognito.sync.model#ListRecords", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID", "IdentityId": "IDENTITY_ID", "DatasetName": "newDataSet" } } \</request> \<response> 1.1 200 OK x-amzn-requestid: b3d2e31e-d6b7-4612-8e84-c9ba288dab5d content-type: application/json content-length: 623 date: Tue, 11 Nov 2014 18:32:30 GMT { "Output": { "\_\_type": "com.amazonaws.cognito.sync.model#ListRecordsResponse", "Count": 0, "DatasetDeletedAfterRequestedSyncCount": false, "DatasetExists": false, "DatasetSyncCount": 0, "LastModifiedBy": null, "MergedDatasetNames": null, "NextToken": null, "Records": [], "SyncSessionToken": "SYNC_SESSION_TOKEN" }, "Version": "1.0" } \</response> \</example> \</examples>
- HTTP: `GET /identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}/records` (success 200)
- CLI: `aws cognito-sync list-records`
- boto3: `list_records` (client `cognito-sync`)
- IAM actions: `cognito-sync:ListRecords`

Request (`ListRecordsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `IdentityId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `DatasetName` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.:-]+$` | A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '\_' (underscore), '-' (dash), and '.' (dot). |
| `LastSyncCount` | long | query `lastSyncCount` | no |  | The last server sync count for this record. |
| `NextToken` | string | query `nextToken` | no |  | A pagination token for obtaining the next page of results. |
| `MaxResults` | integer | query `maxResults` | no |  | The maximum number of results to be returned. |
| `SyncSessionToken` | string | query `syncSessionToken` | no |  | A token containing a session ID, identity ID, and expiration. |

Response (`ListRecordsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Records` | list<[Record](shapes-1.md#record)> | body |  | A list of all records. |
| `NextToken` | string | body |  | A pagination token for obtaining the next page of results. |
| `Count` | integer | body | model default `0` | Total number of records. |
| `DatasetSyncCount` | long | body |  | Server sync count for this dataset. |
| `LastModifiedBy` | string | body |  | The user/device that made the last change to this record. |
| `MergedDatasetNames` | list<string> | body |  | Names of merged datasets. |
| `DatasetExists` | boolean | body | model default `false` | Indicates whether the dataset exists. |
| `DatasetDeletedAfterRequestedSyncCount` | boolean | body | model default `false` | A boolean value specifying whether to delete the dataset locally. |
| `SyncSessionToken` | string | body |  | A token containing a session ID, identity ID, and expiration. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `RegisterDevice`

- Registers a device to receive push sync notifications.<br>This API can only be called with temporary credentials provided by Cognito Identity. You cannot call this API with developer credentials.<br>\<examples> \<example> \<name>RegisterDevice\</name> \<description>The following examples have been edited for readability.\</description> \<request> POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: 368f9200-3eca-449e-93b3-7b9c08d8e185 X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.RegisterDevice HOST: cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T194643Z X-AMZ-SECURITY-TOKEN: \<securitytoken> AUTHORIZATION: AWS4-HMAC-SHA256 Credential=\<credential>, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature=\<signature> { "Operation": "com.amazonaws.cognito.sync.model#RegisterDevice", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID", "IdentityId": "IDENTITY_ID", "Platform": "GCM", "Token": "PUSH_TOKEN" } } \</request> \<response> 1.1 200 OK x-amzn-requestid: 368f9200-3eca-449e-93b3-7b9c08d8e185 date: Sat, 04 Oct 2014 19:46:44 GMT content-type: application/json content-length: 145 { "Output": { "\_\_type": "com.amazonaws.cognito.sync.model#RegisterDeviceResponse", "DeviceId": "5cd28fbe-dd83-47ab-9f83-19093a5fb014" }, "Version": "1.0" } \</response> \</example> \</examples>
- HTTP: `POST /identitypools/{IdentityPoolId}/identity/{IdentityId}/device` (success 200)
- CLI: `aws cognito-sync register-device`
- boto3: `register_device` (client `cognito-sync`)
- IAM actions: `cognito-sync:RegisterDevice`

Request (`RegisterDeviceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. Here, the ID of the pool that the identity belongs to. |
| `IdentityId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | The unique ID for this identity. |
| `Platform` | [Platform](shapes-1.md#platform) | body | yes |  | The SNS platform type (e.g. GCM, SDM, APNS, APNS_SANDBOX). |
| `Token` | string | body | yes |  | The push token. |

Response (`RegisterDeviceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeviceId` | string | body | length 1..256 | The unique ID generated for this device by Cognito. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidConfigurationException`](shapes-1.md#invalidconfigurationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `SetCognitoEvents`

- Sets the AWS Lambda function for a given event type for an identity pool. This request only updates the key/value pair specified. Other key/values pairs are not updated. To remove a key value pair, pass a empty value for the particular key.<br>This API can only be called with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity.
- HTTP: `POST /identitypools/{IdentityPoolId}/events` (success 200)
- CLI: `aws cognito-sync set-cognito-events`
- boto3: `set_cognito_events` (client `cognito-sync`)
- IAM actions: `cognito-sync:SetCognitoEvents`

Request (`SetCognitoEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | The Cognito Identity Pool to use when configuring Cognito Events |
| `Events` | map<string, string> | body | yes | length 0..1 | The events to configure |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `SetIdentityPoolConfiguration`

- Sets the necessary configuration for push sync.<br>This API can only be called with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity.<br>\<examples> \<example> \<name>SetIdentityPoolConfiguration\</name> \<description>The following examples have been edited for readability.\</description> \<request> POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: a46db021-f5dd-45d6-af5b-7069fa4a211b X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.SetIdentityPoolConfiguration HOST: cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T200006Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=\<credential>, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature=\<signature> { "Operation": "com.amazonaws.cognito.sync.model#SetIdentityPoolConfiguration", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID", "PushSync": { "ApplicationArns": ["PLATFORMARN1", "PLATFORMARN2"], "RoleArn": "ROLEARN" } } } \</request> \<response> 1.1 200 OK x-amzn-requestid: a46db021-f5dd-45d6-af5b-7069fa4a211b date: Sat, 04 Oct 2014 20:00:06 GMT content-type: application/json content-length: 332 { "Output": { "\_\_type": "com.amazonaws.cognito.sync.model#SetIdentityPoolConfigurationResponse", "IdentityPoolId": "ID_POOL_ID", "PushSync": { "ApplicationArns": ["PLATFORMARN1", "PLATFORMARN2"], "RoleArn": "ROLEARN" } }, "Version": "1.0" } \</response> \</example> \</examples>
- HTTP: `POST /identitypools/{IdentityPoolId}/configuration` (success 200)
- CLI: `aws cognito-sync set-identity-pool-configuration`
- boto3: `set_identity_pool_configuration` (client `cognito-sync`)
- IAM actions: `cognito-sync:SetIdentityPoolConfiguration`, `iam:PassRole`

Request (`SetIdentityPoolConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. This is the ID of the pool to modify. |
| `PushSync` | [PushSync](shapes-1.md#pushsync) | body | no |  | Options to apply to this identity pool for push synchronization. |
| `CognitoStreams` | [CognitoStreams](shapes-1.md#cognitostreams) | body | no |  | Options to apply to this identity pool for Amazon Cognito streams. |

Response (`SetIdentityPoolConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | body | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. |
| `PushSync` | [PushSync](shapes-1.md#pushsync) | body |  | Options to apply to this identity pool for push synchronization. |
| `CognitoStreams` | [CognitoStreams](shapes-1.md#cognitostreams) | body |  | Options to apply to this identity pool for Amazon Cognito streams. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `SubscribeToDataset`

- Subscribes to receive notifications when a dataset is modified by another device.<br>This API can only be called with temporary credentials provided by Cognito Identity. You cannot call this API with developer credentials.<br>\<examples> \<example> \<name>SubscribeToDataset\</name> \<description>The following examples have been edited for readability.\</description> \<request> POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: 8b9932b7-201d-4418-a960-0a470e11de9f X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.SubscribeToDataset HOST: cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195350Z X-AMZ-SECURITY-TOKEN: \<securitytoken> AUTHORIZATION: AWS4-HMAC-SHA256 Credential=\<credential>, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature=\<signature> { "Operation": "com.amazonaws.cognito.sync.model#SubscribeToDataset", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID", "IdentityId": "IDENTITY_ID", "DatasetName": "Rufus", "DeviceId": "5cd28fbe-dd83-47ab-9f83-19093a5fb014" } } \</request> \<response> 1.1 200 OK x-amzn-requestid: 8b9932b7-201d-4418-a960-0a470e11de9f date: Sat, 04 Oct 2014 19:53:50 GMT content-type: application/json content-length: 99 { "Output": { "\_\_type": "com.amazonaws.cognito.sync.model#SubscribeToDatasetResponse" }, "Version": "1.0" } \</response> \</example> \</examples>
- HTTP: `POST /identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}/subscriptions/{DeviceId}` (success 200)
- CLI: `aws cognito-sync subscribe-to-dataset`
- boto3: `subscribe_to_dataset` (client `cognito-sync`)
- IAM actions: `cognito-sync:SubscribeToDataset`

Request (`SubscribeToDatasetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. The ID of the pool to which the identity belongs. |
| `IdentityId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | Unique ID for this identity. |
| `DatasetName` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.:-]+$` | The name of the dataset to subcribe to. |
| `DeviceId` | string | uri | yes | length 1..256 | The unique ID generated for this device by Cognito. |

Response (`SubscribeToDatasetResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidConfigurationException`](shapes-1.md#invalidconfigurationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UnsubscribeFromDataset`

- Unsubscribes from receiving notifications when a dataset is modified by another device.<br>This API can only be called with temporary credentials provided by Cognito Identity. You cannot call this API with developer credentials.<br>\<examples> \<example> \<name>UnsubscribeFromDataset\</name> \<description>The following examples have been edited for readability.\</description> \<request> POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZ-REQUESTSUPERTRACE: true X-AMZN-REQUESTID: 676896d6-14ca-45b1-8029-6d36b10a077e X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.UnsubscribeFromDataset HOST: cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195446Z X-AMZ-SECURITY-TOKEN: \<securitytoken> AUTHORIZATION: AWS4-HMAC-SHA256 Credential=\<credential>, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature=\<signature> { "Operation": "com.amazonaws.cognito.sync.model#UnsubscribeFromDataset", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID", "IdentityId": "IDENTITY_ID", "DatasetName": "Rufus", "DeviceId": "5cd28fbe-dd83-47ab-9f83-19093a5fb014" } } \</request> \<response> 1.1 200 OK x-amzn-requestid: 676896d6-14ca-45b1-8029-6d36b10a077e date: Sat, 04 Oct 2014 19:54:46 GMT content-type: application/json content-length: 103 { "Output": { "\_\_type": "com.amazonaws.cognito.sync.model#UnsubscribeFromDatasetResponse" }, "Version": "1.0" } \</response> \</example> \</examples>
- HTTP: `DELETE /identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}/subscriptions/{DeviceId}` (success 200)
- CLI: `aws cognito-sync unsubscribe-from-dataset`
- boto3: `unsubscribe_from_dataset` (client `cognito-sync`)
- IAM actions: `cognito-sync:UnsubscribeFromDataset`

Request (`UnsubscribeFromDatasetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. The ID of the pool to which this identity belongs. |
| `IdentityId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | Unique ID for this identity. |
| `DatasetName` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.:-]+$` | The name of the dataset from which to unsubcribe. |
| `DeviceId` | string | uri | yes | length 1..256 | The unique ID generated for this device by Cognito. |

Response (`UnsubscribeFromDatasetResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidConfigurationException`](shapes-1.md#invalidconfigurationexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateRecords`

- Posts updates to records and adds and deletes records for a dataset and user.<br>The sync count in the record patch is your last known sync count for that record. The server will reject an UpdateRecords request with a ResourceConflictException if you try to patch a record with a new value but a stale sync count.<br>For example, if the sync count on the server is 5 for a key called highScore and you try and submit a new highScore with sync count of 4, the request will be rejected. To obtain the current sync count for a record, call ListRecords. On a successful update of the record, the response returns the new sync count for that record. You should present that sync count the next time you try to update that same record. When the record does not exist, specify the sync count as 0.<br>This API can be called with temporary user credentials provided by Cognito Identity or with developer credentials.
- HTTP: `POST /identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}` (success 200)
- CLI: `aws cognito-sync update-records`
- boto3: `update_records` (client `cognito-sync`)
- IAM actions: `cognito-sync:UpdateRecords`

Request (`UpdateRecordsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityPoolId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `IdentityId` | string | uri | yes | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| `DatasetName` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9_.:-]+$` | A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '\_' (underscore), '-' (dash), and '.' (dot). |
| `DeviceId` | string | body | no | length 1..256 | The unique ID generated for this device by Cognito. |
| `RecordPatches` | list<[RecordPatch](shapes-1.md#recordpatch)> | body | no |  | A list of patch operations. |
| `SyncSessionToken` | string | body | yes |  | The SyncSessionToken returned by a previous call to ListRecords for this dataset and identity. |
| `ClientContext` | string | header `x-amz-Client-Context` | no |  | Intended to supply a device ID that will populate the lastModifiedBy field referenced in other methods. The ClientContext field is not yet implemented. |

Response (`UpdateRecordsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Records` | list<[Record](shapes-1.md#record)> | body |  | A list of records that have been updated. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidLambdaFunctionOutputException`](shapes-1.md#invalidlambdafunctionoutputexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LambdaThrottledException`](shapes-1.md#lambdathrottledexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cognito-sync/service/2014-06-30/cognito-sync-2014-06-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-sync.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cognito-sync/2014-06-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cognito-sync/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
