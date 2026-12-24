---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json
---

# Amazon DataZone data types (datazone) (part 4/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `datazone`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json#L42253-L42259 (shape `Unit`, lines 42253-42259 of the model file, verbatim):

```json
    "com.amazonaws.datazone#Unit": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>The details of the policy of creating an environment.</p>"
      }
    },
```

## Options / Props

### AssetItem

- Kind: structure
- A Amazon DataZone inventory asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the inventory asset exists. |
| `identifier` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | the identifier of the Amazon DataZone inventory asset. |
| `name` | string | yes | length 1..256; sensitive | The name of the Amazon DataZone inventory asset. |
| `typeIdentifier` | string | yes | length 1..513; pattern `^(?!\.)[\w\.]*\w$` | The identifier of the asset type of the specified Amazon DataZone inventory asset. |
| `typeRevision` | string | yes | length 1..64 | The revision of the inventory asset type. |
| `externalIdentifier` | string | no | length 1..600 | The external identifier of the Amazon DataZone inventory asset. |
| `description` | string | no | length ..2048; sensitive | The description of an Amazon DataZone inventory asset. |
| `createdAt` | timestamp | no |  | The timestamp of when the Amazon DataZone inventory asset was created. |
| `createdBy` | string | no |  | The Amazon DataZone user who created the inventory asset. |
| `firstRevisionCreatedAt` | timestamp | no |  | The timestamp of when the first revision of the inventory asset was created. |
| `firstRevisionCreatedBy` | string | no |  | The Amazon DataZone user who created the first revision of the inventory asset. |
| `glossaryTerms` | list<string> | no | length 1..20 | The glossary terms attached to the Amazon DataZone inventory asset. |
| `owningProjectId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone project that owns the inventory asset. |
| `additionalAttributes` | [AssetItemAdditionalAttributes](shapes-4.md#assetitemadditionalattributes) | no |  | The additional attributes of a Amazon DataZone inventory asset. |
| `governedGlossaryTerms` | list<string> | no | length 0..20 | The restricted glossary terms accociated with an asset. |

### AssetItemAdditionalAttributes

- Kind: structure
- The additional attributes of an inventory asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `formsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | no | length 0..10 | The forms included in the additional attributes of an inventory asset. |
| `readOnlyFormsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | no | length 0..10 | The read-only forms included in the additional attributes of an inventory asset. |
| `latestTimeSeriesDataPointFormsOutput` | list<[TimeSeriesDataPointSummaryFormOutput](shapes-4.md#timeseriesdatapointsummaryformoutput)> | no |  | The latest time series data points forms included in the additional attributes of an asset. |
| `matchRationale` | list<[MatchRationaleItem](shapes-4.md#matchrationaleitem)> | no |  | List of rationales indicating why this item was matched by search. |

### AssetListing

- Kind: structure
- An asset published in an Amazon DataZone catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assetId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of an asset published in an Amazon DataZone catalog. |
| `assetRevision` | string | no | length 1..64 | The revision of an asset published in an Amazon DataZone catalog. |
| `assetType` | string | no | length 1..256; pattern `^[^\.]*` | The type of an asset published in an Amazon DataZone catalog. |
| `createdAt` | timestamp | no |  | The timestamp of when an asset published in an Amazon DataZone catalog was created. |
| `forms` | string | no |  | The metadata forms attached to an asset published in an Amazon DataZone catalog. |
| `latestTimeSeriesDataPointForms` | list<[TimeSeriesDataPointSummaryFormOutput](shapes-4.md#timeseriesdatapointsummaryformoutput)> | no |  | The latest time series data points forms included in the additional attributes of an asset. |
| `glossaryTerms` | list<[DetailedGlossaryTerm](shapes-1.md#detailedglossaryterm)> | no |  | The glossary terms attached to an asset published in an Amazon DataZone catalog. |
| `governedGlossaryTerms` | list<[DetailedGlossaryTerm](shapes-1.md#detailedglossaryterm)> | no | length 0..20 | The restricted glossary terms associated with an asset. |
| `owningProjectId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project where an asset published in an Amazon DataZone catalog exists. |

### AssetListingItem

