---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-geospatial/service/2020-05-27/sagemaker-geospatial-2020-05-27.json
---

# Amazon SageMaker geospatial capabilities data types (sagemaker-geospatial)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker-geospatial`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-geospatial/service/2020-05-27/sagemaker-geospatial-2020-05-27.json#L279-L285 (shape `CloudMaskingConfigInput`, lines 279-285 of the model file, verbatim):

```json
    "com.amazonaws.sagemakergeospatial#CloudMaskingConfigInput": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Input structure for CloudMasking operation type.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### AreaOfInterest

- Kind: union
- The geographic extent of the Earth Observation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AreaOfInterestGeometry` | [AreaOfInterestGeometry](shapes-1.md#areaofinterestgeometry) | no |  | A GeoJSON object representing the geographic extent in the coordinate space. |

### AreaOfInterestGeometry

- Kind: union
- A GeoJSON object representing the geographic extent in the coordinate space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolygonGeometry` | [PolygonGeometryInput](shapes-1.md#polygongeometryinput) | no |  | The structure representing Polygon Geometry. |
| `MultiPolygonGeometry` | [MultiPolygonGeometryInput](shapes-1.md#multipolygongeometryinput) | no |  | The structure representing the MultiPolygon Geometry. |

### AssetValue

- Kind: structure
- The structure containing the asset properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Href` | string | no |  | Link to the asset object. |

### BandMathConfigInput

- Kind: structure
- Input structure for the BandMath operation type. Defines Predefined and CustomIndices to be computed using BandMath.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredefinedIndices` | list<string> | no | length 1.. | One or many of the supported predefined indices to compute. Allowed values: `NDVI`, `EVI2`, `MSAVI`, `NDWI`, `NDMI`, `NDSI`, and `WDRVI`. |
| `CustomIndices` | [CustomIndicesInput](shapes-1.md#customindicesinput) | no |  | CustomIndices that are computed. |

### CloudMaskingConfigInput

- Kind: structure
- Input structure for CloudMasking operation type.

(no members)

### CloudRemovalConfigInput

- Kind: structure
- Input structure for Cloud Removal Operation type

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlgorithmName` | string | no |  | The name of the algorithm used for cloud removal. |
| `InterpolationValue` | string | no |  | The interpolation value you provide for cloud removal. |
| `TargetBands` | list<string> | no | length 1.. | TargetBands to be returned in the output of CloudRemoval operation. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Updating or deleting a resource can cause an inconsistent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | no |  | Identifier of the resource affected. |

### CustomIndicesInput

- Kind: structure
- Input object defining the custom BandMath indices to compute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operations` | list<[Operation](shapes-1.md#operation)> | no | length 1.. | A list of BandMath indices to compute. |

### EarthObservationJobErrorDetails

- Kind: structure
- The structure representing the errors in an EarthObservationJob.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The type of error in an Earth Observation job. |
| `Message` | string | no |  | A detailed message describing the error in an Earth Observation job. |

### EoCloudCoverInput

- Kind: structure
- The structure representing the EoCloudCover filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LowerBound` | float | yes |  | Lower bound for EoCloudCover. |
| `UpperBound` | float | yes |  | Upper bound for EoCloudCover. |

### ExportErrorDetails

- Kind: structure
- The structure for returning the export error details in a GetEarthObservationJob.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportResults` | [ExportErrorDetailsOutput](shapes-1.md#exporterrordetailsoutput) | no |  | The structure for returning the export error details while exporting results of an Earth Observation job. |
| `ExportSourceImages` | [ExportErrorDetailsOutput](shapes-1.md#exporterrordetailsoutput) | no |  | The structure for returning the export error details while exporting the source images of an Earth Observation job. |

### ExportErrorDetailsOutput

- Kind: structure
- The structure representing the errors in an export EarthObservationJob operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The type of error in an export EarthObservationJob operation. |
| `Message` | string | no |  | A detailed message describing the error in an export EarthObservationJob operation. |

### ExportS3DataInput

- Kind: structure
- The structure containing the Amazon S3 path to export the Earth Observation job output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | pattern `^s3://([^/]+)/?(.*)$` | The URL to the Amazon S3 data input. |
| `KmsKeyId` | string | no | length 0..2048 | The Key Management Service key ID for server-side encryption. |

### ExportVectorEnrichmentJobOutputConfig

- Kind: structure
- An object containing information about the output file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Data` | [VectorEnrichmentJobS3Data](shapes-1.md#vectorenrichmentjobs3data) | yes |  | The input structure for Amazon S3 data; representing the Amazon S3 location of the input data objects. |

### Filter

- Kind: structure
- The structure representing the filters supported by a RasterDataCollection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the filter. |
| `Type` | string | yes |  | The type of the filter being used. |
| `Minimum` | float | no |  | The minimum value of the filter. |
| `Maximum` | float | no |  | The maximum value of the filter. |

### GeoMosaicConfigInput

- Kind: structure
- Input configuration information for the geomosaic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlgorithmName` | string | no |  | The name of the algorithm being used for geomosaic. |
| `TargetBands` | list<string> | no | length 1.. | The target bands for geomosaic. |

### Geometry

- Kind: structure
- The structure representing a Geometry in terms of Type and Coordinates as per GeoJson spec.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | yes |  | GeoJson Geometry types like Polygon and MultiPolygon. |
| `Coordinates` | list<list<list<double>>> | yes | length 1.. | The coordinates of the GeoJson Geometry. |

### InputConfigInput

- Kind: structure
- Input configuration information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PreviousEarthObservationJobArn` | string | no | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:earth-observation-job/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the previous Earth Observation job. |
| `RasterDataCollectionQuery` | [RasterDataCollectionQueryInput](shapes-1.md#rasterdatacollectionqueryinput) | no |  | The structure representing the RasterDataCollection Query consisting of the Area of Interest, RasterDataCollectionArn,TimeRange and Property Filters. |

### InputConfigOutput

- Kind: structure
- The InputConfig for an EarthObservationJob response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PreviousEarthObservationJobArn` | string | no | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:earth-observation-job/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the previous Earth Observation job. |
| `RasterDataCollectionQuery` | [RasterDataCollectionQueryOutput](shapes-1.md#rasterdatacollectionqueryoutput) | no |  | The structure representing the RasterDataCollection Query consisting of the Area of Interest, RasterDataCollectionArn, RasterDataCollectionName, TimeRange, and Property Filters. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception, or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | no |  |  |

### ItemSource

- Kind: structure
- The structure representing the items in the response for SearchRasterDataCollection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | A unique Id for the source item. |
| `Geometry` | [Geometry](shapes-1.md#geometry) | yes |  | The item Geometry in GeoJson format. |
| `Assets` | map<string, [AssetValue](shapes-1.md#assetvalue)> | no |  | This is a dictionary of Asset Objects data associated with the Item that can be downloaded or streamed, each with a unique key. |
| `DateTime` | timestamp | yes |  | The searchable date and time of the item, in UTC. |
| `Properties` | [Properties](shapes-1.md#properties) | no |  | This field contains additional properties of the item. |

### JobConfigInput

- Kind: union
- The input structure for the JobConfig in an EarthObservationJob.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BandMathConfig` | [BandMathConfigInput](shapes-1.md#bandmathconfiginput) | no |  | An object containing information about the job configuration for BandMath. |
| `ResamplingConfig` | [ResamplingConfigInput](shapes-1.md#resamplingconfiginput) | no |  | An object containing information about the job configuration for resampling. |
| `TemporalStatisticsConfig` | [TemporalStatisticsConfigInput](shapes-1.md#temporalstatisticsconfiginput) | no |  | An object containing information about the job configuration for temporal statistics. |
| `CloudRemovalConfig` | [CloudRemovalConfigInput](shapes-1.md#cloudremovalconfiginput) | no |  | An object containing information about the job configuration for cloud removal. |
| `ZonalStatisticsConfig` | [ZonalStatisticsConfigInput](shapes-1.md#zonalstatisticsconfiginput) | no |  | An object containing information about the job configuration for zonal statistics. |
| `GeoMosaicConfig` | [GeoMosaicConfigInput](shapes-1.md#geomosaicconfiginput) | no |  | An object containing information about the job configuration for geomosaic. |
| `StackConfig` | [StackConfigInput](shapes-1.md#stackconfiginput) | no |  | An object containing information about the job configuration for a Stacking Earth Observation job. |
| `CloudMaskingConfig` | [CloudMaskingConfigInput](shapes-1.md#cloudmaskingconfiginput) | no |  | An object containing information about the job configuration for cloud masking. |
| `LandCoverSegmentationConfig` | [LandCoverSegmentationConfigInput](shapes-1.md#landcoversegmentationconfiginput) | no |  | An object containing information about the job configuration for land cover segmentation. |

### LandCoverSegmentationConfigInput

- Kind: structure
- The input structure for Land Cover Operation type.

(no members)

### LandsatCloudCoverLandInput

- Kind: structure
- The structure representing Land Cloud Cover property for Landsat data collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LowerBound` | float | yes |  | The minimum value for Land Cloud Cover property filter. This will filter items having Land Cloud Cover greater than or equal to this value. |
| `UpperBound` | float | yes |  | The maximum value for Land Cloud Cover property filter. This will filter items having Land Cloud Cover less than or equal to this value. |

### ListEarthObservationJobOutputConfig

- Kind: structure
- An object containing information about the output file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the list of the Earth Observation jobs. |
| `Name` | string | yes |  | The names of the Earth Observation jobs in the list. |
| `CreationTime` | timestamp | yes |  | The creation time. |
| `DurationInSeconds` | integer | yes |  | The duration of the session, in seconds. |
| `Status` | string | yes |  | The status of the list of the Earth Observation jobs. |
| `OperationType` | string | yes |  | The operation type for an Earth Observation job. |
| `Tags` | map<string, string> | no |  | Each tag consists of a key and a value. |

### ListVectorEnrichmentJobOutputConfig

- Kind: structure
- An object containing information about the output file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:vector-enrichment-job/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the list of the Vector Enrichment jobs. |
| `Name` | string | yes |  | The names of the Vector Enrichment jobs in the list. |
| `Type` | string | yes |  | The type of the list of Vector Enrichment jobs. |
| `CreationTime` | timestamp | yes |  | The creation time. |
| `DurationInSeconds` | integer | yes |  | The duration of the session, in seconds. |
| `Status` | string | yes |  | The status of the Vector Enrichment jobs list. |
| `Tags` | map<string, string> | no |  | Each tag consists of a key and a value. |

### MapMatchingConfig

- Kind: structure
- The input structure for Map Matching operation type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdAttributeName` | string | yes |  | The field name for the data that describes the identifier representing a collection of GPS points belonging to an individual trace. |
| `YAttributeName` | string | yes |  | The name of the Y-attribute |
| `XAttributeName` | string | yes |  | The name of the X-attribute |
| `TimestampAttributeName` | string | yes |  | The name of the timestamp attribute. |

### MultiPolygonGeometryInput

- Kind: structure
- The structure representing Polygon Geometry based on the [GeoJson spec](https://www.rfc-editor.org/rfc/rfc7946#section-3.1.6).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Coordinates` | list<list<list<list<double>>>> | yes |  | The coordinates of the multipolygon geometry. |

### Operation

- Kind: structure
- Represents an arithmetic operation to compute spectral index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the operation. |
| `Equation` | string | yes |  | Textual representation of the math operation; Equation used to compute the spectral index. |
| `OutputType` | string | no |  | The type of the operation. |

### OutputBand

- Kind: structure
- A single EarthObservationJob output band.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BandName` | string | yes |  | The name of the band. |
| `OutputDataType` | string | yes |  | The datatype of the output band. |

### OutputConfigInput

- Kind: structure
- The response structure for an OutputConfig returned by an ExportEarthObservationJob.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Data` | [ExportS3DataInput](shapes-1.md#exports3datainput) | yes |  | Path to Amazon S3 storage location for the output configuration file. |

### OutputResolutionResamplingInput

- Kind: structure
- OutputResolution Configuration indicating the target resolution for the output of Resampling operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserDefined` | [UserDefined](shapes-1.md#userdefined) | yes |  | User Defined Resolution for the output of Resampling operation defined by value and unit. |

### OutputResolutionStackInput

- Kind: structure
- The input structure representing Output Resolution for Stacking Operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Predefined` | string | no |  | A string value representing Predefined Output Resolution for a stacking operation. Allowed values are `HIGHEST`, `LOWEST`, and `AVERAGE`. |
| `UserDefined` | [UserDefined](shapes-1.md#userdefined) | no |  | The structure representing User Output Resolution for a Stacking operation defined as a value and unit. |

### PlatformInput

- Kind: structure
- The input structure for specifying Platform. Platform refers to the unique name of the specific platform the instrument is attached to. For satellites it is the name of the satellite, eg. landsat-8 (Landsat-8), sentinel-2a.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | yes |  | The value of the platform. |
| `ComparisonOperator` | string | no |  | The ComparisonOperator to use with PlatformInput. |

### PolygonGeometryInput

- Kind: structure
- The structure representing Polygon Geometry based on the [GeoJson spec](https://www.rfc-editor.org/rfc/rfc7946#section-3.1.6).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Coordinates` | list<list<list<double>>> | yes | length 1.. | Coordinates representing a Polygon based on the [GeoJson spec](https://www.rfc-editor.org/rfc/rfc7946#section-3.1.6). |

### Properties

- Kind: structure
- Properties associated with the Item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EoCloudCover` | float | no |  | Estimate of cloud cover. |
| `ViewOffNadir` | float | no |  | The angle from the sensor between nadir (straight down) and the scene center. Measured in degrees (0-90). |
| `ViewSunAzimuth` | float | no |  | The sun azimuth angle. From the scene center point on the ground, this is the angle between truth north and the sun. Measured clockwise in degrees (0-360). |
| `ViewSunElevation` | float | no |  | The sun elevation angle. The angle from the tangent of the scene center point to the sun. Measured from the horizon in degrees (-90-90). Negative values indicate the sun is below the horizon, e.g. sun elevation of -10° means the data was captured during [nautical twilight](https://www.timeanddate.com/astronomy/different-types-twilight.html). |
| `Platform` | string | no |  | Platform property. Platform refers to the unique name of the specific platform the instrument is attached to. For satellites it is the name of the satellite, eg. landsat-8 (Landsat-8), sentinel-2a. |
| `LandsatCloudCoverLand` | float | no |  | Land cloud cover for Landsat Data Collection. |

### Property

- Kind: union
- Represents a single searchable property to search on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EoCloudCover` | [EoCloudCoverInput](shapes-1.md#eocloudcoverinput) | no |  | The structure representing EoCloudCover property filter containing a lower bound and upper bound. |
| `ViewOffNadir` | [ViewOffNadirInput](shapes-1.md#viewoffnadirinput) | no |  | The structure representing ViewOffNadir property filter containing a lower bound and upper bound. |
| `ViewSunAzimuth` | [ViewSunAzimuthInput](shapes-1.md#viewsunazimuthinput) | no |  | The structure representing ViewSunAzimuth property filter containing a lower bound and upper bound. |
| `ViewSunElevation` | [ViewSunElevationInput](shapes-1.md#viewsunelevationinput) | no |  | The structure representing ViewSunElevation property filter containing a lower bound and upper bound. |
| `Platform` | [PlatformInput](shapes-1.md#platforminput) | no |  | The structure representing Platform property filter consisting of value and comparison operator. |
| `LandsatCloudCoverLand` | [LandsatCloudCoverLandInput](shapes-1.md#landsatcloudcoverlandinput) | no |  | The structure representing Land Cloud Cover property filter for Landsat collection containing a lower bound and upper bound. |

### PropertyFilter

- Kind: structure
- The structure representing a single PropertyFilter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Property` | [Property](shapes-1.md#property) | yes |  | Represents a single property to match with when searching a raster data collection. |

### PropertyFilters

- Kind: structure
- A list of PropertyFilter objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Properties` | list<[PropertyFilter](shapes-1.md#propertyfilter)> | no |  | A list of Property Filters. |
| `LogicalOperator` | string | no |  | The Logical Operator used to combine the Property Filters. |

### RasterDataCollectionMetadata

- Kind: structure
- Response object containing details for a specific RasterDataCollection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the raster data collection. |
| `Arn` | string | yes | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:raster-data-collection/(public\|premium\|user)/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the raster data collection. |
| `Type` | string | yes |  | The type of raster data collection. |
| `Description` | string | yes |  | A description of the raster data collection. |
| `DescriptionPageUrl` | string | no |  | The description URL of the raster data collection. |
| `SupportedFilters` | list<[Filter](shapes-1.md#filter)> | yes |  | The list of filters supported by the raster data collection. |
| `Tags` | map<string, string> | no |  | Each tag consists of a key and a value. |

### RasterDataCollectionQueryInput

- Kind: structure
- The input structure for Raster Data Collection Query containing the Area of Interest, TimeRange Filters, and Property Filters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RasterDataCollectionArn` | string | yes | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:raster-data-collection/(public\|premium\|user)/[a-z0-9]{12,}$` | The Amazon Resource Name (ARN) of the raster data collection. |
| `TimeRangeFilter` | [TimeRangeFilterInput](shapes-1.md#timerangefilterinput) | yes | sensitive | The TimeRange Filter used in the RasterDataCollection Query. |
| `AreaOfInterest` | [AreaOfInterest](shapes-1.md#areaofinterest) | no |  | The area of interest being queried for the raster data collection. |
| `PropertyFilters` | [PropertyFilters](shapes-1.md#propertyfilters) | no |  | The list of Property filters used in the Raster Data Collection Query. |

### RasterDataCollectionQueryOutput

- Kind: structure
- The output structure contains the Raster Data Collection Query input along with some additional metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RasterDataCollectionArn` | string | yes | pattern `^arn:aws[a-z-]{0,12}:sagemaker-geospatial:[a-z0-9-]{1,25}:[0-9]{12}:raster-data-collection/(public\|premium\|user)/[a-z0-9]{12,}$` | The ARN of the Raster Data Collection against which the search is done. |
| `RasterDataCollectionName` | string | yes |  | The name of the raster data collection. |
| `TimeRangeFilter` | [TimeRangeFilterOutput](shapes-1.md#timerangefilteroutput) | yes | sensitive | The TimeRange filter used in the search. |
| `AreaOfInterest` | [AreaOfInterest](shapes-1.md#areaofinterest) | no |  | The Area of Interest used in the search. |
| `PropertyFilters` | [PropertyFilters](shapes-1.md#propertyfilters) | no |  | Property filters used in the search. |

### RasterDataCollectionQueryWithBandFilterInput

- Kind: structure
- This is a RasterDataCollectionQueryInput containing AreaOfInterest, Time Range filter and Property filters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeRangeFilter` | [TimeRangeFilterInput](shapes-1.md#timerangefilterinput) | yes | sensitive | The TimeRange Filter used in the search query. |
| `AreaOfInterest` | [AreaOfInterest](shapes-1.md#areaofinterest) | no |  | The Area of interest to be used in the search query. |
| `PropertyFilters` | [PropertyFilters](shapes-1.md#propertyfilters) | no |  | The Property Filters used in the search query. |
| `BandFilter` | list<string> | no | length 1.. | The list of Bands to be displayed in the result for each item. |

### ResamplingConfigInput

- Kind: structure
- The structure representing input for resampling operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputResolution` | [OutputResolutionResamplingInput](shapes-1.md#outputresolutionresamplinginput) | yes |  | The structure representing output resolution (in target georeferenced units) of the result of resampling operation. |
| `AlgorithmName` | string | no |  | The name of the algorithm used for resampling. |
| `TargetBands` | list<string> | no | length 1.. | Bands used in the operation. If no target bands are specified, it uses all bands available in the input. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request references a resource which does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | no |  | Identifier of the resource that was not found. |

### ReverseGeocodingConfig

- Kind: structure
- The input structure for Reverse Geocoding operation type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `YAttributeName` | string | yes |  | The field name for the data that describes y-axis coordinate, eg. latitude of a point. |
| `XAttributeName` | string | yes |  | The field name for the data that describes x-axis coordinate, eg. longitude of a point. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You have exceeded the service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | no |  | Identifier of the resource affected. |

### StackConfigInput

- Kind: structure
- The input structure for Stacking Operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputResolution` | [OutputResolutionStackInput](shapes-1.md#outputresolutionstackinput) | no |  | The structure representing output resolution (in target georeferenced units) of the result of stacking operation. |
| `TargetBands` | list<string> | no | length 1.. | A list of bands to be stacked in the specified order. When the parameter is not provided, all the available bands in the data collection are stacked in the alphabetical order of their asset names. |

### TemporalStatisticsConfigInput

- Kind: structure
- The structure representing the configuration for Temporal Statistics operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupBy` | string | no |  | The input for the temporal statistics grouping by time frequency option. |
| `Statistics` | list<string> | yes | length 1.. | The list of the statistics method options. |
| `TargetBands` | list<string> | no | length 1.. | The list of target band names for the temporal statistic to calculate. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | no |  |  |

### TimeRangeFilterInput

- Kind: structure
- The input for the time-range filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | yes |  | The start time for the time-range filter. |
| `EndTime` | timestamp | yes |  | The end time for the time-range filter. |

### TimeRangeFilterOutput

- Kind: structure
- The output structure of the time range filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | yes |  | The starting time for the time range filter. |
| `EndTime` | timestamp | yes |  | The ending time for the time range filter. |

### UserDefined

- Kind: structure
- The output resolution (in target georeferenced units) of the result of the operation

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | float | yes |  | The value for output resolution of the result. |
| `Unit` | string | yes |  | The units for output resolution of the result. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | no |  |  |

### VectorEnrichmentJobConfig

- Kind: union
- It contains configs such as ReverseGeocodingConfig and MapMatchingConfig.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReverseGeocodingConfig` | [ReverseGeocodingConfig](shapes-1.md#reversegeocodingconfig) | no |  | The input structure for Reverse Geocoding operation type. |
| `MapMatchingConfig` | [MapMatchingConfig](shapes-1.md#mapmatchingconfig) | no |  | The input structure for Map Matching operation type. |

### VectorEnrichmentJobDataSourceConfigInput

- Kind: union
- The input structure for the data source that represents the storage type of the input data objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Data` | [VectorEnrichmentJobS3Data](shapes-1.md#vectorenrichmentjobs3data) | no |  | The input structure for the Amazon S3 data that represents the Amazon S3 location of the input data objects. |

### VectorEnrichmentJobErrorDetails

- Kind: structure
- VectorEnrichmentJob error details in response from GetVectorEnrichmentJob.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorType` | string | no |  | The type of error generated during the Vector Enrichment job. |
| `ErrorMessage` | string | no |  | A message that you define and then is processed and rendered by the Vector Enrichment job when the error occurs. |

### VectorEnrichmentJobExportErrorDetails

- Kind: structure
- VectorEnrichmentJob export error details in response from GetVectorEnrichmentJob.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The output error details for an Export operation on a Vector Enrichment job. |
| `Message` | string | no |  | The message providing details about the errors generated during the Vector Enrichment job. |

### VectorEnrichmentJobInputConfig

- Kind: structure
- The input structure for the InputConfig in a VectorEnrichmentJob.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentType` | string | yes |  | The input structure that defines the data source file type. |
| `DataSourceConfig` | [VectorEnrichmentJobDataSourceConfigInput](shapes-1.md#vectorenrichmentjobdatasourceconfiginput) | yes |  | The input structure for the data source that represents the storage type of the input data objects. |

### VectorEnrichmentJobS3Data

- Kind: structure
- The Amazon S3 data for the Vector Enrichment job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | pattern `^s3://([^/]+)/?(.*)$` | The URL to the Amazon S3 data for the Vector Enrichment job. |
| `KmsKeyId` | string | no | length 0..2048 | The Key Management Service key ID for server-side encryption. |

### ViewOffNadirInput

- Kind: structure
- The input structure for specifying ViewOffNadir property filter. ViewOffNadir refers to the angle from the sensor between nadir (straight down) and the scene center. Measured in degrees (0-90).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LowerBound` | float | yes |  | The minimum value for ViewOffNadir property filter. This filters items having ViewOffNadir greater than or equal to this value. |
| `UpperBound` | float | yes |  | The maximum value for ViewOffNadir property filter. This filters items having ViewOffNadir lesser than or equal to this value. |

### ViewSunAzimuthInput

- Kind: structure
- The input structure for specifying ViewSunAzimuth property filter. ViewSunAzimuth refers to the Sun azimuth angle. From the scene center point on the ground, this is the angle between truth north and the sun. Measured clockwise in degrees (0-360).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LowerBound` | float | yes |  | The minimum value for ViewSunAzimuth property filter. This filters items having ViewSunAzimuth greater than or equal to this value. |
| `UpperBound` | float | yes |  | The maximum value for ViewSunAzimuth property filter. This filters items having ViewSunAzimuth lesser than or equal to this value. |

### ViewSunElevationInput

- Kind: structure
- The input structure for specifying ViewSunElevation angle property filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LowerBound` | float | yes |  | The lower bound to view the sun elevation. |
| `UpperBound` | float | yes |  | The upper bound to view the sun elevation. |

### ZonalStatisticsConfigInput

- Kind: structure
- The structure representing input configuration of ZonalStatistics operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ZoneS3Path` | string | yes | pattern `^s3://([^/]+)/?(.*)$` | The Amazon S3 path pointing to the GeoJSON containing the polygonal zones. |
| `Statistics` | list<string> | yes | length 1.. | List of zonal statistics to compute. |
| `TargetBands` | list<string> | no | length 1.. | Bands used in the operation. If no target bands are specified, it uses all bands available input. |
| `ZoneS3PathKmsKeyId` | string | no | length 0..2048 | The Amazon Resource Name (ARN) or an ID of a Amazon Web Services Key Management Service (Amazon Web Services KMS) key that Amazon SageMaker uses to decrypt your output artifacts with Amazon S3 server-side encryption. The SageMaker execution role must have `kms:GenerateDataKey` permission.<br>The `KmsKeyId` can be any of the following formats:<br>- // KMS Key ID<br>`"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- // Amazon Resource Name (ARN) of a KMS Key<br>`"arn:aws:kms:<region>:<account>:key/<key-id-12ab-34cd-56ef-1234567890ab>"`<br>For more information about key identifiers, see [Key identifiers (KeyID)](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-id) in the Amazon Web Services Key Management Service (Amazon Web Services KMS) documentation. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-geospatial/service/2020-05-27/sagemaker-geospatial-2020-05-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
