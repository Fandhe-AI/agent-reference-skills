---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dataexchange/service/2017-07-25/dataexchange-2017-07-25.json
---

# AWS Data Exchange operations (dataexchange)

## Signature / Usage

Operations of `dataexchange` (sdkId `DataExchange`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptDataGrant`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v1/data-grants/{DataGrantArn}/accept HTTP/1.1
```

## Options / Props

### `AcceptDataGrant`

- This operation accepts a data grant.
- HTTP: `POST /v1/data-grants/{DataGrantArn}/accept` (success 200)
- CLI: `aws dataexchange accept-data-grant`
- boto3: `accept_data_grant` (client `dataexchange`)
- IAM actions: `dataexchange:AcceptDataGrant`, `aws-marketplace:Subscribe`

Request (`AcceptDataGrantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataGrantArn` | string | uri | yes | pattern `^arn:aws:dataexchange:[\-a-z0-9]*:(\d{12}):data-grants\/[a-zA-Z0-9]{30,40}$` | The Amazon Resource Name (ARN) of the data grant to accept. |

Response (`AcceptDataGrantResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..256 | The name of the accepted data grant. |
| `SenderPrincipal` | string | body | pattern `^\d{12}$` | The Amazon Web Services account ID of the data grant sender. |
| `ReceiverPrincipal` | string | body | pattern `^\d{12}$` | The Amazon Web Services account ID of the data grant receiver. |
| `Description` | string | body | length 1..16384 | The description of the accepted data grant. |
| `AcceptanceState` | string | body |  | The acceptance state of the data grant. |
| `AcceptedAt` | timestamp | body |  | The timestamp of when the data grant was accepted. |
| `EndsAt` | timestamp | body |  | The timestamp of when access to the associated data set ends. |
| `GrantDistributionScope` | string | body |  | The distribution scope for the data grant. |
| `DataSetId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data set associated to the data grant. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data grant. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the accepted data grant. |
| `CreatedAt` | timestamp | body |  | The timestamp of when the data grant was created. |
| `UpdatedAt` | timestamp | body |  | The timestamp of when the data grant was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelJob`

- This operation cancels a job. Jobs can be cancelled only when they are in the WAITING state.
- HTTP: `DELETE /v1/jobs/{JobId}` (success 204)
- CLI: `aws dataexchange cancel-job`
- boto3: `cancel_job` (client `dataexchange`)
- IAM actions: `dataexchange:CancelJob`

Request (`CancelJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `JobId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a job. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDataGrant`

- This operation creates a data grant.
- HTTP: `POST /v1/data-grants` (success 201)
- CLI: `aws dataexchange create-data-grant`
- boto3: `create_data_grant` (client `dataexchange`)
- IAM actions: `dataexchange:CreateDataGrant`, `dataexchange:CreateJob`, `dataexchange:PublishDataSet`, `dataexchange:PublishToDataGrant`, `dataexchange:StartJob`, `dataexchange:TagResource`

Request (`CreateDataGrantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..256 | The name of the data grant. |
| `GrantDistributionScope` | string | body | yes |  | The distribution scope of the data grant. |
| `ReceiverPrincipal` | string | body | yes | pattern `^\d{12}$` | The Amazon Web Services account ID of the data grant receiver. |
| `SourceDataSetId` | string | body | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data set used to create the data grant. |
| `EndsAt` | timestamp | body | no |  | The timestamp of when access to the associated data set ends. |
| `Description` | string | body | no |  | The description of the data grant. |
| `Tags` | map<string, string> | body | no |  | The tags to add to the data grant. A tag is a key-value pair. |

Response (`CreateDataGrantResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..256 | The name of the data grant. |
| `SenderPrincipal` | string | body | pattern `^\d{12}$` | The Amazon Web Services account ID of the data grant sender. |
| `ReceiverPrincipal` | string | body | pattern `^\d{12}$` | The Amazon Web Services account ID of the data grant receiver. |
| `Description` | string | body | length 1..16384 | The description of the data grant. |
| `AcceptanceState` | string | body |  | The acceptance state of the data grant. |
| `AcceptedAt` | timestamp | body |  | The timestamp of when the data grant was accepted. |
| `EndsAt` | timestamp | body |  | The timestamp of when access to the associated data set ends. |
| `GrantDistributionScope` | string | body |  | The distribution scope for the data grant. |
| `DataSetId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data set associated to the data grant. |
| `SourceDataSetId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data set used to create the data grant. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data grant. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the data grant. |
| `CreatedAt` | timestamp | body |  | The timestamp of when the data grant was created. |
| `UpdatedAt` | timestamp | body |  | The timestamp of when the data grant was last updated. |
| `Tags` | map<string, string> | body |  | The tags associated to the data grant. A tag is a key-value pair. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDataSet`

- This operation creates a data set.
- HTTP: `POST /v1/data-sets` (success 201)
- CLI: `aws dataexchange create-data-set`
- boto3: `create_data_set` (client `dataexchange`)
- IAM actions: `dataexchange:CreateDataSet`, `dataexchange:TagResource`

Request (`CreateDataSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssetType` | string | body | yes |  | The type of asset that is added to a data set. |
| `Description` | string | body | yes |  | A description for the data set. This value can be up to 16,348 characters long. |
| `Name` | string | body | yes |  | The name of the data set. |
| `Tags` | map<string, string> | body | no |  | A data set tag is an optional label that you can assign to a data set when you create it. Each tag consists of a key and an optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM policies to control access to these data sets and revisions. |

Response (`CreateDataSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN for the data set. |
| `AssetType` | string | body |  | The type of asset that is added to a data set. |
| `CreatedAt` | timestamp | body |  | The date and time that the data set was created, in ISO 8601 format. |
| `Description` | string | body |  | The description for the data set. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set. |
| `Name` | string | body |  | The name of the data set. |
| `Origin` | string | body |  | A property that defines the data set as OWNED by the account (for providers) or ENTITLED to the account (for subscribers). |
| `OriginDetails` | [OriginDetails](shapes-1.md#origindetails) | body |  | If the origin of this data set is ENTITLED, includes the details for the product on AWS Marketplace. |
| `SourceId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The data set ID of the owned data set corresponding to the entitled data set being viewed. This parameter is returned when a data set owner is viewing the entitled copy of its owned data set. |
| `Tags` | map<string, string> | body |  | The tags for the data set. |
| `UpdatedAt` | timestamp | body |  | The date and time that the data set was last updated, in ISO 8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateEventAction`

- This operation creates an event action.
- HTTP: `POST /v1/event-actions` (success 201)
- CLI: `aws dataexchange create-event-action`
- boto3: `create_event_action` (client `dataexchange`)
- IAM actions: `dataexchange:CreateEventAction`, `dataexchange:TagResource`

Request (`CreateEventActionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Action` | [Action](shapes-1.md#action) | body | yes |  | What occurs after a certain event. |
| `Event` | [Event](shapes-1.md#event) | body | yes |  | What occurs to start an action. |
| `Tags` | map<string, string> | body | no |  | Key-value pairs that you can associate with the event action. |

Response (`CreateEventActionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Action` | [Action](shapes-1.md#action) | body |  | What occurs after a certain event. |
| `Arn` | string | body |  | The ARN for the event action. |
| `CreatedAt` | timestamp | body |  | The date and time that the event action was created, in ISO 8601 format. |
| `Event` | [Event](shapes-1.md#event) | body |  | What occurs to start an action. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the event action. |
| `Tags` | map<string, string> | body |  | The tags for the event action. |
| `UpdatedAt` | timestamp | body |  | The date and time that the event action was last updated, in ISO 8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateJob`

- This operation creates a job.
- HTTP: `POST /v1/jobs` (success 201)
- CLI: `aws dataexchange create-job`
- boto3: `create_job` (client `dataexchange`)
- IAM actions: `dataexchange:CreateJob`, `iam:PassRole`

Request (`CreateJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssetConfiguration` | [AssetConfiguration](shapes-1.md#assetconfiguration) | body | no |  | The configuration for the asset, including tags to be applied to assets created by the job. |
| `Details` | [RequestDetails](shapes-1.md#requestdetails) | body | yes |  | The details for the CreateJob request. |
| `Type` | string | body | yes |  | The type of job to be created. |

Response (`CreateJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN for the job. |
| `AssetConfiguration` | [AssetConfiguration](shapes-1.md#assetconfiguration) | body |  | The configuration for the asset, including tags applied to assets created by the job. |
| `CreatedAt` | timestamp | body |  | The date and time that the job was created, in ISO 8601 format. |
| `Details` | [ResponseDetails](shapes-1.md#responsedetails) | body |  | Details about the job. |
| `Errors` | list<[JobError](shapes-1.md#joberror)> | body |  | The errors associated with jobs. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the job. |
| `State` | string | body |  | The state of the job. |
| `Type` | string | body |  | The job type. |
| `UpdatedAt` | timestamp | body |  | The date and time that the job was last updated, in ISO 8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRevision`

- This operation creates a revision for a data set.
- HTTP: `POST /v1/data-sets/{DataSetId}/revisions` (success 201)
- CLI: `aws dataexchange create-revision`
- boto3: `create_revision` (client `dataexchange`)
- IAM actions: `dataexchange:CreateRevision`, `dataexchange:TagResource`

Request (`CreateRevisionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Comment` | string | body | no | length 0..16384 | An optional comment about the revision. |
| `DataSetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a data set. |
| `Tags` | map<string, string> | body | no |  | A revision tag is an optional label that you can assign to a revision when you create it. Each tag consists of a key and an optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM policies to control access to these data sets and revisions. |

Response (`CreateRevisionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN for the revision. |
| `Comment` | string | body | length 0..16384 | An optional comment about the revision. |
| `CreatedAt` | timestamp | body |  | The date and time that the revision was created, in ISO 8601 format. |
| `DataSetId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with the data set revision. |
| `Finalized` | boolean | body | model default `false` | To publish a revision to a data set in a product, the revision must first be finalized. Finalizing a revision tells AWS Data Exchange that your changes to the assets in the revision are complete. After it's in this read-only state, you can publish the revision to your products. Finalized revisions can be published through the AWS Data Exchange console or the AWS Marketplace Catalog API, using the StartChangeSet AWS Marketplace Catalog API action. When using the API, revisions are uniquely identified by their ARN. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision. |
| `SourceId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The revision ID of the owned revision corresponding to the entitled revision being viewed. This parameter is returned when a revision owner is viewing the entitled copy of its owned revision. |
| `Tags` | map<string, string> | body |  | The tags for the revision. |
| `UpdatedAt` | timestamp | body |  | The date and time that the revision was last updated, in ISO 8601 format. |
| `RevocationComment` | string | body | length 10..512 | A required comment to inform subscribers of the reason their access to the revision was revoked. |
| `Revoked` | boolean | body | model default `false` | A status indicating that subscribers' access to the revision was revoked. |
| `RevokedAt` | timestamp | body |  | The date and time that the revision was revoked, in ISO 8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAsset`

- This operation deletes an asset.
- HTTP: `DELETE /v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets/{AssetId}` (success 204)
- CLI: `aws dataexchange delete-asset`
- boto3: `delete_asset` (client `dataexchange`)
- IAM actions: `dataexchange:DeleteAsset`

Request (`DeleteAssetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for an asset. |
| `DataSetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a data set. |
| `RevisionId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a revision. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDataGrant`

- This operation deletes a data grant.
- HTTP: `DELETE /v1/data-grants/{DataGrantId}` (success 204)
- CLI: `aws dataexchange delete-data-grant`
- boto3: `delete_data_grant` (client `dataexchange`)
- IAM actions: `dataexchange:CreateJob`, `dataexchange:DeleteDataGrant`, `dataexchange:DeleteDataSet`, `dataexchange:StartJob`

Request (`DeleteDataGrantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataGrantId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$\|^arn:aws:dataexchange:[\-a-z0-9]*:(\d{12}):data-grants\/[a-zA-Z0-9]{30,40}$` | The ID of the data grant to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDataSet`

- This operation deletes a data set.
- HTTP: `DELETE /v1/data-sets/{DataSetId}` (success 204)
- CLI: `aws dataexchange delete-data-set`
- boto3: `delete_data_set` (client `dataexchange`)
- IAM actions: `dataexchange:DeleteDataSet`

Request (`DeleteDataSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a data set. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEventAction`

- This operation deletes the event action.
- HTTP: `DELETE /v1/event-actions/{EventActionId}` (success 204)
- CLI: `aws dataexchange delete-event-action`
- boto3: `delete_event_action` (client `dataexchange`)
- IAM actions: `dataexchange:DeleteEventAction`

Request (`DeleteEventActionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EventActionId` | string | uri | yes |  | The unique identifier for the event action. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRevision`

- This operation deletes a revision.
- HTTP: `DELETE /v1/data-sets/{DataSetId}/revisions/{RevisionId}` (success 204)
- CLI: `aws dataexchange delete-revision`
- boto3: `delete_revision` (client `dataexchange`)
- IAM actions: `dataexchange:DeleteRevision`

Request (`DeleteRevisionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a data set. |
| `RevisionId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a revision. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAsset`

- This operation returns information about an asset.
- HTTP: `GET /v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets/{AssetId}` (success 200)
- CLI: `aws dataexchange get-asset`
- boto3: `get_asset` (client `dataexchange`)
- IAM actions: `dataexchange:GetAsset`
- Read-only

Request (`GetAssetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for an asset. |
| `DataSetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a data set. |
| `RevisionId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a revision. |

Response (`GetAssetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN for the asset. |
| `AssetDetails` | [AssetDetails](shapes-1.md#assetdetails) | body |  | Details about the asset. |
| `AssetType` | string | body |  | The type of asset that is added to a data set. |
| `CreatedAt` | timestamp | body |  | The date and time that the asset was created, in ISO 8601 format. |
| `DataSetId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this asset. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the asset. |
| `Name` | string | body |  | The name of the asset. When importing from Amazon S3, the Amazon S3 object key is used as the asset name. When exporting to Amazon S3, the asset name is used as default target Amazon S3 object key. When importing from Amazon API Gateway API, the API name is used as the asset name. When importing from Amazon Redshift, the datashare name is used as the asset name. When importing from AWS Lake Formation, the static values of "Database(s) included in the LF-tag policy" or "Table(s) included in the LF-tag policy" are used as the asset name. |
| `RevisionId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision associated with this asset. |
| `SourceId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The asset ID of the owned asset corresponding to the entitled asset being viewed. This parameter is returned when an asset owner is viewing the entitled copy of its owned asset. |
| `Tags` | map<string, string> | body |  | The tags for the asset. |
| `UpdatedAt` | timestamp | body |  | The date and time that the asset was last updated, in ISO 8601 format. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDataGrant`

- This operation returns information about a data grant.
- HTTP: `GET /v1/data-grants/{DataGrantId}` (success 200)
- CLI: `aws dataexchange get-data-grant`
- boto3: `get_data_grant` (client `dataexchange`)
- IAM actions: `dataexchange:GetDataGrant`, `dataexchange:GetDataSet`
- Read-only

Request (`GetDataGrantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataGrantId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$\|^arn:aws:dataexchange:[\-a-z0-9]*:(\d{12}):data-grants\/[a-zA-Z0-9]{30,40}$` | The ID of the data grant. |

Response (`GetDataGrantResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..256 | The name of the data grant. |
| `SenderPrincipal` | string | body | pattern `^\d{12}$` | The Amazon Web Services account ID of the data grant sender. |
| `ReceiverPrincipal` | string | body | pattern `^\d{12}$` | The Amazon Web Services account ID of the data grant receiver. |
| `Description` | string | body | length 1..16384 | The description of the data grant. |
| `AcceptanceState` | string | body |  | The acceptance state of the data grant. |
| `AcceptedAt` | timestamp | body |  | The timestamp of when the data grant was accepted. |
| `EndsAt` | timestamp | body |  | The timestamp of when access to the associated data set ends. |
| `GrantDistributionScope` | string | body |  | The distribution scope for the data grant. |
| `DataSetId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data set associated to the data grant. |
| `SourceDataSetId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data set used to create the data grant. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data grant. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the data grant. |
| `CreatedAt` | timestamp | body |  | The timestamp of when the data grant was created. |
| `UpdatedAt` | timestamp | body |  | The timestamp of when the data grant was last updated. |
| `Tags` | map<string, string> | body |  | The tags associated to the data grant. A tag is a key-value pair. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDataSet`

- This operation returns information about a data set.
- HTTP: `GET /v1/data-sets/{DataSetId}` (success 200)
- CLI: `aws dataexchange get-data-set`
- boto3: `get_data_set` (client `dataexchange`)
- IAM actions: `dataexchange:GetDataSet`
- Read-only

Request (`GetDataSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a data set. |

Response (`GetDataSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN for the data set. |
| `AssetType` | string | body |  | The type of asset that is added to a data set. |
| `CreatedAt` | timestamp | body |  | The date and time that the data set was created, in ISO 8601 format. |
| `Description` | string | body |  | The description for the data set. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set. |
| `Name` | string | body |  | The name of the data set. |
| `Origin` | string | body |  | A property that defines the data set as OWNED by the account (for providers) or ENTITLED to the account (for subscribers). |
| `OriginDetails` | [OriginDetails](shapes-1.md#origindetails) | body |  | If the origin of this data set is ENTITLED, includes the details for the product on AWS Marketplace. |
| `SourceId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The data set ID of the owned data set corresponding to the entitled data set being viewed. This parameter is returned when a data set owner is viewing the entitled copy of its owned data set. |
| `Tags` | map<string, string> | body |  | The tags for the data set. |
| `UpdatedAt` | timestamp | body |  | The date and time that the data set was last updated, in ISO 8601 format. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEventAction`

- This operation retrieves information about an event action.
- HTTP: `GET /v1/event-actions/{EventActionId}` (success 200)
- CLI: `aws dataexchange get-event-action`
- boto3: `get_event_action` (client `dataexchange`)
- IAM actions: `dataexchange:GetEventAction`
- Read-only

Request (`GetEventActionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EventActionId` | string | uri | yes |  | The unique identifier for the event action. |

Response (`GetEventActionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Action` | [Action](shapes-1.md#action) | body |  | What occurs after a certain event. |
| `Arn` | string | body |  | The ARN for the event action. |
| `CreatedAt` | timestamp | body |  | The date and time that the event action was created, in ISO 8601 format. |
| `Event` | [Event](shapes-1.md#event) | body |  | What occurs to start an action. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the event action. |
| `Tags` | map<string, string> | body |  | The tags for the event action. |
| `UpdatedAt` | timestamp | body |  | The date and time that the event action was last updated, in ISO 8601 format. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetJob`

- This operation returns information about a job.
- HTTP: `GET /v1/jobs/{JobId}` (success 200)
- CLI: `aws dataexchange get-job`
- boto3: `get_job` (client `dataexchange`)
- IAM actions: `dataexchange:GetJob`
- Read-only

Request (`GetJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `JobId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a job. |

Response (`GetJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN for the job. |
| `AssetConfiguration` | [AssetConfiguration](shapes-1.md#assetconfiguration) | body |  | The configuration for the asset, including tags applied to assets created by the job. |
| `CreatedAt` | timestamp | body |  | The date and time that the job was created, in ISO 8601 format. |
| `Details` | [ResponseDetails](shapes-1.md#responsedetails) | body |  | Details about the job. |
| `Errors` | list<[JobError](shapes-1.md#joberror)> | body |  | The errors associated with jobs. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the job. |
| `State` | string | body |  | The state of the job. |
| `Type` | string | body |  | The job type. |
| `UpdatedAt` | timestamp | body |  | The date and time that the job was last updated, in ISO 8601 format. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetReceivedDataGrant`

- This operation returns information about a received data grant.
- HTTP: `GET /v1/received-data-grants/{DataGrantArn}` (success 200)
- CLI: `aws dataexchange get-received-data-grant`
- boto3: `get_received_data_grant` (client `dataexchange`)
- IAM actions: `dataexchange:GetDataSet`, `dataexchange:GetReceivedDataGrant`
- Read-only

Request (`GetReceivedDataGrantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataGrantArn` | string | uri | yes | pattern `^arn:aws:dataexchange:[\-a-z0-9]*:(\d{12}):data-grants\/[a-zA-Z0-9]{30,40}$` | The Amazon Resource Name (ARN) of the data grant. |

Response (`GetReceivedDataGrantResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..256 | The name of the data grant. |
| `SenderPrincipal` | string | body | pattern `^\d{12}$` | The Amazon Web Services account ID of the data grant sender. |
| `ReceiverPrincipal` | string | body | pattern `^\d{12}$` | The Amazon Web Services account ID of the data grant receiver. |
| `Description` | string | body | length 1..16384 | The description of the data grant. |
| `AcceptanceState` | string | body |  | The acceptance state of the data grant. |
| `AcceptedAt` | timestamp | body |  | The timestamp of when the data grant was accepted. |
| `EndsAt` | timestamp | body |  | The timestamp of when access to the associated data set ends. |
| `GrantDistributionScope` | string | body |  | The distribution scope for the data grant. |
| `DataSetId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data set associated to the data grant. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data grant. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the data grant. |
| `CreatedAt` | timestamp | body |  | The timestamp of when the data grant was created. |
| `UpdatedAt` | timestamp | body |  | The timestamp of when the data grant was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRevision`

- This operation returns information about a revision.
- HTTP: `GET /v1/data-sets/{DataSetId}/revisions/{RevisionId}` (success 200)
- CLI: `aws dataexchange get-revision`
- boto3: `get_revision` (client `dataexchange`)
- IAM actions: `dataexchange:GetRevision`
- Read-only

Request (`GetRevisionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a data set. |
| `RevisionId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a revision. |

Response (`GetRevisionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN for the revision. |
| `Comment` | string | body | length 0..16384 | An optional comment about the revision. |
| `CreatedAt` | timestamp | body |  | The date and time that the revision was created, in ISO 8601 format. |
| `DataSetId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with the data set revision. |
| `Finalized` | boolean | body | model default `false` | To publish a revision to a data set in a product, the revision must first be finalized. Finalizing a revision tells AWS Data Exchange that your changes to the assets in the revision are complete. After it's in this read-only state, you can publish the revision to your products. Finalized revisions can be published through the AWS Data Exchange console or the AWS Marketplace Catalog API, using the StartChangeSet AWS Marketplace Catalog API action. When using the API, revisions are uniquely identified by their ARN. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision. |
| `SourceId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The revision ID of the owned revision corresponding to the entitled revision being viewed. This parameter is returned when a revision owner is viewing the entitled copy of its owned revision. |
| `Tags` | map<string, string> | body |  | The tags for the revision. |
| `UpdatedAt` | timestamp | body |  | The date and time that the revision was last updated, in ISO 8601 format. |
| `RevocationComment` | string | body | length 10..512 | A required comment to inform subscribers of the reason their access to the revision was revoked. |
| `Revoked` | boolean | body | model default `false` | A status indicating that subscribers' access to the revision was revoked. |
| `RevokedAt` | timestamp | body |  | The date and time that the revision was revoked, in ISO 8601 format. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDataGrants`

- This operation returns information about all data grants.
- HTTP: `GET /v1/data-grants` (success 200)
- CLI: `aws dataexchange list-data-grants`
- boto3: `list_data_grants` (client `dataexchange`)
- IAM actions: `dataexchange:ListDataGrants`, `dataexchange:ListDataSets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DataGrantSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListDataGrantsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..200 | The maximum number of results to be included in the next page. |
| `NextToken` | string | query `nextToken` | no |  | The pagination token used to retrieve the next page of results for this operation. |

Response (`ListDataGrantsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataGrantSummaries` | list<[DataGrantSummaryEntry](shapes-1.md#datagrantsummaryentry)> | body |  | An object that contains a list of data grant information. |
| `NextToken` | string | body |  | The pagination token used to retrieve the next page of results for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDataSetRevisions`

- This operation lists a data set's revisions sorted by CreatedAt in descending order.
- HTTP: `GET /v1/data-sets/{DataSetId}/revisions` (success 200)
- CLI: `aws dataexchange list-data-set-revisions`
- boto3: `list_data_set_revisions` (client `dataexchange`)
- IAM actions: `dataexchange:ListDataSetRevisions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Revisions`, pageSize `MaxResults`
- Read-only

Request (`ListDataSetRevisionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a data set. |
| `MaxResults` | integer | query `maxResults` | no | range 1..200; model default `0` | The maximum number of results returned by a single call. |
| `NextToken` | string | query `nextToken` | no |  | The token value retrieved from a previous call to access the next page of results. |

Response (`ListDataSetRevisionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token value retrieved from a previous call to access the next page of results. |
| `Revisions` | list<[RevisionEntry](shapes-1.md#revisionentry)> | body |  | The asset objects listed by the request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDataSets`

- This operation lists your data sets. When listing by origin OWNED, results are sorted by CreatedAt in descending order. When listing by origin ENTITLED, there is no order.
- HTTP: `GET /v1/data-sets` (success 200)
- CLI: `aws dataexchange list-data-sets`
- boto3: `list_data_sets` (client `dataexchange`)
- IAM actions: `dataexchange:ListDataSets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DataSets`, pageSize `MaxResults`
- Read-only

Request (`ListDataSetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..200; model default `0` | The maximum number of results returned by a single call. |
| `NextToken` | string | query `nextToken` | no |  | The token value retrieved from a previous call to access the next page of results. |
| `Origin` | string | query `origin` | no |  | A property that defines the data set as OWNED by the account (for providers) or ENTITLED to the account (for subscribers). |

Response (`ListDataSetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSets` | list<[DataSetEntry](shapes-1.md#datasetentry)> | body |  | The data set objects listed by the request. |
| `NextToken` | string | body |  | The token value retrieved from a previous call to access the next page of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEventActions`

- This operation lists your event actions.
- HTTP: `GET /v1/event-actions` (success 200)
- CLI: `aws dataexchange list-event-actions`
- boto3: `list_event_actions` (client `dataexchange`)
- IAM actions: `dataexchange:ListEventActions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EventActions`, pageSize `MaxResults`
- Read-only

Request (`ListEventActionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EventSourceId` | string | query `eventSourceId` | no |  | The unique identifier for the event source. |
| `MaxResults` | integer | query `maxResults` | no | range 1..200; model default `0` | The maximum number of results returned by a single call. |
| `NextToken` | string | query `nextToken` | no |  | The token value retrieved from a previous call to access the next page of results. |

Response (`ListEventActionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EventActions` | list<[EventActionEntry](shapes-1.md#eventactionentry)> | body |  | The event action objects listed by the request. |
| `NextToken` | string | body |  | The token value retrieved from a previous call to access the next page of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListJobs`

- This operation lists your jobs sorted by CreatedAt in descending order.
- HTTP: `GET /v1/jobs` (success 200)
- CLI: `aws dataexchange list-jobs`
- boto3: `list_jobs` (client `dataexchange`)
- IAM actions: `dataexchange:ListJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Jobs`, pageSize `MaxResults`
- Read-only

Request (`ListJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSetId` | string | query `dataSetId` | no |  | The unique identifier for a data set. |
| `MaxResults` | integer | query `maxResults` | no | range 1..200; model default `0` | The maximum number of results returned by a single call. |
| `NextToken` | string | query `nextToken` | no |  | The token value retrieved from a previous call to access the next page of results. |
| `RevisionId` | string | query `revisionId` | no |  | The unique identifier for a revision. |

Response (`ListJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Jobs` | list<[JobEntry](shapes-1.md#jobentry)> | body |  | The jobs listed by the request. |
| `NextToken` | string | body |  | The token value retrieved from a previous call to access the next page of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListReceivedDataGrants`

- This operation returns information about all received data grants.
- HTTP: `GET /v1/received-data-grants` (success 200)
- CLI: `aws dataexchange list-received-data-grants`
- boto3: `list_received_data_grants` (client `dataexchange`)
- IAM actions: `dataexchange:ListDataSets`, `dataexchange:ListReceivedDataGrants`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DataGrantSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListReceivedDataGrantsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..200 | The maximum number of results to be included in the next page. |
| `NextToken` | string | query `nextToken` | no |  | The pagination token used to retrieve the next page of results for this operation. |
| `AcceptanceState` | list<string> | query `acceptanceState` | no |  | The acceptance state of the data grants to list. |

Response (`ListReceivedDataGrantsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataGrantSummaries` | list<[ReceivedDataGrantSummariesEntry](shapes-1.md#receiveddatagrantsummariesentry)> | body |  | An object that contains a list of received data grant information. |
| `NextToken` | string | body |  | The pagination token used to retrieve the next page of results for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRevisionAssets`

- This operation lists a revision's assets sorted alphabetically in descending order.
- HTTP: `GET /v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets` (success 200)
- CLI: `aws dataexchange list-revision-assets`
- boto3: `list_revision_assets` (client `dataexchange`)
- IAM actions: `dataexchange:ListRevisionAssets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Assets`, pageSize `MaxResults`
- Read-only

Request (`ListRevisionAssetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a data set. |
| `MaxResults` | integer | query `maxResults` | no | range 1..200; model default `0` | The maximum number of results returned by a single call. |
| `NextToken` | string | query `nextToken` | no |  | The token value retrieved from a previous call to access the next page of results. |
| `RevisionId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a revision. |

Response (`ListRevisionAssetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Assets` | list<[AssetEntry](shapes-1.md#assetentry)> | body |  | The asset objects listed by the request. |
| `NextToken` | string | body |  | The token value retrieved from a previous call to access the next page of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- This operation lists the tags on the resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws dataexchange list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `dataexchange`)
- IAM actions: `dataexchange:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | An Amazon Resource Name (ARN) that uniquely identifies an AWS resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | A label that consists of a customer-defined key and an optional value. |

### `RevokeRevision`

- This operation revokes subscribers' access to a revision.
- HTTP: `POST /v1/data-sets/{DataSetId}/revisions/{RevisionId}/revoke` (success 200)
- CLI: `aws dataexchange revoke-revision`
- boto3: `revoke_revision` (client `dataexchange`)
- IAM actions: `dataexchange:RevokeRevision`

Request (`RevokeRevisionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a data set. |
| `RevisionId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a revision. |
| `RevocationComment` | string | body | yes | length 10..512 | A required comment to inform subscribers of the reason their access to the revision was revoked. |

Response (`RevokeRevisionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN for the revision. |
| `Comment` | string | body | length 0..16384 | An optional comment about the revision. |
| `CreatedAt` | timestamp | body |  | The date and time that the revision was created, in ISO 8601 format. |
| `DataSetId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with the data set revision. |
| `Finalized` | boolean | body | model default `false` | To publish a revision to a data set in a product, the revision must first be finalized. Finalizing a revision tells AWS Data Exchange that changes to the assets in the revision are complete. After it's in this read-only state, you can publish the revision to your products. Finalized revisions can be published through the AWS Data Exchange console or the AWS Marketplace Catalog API, using the StartChangeSet AWS Marketplace Catalog API action. When using the API, revisions are uniquely identified by their ARN. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision. |
| `SourceId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The revision ID of the owned revision corresponding to the entitled revision being viewed. This parameter is returned when a revision owner is viewing the entitled copy of its owned revision. |
| `UpdatedAt` | timestamp | body |  | The date and time that the revision was last updated, in ISO 8601 format. |
| `RevocationComment` | string | body | length 10..512 | A required comment to inform subscribers of the reason their access to the revision was revoked. |
| `Revoked` | boolean | body | model default `false` | A status indicating that subscribers' access to the revision was revoked. |
| `RevokedAt` | timestamp | body |  | The date and time that the revision was revoked, in ISO 8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `SendApiAsset`

- This operation invokes an API Gateway API asset. The request is proxied to the provider’s API Gateway API.
- HTTP: `POST /v1` (success 200)
- CLI: `aws dataexchange send-api-asset`
- boto3: `send_api_asset` (client `dataexchange`)
- IAM actions: `dataexchange:SendApiAsset`

Request (`SendApiAssetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Body` | string | payload | no |  | The request body. |
| `QueryStringParameters` | map<string, string> | query `*` | no |  | Attach query string parameters to the end of the URI (for example, /v1/examplePath?exampleParam=exampleValue). |
| `AssetId` | string | header `x-amzn-dataexchange-asset-id` | yes |  | Asset ID value for the API request. |
| `DataSetId` | string | header `x-amzn-dataexchange-data-set-id` | yes |  | Data set ID value for the API request. |
| `RequestHeaders` | map<string, string> | headers `x-amzn-dataexchange-header-*` | no |  | Any header value prefixed with x-amzn-dataexchange-header- will have that stripped before sending the Asset API request. Use this when you want to override a header that AWS Data Exchange uses. Alternatively, you can use the header without a prefix to the HTTP request. |
| `Method` | string | header `x-amzn-dataexchange-http-method` | no |  | HTTP method value for the API request. Alternatively, you can use the appropriate verb in your request. |
| `Path` | string | header `x-amzn-dataexchange-path` | no |  | URI path value for the API request. Alternatively, you can set the URI path directly by invoking /v1/{pathValue}. |
| `RevisionId` | string | header `x-amzn-dataexchange-revision-id` | yes |  | Revision ID value for the API request. |

Response (`SendApiAssetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Body` | string | payload |  | The response body from the underlying API tracked by the API asset. |
| `ResponseHeaders` | map<string, string> | headers `*` |  | The response headers from the underlying API tracked by the API asset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `SendDataSetNotification`

- The type of event associated with the data set.
- HTTP: `POST /v1/data-sets/{DataSetId}/notification` (success 202)
- CLI: `aws dataexchange send-data-set-notification`
- boto3: `send_data_set_notification` (client `dataexchange`)
- IAM actions: `dataexchange:SendDataSetNotification`

Request (`SendDataSetNotificationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Scope` | [ScopeDetails](shapes-1.md#scopedetails) | body | no |  | Affected scope of this notification such as the underlying resources affected by the notification event. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]{1,64}$` | Idempotency key for the notification, this key allows us to deduplicate notifications that are sent in quick succession erroneously. |
| `Comment` | string | body | no | length 0..4096 | Free-form text field for providers to add information about their notifications. |
| `DataSetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | Affected data set of the notification. |
| `Details` | [NotificationDetails](shapes-1.md#notificationdetails) | body | no |  | Extra details specific to this notification type. |
| `Type` | string | body | yes |  | The type of the notification. Describing the kind of event the notification is alerting you to. |

Response (`SendDataSetNotificationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartJob`

- This operation starts a job.
- HTTP: `PATCH /v1/jobs/{JobId}` (success 202)
- CLI: `aws dataexchange start-job`
- boto3: `start_job` (client `dataexchange`)
- IAM actions: `dataexchange:CreateAsset`, `dataexchange:StartJob`, `dataexchange:TagResource`

Request (`StartJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `JobId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a job. |

Response (`StartJobResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- This operation tags a resource.
- HTTP: `POST /tags/{ResourceArn}` (success 204)
- CLI: `aws dataexchange tag-resource`
- boto3: `tag_resource` (client `dataexchange`)
- IAM actions: `dataexchange:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | An Amazon Resource Name (ARN) that uniquely identifies an AWS resource. |
| `Tags` | map<string, string> | body | yes |  | A label that consists of a customer-defined key and an optional value. |

Response: none

### `UntagResource`

- This operation removes one or more tags from a resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 204)
- CLI: `aws dataexchange untag-resource`
- boto3: `untag_resource` (client `dataexchange`)
- IAM actions: `dataexchange:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | An Amazon Resource Name (ARN) that uniquely identifies an AWS resource. |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | The key tags. |

Response: none

### `UpdateAsset`

- This operation updates an asset.
- HTTP: `PATCH /v1/data-sets/{DataSetId}/revisions/{RevisionId}/assets/{AssetId}` (success 200)
- CLI: `aws dataexchange update-asset`
- boto3: `update_asset` (client `dataexchange`)
- IAM actions: `dataexchange:UpdateAsset`

Request (`UpdateAssetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for an asset. |
| `DataSetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a data set. |
| `Name` | string | body | yes |  | The name of the asset. When importing from Amazon S3, the Amazon S3 object key is used as the asset name. When exporting to Amazon S3, the asset name is used as default target Amazon S3 object key. When importing from Amazon API Gateway API, the API name is used as the asset name. When importing from Amazon Redshift, the datashare name is used as the asset name. When importing from AWS Lake Formation, the static values of "Database(s) included in the LF-tag policy" or "Table(s) included in LF-tag policy" are used as the name. |
| `RevisionId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a revision. |

Response (`UpdateAssetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN for the asset. |
| `AssetDetails` | [AssetDetails](shapes-1.md#assetdetails) | body |  | Details about the asset. |
| `AssetType` | string | body |  | The type of asset that is added to a data set. |
| `CreatedAt` | timestamp | body |  | The date and time that the asset was created, in ISO 8601 format. |
| `DataSetId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this asset. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the asset. |
| `Name` | string | body |  | The name of the asset. When importing from Amazon S3, the Amazon S3 object key is used as the asset name. When exporting to Amazon S3, the asset name is used as default target Amazon S3 object key. When importing from Amazon API Gateway API, the API name is used as the asset name. When importing from Amazon Redshift, the datashare name is used as the asset name. When importing from AWS Lake Formation, the static values of "Database(s) included in the LF-tag policy"- or "Table(s) included in LF-tag policy" are used as the asset name. |
| `RevisionId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision associated with this asset. |
| `SourceId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The asset ID of the owned asset corresponding to the entitled asset being viewed. This parameter is returned when an asset owner is viewing the entitled copy of its owned asset. |
| `UpdatedAt` | timestamp | body |  | The date and time that the asset was last updated, in ISO 8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateDataSet`

- This operation updates a data set.
- HTTP: `PATCH /v1/data-sets/{DataSetId}` (success 200)
- CLI: `aws dataexchange update-data-set`
- boto3: `update_data_set` (client `dataexchange`)
- IAM actions: `dataexchange:UpdateDataSet`

Request (`UpdateDataSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a data set. |
| `Description` | string | body | no |  | The description for the data set. |
| `Name` | string | body | no |  | The name of the data set. |

Response (`UpdateDataSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN for the data set. |
| `AssetType` | string | body |  | The type of asset that is added to a data set. |
| `CreatedAt` | timestamp | body |  | The date and time that the data set was created, in ISO 8601 format. |
| `Description` | string | body |  | The description for the data set. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set. |
| `Name` | string | body |  | The name of the data set. |
| `Origin` | string | body |  | A property that defines the data set as OWNED by the account (for providers) or ENTITLED to the account (for subscribers). |
| `OriginDetails` | [OriginDetails](shapes-1.md#origindetails) | body |  | If the origin of this data set is ENTITLED, includes the details for the product on AWS Marketplace. |
| `SourceId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The data set ID of the owned data set corresponding to the entitled data set being viewed. This parameter is returned when a data set owner is viewing the entitled copy of its owned data set. |
| `UpdatedAt` | timestamp | body |  | The date and time that the data set was last updated, in ISO 8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateEventAction`

- This operation updates the event action.
- HTTP: `PATCH /v1/event-actions/{EventActionId}` (success 200)
- CLI: `aws dataexchange update-event-action`
- boto3: `update_event_action` (client `dataexchange`)
- IAM actions: `dataexchange:UpdateEventAction`

Request (`UpdateEventActionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Action` | [Action](shapes-1.md#action) | body | no |  | What occurs after a certain event. |
| `EventActionId` | string | uri | yes |  | The unique identifier for the event action. |

Response (`UpdateEventActionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Action` | [Action](shapes-1.md#action) | body |  | What occurs after a certain event. |
| `Arn` | string | body |  | The ARN for the event action. |
| `CreatedAt` | timestamp | body |  | The date and time that the event action was created, in ISO 8601 format. |
| `Event` | [Event](shapes-1.md#event) | body |  | What occurs to start an action. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the event action. |
| `UpdatedAt` | timestamp | body |  | The date and time that the event action was last updated, in ISO 8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRevision`

- This operation updates a revision.
- HTTP: `PATCH /v1/data-sets/{DataSetId}/revisions/{RevisionId}` (success 200)
- CLI: `aws dataexchange update-revision`
- boto3: `update_revision` (client `dataexchange`)
- IAM actions: `dataexchange:PublishDataSet`, `dataexchange:PublishToDataGrant`, `dataexchange:UpdateRevision`

Request (`UpdateRevisionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Comment` | string | body | no | length 0..16384 | An optional comment about the revision. |
| `DataSetId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a data set. |
| `Finalized` | boolean | body | no | model default `false` | Finalizing a revision tells AWS Data Exchange that your changes to the assets in the revision are complete. After it's in this read-only state, you can publish the revision to your products. |
| `RevisionId` | string | uri | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a revision. |

Response (`UpdateRevisionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN for the revision. |
| `Comment` | string | body | length 0..16384 | An optional comment about the revision. |
| `CreatedAt` | timestamp | body |  | The date and time that the revision was created, in ISO 8601 format. |
| `DataSetId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with the data set revision. |
| `Finalized` | boolean | body | model default `false` | To publish a revision to a data set in a product, the revision must first be finalized. Finalizing a revision tells AWS Data Exchange that changes to the assets in the revision are complete. After it's in this read-only state, you can publish the revision to your products. Finalized revisions can be published through the AWS Data Exchange console or the AWS Marketplace Catalog API, using the StartChangeSet AWS Marketplace Catalog API action. When using the API, revisions are uniquely identified by their ARN. |
| `Id` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision. |
| `SourceId` | string | body | pattern `^[a-zA-Z0-9]{30,40}$` | The revision ID of the owned revision corresponding to the entitled revision being viewed. This parameter is returned when a revision owner is viewing the entitled copy of its owned revision. |
| `UpdatedAt` | timestamp | body |  | The date and time that the revision was last updated, in ISO 8601 format. |
| `RevocationComment` | string | body | length 10..512 | A required comment to inform subscribers of the reason their access to the revision was revoked. |
| `Revoked` | boolean | body | model default `false` | A status indicating that subscribers' access to the revision was revoked. |
| `RevokedAt` | timestamp | body |  | The date and time that the revision was revoked, in ISO 8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dataexchange/service/2017-07-25/dataexchange-2017-07-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dataexchange.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/dataexchange/2017-07-25/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/dataexchange/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
