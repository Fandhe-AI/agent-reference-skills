---
source: https://dlp.googleapis.com/$discovery/rest?version=v2
---

# Sensitive Data Protection (DLP) message schemas (dlp) (part 2/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/dlp/`.

### `GooglePrivacyDlpV2FileLabel`

- Represents a file label.
- Version: v2

### `GooglePrivacyDlpV2FileLabelInfoType`

- Configuration for a custom infoType that detects file labels.
- Version: v2

### `GooglePrivacyDlpV2FileSet`

- Set of files to scan.
- Version: v2

### `GooglePrivacyDlpV2FileStoreCollection`

- Match file stores (e.g. buckets) using filters.
- Version: v2

### `GooglePrivacyDlpV2FileStoreDataProfile`

- The profile for a file store. \* Cloud Storage: maps 1:1 with a bucket. \* Amazon S3: maps 1:1 with a bucket.
- Version: v2

### `GooglePrivacyDlpV2FileStoreInfoTypeSummary`

- Information regarding the discovered InfoType.
- Version: v2

### `GooglePrivacyDlpV2FileStoreRegex`

- A pattern to match against one or more file stores.
- Version: v2

### `GooglePrivacyDlpV2FileStoreRegexes`

- A collection of regular expressions to determine what file store to match against.
- Version: v2

### `GooglePrivacyDlpV2Finding`

- Represents a piece of potentially sensitive content.
- Version: v2

### `GooglePrivacyDlpV2FindingLimits`

- Configuration to control the number of findings returned for inspection. This is not used for de-identification or data profiling. When redacting sensitive data from images, finding limits don't apply. They can cause unexpected or inconsistent results, where only some data is redacted. Don't include finding limits in RedactImage requests. Otherwise, Cloud DLP returns an error.
- Version: v2

### `GooglePrivacyDlpV2FinishDlpJobRequest`

- The request message for finishing a DLP hybrid job.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2FixedSizeBucketingConfig`

- Buckets values based on fixed size ranges. The Bucketing transformation can provide all of this functionality, but requires more configuration. This message is provided as a convenience to the user for simple bucketing strategies. The transformed value will be a hyphenated string of {lower_bound}-{upper_bound}. For example, if lower_bound = 10 and upper_bound = 20, all values that are within this bucket will be replaced with "10-20". This can be used on data of type: double, long. If the bound Value type differs from the type of data being transformed, we will first attempt converting the type of the data to be transformed to match the type of the bound before comparing. See https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-bucketing to learn more.
- Version: v2

### `GooglePrivacyDlpV2FullyInside`

- Defines a condition where one bounding box is fully inside another.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2GlobalProcessing`

- Processing occurs in the global region.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2GoogleDriveLabel`

- Google Drive labels published by Google.
- Version: v2

### `GooglePrivacyDlpV2GoogleDriveLabelMetadata`

- Google Drive labels published by Google.
- Version: v2

### `GooglePrivacyDlpV2HotwordRule`

- The rule that adjusts the likelihood of findings within a certain proximity of hotwords.
- Version: v2

### `GooglePrivacyDlpV2HybridContentItem`

- An individual hybrid item to inspect. Will be stored temporarily during processing.
- Version: v2

### `GooglePrivacyDlpV2HybridFindingDetails`

- Populate to associate additional data with each finding.
- Version: v2

### `GooglePrivacyDlpV2HybridInspectDlpJobRequest`

- Request to search for potentially sensitive info in a custom location.
- Version: v2

### `GooglePrivacyDlpV2HybridInspectJobTriggerRequest`

- Request to search for potentially sensitive info in a custom location.
- Version: v2

### `GooglePrivacyDlpV2HybridInspectResponse`

- Quota exceeded errors will be thrown once quota has been met.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2HybridInspectStatistics`

- Statistics related to processing hybrid inspect requests.
- Version: v2

### `GooglePrivacyDlpV2HybridOptions`

- Configuration to control jobs where the content being inspected is outside of Google Cloud Platform.
- Version: v2

### `GooglePrivacyDlpV2ImageContainmentType`

- Specifies the relationship between bounding boxes for image findings.
- Version: v2

### `GooglePrivacyDlpV2ImageFallbackLocation`

- Configure image processing to fall back to any of the following processing options if image processing is unavailable in the original request location.
- Version: v2

### `GooglePrivacyDlpV2ImageLocation`

- Location of the finding within an image.
- Version: v2

### `GooglePrivacyDlpV2ImageRedactionConfig`

- Configuration for determining how redaction of images should occur.
- Version: v2

### `GooglePrivacyDlpV2ImageTransformation`

- Configuration for determining how redaction of images should occur.
- Version: v2

### `GooglePrivacyDlpV2ImageTransformations`

- A type of transformation that is applied over images.
- Version: v2

### `GooglePrivacyDlpV2InfoType`

- Type of information detected by the API.
- Version: v2

### `GooglePrivacyDlpV2InfoTypeCategory`

- Classification of infoTypes to organize them according to geographic location, industry, and data type.
- Version: v2

### `GooglePrivacyDlpV2InfoTypeCondition`

- A info type based condition.
- Version: v2

### `GooglePrivacyDlpV2InfoTypeDescription`

- InfoType description.
- Version: v2

### `GooglePrivacyDlpV2InfoTypeLikelihood`

- Configuration for setting a minimum likelihood per infotype. Used to customize the minimum likelihood level for specific infotypes in the request. For example, use this if you want to lower the precision for PERSON_NAME without lowering the precision for the other infotypes in the request.
- Version: v2

### `GooglePrivacyDlpV2InfoTypeLimit`

- Max findings configuration per infoType, per content item or long running DlpJob.
- Version: v2

### `GooglePrivacyDlpV2InfoTypeStats`

- Statistics regarding a specific InfoType.
- Version: v2

### `GooglePrivacyDlpV2InfoTypeSummary`

- The infoType details for this column.
- Version: v2

### `GooglePrivacyDlpV2InfoTypeTransformation`

- A transformation to apply to text that is identified as a specific info_type.
- Version: v2

### `GooglePrivacyDlpV2InfoTypeTransformations`

- A type of transformation that will scan unstructured text and apply various `PrimitiveTransformation`s to each finding, where the transformation is applied to only values that were identified as a specific info_type.
- Version: v2

### `GooglePrivacyDlpV2InfoTypes`

- Info types to match.
- Version: v2

### `GooglePrivacyDlpV2InspectConfig`

- Configuration description of the scanning process. When used with redactContent only info_types and min_likelihood are currently used.
- Version: v2

### `GooglePrivacyDlpV2InspectContentRequest`

- Request to search for potentially sensitive info in a ContentItem.
- Version: v2

### `GooglePrivacyDlpV2InspectContentResponse`

- Results of inspecting an item.
- Version: v2

### `GooglePrivacyDlpV2InspectDataSourceDetails`

- The results of an inspect DataSource job.
- Version: v2

### `GooglePrivacyDlpV2InspectJobConfig`

- Controls what and how to inspect for findings.
- Version: v2

### `GooglePrivacyDlpV2InspectResult`

- All the findings for a single scanned item.
- Version: v2

### `GooglePrivacyDlpV2InspectTemplate`

- The inspectTemplate contains a configuration (set of types of sensitive data to be detected) to be used anywhere you otherwise would normally specify InspectConfig. See https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-templates to learn more.
- Version: v2

### `GooglePrivacyDlpV2InspectionRule`

- A single inspection rule to be applied to infoTypes, specified in `InspectionRuleSet`.
- Version: v2

### `GooglePrivacyDlpV2InspectionRuleSet`

- Rule set for modifying a set of infoTypes to alter behavior under certain circumstances, depending on the specific details of the rules within the set.
- Version: v2

### `GooglePrivacyDlpV2JobNotificationEmails`