- Kind: structure
- The details of an asset published in an Amazon DataZone catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `listingId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the listing (asset published in Amazon DataZone catalog). |
| `listingRevision` | string | no | length 1..64 | The revision of the listing (asset published in Amazon DataZone catalog). |
| `name` | string | no | length 1..256; sensitive | The name of the inventory asset. |
| `entityId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the inventory asset. |
| `entityRevision` | string | no | length 1..64 | The revision of the inventory asset. |
| `entityType` | string | no | length 1..256; pattern `^[^\.]*` | The type of the inventory asset. |
| `description` | string | no | length ..2048; sensitive | The description of an asset published in an Amazon DataZone catalog. |
| `createdAt` | timestamp | no |  | The timestamp of when an asset published in an Amazon DataZone catalog was created. |
| `listingCreatedBy` | string | no |  | The Amazon DataZone user who created the listing. |
| `listingUpdatedBy` | string | no |  | The Amazon DataZone user who updated the listing. |
| `glossaryTerms` | list<[DetailedGlossaryTerm](shapes-1.md#detailedglossaryterm)> | no |  | Glossary terms attached to the inventory asset. |
| `governedGlossaryTerms` | list<[DetailedGlossaryTerm](shapes-1.md#detailedglossaryterm)> | no | length 0..20 | The restricted glossary terms associated with an asset. |
| `owningProjectId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the inventory asset. |
| `additionalAttributes` | [AssetListingItemAdditionalAttributes](shapes-4.md#assetlistingitemadditionalattributes) | no |  | The additional attributes of an asset published in an Amazon DataZone catalog. |

### AssetListingItemAdditionalAttributes

- Kind: structure
- Additional attributes of an inventory asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `forms` | string | no |  | The metadata forms that form additional attributes of the metadata asset. |
| `matchRationale` | list<[MatchRationaleItem](shapes-4.md#matchrationaleitem)> | no |  | List of rationales indicating why this item was matched by search. |
| `latestTimeSeriesDataPointForms` | list<[TimeSeriesDataPointSummaryFormOutput](shapes-4.md#timeseriesdatapointsummaryformoutput)> | no |  | The latest time series data points forms included in the additional attributes of an asset. |

### ConnectionPropertiesInput

- Kind: union
- The properties of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `athenaProperties` | [AthenaPropertiesInput](shapes-1.md#athenapropertiesinput) | no |  | The Amazon Athena properties of a connection. |
| `glueProperties` | [GluePropertiesInput](shapes-3.md#gluepropertiesinput) | no |  | The Amazon Web Services Glue properties of a connection. |
| `hyperPodProperties` | [HyperPodPropertiesInput](shapes-2.md#hyperpodpropertiesinput) | no |  | The hyper pod properties of a connection. |
| `iamProperties` | [IamPropertiesInput](shapes-2.md#iampropertiesinput) | no |  | The IAM properties of a connection. |
| `redshiftProperties` | [RedshiftPropertiesInput](shapes-4.md#redshiftpropertiesinput) | no |  | The Amazon Redshift properties of a connection. |
| `sparkEmrProperties` | [SparkEmrPropertiesInput](shapes-3.md#sparkemrpropertiesinput) | no |  | The Spark EMR properties of a connection. |
| `sparkGlueProperties` | [SparkGluePropertiesInput](shapes-3.md#sparkgluepropertiesinput) | no |  | The Spark Amazon Web Services Glue properties of a connection. |
| `s3Properties` | [S3PropertiesInput](shapes-3.md#s3propertiesinput) | no |  | The Amazon S3 properties of a connection. |
| `snowflakeProperties` | [SnowflakePropertiesInput](shapes-4.md#snowflakepropertiesinput) | no |  | The Snowflake-specific connection properties to use when creating the connection. |
| `amazonQProperties` | [AmazonQPropertiesInput](shapes-1.md#amazonqpropertiesinput) | no |  | The Amazon Q properties of the connection. |
| `mlflowProperties` | [MlflowPropertiesInput](shapes-2.md#mlflowpropertiesinput) | no |  | The MLflow properties of a connection. |
| `workflowsMwaaProperties` | [WorkflowsMwaaPropertiesInput](shapes-4.md#workflowsmwaapropertiesinput) | no |  | The Amazon MWAA properties of a connection. |
| `workflowsServerlessProperties` | [WorkflowsServerlessPropertiesInput](shapes-4.md#workflowsserverlesspropertiesinput) | no |  | The MWAA serverless properties of a connection. |
| `lakehouseProperties` | [LakehousePropertiesInput](shapes-2.md#lakehousepropertiesinput) | no |  | The lakehouse properties of a connection. |
| `vpcProperties` | [VpcPropertiesInput](shapes-4.md#vpcpropertiesinput) | no |  | The VPC properties of a connection. |
| `gitProperties` | [GitPropertiesInput](shapes-1.md#gitpropertiesinput) | no |  | The Git properties of a connection. |

### ConnectionPropertiesOutput

- Kind: union
- The properties of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `athenaProperties` | [AthenaPropertiesOutput](shapes-1.md#athenapropertiesoutput) | no |  | The Amazon Athena properties of a connection. |
| `glueProperties` | [GluePropertiesOutput](shapes-2.md#gluepropertiesoutput) | no |  | The Amazon Web Services Glue properties of a connection. |
| `hyperPodProperties` | [HyperPodPropertiesOutput](shapes-2.md#hyperpodpropertiesoutput) | no |  | The hyper pod properties of a connection. |
| `iamProperties` | [IamPropertiesOutput](shapes-2.md#iampropertiesoutput) | no |  | The IAM properties of a connection. |
| `redshiftProperties` | [RedshiftPropertiesOutput](shapes-4.md#redshiftpropertiesoutput) | no |  | The Amazon Redshift properties of a connection. |
| `sparkEmrProperties` | [SparkEmrPropertiesOutput](shapes-4.md#sparkemrpropertiesoutput) | no |  | The Spark EMR properties of a connection. |
| `sparkGlueProperties` | [SparkGluePropertiesOutput](shapes-3.md#sparkgluepropertiesoutput) | no |  | The Spark Amazon Web Services Glue properties of a connection. |
| `s3Properties` | [S3PropertiesOutput](shapes-3.md#s3propertiesoutput) | no |  | The Amazon S3 properties of a connection. |
| `snowflakeProperties` | [SnowflakePropertiesOutput](shapes-4.md#snowflakepropertiesoutput) | no |  | The Snowflake-specific connection properties for an existing connection. |
| `amazonQProperties` | [AmazonQPropertiesOutput](shapes-1.md#amazonqpropertiesoutput) | no |  | The Amazon Q properties of the connection. |
| `mlflowProperties` | [MlflowPropertiesOutput](shapes-2.md#mlflowpropertiesoutput) | no |  | The MLflow properties of a connection. |
| `workflowsMwaaProperties` | [WorkflowsMwaaPropertiesOutput](shapes-4.md#workflowsmwaapropertiesoutput) | no |  | The Amazon MWAA properties of a connection. |
| `workflowsServerlessProperties` | [WorkflowsServerlessPropertiesOutput](shapes-4.md#workflowsserverlesspropertiesoutput) | no |  | The MWAA serverless properties of a connection. |
| `lakehouseProperties` | [LakehousePropertiesOutput](shapes-2.md#lakehousepropertiesoutput) | no |  | The lakehouse properties of a connection. |
| `vpcProperties` | [VpcPropertiesOutput](shapes-4.md#vpcpropertiesoutput) | no |  | The VPC properties of a connection. |
| `gitProperties` | [GitPropertiesOutput](shapes-2.md#gitpropertiesoutput) | no |  | The Git properties of a connection. |

### ConnectionPropertiesPatch

- Kind: union
- The connection properties patch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `athenaProperties` | [AthenaPropertiesPatch](shapes-1.md#athenapropertiespatch) | no |  | The Amazon Athena properties of a connection properties patch. |
| `glueProperties` | [GluePropertiesPatch](shapes-2.md#gluepropertiespatch) | no |  | The Amazon Web Services Glue properties of a connection properties patch. |
| `iamProperties` | [IamPropertiesPatch](shapes-2.md#iampropertiespatch) | no |  | The IAM properties of a connection properties patch. |
| `redshiftProperties` | [RedshiftPropertiesPatch](shapes-4.md#redshiftpropertiespatch) | no |  | The Amazon Redshift properties of a connection properties patch. |
| `sparkEmrProperties` | [SparkEmrPropertiesPatch](shapes-3.md#sparkemrpropertiespatch) | no |  | The Spark EMR properties of a connection properties patch. |
| `s3Properties` | [S3PropertiesPatch](shapes-3.md#s3propertiespatch) | no |  | The Amazon S3 properties of a connection properties patch. |
| `snowflakeProperties` | [SnowflakePropertiesPatch](shapes-4.md#snowflakepropertiespatch) | no |  | The Snowflake-specific connection properties to update. |
| `amazonQProperties` | [AmazonQPropertiesPatch](shapes-1.md#amazonqpropertiespatch) | no |  | The Amazon Q properties of the connection. |
| `mlflowProperties` | [MlflowPropertiesPatch](shapes-2.md#mlflowpropertiespatch) | no |  | The MLflow properties of a connection. |
| `lakehouseProperties` | [LakehousePropertiesPatch](shapes-2.md#lakehousepropertiespatch) | no |  | The lakehouse properties of a connection properties patch. |
| `vpcProperties` | [VpcPropertiesPatch](shapes-4.md#vpcpropertiespatch) | no |  | The VPC properties of a connection properties patch. |
| `gitProperties` | [GitPropertiesPatch](shapes-2.md#gitpropertiespatch) | no |  | The Git properties of a connection properties patch. |

### ConnectionSummary

- Kind: structure
- The summary of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configurations` | list<[Configuration](shapes-1.md#configuration)> | no |  | The configurations of a connection summary. |
| `connectionId` | string | yes | length ..128 | The ID of a connection. |
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The domain ID of a connection. |
| `domainUnitId` | string | yes | length 1..256; pattern `^[a-z0-9_\-]+$` | The domain unit ID of a connection. |
| `environmentId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The environment ID of a connection. |
| `name` | string | yes | length ..64 | The connection name. |
| `physicalEndpoints` | list<[PhysicalEndpoint](shapes-3.md#physicalendpoint)> | yes |  | The connection physical endpoints. |
| `projectId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The connection project ID. |
| `props` | [ConnectionPropertiesOutput](shapes-4.md#connectionpropertiesoutput) | no |  | The connection props. |
| `type` | [ConnectionType](shapes-1.md#connectiontype) | yes |  | The connection type. |
| `scope` | [ConnectionScope](shapes-1.md#connectionscope) | no |  | The scope of the connection. |

### DataProductItemAdditionalAttributes

- Kind: structure
- The additional attributes of an Amazon DataZone data product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `matchRationale` | list<[MatchRationaleItem](shapes-4.md#matchrationaleitem)> | no |  | List of rationales indicating why this item was matched by search. |

### DataProductListingItem

- Kind: structure
- The asset of the data product listing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `listingId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the listing. |
| `listingRevision` | string | no | length 1..64 | The revision of the listing. |
| `name` | string | no | length 1..64; sensitive | The name of the asset of the data product. |
| `entityId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The entity ID of the asset of the asset of the data product. |
| `entityRevision` | string | no | length 1..64 | The revision of the asset of the asset of the data product. |
| `description` | string | no | length ..2048; sensitive | The description of the asset of the asset of the data product. |
| `createdAt` | timestamp | no |  | The timestamp at which the asset of the data product listing was created. |
| `listingCreatedBy` | string | no |  | The timestamp at which the listing was created. |
| `listingUpdatedBy` | string | no |  | The user who updated the listing. |
| `glossaryTerms` | list<[DetailedGlossaryTerm](shapes-1.md#detailedglossaryterm)> | no |  | The glossary terms of the asset of the asset of the data product. |
| `owningProjectId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the owning project of the asset of the data product. |
| `additionalAttributes` | [DataProductListingItemAdditionalAttributes](shapes-4.md#dataproductlistingitemadditionalattributes) | no |  | The additional attributes of the asset of the data product. |
| `items` | list<[ListingSummaryItem](shapes-2.md#listingsummaryitem)> | no |  | The data of the asset of the data product. |

### DataProductListingItemAdditionalAttributes

- Kind: structure
- The additional attributes of the asset of the data product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `forms` | string | no |  | The metadata forms of the asset of the data product. |
| `matchRationale` | list<[MatchRationaleItem](shapes-4.md#matchrationaleitem)> | no |  | List of rationales indicating why this item was matched by search. |

### DataProductResultItem

- Kind: structure
- The data product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the data product lives. |
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data product. |
| `name` | string | yes | length 1..64; sensitive | The name of the data product. |
| `owningProjectId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the owning project of the data product. |
| `description` | string | no | length 1..4096; sensitive | The description of the data product. |
| `glossaryTerms` | list<string> | no | length 1..20 | The glossary terms of the data product. |
| `createdAt` | timestamp | no |  | The timestamp at which the data product was created. |
| `createdBy` | string | no |  | The user who created the data product. |
| `firstRevisionCreatedAt` | timestamp | no |  | The timestamp at which first revision of the data product was created. |
| `firstRevisionCreatedBy` | string | no |  | The user who created the first revision of the data product. |
| `additionalAttributes` | [DataProductItemAdditionalAttributes](shapes-4.md#dataproductitemadditionalattributes) | no |  | The additional attributes of an Amazon DataZone data product. |

### DataSourceSummary

- Kind: structure
- The details of the data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the data source exists. |
| `environmentId` | string | no |  | The ID of the environment in which the data source exists. |
| `connectionId` | string | no |  | The connection ID that's part of the data source summary. |
| `dataSourceId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data source. |
| `name` | string | yes | length 1..256; sensitive | The name of the data source. |
| `type` | string | yes |  | The type of the data source. |
| `status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | yes |  | The status of the data source. |
| `enableSetting` | [EnableSetting](shapes-1.md#enablesetting) | no |  | Specifies whether the data source is enabled. |
| `schedule` | [ScheduleConfiguration](shapes-4.md#scheduleconfiguration) | no | sensitive |  |
| `lastRunStatus` | [DataSourceRunStatus](shapes-1.md#datasourcerunstatus) | no |  | The status of the last data source run. |
| `lastRunAt` | timestamp | no |  | The timestamp of when the data source run was last performed. |
| `lastRunErrorMessage` | [DataSourceErrorMessage](shapes-1.md#datasourceerrormessage) | no |  |  |
| `lastRunAssetCount` | integer | no |  | The count of the assets created during the last data source run. |
| `createdAt` | timestamp | no |  | The timestamp of when the data source was created. |
| `updatedAt` | timestamp | no |  | The timestamp of when the data source was updated. |
| `description` | string | no | length ..2048; sensitive | The data source description. |

### GlossaryItem

- Kind: structure
- The details of a business glossary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the business glossary exists. |
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the glossary. |
| `name` | string | yes | length 1..256; sensitive | The name of the glossary. |
| `owningProjectId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the business glosary. |
| `description` | string | no | length ..4096; sensitive | The business glossary description. |
| `status` | [GlossaryStatus](shapes-2.md#glossarystatus) | yes |  | The business glossary status. |
| `usageRestrictions` | list<[GlossaryUsageRestriction](shapes-2.md#glossaryusagerestriction)> | no | length 1..1 | The usage restrictions associated with a goverened glossary term. |
| `createdAt` | timestamp | no |  | The timestamp of when the glossary was created. |
| `createdBy` | string | no |  | The Amazon DataZone user who created the glossary. |
| `updatedAt` | timestamp | no |  | The timestamp of when the business glossary was updated. |
| `updatedBy` | string | no |  | The Amazon DataZone user who updated the business glossary. |
| `additionalAttributes` | [GlossaryItemAdditionalAttributes](shapes-4.md#glossaryitemadditionalattributes) | no |  | The additional attributes of an Amazon DataZone glossary. |

### GlossaryItemAdditionalAttributes

- Kind: structure
- The additional attributes of an Amazon DataZone glossary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `matchRationale` | list<[MatchRationaleItem](shapes-4.md#matchrationaleitem)> | no |  | List of rationales indicating why this item was matched by search. |

### GlossaryTermItem

- Kind: structure
- The details of a business glossary term.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the business glossary exists. |
| `glossaryId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the business glossary to which the term belongs. |
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the business glossary term. |
| `name` | string | yes | length 1..256; sensitive | The name of the business glossary term. |
| `shortDescription` | string | no | length ..1024; sensitive | The short description of the business glossary term. |
| `usageRestrictions` | list<[GlossaryUsageRestriction](shapes-2.md#glossaryusagerestriction)> | no | length 1..1 | The usage restrictions associated with a goverened glossary term. |
| `longDescription` | string | no | length ..4096; sensitive | The long description of the business glossary term. |
| `termRelations` | [TermRelations](shapes-4.md#termrelations) | no |  | The relations of the business glossary term. |
| `status` | [GlossaryTermStatus](shapes-2.md#glossarytermstatus) | yes |  | The status of the business glossary term. |
| `createdAt` | timestamp | no |  | The timestamp of when a business glossary term was created. |
| `createdBy` | string | no |  | The Amazon DataZone user who created the business glossary. |
| `updatedAt` | timestamp | no |  | The timestamp of when a business glossary term was updated. |
| `updatedBy` | string | no |  | The Amazon DataZone user who updated the business glossary term. |
| `additionalAttributes` | [GlossaryTermItemAdditionalAttributes](shapes-4.md#glossarytermitemadditionalattributes) | no |  | The additional attributes of an Amazon DataZone glossary term. |

### GlossaryTermItemAdditionalAttributes

- Kind: structure
- The additional attributes of an Amazon DataZone glossary term.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `matchRationale` | list<[MatchRationaleItem](shapes-4.md#matchrationaleitem)> | no |  | List of rationales indicating why this item was matched by search. |

### LineageSyncInput

- Kind: structure
- Contains the settings for configuring lineage sync on a Snowflake connection, including the schedule, timezone, and enabled state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timezone` | [Timezone](shapes-4.md#timezone) | no |  | The timezone of the lineage sync schedule. |
| `enabled` | boolean | yes |  | Specifies whether lineage sync is enabled. |
| `schedule` | string | no | length 1..256; pattern `^cron\((\b[0-5]?[0-9]\b) ([*]\|\b2[0-3]\b\|\b[0-1]?[0-9]\b) ([-?*,/\dLW]){1,83} ([-*,/\d]\|[a-zA-Z]{3}){1,23} ([-?#*,/\dL]\|[a-zA-Z]{3}){1,13} ([^\)]+)\)$` | The schedule of the lineage sync. |

### LineageSyncOutput

- Kind: structure
- Contains the current state of lineage sync for a Snowflake connection, including the schedule, timezone, enabled state, and the ID of the associated lineage job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lineageJobId` | string | no |  | The ID of the lineage sync job. |
| `timezone` | [Timezone](shapes-4.md#timezone) | no |  | The timezone of the lineage sync schedule. |
| `enabled` | boolean | no |  | Specifies whether lineage sync is enabled. |
| `schedule` | string | no | length 1..256; pattern `^cron\((\b[0-5]?[0-9]\b) ([*]\|\b2[0-3]\b\|\b[0-1]?[0-9]\b) ([-?*,/\dLW]){1,83} ([-*,/\d]\|[a-zA-Z]{3}){1,23} ([-?#*,/\dL]\|[a-zA-Z]{3}){1,13} ([^\)]+)\)$` | The schedule of the lineage sync. |

### ListingItem

- Kind: union
- The details of a listing (aka asset published in a Amazon DataZone catalog).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assetListing` | [AssetListing](shapes-4.md#assetlisting) | no |  | An asset published in an Amazon DataZone catalog. |
| `dataProductListing` | [DataProductListing](shapes-2.md#dataproductlisting) | no |  | The data product listing. |

### MatchRationaleItem

- Kind: union
- A rationale indicating why this item was matched by search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textMatches` | list<[TextMatchItem](shapes-4.md#textmatchitem)> | no |  | A list of TextMatchItems. |

### MemberDetails

- Kind: union
- The details about a project member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `user` | [UserDetails](shapes-4.md#userdetails) | no |  | The user details of a project member. |
| `group` | [GroupDetails](shapes-2.md#groupdetails) | no |  | The group details of a project member. |

### NotebookRunSummary

- Kind: structure
- The summary of a notebook run in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook run. |
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain. |
| `owningProjectId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the notebook run. |
| `notebookId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook. |
| `scheduleId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the schedule associated with the notebook run. |
| `status` | [NotebookRunStatus](shapes-2.md#notebookrunstatus) | yes |  | The status of the notebook run. |
| `triggerSource` | [TriggerSource](shapes-4.md#triggersource) | no |  | The source that triggered the notebook run. |
| `createdAt` | timestamp | no |  | The timestamp of when the notebook run was created. |
| `createdBy` | string | no |  | The identifier of the user who created the notebook run. |
| `updatedAt` | timestamp | no |  | The timestamp of when the notebook run was last updated. |
| `updatedBy` | string | no |  | The identifier of the user who last updated the notebook run. |
| `startedAt` | timestamp | no |  | The timestamp of when the notebook run started executing. |
| `completedAt` | timestamp | no |  | The timestamp of when the notebook run completed. |

### NotificationOutput

- Kind: structure
- The details of a notification generated in Amazon DataZone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notification. |
| `domainIdentifier` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of a Amazon DataZone domain in which the notification exists. |
| `type` | [NotificationType](shapes-2.md#notificationtype) | yes |  | The type of the notification. |
| `topic` | [Topic](shapes-4.md#topic) | yes |  | The topic of the notification. |
| `title` | string | yes | length ..1000; sensitive | The title of the notification. |
| `message` | string | yes | length ..16384; sensitive | The message included in the notification. |
| `status` | [TaskStatus](shapes-4.md#taskstatus) | no |  | The status included in the notification. |
| `actionLink` | string | yes | sensitive | The action link included in the notification. |
| `creationTimestamp` | timestamp | yes |  | The timestamp of when a notification was created. |
| `lastUpdatedTimestamp` | timestamp | yes |  | The timestamp of when the notification was last updated. |
| `metadata` | map<string, string> | no |  | The metadata included in the notification. |

### PolicyGrantDetail

- Kind: union
- The details of the policy grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createDomainUnit` | [CreateDomainUnitPolicyGrantDetail](shapes-1.md#createdomainunitpolicygrantdetail) | no |  | Specifies that this is a create domain unit policy. |
| `overrideDomainUnitOwners` | [OverrideDomainUnitOwnersPolicyGrantDetail](shapes-2.md#overridedomainunitownerspolicygrantdetail) | no |  | Specifies whether to override domain unit owners. |
| `addToProjectMemberPool` | [AddToProjectMemberPoolPolicyGrantDetail](shapes-1.md#addtoprojectmemberpoolpolicygrantdetail) | no |  | Specifies that the policy grant is to be added to the members of the project. |
| `overrideProjectOwners` | [OverrideProjectOwnersPolicyGrantDetail](shapes-2.md#overrideprojectownerspolicygrantdetail) | no |  | Specifies whether to override project owners. |
| `createGlossary` | [CreateGlossaryPolicyGrantDetail](shapes-1.md#createglossarypolicygrantdetail) | no |  | Specifies that this is a create glossary policy. |
| `createFormType` | [CreateFormTypePolicyGrantDetail](shapes-1.md#createformtypepolicygrantdetail) | no |  | Specifies that this is a create form type policy. |
| `createAssetType` | [CreateAssetTypePolicyGrantDetail](shapes-1.md#createassettypepolicygrantdetail) | no |  | Specifies that this is a create asset type policy. |
| `createProject` | [CreateProjectPolicyGrantDetail](shapes-1.md#createprojectpolicygrantdetail) | no |  | Specifies that this is a create project policy. |
| `createEnvironmentProfile` | [CreateEnvironmentProfilePolicyGrantDetail](shapes-1.md#createenvironmentprofilepolicygrantdetail) | no |  | Specifies that this is a create environment profile policy. |
| `delegateCreateEnvironmentProfile` | [Unit](shapes-4.md#unit) | no |  | Specifies that this is the delegation of the create environment profile policy. |
| `createEnvironment` | [Unit](shapes-4.md#unit) | no |  | Specifies that this is a create environment policy. |
| `createEnvironmentFromBlueprint` | [Unit](shapes-4.md#unit) | no |  |  |
| `createProjectFromProjectProfile` | [CreateProjectFromProjectProfilePolicyGrantDetail](shapes-1.md#createprojectfromprojectprofilepolicygrantdetail) | no |  | Specifies whether to create a project from project profile. |
| `useAssetType` | [UseAssetTypePolicyGrantDetail](shapes-4.md#useassettypepolicygrantdetail) | no |  | Specifies the domain unit(s) whose projects can use this asset type while creating asset or asset revisions. |

### PolicyGrantMember

- Kind: structure
- A member of the policy grant list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principal` | [PolicyGrantPrincipal](shapes-4.md#policygrantprincipal) | no |  | The principal of the policy grant member. |
| `detail` | [PolicyGrantDetail](shapes-4.md#policygrantdetail) | no |  | The details of the policy grant member. |
| `createdAt` | timestamp | no |  | Specifies the timestamp at which policy grant member was created. |
| `createdBy` | string | no |  | Specifies the user who created the policy grant member. |
| `grantId` | string | no | pattern `^[A-Za-z0-9+/]{10}$` | The ID of the policy grant. |

### PolicyGrantPrincipal

- Kind: union
- The policy grant principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `user` | [UserPolicyGrantPrincipal](shapes-4.md#userpolicygrantprincipal) | no |  | The user of the policy grant principal. |
| `group` | [GroupPolicyGrantPrincipal](shapes-2.md#grouppolicygrantprincipal) | no |  | The group of the policy grant principal. |
| `project` | [ProjectPolicyGrantPrincipal](shapes-3.md#projectpolicygrantprincipal) | no |  | The project of the policy grant principal. |
| `domainUnit` | [DomainUnitPolicyGrantPrincipal](shapes-1.md#domainunitpolicygrantprincipal) | no |  | The domain unit of the policy grant principal. |

### ProjectMember

- Kind: structure
- The details of a project member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memberDetails` | [MemberDetails](shapes-4.md#memberdetails) | yes |  | The membership details of a project member. |
| `designation` | [UserDesignation](shapes-4.md#userdesignation) | yes |  | The designated role of a project member. |
| `userCreatedDesignationId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the user-created designation held by the project member when `designation` is `USER_CREATED_DESIGNATION`. |

### ProjectMembershipAssignment

- Kind: structure
- A map of user or group profiles to designations that need to be assigned in the project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `member` | [Member](shapes-2.md#member) | yes |  | The details about a project member. |
| `designation` | [UserDesignation](shapes-4.md#userdesignation) | yes |  | The designation of the project membership. |
| `userCreatedDesignationId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the user-created designation to assign to this member when creating the project. Required when `designation` is `USER_CREATED_DESIGNATION`; must not be provided otherwise. |

### RedshiftCredentials

- Kind: union
- Amazon Redshift credentials of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretArn` | string | no | pattern `^arn:aws[^:]*:secretsmanager:[a-z]{2}-?(iso\|gov)?-{1}[a-z]*-{1}[0-9]:\d{12}:secret:.*$` | The secret ARN of the Amazon Redshift credentials of a connection. |
| `usernamePassword` | [UsernamePassword](shapes-4.md#usernamepassword) | no | sensitive | The username and password of the Amazon Redshift credentials of a connection. |

### RedshiftPropertiesInput

- Kind: structure
- The Amazon Redshift properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `storage` | [RedshiftStorageProperties](shapes-3.md#redshiftstorageproperties) | no |  | The Amazon Redshift storage. |
| `databaseName` | string | no | length ..256 | The Amazon Redshift database name. |
| `host` | string | no | length ..256 | The Amazon Redshift host. |
| `port` | integer | no |  | The Amaon Redshift port. |
| `credentials` | [RedshiftCredentials](shapes-4.md#redshiftcredentials) | no | sensitive | The Amaon Redshift credentials. |
| `lineageSync` | [RedshiftLineageSyncConfigurationInput](shapes-3.md#redshiftlineagesyncconfigurationinput) | no |  | The lineage sync of the Amazon Redshift. |

### RedshiftPropertiesOutput

- Kind: structure
- The Amazon Redshift properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `storage` | [RedshiftStorageProperties](shapes-3.md#redshiftstorageproperties) | no |  | The storage in the Amazon Redshift properties. |
| `credentials` | [RedshiftCredentials](shapes-4.md#redshiftcredentials) | no | sensitive | The Amazon Redshift credentials. |
| `isProvisionedSecret` | boolean | no |  | Specifies whether Amaon Redshift properties has a provisioned secret. |
| `jdbcIamUrl` | string | no |  | The jdbcIam URL of the Amazon Redshift properties. |
| `jdbcUrl` | string | no |  | The jdbcURL of the Amazon Redshift properties. |
| `redshiftTempDir` | string | no |  | The redshiftTempDir of the Amazon Redshift properties. |
| `lineageSync` | [RedshiftLineageSyncConfigurationOutput](shapes-3.md#redshiftlineagesyncconfigurationoutput) | no |  | The lineage syn of the Amazon Redshift properties. |
| `status` | [ConnectionStatus](shapes-1.md#connectionstatus) | no |  | The status in the Amazon Redshift properties. |
| `databaseName` | string | no |  | The Amazon Redshift database name. |

### RedshiftPropertiesPatch

- Kind: structure
- Amazon Redshift properties patch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `storage` | [RedshiftStorageProperties](shapes-3.md#redshiftstorageproperties) | no |  | The storage in the Amazon Redshift properties patch. |
| `databaseName` | string | no | length ..256 | The name in the Amazon Redshift properties patch. |
| `host` | string | no | length ..256 | The host in the Amazon Redshift properties patch. |
| `port` | integer | no |  | The port in the Amazon Redshift properties patch. |
| `credentials` | [RedshiftCredentials](shapes-4.md#redshiftcredentials) | no | sensitive | The credentials in the Amazon Redshift properties patch. |
| `lineageSync` | [RedshiftLineageSyncConfigurationInput](shapes-3.md#redshiftlineagesyncconfigurationinput) | no |  | The lineage sync in the Amazon Redshift properties patch. |

### ScheduleConfiguration

- Kind: structure
- The details of the schedule of the data source runs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timezone` | [Timezone](shapes-4.md#timezone) | no |  | The timezone of the data source run. |
| `schedule` | string | no | length 1..256; pattern `cron\((\b[0-5]?[0-9]\b) (\b2[0-3]\b\|\b[0-1]?[0-9]\b) ([-?*,/\dLW]){1,83} ([-*,/\d]\|[a-zA-Z]{3}){1,23} ([-?#*,/\dL]\|[a-zA-Z]{3}){1,13} ([^\)]+)\)` | The schedule of the data source runs. |

### SearchInventoryResultItem

- Kind: union
- The details of the search results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glossaryItem` | [GlossaryItem](shapes-4.md#glossaryitem) | no |  | The glossary item included in the search results. |
| `glossaryTermItem` | [GlossaryTermItem](shapes-4.md#glossarytermitem) | no |  | The glossary term item included in the search results. |
| `assetItem` | [AssetItem](shapes-4.md#assetitem) | no |  | The asset item included in the search results. |
| `dataProductItem` | [DataProductResultItem](shapes-4.md#dataproductresultitem) | no |  | The data product. |

### SearchResultItem

- Kind: union
- The details of the results of the `SearchListings` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assetListing` | [AssetListingItem](shapes-4.md#assetlistingitem) | no |  | The asset listing included in the results of the `SearchListings` action. |
| `dataProductListing` | [DataProductListingItem](shapes-4.md#dataproductlistingitem) | no |  | The data product listing. |

### SingleSignOn

- Kind: structure
- The single sign-on details in Amazon DataZone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [AuthType](shapes-1.md#authtype) | no |  | The type of single sign-on in Amazon DataZone. |
| `userAssignment` | [UserAssignment](shapes-4.md#userassignment) | no |  | The single sign-on user assignment in Amazon DataZone. |
| `idcInstanceArn` | string | no | pattern `arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}` | The ARN of the IDC instance. |

### SnowflakePropertiesInput

- Kind: structure
- Contains the Snowflake-specific settings required when creating or updating a connection, including the Snowflake role, identity mapping, and lineage sync configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectivityProperties` | [ConnectivityProperties](shapes-3.md#connectivityproperties) | no |  | The connectivity properties of the Snowflake connection. |
| `snowflakeRole` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_$]+$` | The Snowflake role used to access Snowflake resources. |
| `identityMapping` | [IdentityMapping](shapes-2.md#identitymapping) | yes |  | The identity mapping configuration for the Snowflake connection. |
| `lineageSync` | [LineageSyncInput](shapes-4.md#lineagesyncinput) | no |  | The lineage sync configuration for the Snowflake connection. |

### SnowflakePropertiesOutput

- Kind: structure
- Contains the Snowflake-specific settings returned for an existing connection, including the current role, identity mapping, lineage sync state, and connection status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `snowflakeRole` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_$]+$` | The Snowflake role used to access Snowflake resources. |
| `identityMapping` | [IdentityMapping](shapes-2.md#identitymapping) | yes |  | The identity mapping configuration for the Snowflake connection. |
| `lineageSync` | [LineageSyncOutput](shapes-4.md#lineagesyncoutput) | yes |  | The lineage sync configuration for the Snowflake connection. |
| `status` | [ConnectionStatus](shapes-1.md#connectionstatus) | yes |  | The status of the Snowflake connection. |
| `errorMessage` | string | no |  | An error message returned if the Snowflake connection failed to establish or validate. |

### SnowflakePropertiesPatch

- Kind: structure
- Contains the Snowflake-specific settings to update on an existing connection. Include only the fields you want to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectivityPropertiesPatch` | [ConnectivityPropertiesPatch](shapes-2.md#connectivitypropertiespatch) | no |  | The connectivity properties patch of the Snowflake connection. |
| `snowflakeRole` | string | no | length 1..255; pattern `^[a-zA-Z0-9_$]+$` | The Snowflake role used to access Snowflake resources. |
| `lineageSync` | [LineageSyncInput](shapes-4.md#lineagesyncinput) | no |  | The lineage sync configuration for the Snowflake connection. |

### SparkEmrPropertiesOutput

- Kind: structure
- The Spark EMR properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `computeArn` | string | no |  | The compute ARN of the Spark EMR. |
| `credentials` | [UsernamePassword](shapes-4.md#usernamepassword) | no | sensitive | The credentials of the Spark EMR. |
| `credentialsExpiration` | timestamp | no |  | The credential expiration of the Spark EMR. |
| `governanceType` | [GovernanceType](shapes-2.md#governancetype) | no |  | The governance type of the Spark EMR. |
| `instanceProfileArn` | string | no |  | The instance profile ARN of the Spark EMR. |
| `javaVirtualEnv` | string | no |  | The Java virtual env of the Spark EMR. |
| `livyEndpoint` | string | no |  | The livy endpoint of the Spark EMR. |
| `logUri` | string | no |  | The log URI of the Spark EMR. |
| `pythonVirtualEnv` | string | no |  | The Python virtual env of the Spark EMR. |
| `runtimeRole` | string | no |  | The runtime role of the Spark EMR. |
| `trustedCertificatesS3Uri` | string | no |  | The trusted certificate S3 URL of the Spark EMR. |
| `certificateData` | string | no |  | The certificate data of the EMR on EKS cluster. |
| `managedEndpointArn` | string | no | length ..2048 | The managed endpoint ARN of the EMR on EKS cluster. |
| `managedEndpointCredentials` | [ManagedEndpointCredentials](shapes-2.md#managedendpointcredentials) | no | sensitive | The managed endpoint credentials of the EMR on EKS cluster. |

### SubscribedLocation

- Kind: structure
- The Amazon Web Services account and Region in which a subscription grant is fulfilled. If you don't specify a location, the grant is fulfilled in place, in the same account and Region as the published resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^\d{12}$` | The ID of the Amazon Web Services account in which the subscription grant is fulfilled. |
| `region` | string | yes | pattern `^[a-z]{2}-[a-z]{4,10}-\d$` | The Amazon Web Services Region in which the subscription grant is fulfilled. |

### SubscribedPrincipal

- Kind: union
- The principal that has the subscription grant for the asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `project` | [SubscribedProject](shapes-3.md#subscribedproject) | no |  | The project that has the subscription grant. |
| `user` | [SubscribedUser](shapes-4.md#subscribeduser) | no |  | The subscribed user. |
| `group` | [SubscribedGroup](shapes-3.md#subscribedgroup) | no |  | The subscribed group. |
| `iam` | [SubscribedIamPrincipal](shapes-3.md#subscribediamprincipal) | no |  | The subscribed IAM principal. |

### SubscribedUser

- Kind: structure
- The subscribed user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The ID of the subscribed user. |
| `details` | [UserProfileDetails](shapes-4.md#userprofiledetails) | no |  | The subscribed user details. |

### SubscriptionGrantSummary

- Kind: structure
- The details of the subscription grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription grant. |
| `createdBy` | string | yes |  | The datazone user who created the subscription grant. |
| `updatedBy` | string | no |  | The Amazon DataZone user who updated the subscription grant. |
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a subscription grant exists. |
| `createdAt` | timestamp | yes |  | The timestamp of when a subscription grant was created. |
| `updatedAt` | timestamp | yes |  | The timestamp of when the subscription grant was updated. |
| `environmentId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The environment ID of the subscription grant. |
| `subscriptionTargetId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the target of the subscription grant. |
| `grantedEntity` | [GrantedEntity](shapes-2.md#grantedentity) | yes |  | The entity to which the subscription is granted. |
| `status` | [SubscriptionGrantOverallStatus](shapes-3.md#subscriptiongrantoverallstatus) | yes |  | The status of the subscription grant. |
| `assets` | list<[SubscribedAsset](shapes-3.md#subscribedasset)> | no |  | The assets included in the subscription grant. |
| `subscribedPrincipal` | [SubscribedPrincipal](shapes-4.md#subscribedprincipal) | no |  | The principal that has the subscription grant. |
| `subscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | no |  | The location in which the subscription grant is fulfilled. |
| `subscriptionId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$`; deprecated: Multiple subscriptions can exist for a single grant | The ID of the subscription. |

### SubscriptionRequestStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ACCEPTED` |  |
| `REJECTED` |  |

### SubscriptionRequestSummary

- Kind: structure
- The details of the subscription request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription request. |
| `createdBy` | string | yes |  | The Amazon DataZone user who created the subscription request. |
| `updatedBy` | string | no |  | The identifier of the Amazon DataZone user who updated the subscription request. |
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a subscription request exists. |
| `status` | [SubscriptionRequestStatus](shapes-4.md#subscriptionrequeststatus) | yes |  | The status of the subscription request. |
| `createdAt` | timestamp | yes |  | The timestamp of when a subscription request was created. |
| `updatedAt` | timestamp | yes |  | The timestamp of when the subscription request was updated. |
| `requestReason` | string | yes | length 1..4096; sensitive | The reason for the subscription request. |
| `subscribedPrincipals` | list<[SubscribedPrincipal](shapes-4.md#subscribedprincipal)> | yes | length 1..1 | The principals included in the subscription request. |
| `subscribedListings` | list<[SubscribedListing](shapes-3.md#subscribedlisting)> | yes | length 1..1 | The listings included in the subscription request. |
| `reviewerId` | string | no |  | The identifier of the subscription request reviewer. |
| `decisionComment` | string | no | length 1..4096; sensitive | The decision comment of the subscription request. |
| `existingSubscriptionId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the existing subscription. |
| `metadataFormsSummary` | list<[MetadataFormSummary](shapes-2.md#metadataformsummary)> | no |  | The summary of the metadata forms. |
| `defaultSubscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | no |  | The default location in which subscription grants for this subscription request are fulfilled. |

### SubscriptionStatus

- Kind: enum

| Value | Description |
|---|---|
| `APPROVED` |  |
| `REVOKED` |  |
| `CANCELLED` |  |

### SubscriptionSummary

- Kind: structure
- The details of the subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription. |
| `createdBy` | string | yes |  | The Amazon DataZone user who created the subscription. |
| `updatedBy` | string | no |  | The Amazon DataZone user who updated the subscription. |
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a subscription exists. |
| `status` | [SubscriptionStatus](shapes-4.md#subscriptionstatus) | yes |  | The status of the subscription. |
| `createdAt` | timestamp | yes |  | The timestamp of when the subscription was created. |
| `updatedAt` | timestamp | yes |  | The timestamp of when the subscription was updated. |
| `subscribedPrincipal` | [SubscribedPrincipal](shapes-4.md#subscribedprincipal) | yes |  | The principal included in the subscription. |
| `subscribedListing` | [SubscribedListing](shapes-3.md#subscribedlisting) | yes |  | The listing included in the subscription. |
| `subscriptionRequestId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription request for the subscription. |
| `retainPermissions` | boolean | no |  | The retain permissions included in the subscription. |
| `defaultSubscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | no |  | The default location in which grants for this subscription are fulfilled. |

### SubscriptionTargetForm

- Kind: structure
- The details of the subscription target configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `formName` | string | yes | length 1..128; pattern `^(?![0-9_])\w+$\|^_\w*[a-zA-Z0-9]\w*$` | The form name included in the subscription target configuration. |
| `content` | string | yes |  | The content of the subscription target configuration. |

### SubscriptionTargetSummary

- Kind: structure
- The details of the subscription target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription target. |
| `authorizedPrincipals` | list<string> | yes | length 1..20 | The authorized principals included in the subscription target. |
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the subscription target exists. |
| `projectId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project specified in the subscription target. |
| `environmentId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the environment of the subscription target. |
| `name` | string | yes | length 1..256; sensitive | The name of the subscription target. |
| `type` | string | yes |  | The type of the subscription target. |
| `createdBy` | string | yes |  | The Amazon DataZone user who created the subscription target. |
| `updatedBy` | string | no |  | The Amazon DataZone user who updated the subscription target. |
| `createdAt` | timestamp | yes |  | The timestamp of when the subscription target was created. |
| `updatedAt` | timestamp | no |  | The timestamp of when the subscription target was updated. |
| `manageAccessRole` | string | no | pattern `^arn:aws(\|-cn\|-us-gov):iam::\d{12}:(role\|role/service-role)/[\w+=,.@-]*$` | The manage access role specified in the subscription target. |
| `applicableAssetTypes` | list<string> | yes |  | The asset types included in the subscription target. |
| `subscriptionTargetConfig` | list<[SubscriptionTargetForm](shapes-4.md#subscriptiontargetform)> | yes |  | The configuration of the subscription target. |
| `provider` | string | yes |  | The provider of the subscription target. |
| `subscriptionGrantCreationMode` | [SubscriptionGrantCreationMode](shapes-3.md#subscriptiongrantcreationmode) | no |  | Determines the subscription grant creation mode for this target, defining if grants are auto-created upon subscription approval or managed manually. |

### TargetEntityType

- Kind: enum

| Value | Description |
|---|---|
| `DOMAIN_UNIT` |  |
| `ENVIRONMENT_BLUEPRINT_CONFIGURATION` |  |
| `ENVIRONMENT_PROFILE` |  |
| `ASSET_TYPE` |  |

### TaskStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### TermRelations

- Kind: structure
- The details of the term relations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isA` | list<string> | no | length 1..10 | The `isA` property of the term relations. |
| `classifies` | list<string> | no | length 1..10 | The classifies of the term relations. |

### TextMatchItem

- Kind: structure
- A structure indicating matched terms for an attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | string | no | length 1..128 | The name of the attribute. |
| `text` | string | no |  | Snippet of attribute text containing highlighted content. |
| `matchOffsets` | list<[MatchOffset](shapes-2.md#matchoffset)> | no |  | List of offsets indicating matching terms in the TextMatchItem text. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### TimeSeriesDataPointFormInput

- Kind: structure
- The time series data points form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `formName` | string | yes | length 1..128 | The name of the time series data points form. |
| `typeIdentifier` | string | yes | length 1..385; pattern `^(?!\.)[\w\.]*\w$` | The ID of the type of the time series data points form. |
| `typeRevision` | string | no | length 1..64 | The revision type of the time series data points form. |
| `timestamp` | timestamp | yes |  | The timestamp of the time series data points form. |
| `content` | string | no | length ..500000 | The content of the time series data points form. |

### TimeSeriesDataPointFormOutput

- Kind: structure
- The time series data points form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `formName` | string | yes | length 1..128 | The name of the time series data points form. |
| `typeIdentifier` | string | yes | length 1..385; pattern `^(?!\.)[\w\.]*\w$` | The ID of the type of the time series data points form. |
| `typeRevision` | string | no | length 1..64 | The revision type of the time series data points form. |
| `timestamp` | timestamp | yes |  | The timestamp of the time series data points form. |
| `content` | string | no | length ..500000 | The content of the time series data points form. |
| `id` | string | no | pattern `^[a-zA-Z0-9_-]{0,36}$` | The ID of the time series data points form. |

### TimeSeriesDataPointSummaryFormOutput

- Kind: structure
- The summary of the time series data points form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `formName` | string | yes | length 1..128 | The name of the time series data points summary form. |
| `typeIdentifier` | string | yes | length 1..385; pattern `^(?!\.)[\w\.]*\w$` | The type ID of the time series data points summary form. |
| `typeRevision` | string | no | length 1..64 | The type revision of the time series data points summary form. |
| `timestamp` | timestamp | yes |  | The timestamp of the time series data points summary form. |
| `contentSummary` | string | no | length ..20000 | The content of the summary of the time series data points form. |
| `id` | string | no | pattern `^[a-zA-Z0-9_-]{0,36}$` | The ID of the time series data points summary form. |

### TimeSeriesEntityType

- Kind: enum

| Value | Description |
|---|---|
| `ASSET` |  |
| `LISTING` |  |

### TimeoutConfig

- Kind: structure
- The timeout configuration for a notebook run in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `runTimeoutInMinutes` | integer | no | range 60..1440 | The timeout for the notebook run, in minutes. The minimum value is 60 minutes (1 hour), the maximum value is 1440 minutes (24 hours), and the default value is 720 minutes (12 hours). |

### Timezone

- Kind: enum

| Value | Description |
|---|---|
| `UTC` |  |
| `AFRICA_JOHANNESBURG` |  |
| `AMERICA_MONTREAL` |  |
| `AMERICA_SAO_PAULO` |  |
| `ASIA_BAHRAIN` |  |
| `ASIA_BANGKOK` |  |
| `ASIA_CALCUTTA` |  |
| `ASIA_DUBAI` |  |
| `ASIA_HONG_KONG` |  |
| `ASIA_JAKARTA` |  |
| `ASIA_KUALA_LUMPUR` |  |
| `ASIA_SEOUL` |  |
| `ASIA_SHANGHAI` |  |
| `ASIA_SINGAPORE` |  |
| `ASIA_TAIPEI` |  |
| `ASIA_TOKYO` |  |
| `AUSTRALIA_MELBOURNE` |  |
| `AUSTRALIA_SYDNEY` |  |
| `CANADA_CENTRAL` |  |
| `CET` |  |
| `CST6CDT` |  |
| `ETC_GMT` |  |
| `ETC_GMT0` |  |
| `ETC_GMT_ADD_0` |  |
| `ETC_GMT_ADD_1` |  |
| `ETC_GMT_ADD_10` |  |
| `ETC_GMT_ADD_11` |  |
| `ETC_GMT_ADD_12` |  |
| `ETC_GMT_ADD_2` |  |
| `ETC_GMT_ADD_3` |  |
| `ETC_GMT_ADD_4` |  |
| `ETC_GMT_ADD_5` |  |
| `ETC_GMT_ADD_6` |  |
| `ETC_GMT_ADD_7` |  |
| `ETC_GMT_ADD_8` |  |
| `ETC_GMT_ADD_9` |  |
| `ETC_GMT_NEG_0` |  |
| `ETC_GMT_NEG_1` |  |
| `ETC_GMT_NEG_10` |  |
| `ETC_GMT_NEG_11` |  |
| `ETC_GMT_NEG_12` |  |
| `ETC_GMT_NEG_13` |  |
| `ETC_GMT_NEG_14` |  |
| `ETC_GMT_NEG_2` |  |
| `ETC_GMT_NEG_3` |  |
| `ETC_GMT_NEG_4` |  |
| `ETC_GMT_NEG_5` |  |
| `ETC_GMT_NEG_6` |  |
| `ETC_GMT_NEG_7` |  |
| `ETC_GMT_NEG_8` |  |
| `ETC_GMT_NEG_9` |  |
| `EUROPE_DUBLIN` |  |
| `EUROPE_LONDON` |  |
| `EUROPE_PARIS` |  |
| `EUROPE_STOCKHOLM` |  |
| `EUROPE_ZURICH` |  |
| `ISRAEL` |  |
| `MEXICO_GENERAL` |  |
| `MST7MDT` |  |
| `PACIFIC_AUCKLAND` |  |
| `US_CENTRAL` |  |
| `US_EASTERN` |  |
| `US_MOUNTAIN` |  |
| `US_PACIFIC` |  |

### Topic

- Kind: structure
- The topic of the notification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subject` | string | yes |  | The subject of the resource mentioned in a notification. |
| `resource` | [NotificationResource](shapes-2.md#notificationresource) | yes |  |  |
| `role` | [NotificationRole](shapes-2.md#notificationrole) | yes |  | The role of the resource mentioned in a notification. |

### TriggerSource

- Kind: structure
- The source that triggered a notebook run in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [TriggerSourceType](shapes-4.md#triggersourcetype) | no |  | The type of the trigger source. Valid values are `MANUAL`, `SCHEDULED`, and `WORKFLOW`. |
| `name` | string | no |  | The name of the trigger source. |

### TriggerSourceType

- Kind: enum
- The type of trigger source for a notebook run in Amazon SageMaker Unified Studio.

| Value | Description |
|---|---|
| `MANUAL` | The notebook run was triggered manually. |
| `SCHEDULED` | The notebook run was triggered by a schedule. |
| `WORKFLOW` | The notebook run was triggered by a workflow. |

### TypesSearchScope

- Kind: enum

| Value | Description |
|---|---|
| `ASSET_TYPE` |  |
| `FORM_TYPE` |  |
| `LINEAGE_NODE_TYPE` |  |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- You do not have permission to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Unit

- Kind: structure
- The details of the policy of creating an environment.

(no members)

### UseAssetTypePolicyGrantDetail

- Kind: structure
- Specifies the domain unit(s) whose projects can use this asset type while creating asset or asset revisions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainUnitId` | string | no | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit. |

### UserAssignment

- Kind: enum

| Value | Description |
|---|---|
| `AUTOMATIC` |  |
| `MANUAL` |  |

### UserDesignation

- Kind: enum

| Value | Description |
|---|---|
| `PROJECT_OWNER` |  |
| `PROJECT_CONTRIBUTOR` |  |
| `PROJECT_CATALOG_VIEWER` |  |
| `PROJECT_CATALOG_CONSUMER` |  |
| `PROJECT_CATALOG_STEWARD` |  |
| `USER_CREATED_DESIGNATION` |  |

### UserDetails

- Kind: structure
- The user details of a project member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userId` | string | yes |  | The identifier of the Amazon DataZone user. |

### UserPolicyGrantPrincipal

- Kind: union
- The user policy grant principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userIdentifier` | string | no | pattern `(^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$\|^[a-zA-Z_0-9+=,.@-]+$\|^arn:aws:iam::\d{12}:.+$)` | The user ID of the user policy grant principal. |
| `allUsersGrantFilter` | [AllUsersGrantFilter](shapes-1.md#allusersgrantfilter) | no |  | The all users grant filter of the user policy grant principal. |

### UserProfileDetails

- Kind: union
- The user profile details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `iam` | [IamUserProfileDetails](shapes-2.md#iamuserprofiledetails) | no |  | The IAM details of the user profile. |
| `sso` | [SsoUserProfileDetails](shapes-3.md#ssouserprofiledetails) | no |  | The SSO details of the user profile. |

### UserProfileStatus

- Kind: enum

| Value | Description |
|---|---|
| `ASSIGNED` |  |
| `NOT_ASSIGNED` |  |
| `ACTIVATED` |  |
| `DEACTIVATED` |  |

### UserProfileSummary

- Kind: structure
- The details of the user profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | no | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain of the user profile. |
| `id` | string | no | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The ID of the user profile. |
| `type` | [UserProfileType](shapes-4.md#userprofiletype) | no |  | The type of the user profile. |
| `status` | [UserProfileStatus](shapes-4.md#userprofilestatus) | no |  | The status of the user profile. |
| `details` | [UserProfileDetails](shapes-4.md#userprofiledetails) | no |  | The details of the user profile. |

### UserProfileType

- Kind: enum

| Value | Description |
|---|---|
| `IAM` |  |
| `SSO` |  |

### UserSearchType

- Kind: enum

| Value | Description |
|---|---|
| `SSO_USER` |  |
| `DATAZONE_USER` |  |
| `DATAZONE_SSO_USER` |  |
| `DATAZONE_IAM_USER` |  |

### UserType

- Kind: enum

| Value | Description |
|---|---|
| `IAM_USER` |  |
| `IAM_ROLE` |  |
| `SSO_USER` |  |
| `IAM_ROLE_SESSION` |  |

### UsernamePassword

- Kind: structure
- The username and password of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `password` | string | yes | length ..64; sensitive | The password of a connection. |
| `username` | string | yes | length ..64 | The username of a connection. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by the Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### VpcPropertiesInput

- Kind: structure
- The VPC connection properties used when creating a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcId` | string | yes | length ..32; pattern `^vpc-[a-z0-9]+$` | The identifier of the VPC. Must match the pattern `^vpc-[a-z0-9]+$`. Maximum length of 32. |
| `subnetIds` | list<string> | yes | length 1..16 | The subnet IDs of the VPC connection. You can specify between 1 and 16 subnet IDs. |
| `securityGroupId` | string | no | length ..32; pattern `^sg-[a-z0-9]+$` | The security group ID of the VPC connection. Must match the pattern `^sg-[a-z0-9]+$`. Maximum length of 32. |

### VpcPropertiesOutput

- Kind: structure
- The VPC connection properties returned in responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcId` | string | yes | length ..32; pattern `^vpc-[a-z0-9]+$` | The identifier of the VPC. |
| `subnetIds` | list<string> | yes | length 1..16 | The subnet IDs of the VPC connection. |
| `status` | [ConnectionStatus](shapes-1.md#connectionstatus) | yes |  | The status of the VPC connection. |
| `securityGroupId` | string | no | length ..32; pattern `^sg-[a-z0-9]+$` | The security group ID of the VPC connection. |
| `glueConnectionNames` | list<string> | no | length 1..16 | The Amazon Web Services Glue connection names associated with the VPC connection. |

### VpcPropertiesPatch

- Kind: structure
- The VPC connection properties used when updating a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcId` | string | no | length ..32; pattern `^vpc-[a-z0-9]+$` | The identifier of the VPC. |
| `subnetIds` | list<string> | no | length 1..16 | The subnet IDs of the VPC connection. |
| `securityGroupId` | string | no | length ..32; pattern `^sg-[a-z0-9]+$` | The security group ID of the VPC connection. |

### WorkflowsMwaaPropertiesInput

- Kind: structure
- The Amazon MWAA properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mwaaEnvironmentName` | string | no |  | The MWAA environment name. |

### WorkflowsMwaaPropertiesOutput

- Kind: structure
- The Amazon MWAA properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mwaaEnvironmentName` | string | no |  | The MWAA environment name. |

### WorkflowsServerlessPropertiesInput

- Kind: structure
- The MWAA serverless properties.

(no members)

### WorkflowsServerlessPropertiesOutput

- Kind: structure
- The MWAA serverless properties.

(no members)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `SubscriptionGrantSummary`: `subscriptionId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Multiple subscriptions can exist for a single grant").

## Related

- [README](README.md)
