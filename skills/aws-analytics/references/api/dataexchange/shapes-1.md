---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dataexchange/service/2017-07-25/dataexchange-2017-07-25.json
---

# AWS Data Exchange data types (dataexchange)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `dataexchange`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dataexchange/service/2017-07-25/dataexchange-2017-07-25.json#L190-L203 (shape `Action`, lines 190-203 of the model file, verbatim):

```json
    "com.amazonaws.dataexchange#Action": {
      "type": "structure",
      "members": {
        "ExportRevisionToS3": {
          "target": "com.amazonaws.dataexchange#AutoExportRevisionToS3RequestDetails",
          "traits": {
            "smithy.api#documentation": "<p>Details for the export revision to Amazon S3 action.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>What occurs after a certain event.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Access to the resource is denied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | Access to the resource is denied. |

### Action

- Kind: structure
- What occurs after a certain event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportRevisionToS3` | [AutoExportRevisionToS3RequestDetails](shapes-1.md#autoexportrevisiontos3requestdetails) | no |  | Details for the export revision to Amazon S3 action. |

### ApiGatewayApiAsset

- Kind: structure
- The API Gateway API that is the asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiDescription` | string | no |  | The API description of the API asset. |
| `ApiEndpoint` | string | no |  | The API endpoint of the API asset. |
| `ApiId` | string | no |  | The unique identifier of the API asset. |
| `ApiKey` | string | no |  | The API key of the API asset. |
| `ApiName` | string | no |  | The API name of the API asset. |
| `ApiSpecificationDownloadUrl` | string | no |  | The download URL of the API specification of the API asset. |
| `ApiSpecificationDownloadUrlExpiresAt` | timestamp | no |  | The date and time that the upload URL expires, in ISO 8601 format. |
| `ProtocolType` | string | no |  | The protocol type of the API asset. |
| `Stage` | string | no |  | The stage of the API asset. |

### AssetConfiguration

- Kind: structure
- The configuration for the asset, which can include tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length ..50 | The tags to be applied to assets created by the job. |

### AssetDestinationEntry

- Kind: structure
- The destination for the asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the asset. |
| `Bucket` | string | yes |  | The Amazon S3 bucket that is the destination for the asset. |
| `Key` | string | no |  | The name of the object in Amazon S3 for the asset. |

### AssetDetails

- Kind: structure
- Details about the asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3SnapshotAsset` | [S3SnapshotAsset](shapes-1.md#s3snapshotasset) | no |  | The Amazon S3 object that is the asset. |
| `RedshiftDataShareAsset` | [RedshiftDataShareAsset](shapes-1.md#redshiftdatashareasset) | no |  | The Amazon Redshift datashare that is the asset. |
| `ApiGatewayApiAsset` | [ApiGatewayApiAsset](shapes-1.md#apigatewayapiasset) | no |  | Information about the API Gateway API asset. |
| `S3DataAccessAsset` | [S3DataAccessAsset](shapes-1.md#s3dataaccessasset) | no |  | The Amazon S3 data access that is the asset. |
| `LakeFormationDataPermissionAsset` | [LakeFormationDataPermissionAsset](shapes-1.md#lakeformationdatapermissionasset) | no |  | The AWS Lake Formation data permission that is the asset. |

### AssetEntry

- Kind: structure
- An asset in AWS Data Exchange is a piece of data (Amazon S3 object) or a means of fulfilling data (Amazon Redshift datashare or Amazon API Gateway API, AWS Lake Formation data permission, or Amazon S3 data access). The asset can be a structured data file, an image file, or some other data file that can be stored as an Amazon S3 object, an Amazon API Gateway API, or an Amazon Redshift datashare, an AWS Lake Formation data permission, or an Amazon S3 data access. When you create an import job for your files, API Gateway APIs, Amazon Redshift datashares, AWS Lake Formation data permission, or Amazon S3 data access, you create an asset in AWS Data Exchange.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The ARN for the asset. |
| `AssetDetails` | [AssetDetails](shapes-1.md#assetdetails) | yes |  | Details about the asset. |
| `AssetType` | string | yes |  | The type of asset that is added to a data set. |
| `CreatedAt` | timestamp | yes |  | The date and time that the asset was created, in ISO 8601 format. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this asset. |
| `Id` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the asset. |
| `Name` | string | yes |  | The name of the asset. When importing from Amazon S3, the Amazon S3 object key is used as the asset name. When exporting to Amazon S3, the asset name is used as default target Amazon S3 object key. When importing from Amazon API Gateway API, the API name is used as the asset name. When importing from Amazon Redshift, the datashare name is used as the asset name. When importing from AWS Lake Formation, the static values of "Database(s) included in LF-tag policy" or "Table(s) included in LF-tag policy" are used as the asset name. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision associated with this asset. |
| `SourceId` | string | no | pattern `^[a-zA-Z0-9]{30,40}$` | The asset ID of the owned asset corresponding to the entitled asset being viewed. This parameter is returned when an asset owner is viewing the entitled copy of its owned asset. |
| `UpdatedAt` | timestamp | yes |  | The date and time that the asset was last updated, in ISO 8601 format. |

### AssetSourceEntry

- Kind: structure
- The source of the assets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes |  | The Amazon S3 bucket that's part of the source of the asset. |
| `Key` | string | yes |  | The name of the object in Amazon S3 for the asset. |

### AutoExportRevisionDestinationEntry

- Kind: structure
- A revision destination is the Amazon S3 bucket folder destination to where the export will be sent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes |  | The Amazon S3 bucket that is the destination for the event action. |
| `KeyPattern` | string | no |  | A string representing the pattern for generated names of the individual assets in the revision. For more information about key patterns, see [Key patterns when exporting revisions](https://docs.aws.amazon.com/data-exchange/latest/userguide/jobs.html#revision-export-keypatterns). |

### AutoExportRevisionToS3RequestDetails

- Kind: structure
- Details of the operation to be performed by the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Encryption` | [ExportServerSideEncryption](shapes-1.md#exportserversideencryption) | no |  | Encryption configuration for the auto export job. |
| `RevisionDestination` | [AutoExportRevisionDestinationEntry](shapes-1.md#autoexportrevisiondestinationentry) | yes |  | A revision destination is the Amazon S3 bucket folder destination to where the export will be sent. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request couldn't be completed because it conflicted with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The request couldn't be completed because it conflicted with the current state of the resource. |
| `ResourceId` | string | no |  | The unique identifier for the resource with the conflict. |
| `ResourceType` | string | no |  | The type of the resource with the conflict. |

### CreateS3DataAccessFromS3BucketRequestDetails

- Kind: structure
- Details of the operation to create an Amazon S3 data access from an S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetSource` | [S3DataAccessAssetSourceEntry](shapes-1.md#s3dataaccessassetsourceentry) | yes |  | Details about the S3 data access source asset. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with the creation of this Amazon S3 data access. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for a revision. |

### CreateS3DataAccessFromS3BucketResponseDetails

- Kind: structure
- Details about the response of the operation to create an S3 data access from an S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetSource` | [S3DataAccessAssetSourceEntry](shapes-1.md#s3dataaccessassetsourceentry) | yes |  | Details about the asset source from an Amazon S3 bucket. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for this data set. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision. |

### DataGrantSummaryEntry

- Kind: structure
- Information about a data grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256 | The name of the data grant. |
| `SenderPrincipal` | string | yes | pattern `^\d{12}$` | The Amazon Web Services account ID of the data grant sender. |
| `ReceiverPrincipal` | string | yes | pattern `^\d{12}$` | The Amazon Web Services account ID of the data grant receiver. |
| `AcceptanceState` | string | yes |  | The acceptance state of the data grant. |
| `AcceptedAt` | timestamp | no |  | The timestamp of when the data grant was accepted. |
| `EndsAt` | timestamp | no |  | The timestamp of when access to the associated data set ends. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data set associated to the data grant. |
| `SourceDataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data set used to create the data grant. |
| `Id` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data grant. |
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the data grant. |
| `CreatedAt` | timestamp | yes |  | The timestamp of when the data grant was created. |
| `UpdatedAt` | timestamp | yes |  | The timestamp of when the data grant was last updated. |

### DataSetEntry

- Kind: structure
- A data set is an AWS resource with one or more revisions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The ARN for the data set. |
| `AssetType` | string | yes |  | The type of asset that is added to a data set. |
| `CreatedAt` | timestamp | yes |  | The date and time that the data set was created, in ISO 8601 format. |
| `Description` | string | yes |  | The description for the data set. |
| `Id` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set. |
| `Name` | string | yes |  | The name of the data set. |
| `Origin` | string | yes |  | A property that defines the data set as OWNED by the account (for providers) or ENTITLED to the account (for subscribers). |
| `OriginDetails` | [OriginDetails](shapes-1.md#origindetails) | no |  | If the origin of this data set is ENTITLED, includes the details for the product on AWS Marketplace. |
| `SourceId` | string | no | pattern `^[a-zA-Z0-9]{30,40}$` | The data set ID of the owned data set corresponding to the entitled data set being viewed. This parameter is returned when a data set owner is viewing the entitled copy of its owned data set. |
| `UpdatedAt` | timestamp | yes |  | The date and time that the data set was last updated, in ISO 8601 format. |

### DataUpdateRequestDetails

- Kind: structure
- Extra details specific to a data update type notification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataUpdatedAt` | timestamp | no |  | A datetime in the past when the data was updated. This typically means that the underlying resource supporting the data set was updated. |

### DatabaseLFTagPolicy

- Kind: structure
- The LF-tag policy for database resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | list<[LFTag](shapes-1.md#lftag)> | yes |  | A list of LF-tag conditions that apply to database resources. |

### DatabaseLFTagPolicyAndPermissions

- Kind: structure
- The LF-tag policy and permissions for database resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | list<[LFTag](shapes-1.md#lftag)> | yes |  | A list of LF-tag conditions that apply to database resources. |
| `Permissions` | list<string> | yes |  | The permissions granted to subscribers on database resources. |

### DeprecationRequestDetails

- Kind: structure
- Extra details specific to a deprecation type notification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeprecationAt` | timestamp | yes |  | A datetime in the future when the data set will be deprecated. |

### Details

- Kind: structure
- Information about the job error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImportAssetFromSignedUrlJobErrorDetails` | [ImportAssetFromSignedUrlJobErrorDetails](shapes-1.md#importassetfromsignedurljoberrordetails) | no |  | Information about the job error. |
| `ImportAssetsFromS3JobErrorDetails` | list<[AssetSourceEntry](shapes-1.md#assetsourceentry)> | no |  | Details about the job error. |

### Event

- Kind: structure
- What occurs to start an action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RevisionPublished` | [RevisionPublished](shapes-1.md#revisionpublished) | no |  | What occurs to start the revision publish action. |

### EventActionEntry

- Kind: structure
- An event action is an object that defines the relationship between a specific event and an automated action that will be taken on behalf of the customer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [Action](shapes-1.md#action) | yes |  | What occurs after a certain event. |
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) for the event action. |
| `CreatedAt` | timestamp | yes |  | The date and time that the event action was created, in ISO 8601 format. |
| `Event` | [Event](shapes-1.md#event) | yes |  | What occurs to start an action. |
| `Id` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the event action. |
| `UpdatedAt` | timestamp | yes |  | The date and time that the event action was last updated, in ISO 8601 format. |

### ExportAssetToSignedUrlRequestDetails

- Kind: structure
- Details of the operation to be performed by the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the asset that is exported to a signed URL. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this export job. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision associated with this export request. |

### ExportAssetToSignedUrlResponseDetails

- Kind: structure
- The details of the export to signed URL response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the asset associated with this export job. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this export job. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision associated with this export response. |
| `SignedUrl` | string | no |  | The signed URL for the export request. |
| `SignedUrlExpiresAt` | timestamp | no |  | The date and time that the signed URL expires, in ISO 8601 format. |

### ExportAssetsToS3RequestDetails

- Kind: structure
- Details of the operation to be performed by the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetDestinations` | list<[AssetDestinationEntry](shapes-1.md#assetdestinationentry)> | yes |  | The destination for the asset. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this export job. |
| `Encryption` | [ExportServerSideEncryption](shapes-1.md#exportserversideencryption) | no |  | Encryption configuration for the export job. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision associated with this export request. |

### ExportAssetsToS3ResponseDetails

- Kind: structure
- Details about the export to Amazon S3 response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetDestinations` | list<[AssetDestinationEntry](shapes-1.md#assetdestinationentry)> | yes |  | The destination in Amazon S3 where the asset is exported. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this export job. |
| `Encryption` | [ExportServerSideEncryption](shapes-1.md#exportserversideencryption) | no |  | Encryption configuration of the export job. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision associated with this export response. |

### ExportRevisionsToS3RequestDetails

- Kind: structure
- Details of the operation to be performed by the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this export job. |
| `Encryption` | [ExportServerSideEncryption](shapes-1.md#exportserversideencryption) | no |  | Encryption configuration for the export job. |
| `RevisionDestinations` | list<[RevisionDestinationEntry](shapes-1.md#revisiondestinationentry)> | yes |  | The destination for the revision. |

### ExportRevisionsToS3ResponseDetails

- Kind: structure
- Details about the export revisions to Amazon S3 response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this export job. |
| `Encryption` | [ExportServerSideEncryption](shapes-1.md#exportserversideencryption) | no |  | Encryption configuration of the export job. |
| `RevisionDestinations` | list<[RevisionDestinationEntry](shapes-1.md#revisiondestinationentry)> | yes |  | The destination in Amazon S3 where the revision is exported. |
| `EventActionArn` | string | no |  | The Amazon Resource Name (ARN) of the event action. |

### ExportServerSideEncryption

- Kind: structure
- Encryption configuration of the export job. Includes the encryption type in addition to the AWS KMS key. The KMS key is only necessary if you chose the KMS encryption type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyArn` | string | no |  | The Amazon Resource Name (ARN) of the AWS KMS key you want to use to encrypt the Amazon S3 objects. This parameter is required if you choose aws:kms as an encryption type. |
| `Type` | string | yes |  | The type of server side encryption used for encrypting the objects in Amazon S3. |

### ImportAssetFromApiGatewayApiRequestDetails

- Kind: structure
- The request details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiDescription` | string | no |  | The API description. Markdown supported. |
| `ApiId` | string | yes |  | The API Gateway API ID. |
| `ApiKey` | string | no |  | The API Gateway API key. |
| `ApiName` | string | yes |  | The API name. |
| `ApiSpecificationMd5Hash` | string | yes | length 24..24; pattern `^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==\|[A-Za-z0-9+/]{3}=)?$` | The Base64-encoded MD5 hash of the OpenAPI 3.0 JSON API specification file. It is used to ensure the integrity of the file. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The data set ID. |
| `ProtocolType` | string | yes |  | The protocol type. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The revision ID. |
| `Stage` | string | yes |  | The API stage. |

### ImportAssetFromApiGatewayApiResponseDetails

- Kind: structure
- The response details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiDescription` | string | no |  | The API description. |
| `ApiId` | string | yes |  | The API ID. |
| `ApiKey` | string | no |  | The API key. |
| `ApiName` | string | yes |  | The API name. |
| `ApiSpecificationMd5Hash` | string | yes | length 24..24; pattern `^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==\|[A-Za-z0-9+/]{3}=)?$` | The Base64-encoded Md5 hash for the API asset, used to ensure the integrity of the API at that location. |
| `ApiSpecificationUploadUrl` | string | yes |  | The upload URL of the API specification. |
| `ApiSpecificationUploadUrlExpiresAt` | timestamp | yes |  | The date and time that the upload URL expires, in ISO 8601 format. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The data set ID. |
| `ProtocolType` | string | yes |  | The protocol type. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The revision ID. |
| `Stage` | string | yes |  | The API stage. |

### ImportAssetFromSignedUrlJobErrorDetails

- Kind: structure
- Details about the job error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetName` | string | yes |  | Details about the job error. |

### ImportAssetFromSignedUrlRequestDetails

- Kind: structure
- Details of the operation to be performed by the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetName` | string | yes |  | The name of the asset. When importing from Amazon S3, the Amazon S3 object key is used as the asset name. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this import job. |
| `Md5Hash` | string | yes | length 24..24; pattern `^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==\|[A-Za-z0-9+/]{3}=)?$` | The Base64-encoded Md5 hash for the asset, used to ensure the integrity of the file at that location. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision associated with this import request. |

### ImportAssetFromSignedUrlResponseDetails

- Kind: structure
- The details in the response for an import request, including the signed URL and other information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetName` | string | yes |  | The name for the asset associated with this import job. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this import job. |
| `Md5Hash` | string | no | length 24..24; pattern `^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==\|[A-Za-z0-9+/]{3}=)?$` | The Base64-encoded Md5 hash for the asset, used to ensure the integrity of the file at that location. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision associated with this import response. |
| `SignedUrl` | string | no |  | The signed URL. |
| `SignedUrlExpiresAt` | timestamp | no |  | The time and date at which the signed URL expires, in ISO 8601 format. |

### ImportAssetsFromLakeFormationTagPolicyRequestDetails

- Kind: structure
- Details about the assets imported from an AWS Lake Formation tag policy request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 12..12; pattern `/^[\d]{12}$/` | The identifier for the AWS Glue Data Catalog. |
| `Database` | [DatabaseLFTagPolicyAndPermissions](shapes-1.md#databaselftagpolicyandpermissions) | no |  | A structure for the database object. |
| `Table` | [TableLFTagPolicyAndPermissions](shapes-1.md#tablelftagpolicyandpermissions) | no |  | A structure for the table object. |
| `RoleArn` | string | yes | pattern `^arn:aws:iam::(\d{12}):role\/.+$` | The IAM role's ARN that allows AWS Data Exchange to assume the role and grant and revoke permissions of subscribers to AWS Lake Formation data permissions. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this import job. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision associated with this import job. |

### ImportAssetsFromLakeFormationTagPolicyResponseDetails

- Kind: structure
- Details from an import AWS Lake Formation tag policy job response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 12..12; pattern `/^[\d]{12}$/` | The identifier for the AWS Glue Data Catalog. |
| `Database` | [DatabaseLFTagPolicyAndPermissions](shapes-1.md#databaselftagpolicyandpermissions) | no |  | A structure for the database object. |
| `Table` | [TableLFTagPolicyAndPermissions](shapes-1.md#tablelftagpolicyandpermissions) | no |  | A structure for the table object. |
| `RoleArn` | string | yes | pattern `^arn:aws:iam::(\d{12}):role\/.+$` | The IAM role's ARN that allows AWS Data Exchange to assume the role and grant and revoke permissions to AWS Lake Formation data permissions. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this import job. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision associated with this import job. |

### ImportAssetsFromRedshiftDataSharesRequestDetails

- Kind: structure
- Details from an import from Amazon Redshift datashare request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetSources` | list<[RedshiftDataShareAssetSourceEntry](shapes-1.md#redshiftdatashareassetsourceentry)> | yes |  | A list of Amazon Redshift datashare assets. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this import job. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision associated with this import job. |

### ImportAssetsFromRedshiftDataSharesResponseDetails

- Kind: structure
- Details from an import from Amazon Redshift datashare response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetSources` | list<[RedshiftDataShareAssetSourceEntry](shapes-1.md#redshiftdatashareassetsourceentry)> | yes |  | A list of Amazon Redshift datashare asset sources. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this import job. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision associated with this import job. |

### ImportAssetsFromS3RequestDetails

- Kind: structure
- Details of the operation to be performed by the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetSources` | list<[AssetSourceEntry](shapes-1.md#assetsourceentry)> | yes |  | Is a list of Amazon S3 bucket and object key pairs. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this import job. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision associated with this import request. |

### ImportAssetsFromS3ResponseDetails

- Kind: structure
- Details from an import from Amazon S3 response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetSources` | list<[AssetSourceEntry](shapes-1.md#assetsourceentry)> | yes |  | Is a list of Amazon S3 bucket and object key pairs. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with this import job. |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision associated with this import response. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An exception occurred with the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The message identifying the service exception that occurred. |

### JobEntry

- Kind: structure
- AWS Data Exchange Jobs are asynchronous import or export operations used to create or copy assets. A data set owner can both import and export as they see fit. Someone with an entitlement to a data set can only export. Jobs are deleted 90 days after they are created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The ARN for the job. |
| `AssetConfiguration` | [AssetConfiguration](shapes-1.md#assetconfiguration) | no |  | The configuration for the asset, including tags applied to assets created by the job. |
| `CreatedAt` | timestamp | yes |  | The date and time that the job was created, in ISO 8601 format. |
| `Details` | [ResponseDetails](shapes-1.md#responsedetails) | yes |  | Details of the operation to be performed by the job, such as export destination details or import source details. |
| `Errors` | list<[JobError](shapes-1.md#joberror)> | no |  | Errors for jobs. |
| `Id` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the job. |
| `State` | string | yes |  | The state of the job. |
| `Type` | string | yes |  | The job type. |
| `UpdatedAt` | timestamp | yes |  | The date and time that the job was last updated, in ISO 8601 format. |

### JobError

- Kind: structure
- An error that occurred with the job request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | yes |  | The code for the job error. |
| `Details` | [Details](shapes-1.md#details) | no |  | The details about the job error. |
| `LimitName` | string | no |  | The name of the limit that was reached. |
| `LimitValue` | double | no | model default `0` | The value of the exceeded limit. |
| `Message` | string | yes |  | The message related to the job error. |
| `ResourceId` | string | no |  | The unique identifier for the resource related to the error. |
| `ResourceType` | string | no |  | The type of resource related to the error. |

### KmsKeyToGrant

- Kind: structure
- The Amazon Resource Name (ARN) of the AWS KMS key used to encrypt the shared S3 objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyArn` | string | yes | length 1..2048 | The AWS KMS CMK (Key Management System Customer Managed Key) used to encrypt S3 objects in the shared S3 Bucket. AWS Data exchange will create a KMS grant for each subscriber to allow them to access and decrypt their entitled data that is encrypted using this KMS key specified. |

### LFResourceDetails

- Kind: structure
- Details about the AWS Lake Formation resource (Table or Database) included in the AWS Lake Formation data permission.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Database` | [DatabaseLFTagPolicy](shapes-1.md#databaselftagpolicy) | no |  | Details about the database resource included in the AWS Lake Formation data permission. |
| `Table` | [TableLFTagPolicy](shapes-1.md#tablelftagpolicy) | no |  | Details about the table resource included in the AWS Lake Formation data permission. |

### LFTag

- Kind: structure
- A structure that allows an LF-admin to grant permissions on certain conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagKey` | string | yes |  | The key name for the LF-tag. |
| `TagValues` | list<string> | yes |  | A list of LF-tag values. |

### LFTagPolicyDetails

- Kind: structure
- Details about the LF-tag policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 12..12; pattern `/^[\d]{12}$/` | The identifier for the AWS Glue Data Catalog. |
| `ResourceType` | string | yes |  | The resource type for which the LF-tag policy applies. |
| `ResourceDetails` | [LFResourceDetails](shapes-1.md#lfresourcedetails) | yes |  | Details for the Lake Formation Resources included in the LF-tag policy. |

### LakeFormationDataPermissionAsset

- Kind: structure
- The AWS Lake Formation data permission asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LakeFormationDataPermissionDetails` | [LakeFormationDataPermissionDetails](shapes-1.md#lakeformationdatapermissiondetails) | yes |  | Details about the AWS Lake Formation data permission. |
| `LakeFormationDataPermissionType` | string | yes |  | The data permission type. |
| `Permissions` | list<string> | yes |  | The permissions granted to the subscribers on the resource. |
| `RoleArn` | string | no | pattern `^arn:aws:iam::(\d{12}):role\/.+$` | The IAM role's ARN that allows AWS Data Exchange to assume the role and grant and revoke permissions to AWS Lake Formation data permissions. |

### LakeFormationDataPermissionDetails

- Kind: structure
- Details about the AWS Lake Formation data permission.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LFTagPolicy` | [LFTagPolicyDetails](shapes-1.md#lftagpolicydetails) | no |  | Details about the LF-tag policy. |

### LakeFormationTagPolicyDetails

- Kind: structure
- Extra details specific to the affected scope in this LF data set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Database` | string | no |  | The underlying Glue database that the notification is referring to. |
| `Table` | string | no |  | The underlying Glue table that the notification is referring to. |

### NotificationDetails

- Kind: structure
- Extra details specific to this notification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataUpdate` | [DataUpdateRequestDetails](shapes-1.md#dataupdaterequestdetails) | no |  | Extra details specific to a data update type notification. |
| `Deprecation` | [DeprecationRequestDetails](shapes-1.md#deprecationrequestdetails) | no |  | Extra details specific to a deprecation type notification. |
| `SchemaChange` | [SchemaChangeRequestDetails](shapes-1.md#schemachangerequestdetails) | no |  | Extra details specific to a schema change type notification. |

### OriginDetails

- Kind: structure
- Details about the origin of the data set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductId` | string | no |  | The product ID of the origin of the data set. |
| `DataGrantId` | string | no |  | The ID of the data grant. |

### ReceivedDataGrantSummariesEntry

- Kind: structure
- Information about a received data grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256 | The name of the data grant. |
| `SenderPrincipal` | string | yes | pattern `^\d{12}$` | The Amazon Web Services account ID of the data grant sender. |
| `ReceiverPrincipal` | string | yes | pattern `^\d{12}$` | The Amazon Web Services account ID of the data grant receiver. |
| `AcceptanceState` | string | yes |  | The acceptance state of the data grant. |
| `AcceptedAt` | timestamp | no |  | The timestamp of when the data grant was accepted. |
| `EndsAt` | timestamp | no |  | The timestamp of when access to the associated data set ends. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data set associated to the data grant. |
| `Id` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The ID of the data grant. |
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the data grant. |
| `CreatedAt` | timestamp | yes |  | The timestamp of when the data grant was created. |
| `UpdatedAt` | timestamp | yes |  | The timestamp of when the data grant was last updated. |

### RedshiftDataShareAsset

- Kind: structure
- The Amazon Redshift datashare asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the datashare asset. |

### RedshiftDataShareAssetSourceEntry

- Kind: structure
- The source of the Amazon Redshift datashare asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataShareArn` | string | yes |  | The Amazon Resource Name (ARN) of the datashare asset. |

### RedshiftDataShareDetails

- Kind: structure
- Extra details specific to the affected scope in this Redshift data set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The ARN of the underlying Redshift data share that is being affected by this notification. |
| `Database` | string | yes |  | The database name in the Redshift data share that is being affected by this notification. |
| `Function` | string | no |  | A function name in the Redshift database that is being affected by this notification. |
| `Table` | string | no |  | A table name in the Redshift database that is being affected by this notification. |
| `Schema` | string | no |  | A schema name in the Redshift database that is being affected by this notification. |
| `View` | string | no |  | A view name in the Redshift database that is being affected by this notification. |

### RequestDetails

- Kind: structure
- The details for the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportAssetToSignedUrl` | [ExportAssetToSignedUrlRequestDetails](shapes-1.md#exportassettosignedurlrequestdetails) | no |  | Details about the export to signed URL request. |
| `ExportAssetsToS3` | [ExportAssetsToS3RequestDetails](shapes-1.md#exportassetstos3requestdetails) | no |  | Details about the export to Amazon S3 request. |
| `ExportRevisionsToS3` | [ExportRevisionsToS3RequestDetails](shapes-1.md#exportrevisionstos3requestdetails) | no |  | Details about the export to Amazon S3 request. |
| `ImportAssetFromSignedUrl` | [ImportAssetFromSignedUrlRequestDetails](shapes-1.md#importassetfromsignedurlrequestdetails) | no |  | Details about the import from Amazon S3 request. |
| `ImportAssetsFromS3` | [ImportAssetsFromS3RequestDetails](shapes-1.md#importassetsfroms3requestdetails) | no |  | Details about the import asset from API Gateway API request. |
| `ImportAssetsFromRedshiftDataShares` | [ImportAssetsFromRedshiftDataSharesRequestDetails](shapes-1.md#importassetsfromredshiftdatasharesrequestdetails) | no |  | Details from an import from Amazon Redshift datashare request. |
| `ImportAssetFromApiGatewayApi` | [ImportAssetFromApiGatewayApiRequestDetails](shapes-1.md#importassetfromapigatewayapirequestdetails) | no |  | Details about the import from signed URL request. |
| `CreateS3DataAccessFromS3Bucket` | [CreateS3DataAccessFromS3BucketRequestDetails](shapes-1.md#creates3dataaccessfroms3bucketrequestdetails) | no |  | Details of the request to create S3 data access from the Amazon S3 bucket. |
| `ImportAssetsFromLakeFormationTagPolicy` | [ImportAssetsFromLakeFormationTagPolicyRequestDetails](shapes-1.md#importassetsfromlakeformationtagpolicyrequestdetails) | no |  | Request details for the ImportAssetsFromLakeFormationTagPolicy job. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource couldn't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The resource couldn't be found. |
| `ResourceId` | string | no |  | The unique identifier for the resource that couldn't be found. |
| `ResourceType` | string | no |  | The type of resource that couldn't be found. |

### ResponseDetails

- Kind: structure
- Details for the response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportAssetToSignedUrl` | [ExportAssetToSignedUrlResponseDetails](shapes-1.md#exportassettosignedurlresponsedetails) | no |  | Details for the export to signed URL response. |
| `ExportAssetsToS3` | [ExportAssetsToS3ResponseDetails](shapes-1.md#exportassetstos3responsedetails) | no |  | Details for the export to Amazon S3 response. |
| `ExportRevisionsToS3` | [ExportRevisionsToS3ResponseDetails](shapes-1.md#exportrevisionstos3responsedetails) | no |  | Details for the export revisions to Amazon S3 response. |
| `ImportAssetFromSignedUrl` | [ImportAssetFromSignedUrlResponseDetails](shapes-1.md#importassetfromsignedurlresponsedetails) | no |  | Details for the import from signed URL response. |
| `ImportAssetsFromS3` | [ImportAssetsFromS3ResponseDetails](shapes-1.md#importassetsfroms3responsedetails) | no |  | Details for the import from Amazon S3 response. |
| `ImportAssetsFromRedshiftDataShares` | [ImportAssetsFromRedshiftDataSharesResponseDetails](shapes-1.md#importassetsfromredshiftdatasharesresponsedetails) | no |  | Details from an import from Amazon Redshift datashare response. |
| `ImportAssetFromApiGatewayApi` | [ImportAssetFromApiGatewayApiResponseDetails](shapes-1.md#importassetfromapigatewayapiresponsedetails) | no |  | The response details. |
| `CreateS3DataAccessFromS3Bucket` | [CreateS3DataAccessFromS3BucketResponseDetails](shapes-1.md#creates3dataaccessfroms3bucketresponsedetails) | no |  | Response details from the CreateS3DataAccessFromS3Bucket job. |
| `ImportAssetsFromLakeFormationTagPolicy` | [ImportAssetsFromLakeFormationTagPolicyResponseDetails](shapes-1.md#importassetsfromlakeformationtagpolicyresponsedetails) | no |  | Response details from the ImportAssetsFromLakeFormationTagPolicy job. |

### RevisionDestinationEntry

- Kind: structure
- The destination where the assets in the revision will be exported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes |  | The Amazon S3 bucket that is the destination for the assets in the revision. |
| `KeyPattern` | string | no |  | A string representing the pattern for generated names of the individual assets in the revision. For more information about key patterns, see [Key patterns when exporting revisions](https://docs.aws.amazon.com/data-exchange/latest/userguide/jobs.html#revision-export-keypatterns). |
| `RevisionId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision. |

### RevisionEntry

- Kind: structure
- A revision is a container for one or more assets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The ARN for the revision. |
| `Comment` | string | no | length 0..16384 | An optional comment about the revision. |
| `CreatedAt` | timestamp | yes |  | The date and time that the revision was created, in ISO 8601 format. |
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the data set associated with the data set revision. |
| `Finalized` | boolean | no | model default `false` | To publish a revision to a data set in a product, the revision must first be finalized. Finalizing a revision tells AWS Data Exchange that your changes to the assets in the revision are complete. After it's in this read-only state, you can publish the revision to your products. Finalized revisions can be published through the AWS Data Exchange console or the AWS Marketplace Catalog API, using the StartChangeSet AWS Marketplace Catalog API action. When using the API, revisions are uniquely identified by their ARN. |
| `Id` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The unique identifier for the revision. |
| `SourceId` | string | no | pattern `^[a-zA-Z0-9]{30,40}$` | The revision ID of the owned revision corresponding to the entitled revision being viewed. This parameter is returned when a revision owner is viewing the entitled copy of its owned revision. |
| `UpdatedAt` | timestamp | yes |  | The date and time that the revision was last updated, in ISO 8601 format. |
| `RevocationComment` | string | no | length 10..512 | A required comment to inform subscribers of the reason their access to the revision was revoked. |
| `Revoked` | boolean | no | model default `false` | A status indicating that subscribers' access to the revision was revoked. |
| `RevokedAt` | timestamp | no |  | The date and time that the revision was revoked, in ISO 8601 format. |

### RevisionPublished

- Kind: structure
- Information about the published revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetId` | string | yes | pattern `^[a-zA-Z0-9]{30,40}$` | The data set ID of the published revision. |

### S3DataAccessAsset

- Kind: structure
- The Amazon S3 data access that is the asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes |  | The Amazon S3 bucket hosting data to be shared in the S3 data access. |
| `KeyPrefixes` | list<string> | no |  | The Amazon S3 bucket used for hosting shared data in the Amazon S3 data access. |
| `Keys` | list<string> | no |  | S3 keys made available using this asset. |
| `S3AccessPointAlias` | string | no |  | The automatically-generated bucket-style alias for your Amazon S3 Access Point. Customers can access their entitled data using the S3 Access Point alias. |
| `S3AccessPointArn` | string | no |  | The ARN for your Amazon S3 Access Point. Customers can also access their entitled data using the S3 Access Point ARN. |
| `KmsKeysToGrant` | list<[KmsKeyToGrant](shapes-1.md#kmskeytogrant)> | no | length 1..10 | List of AWS KMS CMKs (Key Management System Customer Managed Keys) and ARNs used to encrypt S3 objects being shared in this S3 Data Access asset. Providers must include all AWS KMS keys used to encrypt these shared S3 objects. |

### S3DataAccessAssetSourceEntry

- Kind: structure
- Source details for an Amazon S3 data access asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes |  | The Amazon S3 bucket used for hosting shared data in the Amazon S3 data access. |
| `KeyPrefixes` | list<string> | no |  | Organizes Amazon S3 asset key prefixes stored in an Amazon S3 bucket. |
| `Keys` | list<string> | no |  | The keys used to create the Amazon S3 data access. |
| `KmsKeysToGrant` | list<[KmsKeyToGrant](shapes-1.md#kmskeytogrant)> | no | length 1..10 | List of AWS KMS CMKs (Key Management System Customer Managed Keys) and ARNs used to encrypt S3 objects being shared in this S3 Data Access asset. |

### S3DataAccessDetails

- Kind: structure
- Extra details specific to the affected scope in this S3 Data Access data set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyPrefixes` | list<string> | no |  | A list of the key prefixes affected by this notification. This can have up to 50 entries. |
| `Keys` | list<string> | no |  | A list of the keys affected by this notification. This can have up to 50 entries. |

### S3SnapshotAsset

- Kind: structure
- The Amazon S3 object that is the asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Size` | double | yes | model default `0` | The size of the Amazon S3 object that is the object. |

### SchemaChangeDetails

- Kind: structure
- Object encompassing information about a schema change to a single, particular field, a notification can have up to 100 of these.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Name of the changing field. This value can be up to 255 characters long. |
| `Type` | string | yes |  | Is the field being added, removed, or modified? |
| `Description` | string | no |  | Description of what's changing about this field. This value can be up to 512 characters long. |

### SchemaChangeRequestDetails

- Kind: structure
- Extra details specific to this schema change type notification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Changes` | list<[SchemaChangeDetails](shapes-1.md#schemachangedetails)> | no |  | List of schema changes happening in the scope of this notification. This can have up to 100 entries. |
| `SchemaChangeAt` | timestamp | yes |  | A date in the future when the schema change is taking effect. |

### ScopeDetails

- Kind: structure
- Details about the scope of the notifications such as the affected resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LakeFormationTagPolicies` | list<[LakeFormationTagPolicyDetails](shapes-1.md#lakeformationtagpolicydetails)> | no |  | Underlying LF resources that will be affected by this notification. |
| `RedshiftDataShares` | list<[RedshiftDataShareDetails](shapes-1.md#redshiftdatasharedetails)> | no |  | Underlying Redshift resources that will be affected by this notification. |
| `S3DataAccesses` | list<[S3DataAccessDetails](shapes-1.md#s3dataaccessdetails)> | no |  | Underlying S3 resources that will be affected by this notification. |

### ServiceLimitExceededException

- Kind: structure (error, client, HTTP 402)
- The request has exceeded the quotas imposed by the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LimitName` | string | no |  | The name of the limit that was reached. |
| `LimitValue` | double | no | model default `0` | The value of the exceeded limit. |
| `Message` | string | yes |  | The request has exceeded the quotas imposed by the service. |

### TableLFTagPolicy

- Kind: structure
- The LF-tag policy for a table resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | list<[LFTag](shapes-1.md#lftag)> | yes |  | A list of LF-tag conditions that apply to table resources. |

### TableLFTagPolicyAndPermissions

- Kind: structure
- The LF-tag policy and permissions that apply to table resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | list<[LFTag](shapes-1.md#lftag)> | yes |  | A list of LF-tag conditions that apply to table resources. |
| `Permissions` | list<string> | yes |  | The permissions granted to subscribers on table resources. |

### Tag

- Kind: structure
- A tag consisting of a key-value pair that can be applied to a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes |  | The key of the tag. |
| `Value` | string | yes |  | The value of the tag. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The limit on the number of requests per second was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The limit on the number of requests per second was exceeded. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request was invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The message that informs you about what was invalid about the request. |
| `ExceptionCause` | string | no |  | The unique identifier for the resource that couldn't be found. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dataexchange/service/2017-07-25/dataexchange-2017-07-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