- Sends an email when the job completes. The email goes to IAM project owners and technical Essential Contacts (https://docs.cloud.google.com/resource-manager/docs/managing-notification-contacts).
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2JobTrigger`

- Contains a configuration to make API calls on a repeating basis. See https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-job-triggers to learn more.
- Version: v2

### `GooglePrivacyDlpV2KAnonymityConfig`

- k-anonymity metric, used for analysis of reidentification risk.
- Version: v2

### `GooglePrivacyDlpV2KAnonymityEquivalenceClass`

- The set of columns' values that share the same ldiversity value
- Version: v2

### `GooglePrivacyDlpV2KAnonymityHistogramBucket`

- Histogram of k-anonymity equivalence classes.
- Version: v2

### `GooglePrivacyDlpV2KAnonymityResult`

- Result of the k-anonymity computation.
- Version: v2

### `GooglePrivacyDlpV2KMapEstimationConfig`

- Reidentifiability metric. This corresponds to a risk model similar to what is called "journalist risk" in the literature, except the attack dataset is statistically modeled instead of being perfectly known. This can be done using publicly available data (like the US Census), or using a custom statistical model (indicated as one or several BigQuery tables), or by extrapolating from the distribution of values in the input dataset.
- Version: v2

### `GooglePrivacyDlpV2KMapEstimationHistogramBucket`

- A KMapEstimationHistogramBucket message with the following values: min_anonymity: 3 max_anonymity: 5 frequency: 42 means that there are 42 records whose quasi-identifier values correspond to 3, 4 or 5 people in the overlying population. An important particular case is when min_anonymity = max_anonymity = 1: the frequency field then corresponds to the number of uniquely identifiable records.
- Version: v2

### `GooglePrivacyDlpV2KMapEstimationQuasiIdValues`

- A tuple of values for the quasi-identifier columns.
- Version: v2

### `GooglePrivacyDlpV2KMapEstimationResult`

- Result of the reidentifiability analysis. Note that these results are an estimation, not exact values.
- Version: v2

### `GooglePrivacyDlpV2Key`

- A unique identifier for a Datastore entity. If a key's partition ID or any of its path kinds or names are reserved/read-only, the key is reserved/read-only. A reserved/read-only key is forbidden in certain documented contexts.
- Version: v2

### `GooglePrivacyDlpV2KeyValueMetadataLabel`

- The metadata key that contains a finding.
- Version: v2

### `GooglePrivacyDlpV2KeyValueMetadataProperty`

- A key-value pair in the Metadata.
- Version: v2

### `GooglePrivacyDlpV2KindExpression`

- A representation of a Datastore kind.
- Version: v2

### `GooglePrivacyDlpV2KmsWrappedCryptoKey`

- Include to use an existing data crypto key wrapped by KMS. The wrapped key must be a 128-, 192-, or 256-bit key. Authorization requires the following IAM permissions when sending a request to perform a crypto transformation using a KMS-wrapped crypto key: dlp.kms.encrypt For more information, see Creating a wrapped key (https://docs.cloud.google.com/sensitive-data-protection/docs/create-wrapped-key). Note: When you use Cloud KMS for cryptographic operations, charges apply (https://cloud.google.com/kms/pricing).
- Version: v2

### `GooglePrivacyDlpV2LDiversityConfig`

- l-diversity metric, used for analysis of reidentification risk.
- Version: v2

### `GooglePrivacyDlpV2LDiversityEquivalenceClass`

- The set of columns' values that share the same ldiversity value.
- Version: v2

### `GooglePrivacyDlpV2LDiversityHistogramBucket`

- Histogram of l-diversity equivalence class sensitive value frequencies.
- Version: v2

### `GooglePrivacyDlpV2LDiversityResult`

- Result of the l-diversity computation.
- Version: v2

### `GooglePrivacyDlpV2LabelField`

- The field values of the Google Drive label to match.
- Version: v2

### `GooglePrivacyDlpV2LabelFieldMetadata`

- The field values of the Google Drive label
- Version: v2

### `GooglePrivacyDlpV2LargeCustomDictionaryConfig`

- Configuration for a custom dictionary created from a data source of any size up to the maximum size defined in the limits (https://docs.cloud.google.com/sensitive-data-protection/limits) page. The artifacts of dictionary creation are stored in the specified Cloud Storage location. Consider using `CustomInfoType.Dictionary` for smaller dictionaries that satisfy the size requirements.
- Version: v2

### `GooglePrivacyDlpV2LargeCustomDictionaryStats`

- Summary statistics of a custom dictionary.
- Version: v2

### `GooglePrivacyDlpV2LeaveUntransformed`

- Skips the data without modifying it if the requested transformation would cause an error. For example, if a `DateShift` transformation were applied an an IP address, this mode would leave the IP address unchanged in the response.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2LikelihoodAdjustment`

- Message for specifying an adjustment to the likelihood of a finding as part of a detection rule.
- Version: v2

### `GooglePrivacyDlpV2ListColumnDataProfilesResponse`

- List of profiles generated for a given organization or project.
- Version: v2

### `GooglePrivacyDlpV2ListConnectionsResponse`

- Response message for ListConnections.
- Version: v2

### `GooglePrivacyDlpV2ListContentPoliciesResponse`

- Response message for ListContentPolicies.
- Version: v2

### `GooglePrivacyDlpV2ListDeidentifyTemplatesResponse`

- Response message for ListDeidentifyTemplates.
- Version: v2

### `GooglePrivacyDlpV2ListDiscoveryConfigsResponse`

- Response message for ListDiscoveryConfigs.
- Version: v2

### `GooglePrivacyDlpV2ListDlpJobsResponse`

- The response message for listing DLP jobs.
- Version: v2

### `GooglePrivacyDlpV2ListFileStoreDataProfilesResponse`

- List of file store data profiles generated for a given organization or project.
- Version: v2

### `GooglePrivacyDlpV2ListInfoTypesResponse`

- Response to the ListInfoTypes request.
- Version: v2

### `GooglePrivacyDlpV2ListInspectTemplatesResponse`

- Response message for ListInspectTemplates.
- Version: v2

### `GooglePrivacyDlpV2ListJobTriggersResponse`

- Response message for ListJobTriggers.
- Version: v2

### `GooglePrivacyDlpV2ListProjectDataProfilesResponse`

- List of profiles generated for a given organization or project.
- Version: v2

### `GooglePrivacyDlpV2ListStoredInfoTypesResponse`

- Response message for ListStoredInfoTypes.
- Version: v2

### `GooglePrivacyDlpV2ListTableDataProfilesResponse`

- List of profiles generated for a given organization or project.
- Version: v2

### `GooglePrivacyDlpV2Location`

- Specifies the location of the finding.
- Version: v2

### `GooglePrivacyDlpV2LocationSupport`

- Locations at which a feature can be used.
- Version: v2

### `GooglePrivacyDlpV2LogToBigQuery`

- Configuration for logging content policy actions to BigQuery.
- Version: v2

### `GooglePrivacyDlpV2LoggingConfig`

- A single logging configuration.
- Version: v2

### `GooglePrivacyDlpV2Manual`

- Job trigger option for hybrid jobs. Jobs must be manually created and finished.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2MessagePart`

- A part of a conversation message.
- Version: v2

### `GooglePrivacyDlpV2MetadataKeyValueExpression`

- Configuration for a custom infoType that detects key-value pairs in the metadata matching the specified regular expressions.
- Version: v2

### `GooglePrivacyDlpV2MetadataLocation`

- Metadata Location
- Version: v2

### `GooglePrivacyDlpV2MultiRegionProcessing`

- Processing occurs in a multi-region that contains the current region if available.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2NumericalStatsConfig`

- Compute numerical stats over an individual column, including min, max, and quantiles.
- Version: v2

### `GooglePrivacyDlpV2NumericalStatsResult`

- Result of the numerical stats computation.
- Version: v2

### `GooglePrivacyDlpV2OrConditions`

- There is an OR relationship between these attributes. They are used to determine if a table should be scanned or not in Discovery.
- Version: v2

### `GooglePrivacyDlpV2OrgConfig`

- Project and scan location information. Only set when the parent is an org.
- Version: v2

### `GooglePrivacyDlpV2OtherCloudDiscoveryStartingLocation`

- The other cloud starting location for discovery.
- Version: v2

### `GooglePrivacyDlpV2OtherCloudDiscoveryTarget`

- Target used to match against for discovery of resources from other clouds. An AWS connector in Security Command Center (Enterprise (https://docs.cloud.google.com/security-command-center/docs/connect-scc-to-aws) is required to use this feature.
- Version: v2

### `GooglePrivacyDlpV2OtherCloudResourceCollection`

- Match resources using regex filters.
- Version: v2

### `GooglePrivacyDlpV2OtherCloudResourceRegex`

- A pattern to match against one or more resources. At least one pattern must be specified. Regular expressions use RE2 syntax (https://github.com/google/re2/wiki/Syntax); a guide can be found under the google/re2 repository on GitHub.
- Version: v2

### `GooglePrivacyDlpV2OtherCloudResourceRegexes`

- A collection of regular expressions to determine what resources to match against.
- Version: v2

### `GooglePrivacyDlpV2OtherCloudSingleResourceReference`

- Identifies a single resource, like a single Amazon S3 bucket.
- Version: v2

### `GooglePrivacyDlpV2OtherInfoTypeSummary`

- Infotype details for other infoTypes found within a column.
- Version: v2

### `GooglePrivacyDlpV2OutputStorageConfig`

- Cloud repository for storing output.
- Version: v2

### `GooglePrivacyDlpV2Overlap`

- Defines a condition for overlapping bounding boxes.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2PartitionId`

- Datastore partition ID. A partition ID identifies a grouping of entities. The grouping is always by project and namespace, however the namespace ID may be empty. A partition ID contains several dimensions: project ID and namespace ID.
- Version: v2

### `GooglePrivacyDlpV2PathElement`

- A (kind, ID/name) pair used to construct a key path. If either name or ID is set, the element is complete. If neither is set, the element is incomplete.
- Version: v2

### `GooglePrivacyDlpV2PolicyAction`

- A possible action to take when applying a content policy.
- Version: v2

### `GooglePrivacyDlpV2PolicyCondition`

- A condition that must match for this rule to apply.
- Version: v2

### `GooglePrivacyDlpV2PolicyRule`

- A single policy rule. The first rule to match from the list above controls the result.
- Version: v2

### `GooglePrivacyDlpV2PrimitiveTransformation`

- A rule for transforming a value.
- Version: v2

### `GooglePrivacyDlpV2PrivacyMetric`

- Privacy metric to compute for reidentification risk analysis.
- Version: v2

### `GooglePrivacyDlpV2ProcessingLocation`

- Configure processing location for discovery and inspection. For example, image OCR is only provided in limited regions but configuring ProcessingLocation will redirect OCR to a location where OCR is provided.
- Version: v2

### `GooglePrivacyDlpV2ProfileStatus`

- Success or errors for the profile generation.
- Version: v2

### `GooglePrivacyDlpV2ProjectDataProfile`

- An aggregated profile for this project, based on the resources profiled within it.
- Version: v2

### `GooglePrivacyDlpV2Proximity`

- Message for specifying a window around a finding to apply a detection rule.
- Version: v2

### `GooglePrivacyDlpV2PubSubCondition`

- A condition consisting of a value.
- Version: v2

### `GooglePrivacyDlpV2PubSubExpressions`

- An expression, consisting of an operator and conditions.
- Version: v2

### `GooglePrivacyDlpV2PubSubNotification`

- Send a Pub/Sub message into the given Pub/Sub topic to connect other systems to data profile generation. The message payload data will be the byte serialization of `DataProfilePubSubMessage`.
- Version: v2

### `GooglePrivacyDlpV2PublishFindingsToCloudDataCatalog`

- Publish findings of a DlpJob to Data Catalog. In Data Catalog, tag templates are applied to the resource that Cloud DLP scanned. Data Catalog tag templates are stored in the same project and region where the BigQuery table exists. For Cloud DLP to create and apply the tag template, the Cloud DLP service agent must have the `roles/datacatalog.tagTemplateOwner` permission on the project. The tag template contains fields summarizing the results of the DlpJob. Any field values previously written by another DlpJob are deleted. InfoType naming patterns are strictly enforced when using this feature. Findings are persisted in Data Catalog storage and are governed by service-specific policies for Data Catalog. For more information, see Service Specific Terms (https://cloud.google.com/terms/service-terms). Only a single instance of this action can be specified. This action is allowed only if all resources being scanned are BigQuery tables. Compatible with: Inspect
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2PublishFindingsToDataplexCatalog`

- Publish findings of a DlpJob to Dataplex Universal Catalog as a `sensitive-data-protection-job-result` aspect. For more information, see Send inspection results to Dataplex Universal Catalog as aspects (https://docs.cloud.google.com/sensitive-data-protection/docs/add-aspects-inspection-job). Aspects are stored in Dataplex Universal Catalog storage and are governed by service-specific policies for Dataplex Universal Catalog. For more information, see Service Specific Terms (https://cloud.google.com/terms/service-terms). Only a single instance of this action can be specified. This action is allowed only if all resources being scanned are BigQuery tables. Compatible with: Inspect
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2PublishSummaryToCscc`

- Publish the result summary of a DlpJob to Security Command Center (https://cloud.google.com/security-command-center). This action is available for only projects that belong to an organization. This action publishes the count of finding instances and their infoTypes. The summary of findings are persisted in Security Command Center and are governed by service-specific policies for Security Command Center (https://cloud.google.com/terms/service-terms). Only a single instance of this action can be specified. Compatible with: Inspect
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2PublishToChronicle`

- Message expressing intention to publish to Google Security Operations.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2PublishToDataplexCatalog`

- Create Dataplex Universal Catalog aspects for profiled resources with the aspect type Sensitive Data Protection Profile. To learn more about aspects, see https://docs.cloud.google.com/sensitive-data-protection/docs/add-aspects.
- Version: v2

### `GooglePrivacyDlpV2PublishToPubSub`

- Publish a message into a given Pub/Sub topic when DlpJob has completed. The message contains a single field, `DlpJobName`, which is equal to the finished job's `DlpJob.name` (https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.dlpJobs#DlpJob). Compatible with: Inspect, Risk
- Version: v2

### `GooglePrivacyDlpV2PublishToSecurityCommandCenter`

- If set, a summary finding will be created or updated in Security Command Center for each profile.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2PublishToStackdriver`

- Enable Stackdriver metric dlp.googleapis.com/finding_count. This will publish a metric to stack driver on each infotype requested and how many findings were found for it. CustomDetectors will be bucketed as 'Custom' under the Stackdriver label 'info_type'.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2QuasiId`

- A column with a semantic tag attached.
- Version: v2

### `GooglePrivacyDlpV2QuasiIdField`

- A quasi-identifier column has a custom_tag, used to know which column in the data corresponds to which column in the statistical model.
- Version: v2

### `GooglePrivacyDlpV2QuasiIdentifierField`

- A quasi-identifier column has a custom_tag, used to know which column in the data corresponds to which column in the statistical model.
- Version: v2

### `GooglePrivacyDlpV2QuoteInfo`

- Message for infoType-dependent details parsed from quote.
- Version: v2

### `GooglePrivacyDlpV2Range`

- Generic half-open interval \[start, end)
- Version: v2

### `GooglePrivacyDlpV2RecordCondition`

- A condition for determining whether a transformation should be applied to a field.
- Version: v2

### `GooglePrivacyDlpV2RecordKey`

- Message for a unique key indicating a record that contains a finding.
- Version: v2

### `GooglePrivacyDlpV2RecordLocation`

- Location of a finding within a row or record.
- Version: v2

### `GooglePrivacyDlpV2RecordSuppression`

- Configuration to suppress records whose suppression conditions evaluate to true.
- Version: v2

### `GooglePrivacyDlpV2RecordTransformation`

- The field in a record to transform.
- Version: v2

### `GooglePrivacyDlpV2RecordTransformations`

- A type of transformation that is applied over structured data such as a table.
- Version: v2

### `GooglePrivacyDlpV2RedactConfig`

- Redact a given value. For example, if used with an `InfoTypeTransformation` transforming PHONE_NUMBER, and input 'My phone number is 206-555-0123', the output would be 'My phone number is '.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2RedactImageRequest`

- Request to search for potentially sensitive info in an image and redact it by covering it with a colored rectangle.
- Version: v2

### `GooglePrivacyDlpV2RedactImageResponse`

- Results of redacting an image.
- Version: v2

### `GooglePrivacyDlpV2Regex`

- Message defining a custom regular expression.
- Version: v2

### `GooglePrivacyDlpV2ReidentifyContentRequest`

- Request to re-identify an item.
- Version: v2

### `GooglePrivacyDlpV2ReidentifyContentResponse`

- Results of re-identifying an item.
- Version: v2

### `GooglePrivacyDlpV2RelatedResource`

- A related resource. Examples: \* The source BigQuery table for a Vertex AI dataset. \* The source Cloud Storage bucket for a Vertex AI dataset.
- Version: v2

### `GooglePrivacyDlpV2ReplaceDictionaryConfig`

- Replace each input value with a value randomly selected from the dictionary.
- Version: v2

### `GooglePrivacyDlpV2ReplaceValueConfig`

- Replace each input value with a given `Value`.
- Version: v2

### `GooglePrivacyDlpV2ReplaceWithInfoTypeConfig`

- Replace each matching finding with the name of the info_type.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2RequestedDeidentifyOptions`

- De-identification options.
- Version: v2

### `GooglePrivacyDlpV2RequestedOptions`

- Snapshot of the inspection configuration.
- Version: v2

### `GooglePrivacyDlpV2RequestedRiskAnalysisOptions`

- Risk analysis options.
- Version: v2

### `GooglePrivacyDlpV2Result`

- All Result fields are updated while the job is processing.
- Version: v2

### `GooglePrivacyDlpV2RiskAnalysisJobConfig`

- Configuration for a risk analysis job. See https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-risk-analysis to learn more.
- Version: v2

### `GooglePrivacyDlpV2Row`

- Values of the row.
- Version: v2

### `GooglePrivacyDlpV2SaveFindings`

- If set, the detailed findings will be persisted to the specified OutputStorageConfig. Only a single instance of this action can be specified. Compatible with: Inspect, Risk
- Version: v2

### `GooglePrivacyDlpV2SaveToGcsFindingsOutput`

- Collection of findings saved to a Cloud Storage bucket. This is used as the proto schema for textproto files created when specifying a cloud storage path to save Inspect findings.
- Version: v2

### Shape of `GooglePrivacyDlpV2FileLabel`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "googleDriveLabel": "GooglePrivacyDlpV2GoogleDriveLabelMetadata",
  "sensitivityLabel": "GooglePrivacyDlpV2SensitivityLabelMetadata"
}
```

### Example `GooglePrivacyDlpV2FileLabel` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "googleDriveLabel": {},
  "sensitivityLabel": {}
}
```

## Options / Props

### `GooglePrivacyDlpV2FileLabel` fields

| Field | Type | Description |
|---|---|---|
| `googleDriveLabel` | GooglePrivacyDlpV2GoogleDriveLabelMetadata | Google Drive labels published by Google. |
| `sensitivityLabel` | GooglePrivacyDlpV2SensitivityLabelMetadata | Sensitivity labels published by Microsoft. |

### `GooglePrivacyDlpV2FileLabelInfoType` fields

| Field | Type | Description |
|---|---|---|
| `googleDriveLabel` | GooglePrivacyDlpV2GoogleDriveLabel | Google Drive labels published by Google. |
| `sensitivityLabel` | GooglePrivacyDlpV2SensitivityLabel | Sensitivity labels published by Microsoft. |

### `GooglePrivacyDlpV2FileSet` fields

| Field | Type | Description |
|---|---|---|
| `regexFileSet` | GooglePrivacyDlpV2CloudStorageRegexFileSet | The regex-filtered set of files to scan. Exactly one of `url` or `regex_file_set` must be set. |
| `url` | string | The Cloud Storage url of the file(s) to scan, in the format `gs://<bucket>/<path>`. Trailing wildcard in the path is allowed. If the url ends in a trailing slash, the bucket or directory represented by the url will be scanned non-recursively (content in sub-directories will not be scanned). This means that `gs://mybucket/` is equivalent to `gs://mybucket/*`, and `gs://mybucket/directory/` is equivalent to `gs://mybucket/directory/*`. Exactly one of `url` or `regex_file_set` must be set. |

### `GooglePrivacyDlpV2FileStoreCollection` fields

| Field | Type | Description |
|---|---|---|
| `includeRegexes` | GooglePrivacyDlpV2FileStoreRegexes | Optional. A collection of regular expressions to match a file store against. |
| `includeTags` | GooglePrivacyDlpV2TagFilters | Optional. To be included in the collection, a resource must meet all of the following requirements: - If tag filters are provided, match all provided tag filters. - If one or more patterns are specified, match at least one pattern. For a resource to match the tag filters, the resource must have all of the provided tags attached. Tags refer to Resource Manager tags bound to the resource or its ancestors. For more information, see Manage schedules (https://docs.cloud.google.com/sensitive-data-protection/docs/profile-project-cloud-storage#manage-schedules). |

### `GooglePrivacyDlpV2FileStoreDataProfile` fields

| Field | Type | Description |
|---|---|---|
| `configSnapshot` | GooglePrivacyDlpV2DataProfileConfigSnapshot | The snapshot of the configurations used to generate the profile. |
| `createTime` | string (google-datetime) | The time the file store was first created. |
| `dataRiskLevel` | GooglePrivacyDlpV2DataRiskLevel | The data risk level of this resource. |
| `dataSourceType` | GooglePrivacyDlpV2DataSourceType | The resource type that was profiled. |
| `dataStorageLocations` | `array<string>` | For resources that have multiple storage locations, these are those regions. For Cloud Storage this is the list of regions chosen for dual-region storage. `file_store_location` will normally be the corresponding multi-region for the list of individual locations. The first region is always picked as the processing and storage location for the data profile. |
| `domains` | `array<GooglePrivacyDlpV2Domain>` | Domains associated with the profile. |
| `fileClusterSummaries` | `array<GooglePrivacyDlpV2FileClusterSummary>` | FileClusterSummary per each cluster. |
| `fileStoreInfoTypeSummaries` | `array<GooglePrivacyDlpV2FileStoreInfoTypeSummary>` | InfoTypes detected in this file store. |
| `fileStoreIsEmpty` | boolean | The file store does not have any files. If the profiling operation failed, this is false. |
| `fileStoreLocation` | string | The location of the file store. \* Cloud Storage: https://docs.cloud.google.com/storage/docs/locations#available-locations \* Amazon S3: https://docs.aws.amazon.com/general/latest/gr/rande.html#regional-endpoints |
| `fileStorePath` | string | The file store path. \* Cloud Storage: `gs://{bucket}` \* Amazon S3: `s3://{bucket}` \* Vertex AI dataset: `projects/{project_number}/locations/{location}/datasets/{dataset_id}` |
| `fullResource` | string | The resource name of the resource profiled. https://cloud.google.com/apis/design/resource_names#full_resource_name Example format of an S3 bucket full resource name: `//cloudasset.googleapis.com/organizations/{org_id}/otherCloudConnections/aws/arn:aws:s3:::{bucket_name}` |
| `lastModifiedTime` | string (google-datetime) | The time the file store was last modified. |
| `locationType` | string | The location type of the file store (region, dual-region, multi-region, etc). If dual-region, expect data_storage_locations to be populated. |
| `name` | string | The name of the profile. |
| `profileLastGenerated` | string (google-datetime) | The last time the profile was generated. |
| `profileStatus` | GooglePrivacyDlpV2ProfileStatus | Success or error status from the most recent profile generation attempt. May be empty if the profile is still being generated. |
| `projectDataProfile` | string | The resource name of the project data profile for this file store. |
| `projectId` | string | The Google Cloud project ID that owns the resource. For Amazon S3 buckets, this is the AWS Account Id. |
| `relatedResources` | `array<GooglePrivacyDlpV2RelatedResource>` | Resources related to this profile. |
| `resourceAttributes` | `map<string, GooglePrivacyDlpV2Value>` | Attributes of the resource being profiled. Currently used attributes: \* customer_managed_encryption: boolean - true: the resource is encrypted with a customer-managed key. - false: the resource is encrypted with a provider-managed key. |
| `resourceLabels` | `map<string, string>` | The labels applied to the resource at the time the profile was generated. |
| `resourceVisibility` | string enum | How broadly a resource has been shared. Values: `RESOURCE_VISIBILITY_UNSPECIFIED`, `RESOURCE_VISIBILITY_PUBLIC`, `RESOURCE_VISIBILITY_INCONCLUSIVE`, `RESOURCE_VISIBILITY_RESTRICTED`. |
| `sampleFindingsTable` | GooglePrivacyDlpV2BigQueryTable | The BigQuery table to which the sample findings are written. |
| `sensitivityScore` | GooglePrivacyDlpV2SensitivityScore | The sensitivity score of this resource. |
| `state` | string enum | State of a profile. Values: `STATE_UNSPECIFIED`, `RUNNING`, `DONE`. |
| `tags` | `array<GooglePrivacyDlpV2Tag>` | The tags attached to the resource, including any tags attached during profiling. |

### `GooglePrivacyDlpV2FileStoreInfoTypeSummary` fields

| Field | Type | Description |
|---|---|---|
| `infoType` | GooglePrivacyDlpV2InfoType | The InfoType seen. |

### `GooglePrivacyDlpV2FileStoreRegex` fields

| Field | Type | Description |
|---|---|---|
| `cloudStorageRegex` | GooglePrivacyDlpV2CloudStorageRegex | Optional. Regex for Cloud Storage. |

### `GooglePrivacyDlpV2FileStoreRegexes` fields

| Field | Type | Description |
|---|---|---|
| `patterns` | `array<GooglePrivacyDlpV2FileStoreRegex>` | Required. The group of regular expression patterns to match against one or more file stores. Maximum of 100 entries. The sum of all regular expression's length can't exceed 10 KiB. |

### `GooglePrivacyDlpV2Finding` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Timestamp when finding was detected. |
| `findingId` | string | The unique finding id. |
| `infoType` | GooglePrivacyDlpV2InfoType | The type of content that might have been found. Provided if `excluded_types` is false. |
| `jobCreateTime` | string (google-datetime) | Time the job started that produced this finding. |
| `jobName` | string | The job that stored the finding. |
| `labels` | `map<string, string>` | The labels associated with this `Finding`. Label keys must be between 1 and 63 characters long and must conform to the following regular expression: `[a-z]([-a-z0-9]*[a-z0-9])?`. Label values must be between 0 and 63 characters long and must conform to the regular expression `([a-z]([-a-z0-9]*[a-z0-9])?)?`. No more than 10 labels can be associated with a given finding. Examples: \* `"environment" : "production"` \* `"pipeline" : "etl"` |
| `likelihood` | string enum | Confidence of how likely it is that the `info_type` is correct. Values: `LIKELIHOOD_UNSPECIFIED`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `location` | GooglePrivacyDlpV2Location | Where the content was found. |
| `name` | string | Resource name in format projects/{project}/locations/{location}/findings/{finding} Populated only when viewing persisted findings. |
| `quote` | string | The content that was found. Even if the content is not textual, it may be converted to a textual representation here. Provided if `include_quote` is true and the finding is less than or equal to 4096 bytes long. If the finding exceeds 4096 bytes in length, the quote may be omitted. |
| `quoteInfo` | GooglePrivacyDlpV2QuoteInfo | Contains data parsed from quotes. Only populated if include_quote was set to true and a supported infoType was requested. Currently supported infoTypes: DATE, DATE_OF_BIRTH and TIME. |
| `resourceName` | string | The job that stored the finding. |
| `triggerName` | string | Job trigger name, if applicable, for this finding. |

### `GooglePrivacyDlpV2FindingLimits` fields

| Field | Type | Description |
|---|---|---|
| `maxFindingsPerInfoType` | `array<GooglePrivacyDlpV2InfoTypeLimit>` | Configuration of findings limit given for specified infoTypes. |
| `maxFindingsPerItem` | integer (int32) | Max number of findings that are returned for each item scanned. When set within an InspectContentRequest, this field is ignored. This value isn't a hard limit. If the number of findings for an item reaches this limit, the inspection of that item ends gradually, not abruptly. Therefore, the actual number of findings that Cloud DLP returns for the item can be multiple times higher than this value. |
| `maxFindingsPerRequest` | integer (int32) | Max number of findings that are returned per request or job. If you set this field in an InspectContentRequest, the resulting maximum value is the value that you set or 3,000, whichever is lower. This value isn't a hard limit. If an inspection reaches this limit, the inspection ends gradually, not abruptly. Therefore, the actual number of findings that Cloud DLP returns can be multiple times higher than this value. |

### `GooglePrivacyDlpV2FixedSizeBucketingConfig` fields

| Field | Type | Description |
|---|---|---|
| `bucketSize` | number (double) | Required. Size of each bucket (except for minimum and maximum buckets). So if `lower_bound` = 10, `upper_bound` = 89, and `bucket_size` = 10, then the following buckets would be used: -10, 10-20, 20-30, 30-40, 40-50, 50-60, 60-70, 70-80, 80-89, 89+. Precision up to 2 decimals works. |
| `lowerBound` | GooglePrivacyDlpV2Value | Required. Lower bound value of buckets. All values less than `lower_bound` are grouped together into a single bucket; for example if `lower_bound` = 10, then all values less than 10 are replaced with the value "-10". |
| `upperBound` | GooglePrivacyDlpV2Value | Required. Upper bound value of buckets. All values greater than upper_bound are grouped together into a single bucket; for example if `upper_bound` = 89, then all values greater than 89 are replaced with the value "89+". |

### `GooglePrivacyDlpV2GoogleDriveLabel` fields

| Field | Type | Description |
|---|---|---|
| `labelFieldsToMatch` | `array<GooglePrivacyDlpV2LabelField>` | The field values of the Google Drive label to match. |
| `labelId` | string | The label ID (https://developers.google.com/workspace/drive/labels/guides/overview) of the Google Drive label. |

### `GooglePrivacyDlpV2GoogleDriveLabelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `labelFields` | `array<GooglePrivacyDlpV2LabelFieldMetadata>` | The field values of the Google Drive label |
| `labelId` | string | The label ID (https://developers.google.com/workspace/drive/labels/guides/overview) of the Google Drive label. |

### `GooglePrivacyDlpV2HotwordRule` fields

| Field | Type | Description |
|---|---|---|
| `hotwordRegex` | GooglePrivacyDlpV2Regex | Regular expression pattern defining what qualifies as a hotword. |
| `likelihoodAdjustment` | GooglePrivacyDlpV2LikelihoodAdjustment | Likelihood adjustment to apply to all matching findings. |
| `proximity` | GooglePrivacyDlpV2Proximity | Range of characters within which the entire hotword must reside. The total length of the window cannot exceed 1000 characters. The finding itself will be included in the window, so that hotwords can be used to match substrings of the finding itself. Suppose you want Cloud DLP to promote the likelihood of the phone number regex "\\(\d{3}\\) \d{3}-\d{4}" if the area code is known to be the area code of a company's office. In this case, use the hotword regex "\\(xxx\\)", where "xxx" is the area code in question. For tabular data, if you want to modify the likelihood of an entire column of findngs, see Hotword example: Set the match likelihood of a table column (https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-likelihood#match-column-values). |

### `GooglePrivacyDlpV2HybridContentItem` fields

| Field | Type | Description |
|---|---|---|
| `findingDetails` | GooglePrivacyDlpV2HybridFindingDetails | Supplementary information that will be added to each finding. |
| `item` | GooglePrivacyDlpV2ContentItem | The item to inspect. |

### `GooglePrivacyDlpV2HybridFindingDetails` fields

| Field | Type | Description |
|---|---|---|
| `containerDetails` | GooglePrivacyDlpV2Container | Details about the container where the content being inspected is from. |
| `fileOffset` | string (int64) | Offset in bytes of the line, from the beginning of the file, where the finding is located. Populate if the item being scanned is only part of a bigger item, such as a shard of a file and you want to track the absolute position of the finding. |
| `labels` | `map<string, string>` | Labels to represent user provided metadata about the data being inspected. If configured by the job, some key values may be required. The labels associated with `Finding`'s produced by hybrid inspection. Label keys must be between 1 and 63 characters long and must conform to the following regular expression: `[a-z]([-a-z0-9]*[a-z0-9])?`. Label values must be between 0 and 63 characters long and must conform to the regular expression `([a-z]([-a-z0-9]*[a-z0-9])?)?`. No more than 10 labels can be associated with a given finding. Examples: \* `"environment" : "production"` \* `"pipeline" : "etl"` |
| `rowOffset` | string (int64) | Offset of the row for tables. Populate if the row(s) being scanned are part of a bigger dataset and you want to keep track of their absolute position. |
| `tableOptions` | GooglePrivacyDlpV2TableOptions | If the container is a table, additional information to make findings meaningful such as the columns that are primary keys. If not known ahead of time, can also be set within each inspect hybrid call and the two will be merged. Note that identifying_fields will only be stored to BigQuery, and only if the BigQuery action has been included. |

### `GooglePrivacyDlpV2HybridInspectDlpJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `hybridItem` | GooglePrivacyDlpV2HybridContentItem | The item to inspect. |

### `GooglePrivacyDlpV2HybridInspectJobTriggerRequest` fields

| Field | Type | Description |
|---|---|---|
| `hybridItem` | GooglePrivacyDlpV2HybridContentItem | The item to inspect. |

### `GooglePrivacyDlpV2HybridInspectStatistics` fields

| Field | Type | Description |
|---|---|---|
| `abortedCount` | string (int64) | The number of hybrid inspection requests aborted because the job ran out of quota or was ended before they could be processed. |
| `pendingCount` | string (int64) | The number of hybrid requests currently being processed. Only populated when called via method `getDlpJob`. A burst of traffic may cause hybrid inspect requests to be enqueued. Processing will take place as quickly as possible, but resource limitations may impact how long a request is enqueued for. |
| `processedCount` | string (int64) | The number of hybrid inspection requests processed within this job. |

### `GooglePrivacyDlpV2HybridOptions` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | A short description of where the data is coming from. Will be stored once in the job. 256 max length. |
| `labels` | `map<string, string>` | To organize findings, these labels will be added to each finding. Label keys must be between 1 and 63 characters long and must conform to the following regular expression: `[a-z]([-a-z0-9]*[a-z0-9])?`. Label values must be between 0 and 63 characters long and must conform to the regular expression `([a-z]([-a-z0-9]*[a-z0-9])?)?`. No more than 10 labels can be associated with a given finding. Examples: \* `"environment" : "production"` \* `"pipeline" : "etl"` |
| `requiredFindingLabelKeys` | `array<string>` | These are labels that each inspection request must include within their 'finding_labels' map. Request may contain others, but any missing one of these will be rejected. Label keys must be between 1 and 63 characters long and must conform to the following regular expression: `[a-z]([-a-z0-9]*[a-z0-9])?`. No more than 10 keys can be required. |
| `tableOptions` | GooglePrivacyDlpV2TableOptions | If the container is a table, additional information to make findings meaningful such as the columns that are primary keys. |

### `GooglePrivacyDlpV2ImageContainmentType` fields

| Field | Type | Description |
|---|---|---|
| `encloses` | GooglePrivacyDlpV2Encloses | The context finding's bounding box must fully contain the target finding's bounding box. |
| `fullyInside` | GooglePrivacyDlpV2FullyInside | The context finding's bounding box must be fully inside the target finding's bounding box. |
| `overlaps` | GooglePrivacyDlpV2Overlap | The context finding's bounding box and the target finding's bounding box must have a non-zero intersection. |

### `GooglePrivacyDlpV2ImageFallbackLocation` fields

| Field | Type | Description |
|---|---|---|
| `globalProcessing` | GooglePrivacyDlpV2GlobalProcessing | Processing occurs in the global region. |
| `multiRegionProcessing` | GooglePrivacyDlpV2MultiRegionProcessing | Processing occurs in a multi-region that contains the current region if available. |

### `GooglePrivacyDlpV2ImageLocation` fields

| Field | Type | Description |
|---|---|---|
| `boundingBoxes` | `array<GooglePrivacyDlpV2BoundingBox>` | Bounding boxes locating the pixels within the image containing the finding. |
| `pageNumber` | integer (int32) | The 0-indexed page number or frame index for multi-page image formats. |

### `GooglePrivacyDlpV2ImageRedactionConfig` fields

| Field | Type | Description |
|---|---|---|
| `infoType` | GooglePrivacyDlpV2InfoType | Only one per info_type should be provided per request. If not specified, and redact_all_text is false, the DLP API will redact all text that it matches against all info_types that are found, but not specified in another ImageRedactionConfig. |
| `redactAllText` | boolean | If true, all text found in the image, regardless whether it matches an info_type, is redacted. Only one should be provided. |
| `redactionColor` | GooglePrivacyDlpV2Color | The color to use when redacting content from an image. If not specified, the default is black. |

### `GooglePrivacyDlpV2ImageTransformation` fields

| Field | Type | Description |
|---|---|---|
| `allInfoTypes` | GooglePrivacyDlpV2AllInfoTypes | Apply transformation to all findings not specified in other ImageTransformation's selected_info_types. Only one instance is allowed within the ImageTransformations message. |
| `allText` | GooglePrivacyDlpV2AllText | Apply transformation to all text that doesn't match an infoType. Only one instance is allowed within the ImageTransformations message. |
| `redactionColor` | GooglePrivacyDlpV2Color | The color to use when redacting content from an image. If not specified, the default is black. |
| `selectedInfoTypes` | GooglePrivacyDlpV2SelectedInfoTypes | Apply transformation to the selected info_types. |

### `GooglePrivacyDlpV2ImageTransformations` fields

| Field | Type | Description |
|---|---|---|
| `transforms` | `array<GooglePrivacyDlpV2ImageTransformation>` | List of transforms to make. |

### `GooglePrivacyDlpV2InfoType` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the information type. Either a name of your choosing when creating a CustomInfoType, or one of the names listed at https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference when specifying a built-in type. When sending Cloud DLP results to Data Catalog, infoType names should conform to the pattern `[A-Za-z0-9$_-]{1,64}`. |
| `sensitivityScore` | GooglePrivacyDlpV2SensitivityScore | Optional custom sensitivity for this InfoType. This only applies to data profiling. |
| `version` | string | Optional version name for this InfoType. |

### `GooglePrivacyDlpV2InfoTypeCategory` fields

| Field | Type | Description |
|---|---|---|
| `industryCategory` | string enum | The group of relevant businesses where this infoType is commonly used Values: `INDUSTRY_UNSPECIFIED`, `FINANCE`, `HEALTH`, `TELECOMMUNICATIONS`. |
| `locationCategory` | string enum | The region or country that issued the ID or document represented by the infoType. Values: `LOCATION_UNSPECIFIED`, `GLOBAL`, `ARGENTINA`, `ARMENIA`, `AUSTRALIA`, `AUSTRIA`, `AZERBAIJAN`, `BELARUS`, `BELGIUM`, `BRAZIL`, `CANADA`, `CHILE`, `CHINA`, `COLOMBIA`, `CROATIA`, `CZECHIA`, `DENMARK`, `FRANCE`, `FINLAND`, `GERMANY`, `HONG_KONG`, `INDIA`, `INDONESIA`, `IRELAND`, `ISRAEL`, `ITALY`, `JAPAN`, `KAZAKHSTAN`, `KOREA`, `MEXICO`, `THE_NETHERLANDS`, `NEW_ZEALAND`, `NORWAY`, `PARAGUAY`, `PERU`, `POLAND`, `PORTUGAL`, `RUSSIA`, `SINGAPORE`, `SOUTH_AFRICA`, `SPAIN`, `SWEDEN`, `SWITZERLAND`, `TAIWAN`, `THAILAND`, `TURKEY`, `UKRAINE`, `UNITED_KINGDOM`, `UNITED_STATES`, `URUGUAY`, `UZBEKISTAN`, `VENEZUELA`, `INTERNAL`. |
| `typeCategory` | string enum | The class of identifiers where this infoType belongs Values: `TYPE_UNSPECIFIED`, `PII`, `SPII`, `DEMOGRAPHIC`, `CREDENTIAL`, `GOVERNMENT_ID`, `DOCUMENT`, `CONTEXTUAL_INFORMATION`, `CUSTOM`. |

### `GooglePrivacyDlpV2InfoTypeCondition` fields

| Field | Type | Description |
|---|---|---|
| `anyInfoType` | GoogleProtobufEmpty | match any info types. |
| `infoTypes` | GooglePrivacyDlpV2InfoTypes | match any of these info types. |
| `minCount` | string (int64) | Optional. The minimum total number of findings of all matching info types required for this condition to evaluate to true. Defaults to 1 if unset. |

### `GooglePrivacyDlpV2InfoTypeDescription` fields

| Field | Type | Description |
|---|---|---|
| `categories` | `array<GooglePrivacyDlpV2InfoTypeCategory>` | The category of the infoType. |
| `description` | string | Description of the infotype. Translated when language is provided in the request. |
| `displayName` | string | Human readable form of the infoType name. |
| `example` | string | A sample that is a true positive for this infoType. |
| `launchStatus` | string enum | The launch status of the infoType. Values: `INFO_TYPE_LAUNCH_STATUS_UNSPECIFIED`, `GENERAL_AVAILABILITY`, `PUBLIC_PREVIEW`, `PRIVATE_PREVIEW`. |
| `locationSupport` | GooglePrivacyDlpV2LocationSupport | Locations at which this feature can be used. May change over time. |
| `name` | string | Internal name of the infoType. |
| `sensitivityScore` | GooglePrivacyDlpV2SensitivityScore | The default sensitivity of the infoType. |
| `specificInfoTypes` | `array<string>` | If this field is set, this infoType is a general infoType and these specific infoTypes are contained within it. General infoTypes are infoTypes that encompass multiple specific infoTypes. For example, the "GEOGRAPHIC_DATA" general infoType would have set for this field "LOCATION", "LOCATION_COORDINATES", and "STREET_ADDRESS". |
| `supportedBy` | `array<string enum>` | Which parts of the API supports this InfoType. Values: `ENUM_TYPE_UNSPECIFIED`, `INSPECT`, `RISK_ANALYSIS`. |
| `versions` | `array<GooglePrivacyDlpV2VersionDescription>` | A list of available versions for the infotype. |

### `GooglePrivacyDlpV2InfoTypeLikelihood` fields

| Field | Type | Description |
|---|---|---|
| `infoType` | GooglePrivacyDlpV2InfoType | Type of information the likelihood threshold applies to. Only one likelihood per info_type should be provided. If InfoTypeLikelihood does not have an info_type, the configuration fails. |
| `minLikelihood` | string enum | Only returns findings equal to or above this threshold. This field is required or else the configuration fails. Values: `LIKELIHOOD_UNSPECIFIED`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |

### `GooglePrivacyDlpV2InfoTypeLimit` fields

| Field | Type | Description |
|---|---|---|
| `infoType` | GooglePrivacyDlpV2InfoType | Type of information the findings limit applies to. Only one limit per info_type should be provided. If InfoTypeLimit does not have an info_type, the DLP API applies the limit against all info_types that are found but not specified in another InfoTypeLimit. |
| `maxFindings` | integer (int32) | Max findings limit for the given infoType. |

### `GooglePrivacyDlpV2InfoTypeStats` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | Number of findings for this infoType. |
| `infoType` | GooglePrivacyDlpV2InfoType | The type of finding this stat is for. |

### `GooglePrivacyDlpV2InfoTypeSummary` fields

| Field | Type | Description |
|---|---|---|
| `estimatedPrevalence` | integer (int32) | Not populated for predicted infotypes. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `infoType` | GooglePrivacyDlpV2InfoType | The infoType. |

### `GooglePrivacyDlpV2InfoTypeTransformation` fields

| Field | Type | Description |
|---|---|---|
| `infoTypes` | `array<GooglePrivacyDlpV2InfoType>` | InfoTypes to apply the transformation to. An empty list will cause this transformation to apply to all findings that correspond to infoTypes that were requested in `InspectConfig`. |
| `primitiveTransformation` | GooglePrivacyDlpV2PrimitiveTransformation | Required. Primitive transformation to apply to the infoType. |

### `GooglePrivacyDlpV2InfoTypeTransformations` fields

| Field | Type | Description |
|---|---|---|
| `transformations` | `array<GooglePrivacyDlpV2InfoTypeTransformation>` | Required. Transformation for each infoType. Cannot specify more than one for a given infoType. |

### `GooglePrivacyDlpV2InfoTypes` fields

| Field | Type | Description |
|---|---|---|
| `infoTypeNames` | `array<string>` | Required. A list of info types to match. |

### `GooglePrivacyDlpV2InspectConfig` fields

| Field | Type | Description |
|---|---|---|
| `contentOptions` | `array<string enum>` | Deprecated and unused. Values: `CONTENT_UNSPECIFIED`, `CONTENT_TEXT`, `CONTENT_IMAGE`. |
| `customInfoTypes` | `array<GooglePrivacyDlpV2CustomInfoType>` | CustomInfoTypes provided by the user. See https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes to learn more. |
| `excludeInfoTypes` | boolean | When true, excludes type information of the findings. This is not used for data profiling. |
| `includeQuote` | boolean | When true, a contextual quote from the data that triggered a finding is included in the response; see Finding.quote. This is not used for data profiling. |
| `infoTypes` | `array<GooglePrivacyDlpV2InfoType>` | Restricts what info_types to look for. The values must correspond to InfoType values returned by ListInfoTypes or listed at https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference. When no InfoTypes or CustomInfoTypes are specified in a request, the system may automatically choose a default list of detectors to run, which may change over time. If you need precise control and predictability as to what detectors are run you should specify specific InfoTypes listed in the reference, otherwise a default list will be used, which may change over time. |
| `limits` | GooglePrivacyDlpV2FindingLimits | Configuration to control the number of findings returned. This is not used for data profiling. When redacting sensitive data from images, finding limits don't apply. They can cause unexpected or inconsistent results, where only some data is redacted. Don't include finding limits in RedactImage requests. Otherwise, Cloud DLP returns an error. When set within an InspectJobConfig, the specified maximum values aren't hard limits. If an inspection job reaches these limits, the job ends gradually, not abruptly. Therefore, the actual number of findings that Cloud DLP returns can be multiple times higher than these maximum values. |
| `minLikelihood` | string enum | Only returns findings equal to or above this threshold. The default is POSSIBLE. In general, the highest likelihood setting yields the fewest findings in results and the lowest chance of a false positive. For more information, see Match likelihood (https://docs.cloud.google.com/sensitive-data-protection/docs/likelihood). Values: `LIKELIHOOD_UNSPECIFIED`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `minLikelihoodPerInfoType` | `array<GooglePrivacyDlpV2InfoTypeLikelihood>` | Minimum likelihood per infotype. For each infotype, a user can specify a minimum likelihood. The system only returns a finding if its likelihood is above this threshold. If this field is not set, the system uses the InspectConfig min_likelihood. |
| `ruleSet` | `array<GooglePrivacyDlpV2InspectionRuleSet>` | Set of rules to apply to the findings for this InspectConfig. Exclusion rules, contained in the set are executed in the end, other rules are executed in the order they are specified for each info type. Not supported for the `metadata_key_value_expression` CustomInfoType. |

### `GooglePrivacyDlpV2InspectContentRequest` fields

| Field | Type | Description |
|---|---|---|
| `inspectConfig` | GooglePrivacyDlpV2InspectConfig | Configuration for the inspector. What specified here will override the template referenced by the inspect_template_name argument. |
| `inspectTemplateName` | string | Template to use. Any configuration directly specified in inspect_config will override those set in the template. Singular fields that are set in this request will replace their corresponding fields in the template. Repeated fields are appended. Singular sub-messages and groups are recursively merged. |
| `item` | GooglePrivacyDlpV2ContentItem | The item to inspect. |
| `locationId` | string | Deprecated. This field has no effect. |

### `GooglePrivacyDlpV2InspectContentResponse` fields

| Field | Type | Description |
|---|---|---|
| `result` | GooglePrivacyDlpV2InspectResult | The findings. |

### `GooglePrivacyDlpV2InspectDataSourceDetails` fields

| Field | Type | Description |
|---|---|---|
| `requestedOptions` | GooglePrivacyDlpV2RequestedOptions | The configuration used for this job. |
| `result` | GooglePrivacyDlpV2Result | Output only. A summary of the outcome of this inspection job. |

### `GooglePrivacyDlpV2InspectJobConfig` fields

| Field | Type | Description |
|---|---|---|
| `actions` | `array<GooglePrivacyDlpV2Action>` | Actions to execute at the completion of the job. |
| `inspectConfig` | GooglePrivacyDlpV2InspectConfig | How and what to scan for. |
| `inspectTemplateName` | string | If provided, will be used as the default for all values in InspectConfig. `inspect_config` will be merged into the values persisted as part of the template. |
| `storageConfig` | GooglePrivacyDlpV2StorageConfig | The data to scan. |

### `GooglePrivacyDlpV2InspectResult` fields

| Field | Type | Description |
|---|---|---|
| `findings` | `array<GooglePrivacyDlpV2Finding>` | List of findings for an item. |
| `findingsTruncated` | boolean | If true, then this item might have more findings than were returned, and the findings returned are an arbitrary subset of all findings. The findings list might be truncated because the input items were too large, or because the server reached the maximum amount of resources allowed for a single API call. For best results, divide the input into smaller batches. |

### `GooglePrivacyDlpV2InspectTemplate` fields

| Field | Type | Description |
|---|---|---|
| `allowLimitedAvailabilityInfoTypes` | boolean | Optional. Enables the use of limited-availability built-in infoTypes (https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference#limited-availability-infotypes) in inspect_config. These infoTypes are supported only in specific regions and can cause scanning errors if used elsewhere. |
| `createTime` | string (google-datetime) | Output only. The creation timestamp of an inspectTemplate. |
| `description` | string | Short description (max 256 chars). |
| `displayName` | string | Display name (max 256 chars). |
| `inspectConfig` | GooglePrivacyDlpV2InspectConfig | The core content of the template. Configuration of the scanning process. |
| `name` | string | Output only. The template name. The template will have one of the following formats: `projects/PROJECT_ID/inspectTemplates/TEMPLATE_ID` OR `organizations/ORGANIZATION_ID/inspectTemplates/TEMPLATE_ID`; |
| `updateTime` | string (google-datetime) | Output only. The last update timestamp of an inspectTemplate. |

### `GooglePrivacyDlpV2InspectionRule` fields

| Field | Type | Description |
|---|---|---|
| `adjustmentRule` | GooglePrivacyDlpV2AdjustmentRule | Adjustment rule. |
| `exclusionRule` | GooglePrivacyDlpV2ExclusionRule | Exclusion rule. |
| `hotwordRule` | GooglePrivacyDlpV2HotwordRule | Hotword-based detection rule. |

### `GooglePrivacyDlpV2InspectionRuleSet` fields

| Field | Type | Description |
|---|---|---|
| `infoTypes` | `array<GooglePrivacyDlpV2InfoType>` | List of infoTypes this rule set is applied to. |
| `rules` | `array<GooglePrivacyDlpV2InspectionRule>` | Set of rules to be applied to infoTypes. The rules are applied in order. |

### `GooglePrivacyDlpV2JobTrigger` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The creation timestamp of a triggeredJob. |
| `description` | string | User provided description (max 256 chars) |
| `displayName` | string | Display name (max 100 chars) |
| `errors` | `array<GooglePrivacyDlpV2Error>` | Output only. A stream of errors encountered when the trigger was activated. Repeated errors may result in the JobTrigger automatically being paused. Will return the last 100 errors. Whenever the JobTrigger is modified this list will be cleared. |
| `inspectJob` | GooglePrivacyDlpV2InspectJobConfig | For inspect jobs, a snapshot of the configuration. |
| `lastRunTime` | string (google-datetime) | Output only. The timestamp of the last time this trigger executed. |
| `name` | string | Output only. Unique resource name for the triggeredJob, assigned by the service when the triggeredJob is created, for example `projects/dlp-test-project/jobTriggers/53234423`. |
| `status` | string enum | Required. A status for this trigger. Values: `STATUS_UNSPECIFIED`, `HEALTHY`, `PAUSED`, `CANCELLED`. |
| `triggers` | `array<GooglePrivacyDlpV2Trigger>` | A list of triggers which will be OR'ed together. Only one in the list needs to trigger for a job to be started. The list may contain only a single Schedule trigger and must have at least one object. |
| `updateTime` | string (google-datetime) | Output only. The last update timestamp of a triggeredJob. |

### `GooglePrivacyDlpV2KAnonymityConfig` fields

| Field | Type | Description |
|---|---|---|
| `entityId` | GooglePrivacyDlpV2EntityId | Message indicating that multiple rows might be associated to a single individual. If the same entity_id is associated to multiple quasi-identifier tuples over distinct rows, we consider the entire collection of tuples as the composite quasi-identifier. This collection is a multiset: the order in which the different tuples appear in the dataset is ignored, but their frequency is taken into account. Important note: a maximum of 1000 rows can be associated to a single entity ID. If more rows are associated with the same entity ID, some might be ignored. |
| `quasiIds` | `array<GooglePrivacyDlpV2FieldId>` | Set of fields to compute k-anonymity over. When multiple fields are specified, they are considered a single composite key. Structs and repeated data types are not supported; however, nested fields are supported so long as they are not structs themselves or nested within a repeated field. |

### `GooglePrivacyDlpV2KAnonymityEquivalenceClass` fields

| Field | Type | Description |
|---|---|---|
| `equivalenceClassSize` | string (int64) | Size of the equivalence class, for example number of rows with the above set of values. |
| `quasiIdsValues` | `array<GooglePrivacyDlpV2Value>` | Set of values defining the equivalence class. One value per quasi-identifier column in the original KAnonymity metric message. The order is always the same as the original request. |

### `GooglePrivacyDlpV2KAnonymityHistogramBucket` fields

| Field | Type | Description |
|---|---|---|
| `bucketSize` | string (int64) | Total number of equivalence classes in this bucket. |
| `bucketValueCount` | string (int64) | Total number of distinct equivalence classes in this bucket. |
| `bucketValues` | `array<GooglePrivacyDlpV2KAnonymityEquivalenceClass>` | Sample of equivalence classes in this bucket. The total number of classes returned per bucket is capped at 20. |
| `equivalenceClassSizeLowerBound` | string (int64) | Lower bound on the size of the equivalence classes in this bucket. |
| `equivalenceClassSizeUpperBound` | string (int64) | Upper bound on the size of the equivalence classes in this bucket. |

### `GooglePrivacyDlpV2KAnonymityResult` fields

| Field | Type | Description |
|---|---|---|
| `equivalenceClassHistogramBuckets` | `array<GooglePrivacyDlpV2KAnonymityHistogramBucket>` | Histogram of k-anonymity equivalence classes. |

### `GooglePrivacyDlpV2KMapEstimationConfig` fields

| Field | Type | Description |
|---|---|---|
| `auxiliaryTables` | `array<GooglePrivacyDlpV2AuxiliaryTable>` | Several auxiliary tables can be used in the analysis. Each custom_tag used to tag a quasi-identifiers column must appear in exactly one column of one auxiliary table. |
| `quasiIds` | `array<GooglePrivacyDlpV2TaggedField>` | Required. Fields considered to be quasi-identifiers. No two columns can have the same tag. |
| `regionCode` | string | ISO 3166-1 alpha-2 region code to use in the statistical modeling. Set if no column is tagged with a region-specific InfoType (like US_ZIP_5) or a region code. |

### `GooglePrivacyDlpV2KMapEstimationHistogramBucket` fields

| Field | Type | Description |
|---|---|---|
| `bucketSize` | string (int64) | Number of records within these anonymity bounds. |
| `bucketValueCount` | string (int64) | Total number of distinct quasi-identifier tuple values in this bucket. |
| `bucketValues` | `array<GooglePrivacyDlpV2KMapEstimationQuasiIdValues>` | Sample of quasi-identifier tuple values in this bucket. The total number of classes returned per bucket is capped at 20. |
| `maxAnonymity` | string (int64) | Always greater than or equal to min_anonymity. |
| `minAnonymity` | string (int64) | Always positive. |

### `GooglePrivacyDlpV2KMapEstimationQuasiIdValues` fields

| Field | Type | Description |
|---|---|---|
| `estimatedAnonymity` | string (int64) | The estimated anonymity for these quasi-identifier values. |
| `quasiIdsValues` | `array<GooglePrivacyDlpV2Value>` | The quasi-identifier values. |

### `GooglePrivacyDlpV2KMapEstimationResult` fields

| Field | Type | Description |
|---|---|---|
| `kMapEstimationHistogram` | `array<GooglePrivacyDlpV2KMapEstimationHistogramBucket>` | The intervals \[min_anonymity, max_anonymity\] do not overlap. If a value doesn't correspond to any such interval, the associated frequency is zero. For example, the following records: {min_anonymity: 1, max_anonymity: 1, frequency: 17} {min_anonymity: 2, max_anonymity: 3, frequency: 42} {min_anonymity: 5, max_anonymity: 10, frequency: 99} mean that there are no record with an estimated anonymity of 4, 5, or larger than 10. |

### `GooglePrivacyDlpV2Key` fields

| Field | Type | Description |
|---|---|---|
| `partitionId` | GooglePrivacyDlpV2PartitionId | Entities are partitioned into subsets, currently identified by a project ID and namespace ID. Queries are scoped to a single partition. |
| `path` | `array<GooglePrivacyDlpV2PathElement>` | The entity path. An entity path consists of one or more elements composed of a kind and a string or numerical identifier, which identify entities. The first element identifies a \_root entity\_, the second element identifies a \_child\_ of the root entity, the third element identifies a child of the second entity, and so forth. The entities identified by all prefixes of the path are called the element's \_ancestors\_. A path can never be empty, and a path can have at most 100 elements. |

### `GooglePrivacyDlpV2KeyValueMetadataLabel` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | The metadata key. The format depends on the source of the metadata. Example: - `MSIP_Label_122709e3-8f6b-4860-985f-7f722a94f61e_Enabled` (a Microsoft Purview Information Protection key example) |

### `GooglePrivacyDlpV2KeyValueMetadataProperty` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | The key of the property. |
| `value` | string | The value of the property. |

### `GooglePrivacyDlpV2KindExpression` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The name of the kind. |

### `GooglePrivacyDlpV2KmsWrappedCryptoKey` fields

| Field | Type | Description |
|---|---|---|
| `cryptoKeyName` | string | Required. The resource name of the KMS CryptoKey to use for unwrapping. |
| `wrappedKey` | string (byte) | Required. The wrapped data crypto key. |

### `GooglePrivacyDlpV2LDiversityConfig` fields

| Field | Type | Description |
|---|---|---|
| `quasiIds` | `array<GooglePrivacyDlpV2FieldId>` | Set of quasi-identifiers indicating how equivalence classes are defined for the l-diversity computation. When multiple fields are specified, they are considered a single composite key. |
| `sensitiveAttribute` | GooglePrivacyDlpV2FieldId | Sensitive field for computing the l-value. |

### `GooglePrivacyDlpV2LDiversityEquivalenceClass` fields

| Field | Type | Description |
|---|---|---|
| `equivalenceClassSize` | string (int64) | Size of the k-anonymity equivalence class. |
| `numDistinctSensitiveValues` | string (int64) | Number of distinct sensitive values in this equivalence class. |
| `quasiIdsValues` | `array<GooglePrivacyDlpV2Value>` | Quasi-identifier values defining the k-anonymity equivalence class. The order is always the same as the original request. |
| `topSensitiveValues` | `array<GooglePrivacyDlpV2ValueFrequency>` | Estimated frequencies of top sensitive values. |

### `GooglePrivacyDlpV2LDiversityHistogramBucket` fields

| Field | Type | Description |
|---|---|---|
| `bucketSize` | string (int64) | Total number of equivalence classes in this bucket. |
| `bucketValueCount` | string (int64) | Total number of distinct equivalence classes in this bucket. |
| `bucketValues` | `array<GooglePrivacyDlpV2LDiversityEquivalenceClass>` | Sample of equivalence classes in this bucket. The total number of classes returned per bucket is capped at 20. |
| `sensitiveValueFrequencyLowerBound` | string (int64) | Lower bound on the sensitive value frequencies of the equivalence classes in this bucket. |
| `sensitiveValueFrequencyUpperBound` | string (int64) | Upper bound on the sensitive value frequencies of the equivalence classes in this bucket. |

### `GooglePrivacyDlpV2LDiversityResult` fields

| Field | Type | Description |
|---|---|---|
| `sensitiveValueFrequencyHistogramBuckets` | `array<GooglePrivacyDlpV2LDiversityHistogramBucket>` | Histogram of l-diversity equivalence class sensitive value frequencies. |

### `GooglePrivacyDlpV2LabelField` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The identifier of the Label Field. |
| `value` | string | The value of the Label Field to match. |

### `GooglePrivacyDlpV2LabelFieldMetadata` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The identifier of the Label Field. |
| `value` | GooglePrivacyDlpV2Value | The value of the Label Field. |

### `GooglePrivacyDlpV2LargeCustomDictionaryConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigQueryField` | GooglePrivacyDlpV2BigQueryField | Field in a BigQuery table where each cell represents a dictionary phrase. |
| `cloudStorageFileSet` | GooglePrivacyDlpV2CloudStorageFileSet | Set of files containing newline-delimited lists of dictionary phrases. |
| `outputPath` | GooglePrivacyDlpV2CloudStoragePath | Location to store dictionary artifacts in Cloud Storage. These files will only be accessible by project owners and the DLP API. If any of these artifacts are modified, the dictionary is considered invalid and can no longer be used. |

### `GooglePrivacyDlpV2LargeCustomDictionaryStats` fields

| Field | Type | Description |
|---|---|---|
| `approxNumPhrases` | string (int64) | Approximate number of distinct phrases in the dictionary. |

### `GooglePrivacyDlpV2LikelihoodAdjustment` fields

| Field | Type | Description |
|---|---|---|
| `fixedLikelihood` | string enum | Set the likelihood of a finding to a fixed value. Values: `LIKELIHOOD_UNSPECIFIED`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `relativeLikelihood` | integer (int32) | Increase or decrease the likelihood by the specified number of levels. For example, if a finding would be `POSSIBLE` without the detection rule and `relative_likelihood` is 1, then it is upgraded to `LIKELY`, while a value of -1 would downgrade it to `UNLIKELY`. Likelihood may never drop below `VERY_UNLIKELY` or exceed `VERY_LIKELY`, so applying an adjustment of 1 followed by an adjustment of -1 when base likelihood is `VERY_LIKELY` will result in a final likelihood of `LIKELY`. |

### `GooglePrivacyDlpV2ListColumnDataProfilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `columnDataProfiles` | `array<GooglePrivacyDlpV2ColumnDataProfile>` | List of data profiles. |
| `nextPageToken` | string | The next page token. |

### `GooglePrivacyDlpV2ListConnectionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `connections` | `array<GooglePrivacyDlpV2Connection>` | List of connections. |
| `nextPageToken` | string | Token to retrieve the next page of results. An empty value means there are no more results. |

### `GooglePrivacyDlpV2ListContentPoliciesResponse` fields

| Field | Type | Description |
|---|---|---|
| `contentPolicies` | `array<GooglePrivacyDlpV2ContentPolicy>` | List of content policies. |
| `nextPageToken` | string | Token to retrieve the next page of results. An empty value means there are no more results. |

### `GooglePrivacyDlpV2ListDeidentifyTemplatesResponse` fields

| Field | Type | Description |
|---|---|---|
| `deidentifyTemplates` | `array<GooglePrivacyDlpV2DeidentifyTemplate>` | List of deidentify templates, up to page_size in ListDeidentifyTemplatesRequest. |
| `nextPageToken` | string | If the next page is available then the next page token to be used in the following ListDeidentifyTemplates request. |

### `GooglePrivacyDlpV2ListDiscoveryConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `discoveryConfigs` | `array<GooglePrivacyDlpV2DiscoveryConfig>` | List of configs, up to page_size in ListDiscoveryConfigsRequest. |
| `nextPageToken` | string | If the next page is available then this value is the next page token to be used in the following ListDiscoveryConfigs request. |

### `GooglePrivacyDlpV2ListDlpJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `jobs` | `array<GooglePrivacyDlpV2DlpJob>` | A list of DlpJobs that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `GooglePrivacyDlpV2ListFileStoreDataProfilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `fileStoreDataProfiles` | `array<GooglePrivacyDlpV2FileStoreDataProfile>` | List of data profiles. |
| `nextPageToken` | string | The next page token. |

### `GooglePrivacyDlpV2ListInfoTypesResponse` fields

| Field | Type | Description |
|---|---|---|
| `infoTypes` | `array<GooglePrivacyDlpV2InfoTypeDescription>` | Set of sensitive infoTypes. |

### `GooglePrivacyDlpV2ListInspectTemplatesResponse` fields

| Field | Type | Description |
|---|---|---|
| `inspectTemplates` | `array<GooglePrivacyDlpV2InspectTemplate>` | List of inspectTemplates, up to page_size in ListInspectTemplatesRequest. |
| `nextPageToken` | string | If the next page is available then the next page token to be used in the following ListInspectTemplates request. |

### `GooglePrivacyDlpV2ListJobTriggersResponse` fields

| Field | Type | Description |
|---|---|---|
| `jobTriggers` | `array<GooglePrivacyDlpV2JobTrigger>` | List of triggeredJobs, up to page_size in ListJobTriggersRequest. |
| `nextPageToken` | string | If the next page is available then this value is the next page token to be used in the following ListJobTriggers request. |

### `GooglePrivacyDlpV2ListProjectDataProfilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The next page token. |
| `projectDataProfiles` | `array<GooglePrivacyDlpV2ProjectDataProfile>` | List of data profiles. |

### `GooglePrivacyDlpV2ListStoredInfoTypesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | If the next page is available then the next page token to be used in the following ListStoredInfoTypes request. |
| `storedInfoTypes` | `array<GooglePrivacyDlpV2StoredInfoType>` | List of storedInfoTypes, up to page_size in ListStoredInfoTypesRequest. |

### `GooglePrivacyDlpV2ListTableDataProfilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The next page token. |
| `tableDataProfiles` | `array<GooglePrivacyDlpV2TableDataProfile>` | List of data profiles. |

### `GooglePrivacyDlpV2Location` fields

| Field | Type | Description |
|---|---|---|
| `byteRange` | GooglePrivacyDlpV2Range | Zero-based byte offsets delimiting the finding. These are relative to the finding's containing element. Note that when the content is not textual, this references the UTF-8 encoded textual representation of the content. Omitted if content is an image. |
| `codepointRange` | GooglePrivacyDlpV2Range | Unicode character offsets delimiting the finding. These are relative to the finding's containing element. Provided when the content is text. |
| `container` | GooglePrivacyDlpV2Container | Information about the container where this finding occurred, if available. |
| `contentLocations` | `array<GooglePrivacyDlpV2ContentLocation>` | List of nested objects pointing to the precise location of the finding within the file or record. |

### `GooglePrivacyDlpV2LocationSupport` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<string>` | Specific locations where the feature may be used. Examples: us-central1, us, asia, global If scope is ANY_LOCATION, no regions will be listed. |
| `regionalizationScope` | string enum | The current scope for location on this feature. This may expand over time. Values: `REGIONALIZATION_SCOPE_UNSPECIFIED`, `REGIONAL`, `ANY_LOCATION`. |

### `GooglePrivacyDlpV2LogToBigQuery` fields

| Field | Type | Description |
|---|---|---|
| `datasetId` | string | Required. The ID of the dataset containing the BigQuery table to write to. |
| `projectId` | string | Required. The ID of the project containing the BigQuery table to write to. |
| `tableId` | string | Required. The ID of the BigQuery table to write to. |

### `GooglePrivacyDlpV2LoggingConfig` fields

| Field | Type | Description |
|---|---|---|
| `logToBigQuery` | GooglePrivacyDlpV2LogToBigQuery | Optional. Log the actions taken to a BigQuery table. |

### `GooglePrivacyDlpV2MessagePart` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | String content for text-based messages. |

### `GooglePrivacyDlpV2MetadataKeyValueExpression` fields

| Field | Type | Description |
|---|---|---|
| `keyRegex` | string | The regular expression for the key. Key should be non-empty. |
| `valueRegex` | string | The regular expression for the value. Value should be non-empty. |

### `GooglePrivacyDlpV2MetadataLocation` fields

| Field | Type | Description |
|---|---|---|
| `keyValueMetadataLabel` | GooglePrivacyDlpV2KeyValueMetadataLabel | Metadata key that contains the finding. |
| `storageLabel` | GooglePrivacyDlpV2StorageMetadataLabel | Storage metadata. |
| `type` | string enum | Type of metadata containing the finding. Values: `METADATATYPE_UNSPECIFIED`, `STORAGE_METADATA`, `CONTENT_METADATA`, `CLIENT_PROVIDED_METADATA`. |

### `GooglePrivacyDlpV2NumericalStatsConfig` fields

| Field | Type | Description |
|---|---|---|
| `field` | GooglePrivacyDlpV2FieldId | Field to compute numerical stats on. Supported types are integer, float, date, datetime, timestamp, time. |

### `GooglePrivacyDlpV2NumericalStatsResult` fields

| Field | Type | Description |
|---|---|---|
| `maxValue` | GooglePrivacyDlpV2Value | Maximum value appearing in the column. |
| `minValue` | GooglePrivacyDlpV2Value | Minimum value appearing in the column. |
| `quantileValues` | `array<GooglePrivacyDlpV2Value>` | List of 99 values that partition the set of field values into 100 equal sized buckets. |

### `GooglePrivacyDlpV2OrConditions` fields

| Field | Type | Description |
|---|---|---|
| `minAge` | string (google-duration) | Minimum age a table must have before Cloud DLP can profile it. Value must be 1 hour or greater. |
| `minRowCount` | integer (int32) | Minimum number of rows that should be present before Cloud DLP profiles a table |

### `GooglePrivacyDlpV2OrgConfig` fields

| Field | Type | Description |
|---|---|---|
| `location` | GooglePrivacyDlpV2DiscoveryStartingLocation | The data to scan: folder, org, or project |
| `projectId` | string | The project that will run the scan. The DLP service account that exists within this project must have access to all resources that are profiled, and the DLP API must be enabled. |

### `GooglePrivacyDlpV2OtherCloudDiscoveryStartingLocation` fields

| Field | Type | Description |
|---|---|---|
| `awsLocation` | GooglePrivacyDlpV2AwsDiscoveryStartingLocation | The AWS starting location for discovery. |

### `GooglePrivacyDlpV2OtherCloudDiscoveryTarget` fields

| Field | Type | Description |
|---|---|---|
| `conditions` | GooglePrivacyDlpV2DiscoveryOtherCloudConditions | Optional. In addition to matching the filter, these conditions must be true before a profile is generated. |
| `dataSourceType` | GooglePrivacyDlpV2DataSourceType | Required. The type of data profiles generated by this discovery target. Supported values are: \* aws/s3/bucket |
| `disabled` | GooglePrivacyDlpV2Disabled | Disable profiling for resources that match this filter. |
| `filter` | GooglePrivacyDlpV2DiscoveryOtherCloudFilter | Required. The resources that the discovery cadence applies to. The first target with a matching filter will be the one to apply to a resource. |
| `generationCadence` | GooglePrivacyDlpV2DiscoveryOtherCloudGenerationCadence | How often and when to update data profiles. New resources that match both the filter and conditions are scanned as quickly as possible depending on system capacity. |

### `GooglePrivacyDlpV2OtherCloudResourceCollection` fields

| Field | Type | Description |
|---|---|---|
| `includeRegexes` | GooglePrivacyDlpV2OtherCloudResourceRegexes | A collection of regular expressions to match a resource against. |

### `GooglePrivacyDlpV2OtherCloudResourceRegex` fields

| Field | Type | Description |
|---|---|---|
| `amazonS3BucketRegex` | GooglePrivacyDlpV2AmazonS3BucketRegex | Regex for Amazon S3 buckets. |

### `GooglePrivacyDlpV2OtherCloudResourceRegexes` fields

| Field | Type | Description |
|---|---|---|
| `patterns` | `array<GooglePrivacyDlpV2OtherCloudResourceRegex>` | A group of regular expression patterns to match against one or more resources. Maximum of 100 entries. The sum of all regular expression's length can't exceed 10 KiB. |

### `GooglePrivacyDlpV2OtherCloudSingleResourceReference` fields

| Field | Type | Description |
|---|---|---|
| `amazonS3Bucket` | GooglePrivacyDlpV2AmazonS3Bucket | Amazon S3 bucket. |

### `GooglePrivacyDlpV2OtherInfoTypeSummary` fields

| Field | Type | Description |
|---|---|---|
| `estimatedPrevalence` | integer (int32) | Approximate percentage of non-null rows that contained data detected by this infotype. |
| `excludedFromAnalysis` | boolean | Whether this infoType was excluded from sensitivity and risk analysis due to factors such as low prevalence (subject to change). |
| `infoType` | GooglePrivacyDlpV2InfoType | The other infoType. |

### `GooglePrivacyDlpV2OutputStorageConfig` fields

| Field | Type | Description |
|---|---|---|
| `outputSchema` | string enum | Schema used for writing the findings for Inspect jobs. This field is only used for Inspect and must be unspecified for Risk jobs. Columns are derived from the `Finding` object. If appending to an existing table, any columns from the predefined schema that are missing will be added. No columns in the existing table will be deleted. If unspecified, then all available columns will be used for a new table or an (existing) table with no schema, and no changes will be made to an existing table that has a schema. Only for use with external storage. Values: `OUTPUT_SCHEMA_UNSPECIFIED`, `BASIC_COLUMNS`, `GCS_COLUMNS`, `DATASTORE_COLUMNS`, `BIG_QUERY_COLUMNS`, `ALL_COLUMNS`. |
| `storagePath` | GooglePrivacyDlpV2CloudStoragePath | Store findings in an existing Cloud Storage bucket. Files will be generated with the job ID and file part number as the filename and will contain findings in textproto format as SaveToGcsFindingsOutput. The filename will follow the naming convention `-`. Example: `my-job-id-2`. Supported for Inspect jobs. The bucket must not be the same as the bucket being inspected. If storing findings to Cloud Storage, the output schema field should not be set. If set, it will be ignored. |
| `table` | GooglePrivacyDlpV2BigQueryTable | Store findings in an existing table or a new table in an existing dataset. If table_id is not set a new one will be generated for you with the following format: dlp_googleapis_yyyy_mm_dd\_\[dlp_job_id\]. Pacific time zone will be used for generating the date details. For Inspect, each column in an existing output table must have the same name, type, and mode of a field in the `Finding` object. For Risk, an existing output table should be the output of a previous Risk analysis job run on the same source table, with the same privacy metric and quasi-identifiers. Risk jobs that analyze the same table but compute a different privacy metric, or use different sets of quasi-identifiers, cannot store their results in the same table. |

### `GooglePrivacyDlpV2PartitionId` fields

| Field | Type | Description |
|---|---|---|
| `namespaceId` | string | If not empty, the ID of the namespace to which the entities belong. |
| `projectId` | string | The ID of the project to which the entities belong. |

### `GooglePrivacyDlpV2PathElement` fields

| Field | Type | Description |
|---|---|---|
| `id` | string (int64) | The auto-allocated ID of the entity. Never equal to zero. Values less than zero are discouraged and may not be supported in the future. |
| `kind` | string | The kind of the entity. A kind matching regex `__.*__` is reserved/read-only. A kind must not contain more than 1500 bytes when UTF-8 encoded. Cannot be `""`. |
| `name` | string | The name of the entity. A name matching regex `__.*__` is reserved/read-only. A name must not be more than 1500 bytes when UTF-8 encoded. Cannot be `""`. |

### `GooglePrivacyDlpV2PolicyAction` fields

| Field | Type | Description |
|---|---|---|
| `returnVerdict` | string enum | Optional. If set, the verdict will be returned to the user. Values: `CONTENT_POLICY_VERDICT_UNSPECIFIED`, `ALLOW`, `BLOCK`. |

### `GooglePrivacyDlpV2PolicyCondition` fields

| Field | Type | Description |
|---|---|---|
| `infoTypeCondition` | GooglePrivacyDlpV2InfoTypeCondition | A condition based on info types. |

### `GooglePrivacyDlpV2PolicyRule` fields

| Field | Type | Description |
|---|---|---|
| `action` | GooglePrivacyDlpV2PolicyAction | Required. Action to take if this rule applies. |
| `conditions` | `array<GooglePrivacyDlpV2PolicyCondition>` | Optional. Conditions that must match for this rule to apply. All conditions must match (`AND`). For `OR` conditions, use multiple rules. |

### `GooglePrivacyDlpV2PrimitiveTransformation` fields

| Field | Type | Description |
|---|---|---|
| `bucketingConfig` | GooglePrivacyDlpV2BucketingConfig | Bucketing |
| `characterMaskConfig` | GooglePrivacyDlpV2CharacterMaskConfig | Mask |
| `cryptoDeterministicConfig` | GooglePrivacyDlpV2CryptoDeterministicConfig | Deterministic Crypto |
| `cryptoHashConfig` | GooglePrivacyDlpV2CryptoHashConfig | Crypto |
| `cryptoReplaceFfxFpeConfig` | GooglePrivacyDlpV2CryptoReplaceFfxFpeConfig | Ffx-Fpe. Strongly discouraged, consider using CryptoDeterministicConfig instead. Fpe is computationally expensive incurring latency costs. |
| `dateShiftConfig` | GooglePrivacyDlpV2DateShiftConfig | Date Shift |
| `fixedSizeBucketingConfig` | GooglePrivacyDlpV2FixedSizeBucketingConfig | Fixed size bucketing |
| `redactConfig` | GooglePrivacyDlpV2RedactConfig | Redact |
| `replaceConfig` | GooglePrivacyDlpV2ReplaceValueConfig | Replace with a specified value. |
| `replaceDictionaryConfig` | GooglePrivacyDlpV2ReplaceDictionaryConfig | Replace with a value randomly drawn (with replacement) from a dictionary. |
| `replaceWithInfoTypeConfig` | GooglePrivacyDlpV2ReplaceWithInfoTypeConfig | Replace with infotype |
| `timePartConfig` | GooglePrivacyDlpV2TimePartConfig | Time extraction |

### `GooglePrivacyDlpV2PrivacyMetric` fields

| Field | Type | Description |
|---|---|---|
| `categoricalStatsConfig` | GooglePrivacyDlpV2CategoricalStatsConfig | Categorical stats |
| `deltaPresenceEstimationConfig` | GooglePrivacyDlpV2DeltaPresenceEstimationConfig | delta-presence |
| `kAnonymityConfig` | GooglePrivacyDlpV2KAnonymityConfig | K-anonymity |
| `kMapEstimationConfig` | GooglePrivacyDlpV2KMapEstimationConfig | k-map |
| `lDiversityConfig` | GooglePrivacyDlpV2LDiversityConfig | l-diversity |
| `numericalStatsConfig` | GooglePrivacyDlpV2NumericalStatsConfig | Numerical stats |

### `GooglePrivacyDlpV2ProcessingLocation` fields

| Field | Type | Description |
|---|---|---|
| `documentFallbackLocation` | GooglePrivacyDlpV2DocumentFallbackLocation | Document processing falls back using this configuration. |
| `imageFallbackLocation` | GooglePrivacyDlpV2ImageFallbackLocation | Image processing falls back using this configuration. |

### `GooglePrivacyDlpV2ProfileStatus` fields

| Field | Type | Description |
|---|---|---|
| `status` | GoogleRpcStatus | Profiling status code and optional message. The `status.code` value is 0 (default value) for OK. |
| `timestamp` | string (google-datetime) | Time when the profile generation status was updated |

### `GooglePrivacyDlpV2ProjectDataProfile` fields

| Field | Type | Description |
|---|---|---|
| `dataRiskLevel` | GooglePrivacyDlpV2DataRiskLevel | The data risk level of this project. |
| `fileStoreDataProfileCount` | string (int64) | The number of file store data profiles generated for this project. |
| `name` | string | The resource name of the profile. |
| `profileLastGenerated` | string (google-datetime) | The last time the profile was generated. |
| `profileStatus` | GooglePrivacyDlpV2ProfileStatus | Success or error status of the last attempt to profile the project. |
| `projectId` | string | Project ID or account that was profiled. |
| `sensitivityScore` | GooglePrivacyDlpV2SensitivityScore | The sensitivity score of this project. |
| `tableDataProfileCount` | string (int64) | The number of table data profiles generated for this project. |

### `GooglePrivacyDlpV2Proximity` fields

| Field | Type | Description |
|---|---|---|
| `windowAfter` | integer (int32) | Number of characters after the finding to consider. |
| `windowBefore` | integer (int32) | Number of characters before the finding to consider. For tabular data, if you want to modify the likelihood of an entire column of findngs, set this to 1. For more information, see Hotword example: Set the match likelihood of a table column (https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-likelihood#match-column-values). |

### `GooglePrivacyDlpV2PubSubCondition` fields

| Field | Type | Description |
|---|---|---|
| `minimumRiskScore` | string enum | The minimum data risk score that triggers the condition. Values: `PROFILE_SCORE_BUCKET_UNSPECIFIED`, `HIGH`, `MEDIUM_OR_HIGH`. |
| `minimumSensitivityScore` | string enum | The minimum sensitivity level that triggers the condition. Values: `PROFILE_SCORE_BUCKET_UNSPECIFIED`, `HIGH`, `MEDIUM_OR_HIGH`. |

### `GooglePrivacyDlpV2PubSubExpressions` fields

| Field | Type | Description |
|---|---|---|
| `conditions` | `array<GooglePrivacyDlpV2PubSubCondition>` | Conditions to apply to the expression. |
| `logicalOperator` | string enum | The operator to apply to the collection of conditions. Values: `LOGICAL_OPERATOR_UNSPECIFIED`, `OR`, `AND`. |

### `GooglePrivacyDlpV2PubSubNotification` fields

| Field | Type | Description |
|---|---|---|
| `detailOfMessage` | string enum | How much data to include in the Pub/Sub message. If the user wishes to limit the size of the message, they can use resource_name and fetch the profile fields they wish to. Per table profile (not per column). Values: `DETAIL_LEVEL_UNSPECIFIED`, `TABLE_PROFILE`, `RESOURCE_NAME`, `FILE_STORE_PROFILE`. |
| `event` | string enum | The type of event that triggers a Pub/Sub. At most one `PubSubNotification` per EventType is permitted. Values: `EVENT_TYPE_UNSPECIFIED`, `NEW_PROFILE`, `CHANGED_PROFILE`, `SCORE_INCREASED`, `ERROR_CHANGED`. |
| `pubsubCondition` | GooglePrivacyDlpV2DataProfilePubSubCondition | Conditions (e.g., data risk or sensitivity level) for triggering a Pub/Sub. |
| `topic` | string | Cloud Pub/Sub topic to send notifications to. Format is projects/{project}/topics/{topic}. |

### `GooglePrivacyDlpV2PublishToDataplexCatalog` fields

| Field | Type | Description |
|---|---|---|
| `lowerDataRiskToLow` | boolean | Whether creating a Dataplex Universal Catalog aspect for a profiled resource should lower the risk of the profile for that resource. This also lowers the data risk of resources at the lower levels of the resource hierarchy. For example, reducing the data risk of a table data profile also reduces the data risk of the constituent column data profiles. |

### `GooglePrivacyDlpV2PublishToPubSub` fields

| Field | Type | Description |
|---|---|---|
| `topic` | string | Cloud Pub/Sub topic to send notifications to. The topic must have given publishing access rights to the DLP API service account executing the long running DlpJob sending the notifications. Format is projects/{project}/topics/{topic}. |

### `GooglePrivacyDlpV2QuasiId` fields

| Field | Type | Description |
|---|---|---|
| `customTag` | string | A column can be tagged with a custom tag. In this case, the user must indicate an auxiliary table that contains statistical information on the possible values of this column. |
| `field` | GooglePrivacyDlpV2FieldId | Required. Identifies the column. |
| `inferred` | GoogleProtobufEmpty | If no semantic tag is indicated, we infer the statistical model from the distribution of values in the input data |
| `infoType` | GooglePrivacyDlpV2InfoType | A column can be tagged with a InfoType to use the relevant public dataset as a statistical model of population, if available. We currently support US ZIP codes, region codes, ages and genders. To programmatically obtain the list of supported InfoTypes, use ListInfoTypes with the supported_by=RISK_ANALYSIS filter. |

### `GooglePrivacyDlpV2QuasiIdField` fields

| Field | Type | Description |
|---|---|---|
| `customTag` | string | A auxiliary field. |
| `field` | GooglePrivacyDlpV2FieldId | Identifies the column. |

### `GooglePrivacyDlpV2QuasiIdentifierField` fields

| Field | Type | Description |
|---|---|---|
| `customTag` | string | A column can be tagged with a custom tag. In this case, the user must indicate an auxiliary table that contains statistical information on the possible values of this column. |
| `field` | GooglePrivacyDlpV2FieldId | Identifies the column. |

### `GooglePrivacyDlpV2QuoteInfo` fields

| Field | Type | Description |
|---|---|---|
| `dateTime` | GooglePrivacyDlpV2DateTime | The date time indicated by the quote. |

### `GooglePrivacyDlpV2Range` fields

| Field | Type | Description |
|---|---|---|
| `end` | string (int64) | Index of the last character of the range (exclusive). |
| `start` | string (int64) | Index of the first character of the range (inclusive). |

### `GooglePrivacyDlpV2RecordCondition` fields

| Field | Type | Description |
|---|---|---|
| `expressions` | GooglePrivacyDlpV2Expressions | An expression. |

### `GooglePrivacyDlpV2RecordKey` fields

| Field | Type | Description |
|---|---|---|
| `bigQueryKey` | GooglePrivacyDlpV2BigQueryKey | Datastore key |
| `datastoreKey` | GooglePrivacyDlpV2DatastoreKey | BigQuery key |
| `idValues` | `array<string>` | Values of identifying columns in the given row. Order of values matches the order of `identifying_fields` specified in the scanning request. |

### `GooglePrivacyDlpV2RecordLocation` fields

| Field | Type | Description |
|---|---|---|
| `fieldId` | GooglePrivacyDlpV2FieldId | Field id of the field containing the finding. |
| `recordKey` | GooglePrivacyDlpV2RecordKey | Key of the finding. |
| `tableLocation` | GooglePrivacyDlpV2TableLocation | Location within a `ContentItem.Table`. |

### `GooglePrivacyDlpV2RecordSuppression` fields

| Field | Type | Description |
|---|---|---|
| `condition` | GooglePrivacyDlpV2RecordCondition | A condition that when it evaluates to true will result in the record being evaluated to be suppressed from the transformed content. |

### `GooglePrivacyDlpV2RecordTransformation` fields

| Field | Type | Description |
|---|---|---|
| `containerTimestamp` | string (google-datetime) | Findings container modification timestamp, if applicable. |
| `containerVersion` | string | Container version, if available ("generation" for Cloud Storage). |
| `fieldId` | GooglePrivacyDlpV2FieldId | For record transformations, provide a field. |

### `GooglePrivacyDlpV2RecordTransformations` fields

| Field | Type | Description |
|---|---|---|
| `fieldTransformations` | `array<GooglePrivacyDlpV2FieldTransformation>` | Transform the record by applying various field transformations. |
| `recordSuppressions` | `array<GooglePrivacyDlpV2RecordSuppression>` | Configuration defining which records get suppressed entirely. Records that match any suppression rule are omitted from the output. |

### `GooglePrivacyDlpV2RedactImageRequest` fields

| Field | Type | Description |
|---|---|---|
| `byteItem` | GooglePrivacyDlpV2ByteContentItem | The content must be PNG, JPEG, SVG or BMP. |
| `deidentifyTemplate` | string | The full resource name of the de-identification template to use. Settings in the main `image_redaction_configs` field override the corresponding settings in this de-identification template. The request fails if the type of the template's deidentify_config is not image_transformations. |
| `imageRedactionConfigs` | `array<GooglePrivacyDlpV2ImageRedactionConfig>` | The configuration for specifying what content to redact from images. |
| `includeFindings` | boolean | Whether the response should include findings along with the redacted image. |
| `inspectConfig` | GooglePrivacyDlpV2InspectConfig | Configuration for the inspector. |
| `inspectTemplate` | string | The full resource name of the inspection template to use. Settings in the main `inspect_config` field override the corresponding settings in this inspection template. The merge behavior is as follows: - Singular field: The main field's value replaces the value of the corresponding field in the template. - Repeated fields: The field values are appended to the list defined in the template. - Sub-messages and groups: The fields are recursively merged. |
| `locationId` | string | Deprecated. This field has no effect. |

### `GooglePrivacyDlpV2RedactImageResponse` fields

| Field | Type | Description |
|---|---|---|
| `extractedText` | string | If an image was being inspected and the InspectConfig's include_quote was set to true, then this field will include all text, if any, that was found in the image. |
| `inspectResult` | GooglePrivacyDlpV2InspectResult | The findings. Populated when include_findings in the request is true. |
| `redactedImage` | string (byte) | The redacted image. The type will be the same as the original image. |

### `GooglePrivacyDlpV2Regex` fields

| Field | Type | Description |
|---|---|---|
| `groupIndexes` | `array<integer (int32)>` | The index of the submatch to extract as findings. When not specified, the entire match is returned. No more than 3 may be included. |
| `pattern` | string | Pattern defining the regular expression. Its syntax (https://github.com/google/re2/wiki/Syntax) can be found under the google/re2 repository on GitHub. |

### `GooglePrivacyDlpV2ReidentifyContentRequest` fields

| Field | Type | Description |
|---|---|---|
| `inspectConfig` | GooglePrivacyDlpV2InspectConfig | Configuration for the inspector. |
| `inspectTemplateName` | string | Template to use. Any configuration directly specified in `inspect_config` will override those set in the template. Singular fields that are set in this request will replace their corresponding fields in the template. Repeated fields are appended. Singular sub-messages and groups are recursively merged. |
| `item` | GooglePrivacyDlpV2ContentItem | The item to re-identify. Will be treated as text. |
| `locationId` | string | Deprecated. This field has no effect. |
| `reidentifyConfig` | GooglePrivacyDlpV2DeidentifyConfig | Configuration for the re-identification of the content item. This field shares the same proto message type that is used for de-identification, however its usage here is for the reversal of the previous de-identification. Re-identification is performed by examining the transformations used to de-identify the items and executing the reverse. This requires that only reversible transformations be provided here. The reversible transformations are: - `CryptoDeterministicConfig` - `CryptoReplaceFfxFpeConfig` |
| `reidentifyTemplateName` | string | Template to use. References an instance of `DeidentifyTemplate`. Any configuration directly specified in `reidentify_config` or `inspect_config` will override those set in the template. The `DeidentifyTemplate` used must include only reversible transformations. Singular fields that are set in this request will replace their corresponding fields in the template. Repeated fields are appended. Singular sub-messages and groups are recursively merged. |

### `GooglePrivacyDlpV2ReidentifyContentResponse` fields

| Field | Type | Description |
|---|---|---|
| `item` | GooglePrivacyDlpV2ContentItem | The re-identified item. |
| `overview` | GooglePrivacyDlpV2TransformationOverview | An overview of the changes that were made to the `item`. |

### `GooglePrivacyDlpV2RelatedResource` fields

| Field | Type | Description |
|---|---|---|
| `fullResource` | string | The full resource name of the related resource. |

### `GooglePrivacyDlpV2ReplaceDictionaryConfig` fields

| Field | Type | Description |
|---|---|---|
| `wordList` | GooglePrivacyDlpV2WordList | A list of words to select from for random replacement. The limits (https://docs.cloud.google.com/sensitive-data-protection/limits) page contains details about the size limits of dictionaries. |

### `GooglePrivacyDlpV2ReplaceValueConfig` fields

| Field | Type | Description |
|---|---|---|
| `newValue` | GooglePrivacyDlpV2Value | Value to replace it with. |

### `GooglePrivacyDlpV2RequestedDeidentifyOptions` fields

| Field | Type | Description |
|---|---|---|
| `snapshotDeidentifyTemplate` | GooglePrivacyDlpV2DeidentifyTemplate | Snapshot of the state of the `DeidentifyTemplate` from the Deidentify action at the time this job was run. |
| `snapshotImageRedactTemplate` | GooglePrivacyDlpV2DeidentifyTemplate | Snapshot of the state of the image transformation `DeidentifyTemplate` from the `Deidentify` action at the time this job was run. |
| `snapshotStructuredDeidentifyTemplate` | GooglePrivacyDlpV2DeidentifyTemplate | Snapshot of the state of the structured `DeidentifyTemplate` from the `Deidentify` action at the time this job was run. |

### `GooglePrivacyDlpV2RequestedOptions` fields

| Field | Type | Description |
|---|---|---|
| `jobConfig` | GooglePrivacyDlpV2InspectJobConfig | Inspect config. |
| `snapshotInspectTemplate` | GooglePrivacyDlpV2InspectTemplate | Output only. If run with an InspectTemplate, a snapshot of its state at the time of this run. |

### `GooglePrivacyDlpV2RequestedRiskAnalysisOptions` fields

| Field | Type | Description |
|---|---|---|
| `jobConfig` | GooglePrivacyDlpV2RiskAnalysisJobConfig | The job config for the risk job. |

### `GooglePrivacyDlpV2Result` fields

| Field | Type | Description |
|---|---|---|
| `hybridStats` | GooglePrivacyDlpV2HybridInspectStatistics | Statistics related to the processing of hybrid inspect. |
| `infoTypeStats` | `array<GooglePrivacyDlpV2InfoTypeStats>` | Statistics of how many instances of each info type were found during inspect job. |
| `numRowsProcessed` | string (int64) | Number of rows scanned after sampling and time filtering (applicable for row based stores such as BigQuery). |
| `processedBytes` | string (int64) | Total size in bytes that were processed. |
| `totalEstimatedBytes` | string (int64) | Estimate of the number of bytes to process. |

### `GooglePrivacyDlpV2RiskAnalysisJobConfig` fields

| Field | Type | Description |
|---|---|---|
| `actions` | `array<GooglePrivacyDlpV2Action>` | Actions to execute at the completion of the job. Are executed in the order provided. |
| `privacyMetric` | GooglePrivacyDlpV2PrivacyMetric | Privacy metric to compute. |
| `sourceTable` | GooglePrivacyDlpV2BigQueryTable | Input dataset to compute metrics over. |

### `GooglePrivacyDlpV2Row` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<GooglePrivacyDlpV2Value>` | Individual cells. |

### `GooglePrivacyDlpV2SaveFindings` fields

| Field | Type | Description |
|---|---|---|
| `outputConfig` | GooglePrivacyDlpV2OutputStorageConfig | Location to store findings outside of DLP. |

### `GooglePrivacyDlpV2SaveToGcsFindingsOutput` fields

| Field | Type | Description |
|---|---|---|
| `findings` | `array<GooglePrivacyDlpV2Finding>` | List of findings. |

## Notes

- Generated from the Discovery document(s) v2 of `dlp` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/dlp.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20261031) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dlp.v2.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Corrected from the source proto: Discovery dropped the `<bucket>` and `<path>` placeholders of the Cloud Storage URL format in the `FileSet.url` and `CloudStorageFileSet.url` descriptions (shown as `gs:///`); in google/privacy/dlp/v2/storage.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/privacy/dlp/v2/storage.proto) it is `gs://<bucket>/<path>`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GooglePrivacyDlpV2InfoTypeSummary.estimatedPrevalence` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GooglePrivacyDlpV2InspectConfig.contentOptions` (its Discovery description). Replacement or status stated in the description: "Deprecated and unused."
- Deprecated: `GooglePrivacyDlpV2InspectContentRequest.locationId` (its Discovery description). Replacement or status stated in the description: "This field has no effect."
- Deprecated: `GooglePrivacyDlpV2RedactImageRequest.locationId` (its Discovery description). Replacement or status stated in the description: "This field has no effect."
- Deprecated: `GooglePrivacyDlpV2ReidentifyContentRequest.locationId` (its Discovery description). Replacement or status stated in the description: "This field has no effect."
- Source: https://dlp.googleapis.com/$discovery/rest?version=v2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
